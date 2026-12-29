# litert-community/Matcha-TTS

## Resumen

Matcha-TTS en formato LiteRT es una implementación on-device del sistema de síntesis de voz Matcha-TTS, convertida al runtime LiteRT (el nuevo nombre de TensorFlow Lite) por la comunidad `litert-community`. El modelo combina un modelo acústico de flow matching condicional (CFM) con un vocoder HiFi-GAN en dominio temporal, de modo que todo el pipeline de síntesis funciona sin FFT ni iSTFT en ningún punto.

El paquete está pensado para inferencia local en Android y en equipos Apple silicon mediante el runtime `CompiledModel` de LiteRT. Genera audio a 22,05 kHz con una voz en inglés entrenada sobre LJSpeech (voz femenina única de LJSpeech). La versión actual incluye ficheros "multi" (`matcha_*_multi_fp16.tflite`) que contienen varias formas de firma por longitud (64, 256, 128, 384, 512), de manera que una frase corta no paga el coste computacional de una de 5,9 s.

Es relevante porque demuestra una ruta reproducible de conversión PyTorch → LiteRT con pesos fp16, con métricas declaradas (correlación tflite-vs-torch de 1,0 en cada grafo y ≥0,99 en la forma de onda end-to-end) y con latencias medidas en dispositivos reales: entre 39 y 79 ms de símbolos a sonido en la GPU de un Mac M4 Max, y ejecución verificada en Pixel 8a (Tensor G3) y Galaxy S26 (Snapdragon SM8850). El repositorio ocupa unos 0,2 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS: modelo acustico conditional flow matching (CFM) + vocoder HiFi-GAN en dominio temporal, sin FFT/iSTFT; encoder de texto con embeddings de fonemas (178 x 192, f32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | No es un LLM: limites de entrada de 256 simbolos y de 5,9 s (512 tramas mel) por pasada; las frases mas largas deben dividirse |
| Tipos de cuantizacion | Pesos fp16 (los ficheros `*_fp16.tflite`); el decodificador antiguo debe ejecutarse en CPU o en float32 sobre GPU |
| Idiomas soportados | Ingles (`en`), voz LJSpeech |
| Licencia | MIT |
| Formato de pesos | TFLite / LiteRT (`.tflite`), mas `emb.bin` (tabla de embeddings en f32), `g2p_dict.txt.gz`, `config.json` y `g2p_meta.json` |

Ficheros principales y tamanos:

| Fichero | Tamano | Formas / firma | Entrada → salida |
|---|---|---|---|
| `matcha_textenc_multi_fp16.tflite` | 15,1 MB | 64, 256 simbolos | emb[1,L,192] + mask[1,1,L] → mu[1,80,L], logw[1,1,L] |
| `matcha_decoder_multi_fp16.tflite` | 24,3 MB | 128, 256, 384, 512 tramas mel | x,mu[1,80,L] + t_sin[1,160] + mask[1,1,L] → v[1,80,L] |
| `matcha_vocoder_multi_fp16.tflite` | 30,5 MB | 128, 256, 384, 512 tramas mel | mel[1,80,L] → wav[1,1,256·L] |
| `matcha_textenc_fp16.tflite` (antiguo) | 15 MB | 256 simbolos | emb[1,256,192] + mask[1,1,256] → mu[1,80,256], logw[1,1,256] |
| `matcha_decoder_fp16.tflite` (antiguo) | 23 MB | 512 tramas mel | x,mu[1,80,512] + t_sin[1,160] + mask[1,1,512] → v[1,80,512] |
| `matcha_vocoder_fp16.tflite` (antiguo) | 29 MB | 512 tramas mel | mel[1,80,512] → wav[1,1,131072] |
| `dp_g2p_matcha_fp16.tflite` | 26 MB | 96 caracteres | text[1,96] → logits[1,96,64] (IPA) |
| `emb.bin` | 0,1 MB | tabla de embeddings de fonemas (178 x 192 f32) | lookup en host |
| `g2p_dict.txt.gz` | 1,8 MB | diccionario espeak-IPA de 275.000 entradas | G2P primario en host |

## Arquitectura y entrenamiento

El pipeline tiene cuatro etapas: G2P (conversion grafema-fonema), encoder de texto, decodificador acustico y vocoder. El G2P primario es un diccionario espeak-IPA de 275.000 entradas con truncado por longitud maxima de 256 simbolos; para palabras fuera de diccionario, las aplicaciones de ejemplo y la demo web consultan el fichero neuronal `dp_g2p_matcha_fp16.tflite`, que mapea ids de caracteres (96) a logits IPA (64 clases). El encoder de texto transforma embeddings de fonemas (dimension 192, vocabulario de 178 simbolos) en los parametros de la distribucion acustica `mu` (80 canales mel) y `logw` (varianza logaritmica).

El decodificador aplica flow matching condicional con una codificacion senoidal del tiempo `t_sin` de 160 dimensiones sobre representaciones mel de 80 canales, produciendo el campo de velocidad `v`. El vocoder es un HiFi-GAN en dominio temporal que convierte 80 canales mel en 256 muestras de audio por trama mel, es decir, 22,05 kHz con salto de 256. No hay FFT ni iSTFT en ninguna etapa. Los checkpoints originales son `matcha_ljspeech` y `hifigan_T2_v1`, convertidos con `litert-torch` (antes `ai-edge-torch`) y reescritos para ser compatibles con ML Drift en GPU.

Las diferencias entre las dos generaciones de ficheros son tecnicas: los antiguos tienen una unica longitud fija por grafo (256 simbolos / 512 tramas mel); los nuevos son ficheros "multi" generados a partir de los antiguos con los comandos `mean`, `norm`, `lift`, `cut` y `join` de la herramienta `faster_tflite`, compartiendo los pesos entre las distintas formas de firma. El decodificador antiguo presenta problemas numericos en fp16 sobre GPU (los valores crecen demasiado y las salidas son incorrectas), problema que no aparece en el decodificador nuevo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz en ingles (text-to-speech) a 22,05 kHz con voz LJSpeech.
- Pipeline completo sin FFT ni iSTFT: encoder de texto + decodificador CFM + vocoder HiFi-GAN, los tres en LiteRT.
- Conversion grafema-fonema por diccionario espeak-IPA (275.000 entradas) y G2P neuronal de respaldo para palabras desconocidas (`dp_g2p_matcha_fp16.tflite`).
- Ejecucion on-device en Android (LiteRT `CompiledModel`, paquete `com.google.ai.edge.litert:litert`), macOS con Apple silicon y en navegador mediante LiteRT.js.
- Aceleracion por delegado GPU (ML Drift) en el encoder de texto y el vocoder; el decodificador puede ir en CPU o GPU.
- Multiples formas de entrada por fichero (longitudes 64/256 simbolos y 128/256/384/512 tramas mel) para adaptar el coste computacional a la longitud del texto.
- Reproducibilidad de conversion verificada: correlacion tflite-vs-torch de 1,000000 por grafo y ≥0,99 en la forma de onda end-to-end; una conversion sin modificar con `litert_torch.convert` coincidio con el original hasta 4e-7 en un Galaxy S26.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada: no es un modelo de lenguaje generativo.

## Casos de uso

- Lectura en voz alta en aplicaciones Android: el pipeline cabe en 0,2 GB de repositorio y las formas multiples permiten sintetizar frases cortas en decenas de milisegundos; ideal para asistentes, lectores de noticias o accesibilidad en el propio dispositivo sin red.
- Asistentes de voz offline: la descomposicion en encoder, decodificador y vocoder permite ejecutar el encoder y el vocoder en GPU y el decodificador en CPU, ajustando el reparto segun el SoC (en el Galaxy S26 el decodificador es mas rapido en CPU).
- Sintesis de locuciones en la web sin instalacion: la demo de Hugging Face Spaces usa los tres `.tflite` antiguos y el fichero G2P neural sobre LiteRT.js (WebGPU para encoder y vocoder, WASM para el decodificador), con inferencia en la maquina del usuario.
- Integracion en aplicaciones de lectura de contenido textual con diccionario de pronunciacion propio: el diccionario espeak-IPA de 275.000 entradas y el G2P neuronal de respaldo cubren palabras habituales y nombres propios, y ambos son sustituibles.
- Validacion y benchmarking de pipelines de conversion PyTorch → LiteRT: el repositorio publica correlaciones tflite-vs-torch por grafo y medidas de latencia en tres plataformas, de modo que sirve como referencia de calidad para conversiones propias con `litert-torch`.
- Prototipado de interfaces conversacionales en Mac con Apple silicon: la ejecucion con `--gpu` mediante `matcha_speak.py` permite obtener audio en 42-79 ms por frase de 1 a 5 s, util para iterar en diseno de interaccion antes de portar a movil.
- Evaluacion de TTS en dispositivos de recursos limitados: los datos publicados incluyen mediciones en Raspberry Pi 5 (con los ficheros antiguos), Pixel 8a (Tensor G3) y Galaxy S26 (SM8850) para estimar el coste antes de decidir arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER de reconocimiento, MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos numericos publicados son medidas de latencia y correlacion de conversion:

| Medida | Plataforma | Valor |
|---|---|---|
| Latencia simbolos → audio (ficheros multi, GPU) | Mac M4 Max | 39-79 ms para 6 frases de 1 a 5 s (42-79 ms con `--gpu` en la segunda medicion) |
| Latencia simbolos → audio (ficheros antiguos, decodificador en CPU, 2 hilos) | Mac M4 Max | 148-150 ms |
| Correlacion tflite vs torch por grafo | Conversion | 1,000000 |
| Correlacion de forma de onda end-to-end | Conversion | ≥0,99 |
| Error de conversion `litert_torch.convert` sin modificar | Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05) | 4e-7 |
| Inteligibilidad percibida (Whisper small.en) | Pixel 8a | Transcripcion correcta de las tres frases de prueba |

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio completo ocupa 0,2 GB; los tres ficheros multi suman 69,9 MB (15,1 + 24,3 + 30,5 MB), mas 26 MB del G2P neuronal y 1,8 MB del diccionario comprimido.
- Aceleracion: GPU mediante delegado ML Drift de LiteRT para encoder y vocoder; el decodificador puede ir en CPU o GPU, dependiendo del dispositivo.
- Compatibilidad verificada: Mac M4 Max (Apple silicon, los tres ficheros multi en GPU), Pixel 8a con Tensor G3 (los tres ficheros multi), Galaxy S26 con Snapdragon SM8850 (formas individuales: vocoder 128 y 256 en GPU, decodificador 128 en CPU y GPU, 512 en GPU; el decodificador es mas rapido en CPU).
- Dispositivos adicionales con las que se midio el pipeline: Raspberry Pi 5 (con los ficheros antiguos).
- Navegador: LiteRT.js con WebGPU y WASM, sin instalacion.
- Despliegue: LiteRT `CompiledModel` en Android (`com.google.ai.edge.litert:litert`), `ai-edge-litert==2.5.0` en Python, LiteRT.js en web. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un LLM.
- Latencia y throughput: 39-79 ms por frase (1-5 s de audio) en Mac M4 Max con GPU; 148-150 ms con los ficheros antiguos y decodificador en CPU. No se publican cifras de throughput continuo ni de latencia en Android mas alla de las pruebas cualitativas.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Ejecucion | Datos en la informacion disponible |
|---|---|---|---|---|
| Matcha-TTS (LiteRT, este repositorio) | TTS sin FFT (CFM + HiFi-GAN), 22,05 kHz, ingles | MIT | On-device: LiteRT Android, macOS, navegador | 0,2 GB de repo; 39-79 ms en M4 Max GPU |
| Matcha-TTS original (`shivammehta25/Matcha-TTS`) | TTS CFM + vocoder, PyTorch | no disponible en la informacion | Escritorio, PyTorch | Checkpoints `matcha_ljspeech` y `hifigan_T2_v1`; latencias no disponibles |
| iSTFTNet / HiFi-GAN basado en iSTFT | TTS con iSTFT en el vocoder | no disponible | Escritorio / servidor | No disponible; este repositorio incide en que elimina cualquier FFT/iSTFT del camino de sintesis |
| `faster_tflite` / otros modelos LiteRT | Herramienta o conversiones LiteRT | no disponible | On-device | No disponible |

No se han podido extraer mas comparaciones cuantitativas (parametros, contexto, calidad) de los datos proporcionados; los campos restantes quedan como no disponibles.

## Limitaciones y advertencias

- Idioma unico: solo ingles, con voz LJSpeech (una unica voz femenina). No hay soporte multilingue ni cambio de hablante.
- Longitud maxima: una frase mayor de 5,9 s (512 tramas mel) o de 256 simbolos debe dividirse; `matcha_speak.py` detiene la ejecucion en ese caso.
- Cobertura lexica: `matcha_speak.py` solo conoce las palabras de su diccionario y aborta con numeros o palabras desconocidas; hace falta consultar el G2P neuronal `dp_g2p_matcha_fp16.tflite` para esas entradas.
- Decodificador antiguo en fp16 sobre GPU: produce salidas incorrectas en Mac M4 Max, Galaxy S26 y Pixel 8a; debe ejecutarse en CPU o en float32 sobre GPU. El decodificador nuevo corrige el problema.
- Alcance de las pruebas: solo se han probado algunos formularios individuales en Galaxy S26, no las tres piezas "multi" completas.
- Fragmentacion de ficheros: conviven dos generaciones de modelos (antiguos con forma fija y nuevos multi) con requisitos distintos; la demo web, las muestras y las mediciones en Raspberry Pi 5 usan todavia los antiguos.
- Licencia MIT: permisiva para uso comercial, pero los datos de LJSpeech y espeak-IPA tienen sus propios terminos, no descritos en la informacion proporcionada.
- Riesgo de alucinacion en el sentido clasico (texto generado) no aplica; los errores probables son de pronunciacion (G2P) y de calidad acustica en frases largas.
- No se publican evaluaciones subjetivas de calidad (MOS), ni datos de entrenamiento, ni tamano de parametros, por lo que no puede validarse la calidad frente a otros TTS solo con esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Matcha-TTS
- Demo web en Spaces: https://huggingface.co/spaces/litert-community/matcha-tts-text-to-speech
- Demo web en GitHub Pages: https://google-ai-edge.github.io/litert-samples/samples/web_demos/dist/matcha-tts/
- Repositorio Matcha-TTS original: https://github.com/shivammehta25/Matcha-TTS
- LiteRT (Google AI Edge, antes TensorFlow Lite): https://github.com/google-ai-edge/litert
- Herramienta `faster_tflite`: https://github.com/john-rocky/hf-to-litertlm/tree/main/tools/faster_tflite
- LiteRT.js (npm): https://www.npmjs.com/package/@litertjs/core
- Mediciones Android de referencia (LiteRT 2.2.0): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
