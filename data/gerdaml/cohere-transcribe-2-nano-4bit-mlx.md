# GerdaML/Cohere-Transcribe-2-Nano-4bit-MLX

## Resumen

Cohere-Transcribe-2-Nano-4bit-MLX es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano (450 millones de parametros), preparada por GerdaML para ejecutarse en Apple Silicon mediante MLX y la libreria mlx-audio. El objetivo es ofrecer dictado y transcripcion local en Macs sin depender de servicios en la nube, reduciendo la huella de memoria de 1.079 MB a 555 MB y el peso de los ficheros de 912 MB a 365 MB respecto al checkpoint original en BF16.

La cuantizacion se realizo con `mlx_audio.convert` (mlx-audio 0.6.11, MLX 0.32.5) usando cuantizacion afin de 4 bits con group size 64, sin modificar otra cosa. El modelo conserva las capacidades del original: 14 idiomas, seleccion automatica de idioma, transcripcion literal o limpia y marcas temporales a nivel de palabra. En la evaluacion del autor sobre 200 clips en ingles, el WER se mantiene en 7,27 % frente al 7,47 % del BF16, con una velocidad de 113x (segundos de audio por segundo de computo) en un MacBook Pro con M5 Pro.

Es relevante porque demuestra que un modelo ASR de 450M puede cuantizarse agresivamente sin perdida medible de precision en un banco de pruebas acotado, habilitando transcripcion offline con requisitos de memoria propios de un portatil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo ASR de Cohere (cohere_asr_v2); arquitectura interna no detallada en la informacion disponible; pesos cuantizados a 4 bits con MLX (cuantizacion afin, group size 64) |
| Parametros totales | 450 millones (segun la model card del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible; la model card indica troceado de audio de mas de 20 s en puntos de silencio en el handler de referencia |
| Tipos de cuantizacion | 4 bits (este repo, group size 64); el autor documenta tambien 8 bits, 6 bits y 4 bits con group size 32 |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano mas alla del identificador `cohere_asr_v2` y del pipeline `automatic-speech-recognition`. El checkpoint original tiene 450 millones de parametros y se distribuye en BF16. La version de este repositorio se obtiene exclusivamente aplicando cuantizacion afin a 4 bits con group size 64 sobre dicho checkpoint mediante `mlx_audio.convert` de mlx-audio 0.6.11 (MLX 0.32.5); no se documenta reentrenamiento, ajuste fino ni destilacion.

El modelo mantiene las funcionalidades del original: seleccion automatica de idioma, dos modos de transcripcion (literal y limpia) y marcas temporales de palabra, para lo que se incluye el directorio `alignment_tokenizer/`. El checkpoint se carga con `mlx_audio.stt.load`. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe.
- Seleccion automatica del idioma cuando no se especifica de forma explicita.
- Dos modos de transcripcion: literal (verbatim) y limpio (clean).
- Marcas temporales a nivel de palabra mediante el `alignment_tokenizer/` incluido.
- Ejecucion local en Apple Silicon con MLX, sin dependencia de red.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision ni tool calling en la informacion disponible.

## Casos de uso

- Dictado en escritorio en Mac: el modelo actua como motor de dictado en local con 555 MB de RAM pico y 365 MB de pesos, adecuado para portatiles Apple Silicon sin GPU dedicada. El autor lo describe como el modelo de dictado en ingles de Kova.
- Transcripcion offline de reuniones y notas de voz: con marcas temporales de palabra y modo de transcripcion limpia, resulta util para generar actas con referencias temporales. El handler de referencia trocea audios de mas de 20 s en puntos de silencio, lo que limita el consumo de memoria en grabaciones largas.
- Procesamiento por lotes de audio multilingue: al soportar 14 idiomas con deteccion automatica, permite transcribir archivos en varios idiomas sin configurar modelos distintos por idioma.
- Subtitulado y alineacion temporal: las marcas temporales de palabra permiten generar subtitulos sincronizados a partir de audio.
- Aplicaciones de privacidad: al ejecutarse en local, es apto para transcripcion de contenido sensible (salud, legal, entrevistas) que no puede salir a la nube.
- Prototipado y experimentacion en investigacion: el formato MLX y la carga sencilla con `mlx_audio.stt.load` facilitan pruebas rapidas de ASR en entornos macOS sin infraestructura de servidor.
- Integracion en aplicaciones macOS nativas: la API de Python con `model.generate("audio.wav", language="en", transcript_mode="clean")` permite integrar la transcripcion en herramientas de escritorio.

## Benchmarks y rendimiento

Evaluacion del autor sobre 200 clips en ingles (11,5 minutos, 2.049 palabras de referencia), tomados como 40 filas consecutivas desde un desplazamiento aleatorio en cada uno de cinco conjuntos del Open ASR Leaderboard. Normalizador simple (minusculas, sin puntuacion ni muletillas, numeros sin expandir), idioma `en`, modo `clean` y decodificacion greedy. Las cifras absolutas no son comparables con el leaderboard oficial; solo la comparacion relativa es valida.

| Build | Pesos | WER global | WER media de 5 conjuntos | RAM pico | RAM en reposo | Velocidad |
|---|---:|---:|---:|---:|---:|---:|
| Original BF16 | 912 MB | 7,47 % | 9,58 % | 1.079 MB | 1.064 MB | 88x |
| 8 bits, group 64 | 565 MB | 7,47 % | 9,58 % | 746 MB | 733 MB | 104x |
| 6 bits, group 64 | 465 MB | 7,27 % | 9,20 % | 660 MB | 638 MB | 108x |
| 4 bits, group 64 (este repo) | 365 MB | 7,27 % | 9,29 % | 555 MB | 543 MB | 113x |
| 4 bits, group 32 | 390 MB | 7,47 % | 9,57 % | 580 MB | 567 MB | 111x |

WER por conjunto, BF16 a 4 bits: AMI 8,00 % a 7,06 %, Earnings-22 19,42 % a 18,71 %, LibriSpeech test-clean 1,25 % a 1,25 %, LibriSpeech test-other 3,43 % a 3,64 %, GigaSpeech 15,81 % a 15,81 %. La diferencia entre builds es de 4 palabras (153 frente a 149 errores), dentro del ruido para un conjunto de este tamano.

Medido en un MacBook Pro con M5 Pro (64 GB de memoria unificada, macOS 27.3), una ejecucion por build y carga de fondo variable. La velocidad se expresa como segundos de audio por segundo de computo. La memoria es la huella fisica del proceso medida con `footprint` cada 0,3 s, incluyendo carga del modelo y una llamada de calentamiento. En el handler de referencia se limita la cache de MLX con `mx.set_cache_limit(256 MB)` y se limpia con `mx.clear_cache()` tras cada peticion; sin estas medidas la memoria crece con la duracion de la grabacion: en serie de diez grabaciones de 10 a 120 s, el BF16 alcanzo 1.762 MB sin ellas y 1.183 MB con ellas, mientras que el build de 4 bits llego a 650 MB.

## Requisitos de hardware

- Pesos en disco: 365 MB (fichero safetensors en formato MLX), tamano total del repositorio 0,4 GB.
- RAM pico en inferencia: 555 MB y 543 MB en reposo con el handler de referencia (cache MLX limitada a 256 MB y limpieza tras cada peticion); hasta 650 MB en series de grabaciones de 10 a 120 s.
- Hardware objetivo: Apple Silicon (unified memory). Mediciones realizadas en MacBook Pro con M5 Pro y 64 GB de memoria unificada.
- Cabe en cualquier Mac Apple Silicon en terminos de memoria; no requiere GPU dedicada ni CUDA.
- Opciones de despliegue: mlx-audio 0.6.11 con `mlx_audio.stt.generate` (CLI) o `mlx_audio.stt.load` (API Python); MLX 0.32.5 como dependencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 113x en tiempo real (segundos de audio transcritos por segundo de computo) en el hardware de referencia.
- No se dispone de latencia absoluta ni de throughput en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2-Nano-4bit-MLX (este repo) | 450M | MLX, 4 bits group 64 | 365 MB | Apache 2.0 | Hugging Face, MLX |
| CohereLabs/cohere-transcribe-2.0-nano (BF16) | 450M | MLX/safetensors BF16 | 912 MB | Apache 2.0 | Hugging Face |
| Version 8 bits group 64 del mismo modelo | 450M | MLX, 8 bits | 565 MB | Apache 2.0 | Hugging Face |
| Version 6 bits group 64 del mismo modelo | 450M | MLX, 6 bits | 465 MB | Apache 2.0 | Hugging Face |

No se han facilitado datos de modelos comparables de otros autores (por ejemplo Whisper u otros ASR de tamano similar) en la informacion disponible, por lo que la comparativa se limita a las variantes del mismo modelo documentadas por el autor.

## Limitaciones y advertencias

- La evaluacion se ha realizado solo en ingles y sobre 200 clips (11,5 minutos), con un normalizador propio; la diferencias de WER entre builds estan dentro del ruido y no hay datos de precision para los otros 13 idiomas.
- El conjunto Earnings-22 muestra un WER notablemente alto (18,71 %), lo que sugiere menor robustez en audio conversacional o con ruido.
- La comparacion de rendimiento se hizo con una sola ejecucion por build y carga de fondo variable en el equipo, sin repeticiones estadisticas.
- Depende de Apple Silicon y MLX: no es ejecutable en GPU NVIDIA ni en CPU generica con esta libreria.
- La memoria crece con la duracion de la grabacion si no se aplican `mx.set_cache_limit(256 MB)`, `mx.clear_cache()` y el troceado de audio en puntos de silencio; sin esas medidas el BF16 llego a 1.762 MB en series largas y este build a 650 MB.
- La model card contiene una ruta de descarga con el identificador `KovaML/Cohere-Transcribe-2-Nano-4bit-MLX` donde el repo real es `GerdaML/Cohere-Transcribe-2-Nano-4bit-MLX`, y los ejemplos recomiendan `mlx-audio==0.6.11`; hay que corregir el identificador al ejecutar los comandos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano por si anaden requisitos adicionales.
- Riesgo de alucinacion en audio ininteligible o muy ruidoso, comportamiento habitual en modelos ASR; no hay datos publicados sobre tasas de insercion en silencios o audios vacios.
- No se documentan datos sobre sesgos por idioma, acento o variedad dialectal, ni sobre comportamiento con audio musical o con superposicion de hablantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GerdaML/Cohere-Transcribe-2-Nano-4bit-MLX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revision del base citada por el autor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Libreria mlx-audio: https://github.com/Neywa-Labs/mlx-audio
- Dataset de evaluacion (Open ASR Leaderboard): https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Documentacion de uso del repositorio: USAGE.md (incluido en el repositorio en Hugging Face)
