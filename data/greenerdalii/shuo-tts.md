# greenerdalii/shuo-tts

## Resumen

ShuoTTS v3.0.0 es un sistema de texto a voz (TTS) bilingue (mandarin e ingles, con soporte de code-switching) desarrollado por greenerdalii. Su rasgo diferencial es el empaquetado: todo el modelo, incluyendo el motor de G2P neuronal para chino y las tablas de pronunciacion en ingles, cabe en un unico fichero binario de 29,94 MiB (`shuotts_v3.0.bin`) con 28,00 M de parametros en INT8, listo para `mmap`, sin Python, sin ONNX Runtime, sin diccionarios externos y sin dependencias GPL.

El modelo resuelve el despliegue de TTS de calidad en entornos de borde (edge) y navegador: se compila a un motor WebAssembly SIMD128 de 986 KB que corre en local a 6,0x tiempo real, y en CPU nativa alcanza 39,5x tiempo real en una maquina de un solo hilo. Esto lo hace adecuado para aplicaciones offline, dispositivos con poca memoria y entornos donde no se puede asumir un runtime de Python o una GPU.

La version 3.0.0 deriva de modelos Apache-2.0 y MIT: `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (destilado a un DiT de flow-matching de 12,48 M), `charactr/vocos-mel-24khz` (vocoder oficial MIT de 13,53 M) y los legados `sahilmahendrakar/Paradee-8M-v1.3` y `hexgrad/Kokoro-82M-v1.1-zh`. El repositorio de Hugging Face se creo el 27 de diciembre de 2026 y se actualizo el 30 de diciembre de 2026, con 32 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres motores INT8: G2P neuronal (Conformer de 4 capas con RoPE para chino + PG2P en ingles), DiT de flow-matching rectificado de 4 pasos (S3-v2 Harmonic-Sharp) con codificador dual de hanzi y fonemas + predictor de duracion con RoPE global, y vocoder Vocos-24kHz |
| Parametros totales | 28,00 M (G2P zh+en: 1,99 M; DiT: 12,48 M; Vocos: 13,53 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; la demo WASM acepta textos de hasta 10.000 caracteres) |
| Tipos de cuantizacion | INT8 (weight-only por canal en Vocos; INT8 en todo el stack) |
| Idiomas soportados | Mandarín (zh) e ingles (en), con code-switching zh-en |
| Licencia | Apache-2.0 (sin componentes GPL) |
| Formato de pesos | Fichero binario unico `shuotts_v3.0.bin` (29,94 MiB, 480 tensores alineados a 64 B + 3 blobs auxiliares, SHA256 `2c86b40df0d15cd0c6284c839b184456225c2251a69b0a4d128c6c58b8131af4`); libreria declarada `onnx`; tags de Rust, WASM y nativo |

## Arquitectura y entrenamiento

ShuoTTS v3.0.0 agrupa tres motores neuronales compactos en un unico fichero con `mmap`. El front-end de texto es un lector de polifonos neuronal (`g2pO`) basado en un Conformer de 4 capas con RoPE, entrenado sobre pronunciacion estandar de mandarin (elimina variantes taiwanesas como `和=han4`), acompanado de 168 KB de compuestos en gzip y un PG2P en ingles de 2,40 MB que logra paridad PyTorch-Rust del 100,0% (226/226) a 0,86 ms por enunciado, sin `jieba`, `pypinyin`, `spaCy` ni `espeak`. El nucleo acustico es un DiT de flow-matching rectificado de 4 pasos con CFG=1,7 (`S3-v2 Harmonic-Sharp`, 12,48 M), con codificador dual de hanzi y fonemas y predictor de duracion con RoPE global, destilado de `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (variante `V7c_SelfBoot_L`) sobre 12.000 enunciados bilingues verificados por ASR. La salida la genera `charactr/vocos-mel-24khz` (13,53 M) con cuantizacion INT8 weight-only por canal, que convierte 100 Mel a 93,75 Hz en audio de 24 kHz con una similitud de hablante CAM++ de 0,9895 frente a FP32.

La paridad numerica entre la implementacion PyTorch INT8 y el runtime en Rust puro es exacta en duraciones enteras, con `mel_mae = 1e-6` y SI-SDR de +80,99 a +95,01 dB en zh, cs y en. La inferencia es determinista. El stack completo ocupa 31,6 MiB, de los cuales el 94,8% es el modelo puro y no se incluye ningun diccionario externo. El motor compilado a WebAssembly SIMD128 ocupa 986 KB y corre en el navegador a 6,0x tiempo real; la carga en frio en CPU nativa es de 11,6 ms y el RSS de una sola locucion es de 63,8 MB.

## Capacidades

- Sintesis de voz bilingue mandarin-ingles con soporte nativo de code-switching dentro de una misma frase.
- Lectura neuronal de polifonos chinos y conversion grafema-fonema en ingles sin diccionarios externos ni dependencias de Python.
- Generacion de audio a 24 kHz a partir de 100 bandas Mel a 93,75 Hz mediante vocoder Vocos.
- Inferencia en streaming y generacion determinista (misma entrada, misma salida).
- Ejecucion en CPU sin GPU, con opciones nativas en Rust y compilacion a WebAssembly SIMD128 para navegador.
- Empaquetado en un unico fichero binario apto para `mmap`, con carga en frio de 11,6 ms.
- Capacidad de manejar textos largos en la demo WASM (hasta 10.000 caracteres).
- No se documentan capacidades de clonacion de voz, control de emocion ni tool calling en la informacion disponible.

## Casos de uso

- **Sintesis de voz en el navegador sin servidor**: la demo publica compila el modelo a un motor WASM SIMD128 de 986 KB que sintetiza en local a 6,0x tiempo real; es adecuado para aplicaciones web de accesibilidad o lectura de articulos que no pueden enviar texto a un backend.
- **Dispositivos de borde y sistemas embebidos**: el fichero unico de 29,94 MiB con RSS de 63,8 MB por locucion y carga en frio de 11,6 ms permite integrar TTS en hardware con memoria limitada y CPU de un solo hilo, sin runtime de Python.
- **Aplicaciones offline de asistencia bilingue**: el soporte de mandarin, ingles y code-switching en la misma frase encaja en asistentes o traductores de voz que atienden usuarios que mezclan ambos idiomas, sin necesidad de conectar con la nube.
- **Integracion en pipelines nativos en Rust**: el runtime en Rust puro con cero dependencias GPL y paridad PyTorch-Rust (SI-SDR de +80,99 a +95,01 dB) permite enlazar el motor como biblioteca en productos nativos con licencia Apache-2.0.
- **Generacion de audiolibros y contenido largo en lote**: la generacion determinista y la capacidad de procesar textos de hasta 10.000 caracteres en la demo permiten sintetizar capitulos completos de forma reproducible en CPU a 39,5x tiempo real.
- **Sistemas de atencion al cliente con audio pregrabado**: la carga rapida y el bajo consumo de memoria permiten generar avisos y respuestas de voz dinamicas en servidores de CPU sin GPU, reduciendo coste frente a modelos de 0,35 B a 1,9 B.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| ShuoTTS v3.0.0, mandarin (Paraformer-zh) | ShuoTTS Public-400 (200 zh / 100 en / 100 cs) | CER ↓ | 0,99 |
| ShuoTTS v3.0.0, ingles (Whisper large-v3) | ShuoTTS Public-400 | WER ↓ | 0,78 |
| ShuoTTS v3.0.0, code-switch (Whisper large-v3) | ShuoTTS Public-400 | CER ↓ | 2,71 |
| Legacy 8M, mandarin (Paraformer-zh) | Legacy v1.2 / v2.0 held-out (200 zh / 200 en / 200 cs) | CER ↓ | 8,49 |
| Legacy 8M, ingles (Whisper large-v3) | Legacy v1.2 / v2.0 held-out | WER ↓ | 3,31 |
| Legacy 8M, code-switch (Whisper large-v3) | Legacy v1.2 / v2.0 held-out | CER ↓ | 3,79 |
| Legacy 8M, similitud de hablante vs Kokoro teacher (CAM++) | Legacy v1.2 / v2.0 held-out | Similaridad ↑ | 0,9445 |
| Legacy 8M, calidad (UTMOS22 zh, solo relativo) | Legacy v1.2 / v2.0 held-out | UTMOS ↑ | 3,57 |

Datos de rendimiento declarados en la model card: 39,5x tiempo real en CPU de un hilo, 6,0x en WASM, 21-120x mas rapido que modelos de 0,35 B a 1,9 B en GPU T4, carga en frio de 11,6 ms, RSS de 63,8 MB por locucion, coincidencia CAM++ de 0,9895 del Vocos INT8 frente a FP32 y paridad PG2P PyTorch-Rust del 100% (226/226) a 0,86 ms por enunciado.

## Requisitos de hardware

- **VRAM para inferencia**: no requiere GPU; el modelo completo ocupa 29,94 MiB en disco y el stack 31,6 MiB. El RSS medido por locucion es de 63,8 MB.
- **GPU recomendadas**: no aplica; el modelo esta disenado para CPU. La model card menciona como referencia comparativa una GPU T4, donde es 21-120x mas rapido que modelos de 0,35 B a 1,9 B.
- **Cabida en GPU de consumo**: irrelevante, ya que funciona en CPU de un solo hilo; no se documentan requisitos de GPU.
- **Opciones de despliegue**: runtime nativo en Rust puro con `mmap` del fichero `shuotts_v3.0.bin`; WebAssembly SIMD128 para navegador; libreria declarada `onnx`. La informacion disponible no menciona soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: carga en frio de 11,6 ms; 39,5x tiempo real en CPU de un hilo; 6,0x tiempo real en WASM; 0,86 ms por enunciado en el G2P en ingles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| ShuoTTS v3.0.0 | 28,00 M (INT8) | zh, en, code-switching | Apache-2.0 | CPU, WASM, fichero unico de 29,94 MiB | CER zh 0,99; WER en 0,78; CER cs 2,71 |
| Qwen3-TTS-12Hz-1.7B-Base (modelo base) | 1,7 B | no disponible | Apache-2.0 (segun base_model) | requiere runtime Python/PyTorch | Fuente de destilacion del DiT de ShuoTTS; la card indica que ShuoTTS es 21-120x mas rapido que modelos de 0,35 B a 1,9 B en T4 |
| Kokoro-82M-v1.1-zh (base y teacher) | 82 M | zh | no disponible | runtime PyTorch/ONNX | Modelo teacher de similitud de hablante; ShuoTTS legacy reporta CAM++ 0,9445 frente a el |
| Paradee-8M-v1.3 (base) | 8 M | zh | no disponible | no disponible | Linaje del modelo; los benchmarks legacy 8M muestran CER zh 8,49 frente a 0,99 de v3.0.0 |
| Vocos-mel-24khz (base) | 13,53 M | no aplica (vocoder) | MIT | no disponible | Vocoder oficial de ShuoTTS; el INT8 alcanza CAM++ 0,9895 frente a FP32 |

## Limitaciones y advertencias

- Los resultados de benchmarks del model-index (CER, WER, UTMOS, similitud de hablante) estan marcados como `verified: false`; proceden del autor y no han sido verificados de forma independiente.
- El UTMOS de 3,57 es un valor relativo (UTMOS22 zh) y la model card indica explicitamente "relative only"; no debe compararse con cifras absolutas de otros sistemas.
- La evaluacion publica se limita a 400 enunciados (200 mandarin, 100 ingles, 100 code-switching) y el conjunto heredado a 600; son muestras pequenas.
- Cobertura linguistica limitada a mandarin e ingles; no se documenta soporte de otros idiomas ni de variantes de acento.
- La model card menciona una seccion de limites y trabajo futuro (v3.1), lo que indica limitaciones conocidas pendientes de resolver; el contenido concreto no esta disponible en la informacion suministrada.
- El G2P de chino usa pronunciacion estandar de mandarin y elimina variantes taiwanesas, por lo que no se ajusta a lectores que requieran esas variantes.
- No se documentan capacidades de clonacion de voz ni control de estilo o emocion; no deben asumirse.
- La licencia Apache-2.0 permite uso comercial sin componentes GPL, pero los modelos base (`Kokoro-82M-v1.1-zh`, `Paradee-8M-v1.3`) tienen licencias no detalladas en la informacion disponible; conviene verificarlas antes de distribuirlo en produccion.
- Aunque el tag del repositorio es `onnx`, la distribucion principal es un binario unico propietario con su propio runtime Rust; el fichero no es directamente un artefacto ONNX estandar.
- El repositorio tiene un tamano reportado de 0.0 GB y solo 32 descargas en el momento de la consulta; es un proyecto reciente con validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/greenerdalii/shuo-tts
- Repositorio GitHub: https://github.com/green-dalii/shuo-tts
- Demo interactiva WASM: https://huggingface.co/spaces/greenerdalii/shuo-tts-demo
- Guia interactiva de 7 capitulos: https://green-dalii.github.io/shuo-tts/
- CI: https://github.com/green-dalii/shuo-tts/actions/workflows/ci.yml
- Licencia: https://github.com/green-dalii/shuo-tts/blob/main/LICENSE
- Modelo base Qwen3-TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Kokoro-82M-v1.1-zh: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
