# lucky-pirates/SiliconEar

## Resumen

SiliconEar es un repositorio de modelos de reconocimiento automatico del habla (ASR) empaquetados en formato LiteRT/TFLite para su ejecucion en dispositivos Android. No se trata de un modelo entrenado desde cero, sino de una coleccion de seis conversiones de modelos ASR de terceros (NVIDIA Canary 1B v2, NVIDIA Parakeet TDT 0.6B v3, OpenAI Whisper base y Whisper large-v3-turbo) realizadas sin reentrenamiento y orientadas a la aplicacion movil SiliconEar del mismo autor.

El repositorio lo publica el usuario lucky-pirates y resuelve un problema concreto de ingenieria: llevar transcripcion de voz de calidad a telefonos arm64 y, en algunos casos, acelerar la inferencia mediante la TPU de Google Tensor G5 (serie Pixel 10) con compilacion ahead-of-time. Cada variante esta optimizada para un perfil de hardware distinto (CPU generica o TPU G5) y ofrece distintos compromisos entre tamano, velocidad y cobertura de idiomas.

La relevancia actual radica en que demuestra un flujo de despliegue on-device real para ASR: pesos en float16, int8 y bfloat16, ficheros separados por etapa del modelo (encoder, cross-attention, decoder step, prefill) y metadatos con tamanos y SHA-256. La cobertura linguistica va de 25 idiomas europeos (Canary, Parakeet) a 99-100 idiomas (Whisper).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: Canary 1B v2 (encoder-decoder con atencion cruzada), Parakeet TDT 0.6B v3 (FastConformer + token-and-duration transducer), Whisper base y large-v3-turbo (encoder-decoder transformer) |
| Parametros totales | Canary 1B v2: 1B; Parakeet TDT 0.6B v3: 0.6B; Whisper base: 74M; Whisper large-v3-turbo: 809M |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper: 30 s; no especificada para Canary ni Parakeet en la informacion) |
| Tipos de cuantizacion | float16, int8, bfloat16 (segun variante) |
| Idiomas soportados | 25 (Canary, Parakeet), 99 (Whisper base), 100 (Whisper large-v3-turbo) |
| Licencia | Apache 2.0 para las conversiones; las licencias originales (CC-BY-4.0, MIT) siguen aplicando |
| Formato de pesos | TFLite (LiteRT): encoder, cross, step, prefill, vocab.txt, mel_filters.bin |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: exporta pesos originales a LiteRT/TFLite sin reentrenamiento, mediante scripts de conversion alojados en `tools/models` del repositorio de la aplicacion. Las arquitecturas subyacentes son las de los modelos fuente. Canary 1B v2 es un modelo encoder-decoder con atencion cruzada, exportado en cuatro etapas (`encoder.tflite`, `cross.tflite`, `step.tflite`, `prefill.tflite`). Parakeet TDT 0.6B v3 emplea un encoder FastConformer y un decoder transducer token-and-duration, con encoder en la TPU y decoder/joint en la CPU. Whisper base y large-v3-turbo son transformers encoder-decoder con ventana de audio de 30 segundos.

La innovacion tecnica principal es el despliegue: compilacion ahead-of-time para la TPU de Google Tensor G5 (los ficheros con sufijo `_Google_Tensor_G5` no funcionan en otros chips), particion encoder/decoder entre TPU y CPU, y cuantizacion a int8 para reducir el modelo Canary de 2,2 GB a 1,1 GB. Los ficheros `model.json` incluyen tamanos y hashes SHA-256 para verificacion de integridad. La aplicacion descarga `index.json` y los ficheros del modelo elegido desde el repositorio.

## Capacidades

- Transcripcion de voz a texto con puntuacion en 25 idiomas europeos (Canary, Parakeet) y hasta 100 idiomas (Whisper large-v3-turbo).
- Deteccion automatica del idioma en Parakeet TDT 0.6B v3 y en ambas variantes de Whisper; seleccion manual del idioma en Canary.
- Traduccion hacia y desde ingles en Canary 1B v2; traduccion al ingles en Whisper base.
- Ejecucion on-device: servicio de reconocimiento de Android, dialogo de dictado, teclado de voz y transcripcion de ficheros.
- Inferencia en CPU arm64 generica (Canary fp16/int8, Whisper base) o acelerada en TPU Tensor G5 (Canary g5, encoder de Parakeet y Whisper large-v3-turbo).
- No soporta tool calling, function calling ni razonamiento multi-paso: es exclusivamente ASR.

## Casos de uso

- Dictado por voz en Android: la variante `whisper-base-cpu` (0,3 GB) se integra como teclado de voz en cualquier telefono arm64, con latencia baja y sin conexion.
- Transcripcion multilingue de reuniones: `whisper-large-v3-turbo-g5` cubre 100 idiomas con deteccion automatica y encoder en TPU, adecuado para Pixel 10 con audio largo.
- Subtitulado de contenido en 25 idiomas europeos: `canary-1b-v2-cpu` (int8, 1,1 GB) genera texto con puntuacion y permite traducir a ingles en el propio dispositivo.
- Accesibilidad para personas con discapacidad auditiva: el servicio de reconocimiento de Android transcribe en tiempo real conversaciones presenciales sin enviar audio a la nube.
- Notas de voz transcritas en campo sin conectividad: `parakeet-tdt-0.6b-v3-g5` detecta el idioma y transcribe con encoder en TPU, util en entornos sin red.
- Traduccion de voz a texto en ingles para viajes: Canary 1B v2 traduce desde cualquiera de sus 25 idiomas al ingles on-device.
- Procesamiento por lotes de ficheros de audio en el telefono: la app transcribe ficheros completos con cualquiera de las variantes, sin depender de servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- `whisper-base-cpu`: 0,3 GB, CPU arm64 de cualquier telefono; la opcion mas ligera.
- `canary-1b-v2-cpu` (int8): 1,1 GB, CPU arm64; mas lento que la TPU pero con menor huella de memoria.
- `canary-1b-v2-cpu-fp16`: 2,2 GB, CPU arm64; requiere mas memoria y es mas lento que la variante int8.
- `canary-1b-v2-g5`: 2,3 GB, exclusivamente TPU de Google Tensor G5 (Pixel 10); no funciona en otros chips.
- `parakeet-tdt-0.6b-v3-g5`: 1,3 GB; encoder en TPU Tensor G5 y decoder en CPU.
- `whisper-large-v3-turbo-g5`: 2,0 GB; encoder y atencion cruzada en TPU Tensor G5, decoder en CPU.
- Despliegue: aplicacion Android SiliconEar con runtime LiteRT; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son ficheros TFLite, no GGUF ni safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Hardware | Licencia | Formato |
|---|---|---|---|---|---|
| SiliconEar / Canary 1B v2 | 1B | 25 | CPU arm64 o TPU G5 | Apache 2.0 (conversion); CC-BY-4.0 (original) | TFLite |
| SiliconEar / Parakeet TDT 0.6B v3 | 0,6B | 25 (deteccion automatica) | TPU G5 + CPU | Apache 2.0; CC-BY-4.0 | TFLite |
| SiliconEar / Whisper large-v3-turbo | 809M | 100 | TPU G5 + CPU | Apache 2.0; MIT | TFLite |
| SiliconEar / Whisper base | 74M | 99 | CPU arm64 | Apache 2.0; MIT | TFLite |

Las alternativas directas serian los modelos originales de NVIDIA y OpenAI en formato PyTorch/safetensors, pero no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Las variantes con sufijo `g5` solo funcionan en la TPU de Google Tensor G5 (Pixel 10); no son portables a otros chips.
- El repositorio no incluye resultados de benchmarks; el rendimiento real (WER, latencia) no esta documentado.
- Las conversiones no se han reentrenado: heredan los sesgos, alucinaciones y errores de los modelos originales.
- Las licencias originales (CC-BY-4.0 para NVIDIA, MIT para OpenAI) siguen aplicando ademas de la Apache 2.0 de la conversion; es necesario cumplir ambas para uso comercial.
- La cobertura de 25 idiomas de Canary y Parakeet excluye idiomas no europeos; solo Whisper cubre 99-100 idiomas.
- No hay informacion sobre el tratamiento de audio de mas de 30 segundos ni sobre el contexto maximo en Canary o Parakeet.
- El repositorio pesa 9,1 GB y la app descarga los ficheros en tiempo de ejecucion; requiere gestion de almacenamiento y verificacion de integridad por SHA-256.
- No se documentan tasas de alucinacion ni sesgos especificos de las conversiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lucky-pirates/SiliconEar
- Aplicacion SiliconEar: https://github.com/lucky-pirates/SiliconEar
- NVIDIA Canary 1B v2: https://huggingface.co/nvidia/canary-1b-v2
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- OpenAI Whisper base: https://huggingface.co/openai/whisper-base
- OpenAI Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
