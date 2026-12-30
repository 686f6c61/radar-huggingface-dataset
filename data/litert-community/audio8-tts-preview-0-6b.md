# litert-community/Audio8-TTS-Preview-0.6b

## Resumen

Audio8-TTS-Preview-0.6b en formato LiteRT es una conversión cuantizada del modelo de síntesis de voz Edge0/Audio8-TTS-Preview-0.6b, publicada por la comunidad litert-community para ejecución local en dispositivos (on-device). El modelo lee texto en voz alta a 44,1 kHz en once idiomas (inglés, chino, cantonés, japonés, coreano, alemán, francés, español, italiano, neerlandés y polaco) y admite clonación de voz a partir de una grabación de referencia de entre 0,5 y 10 segundos.

La relevancia de esta ficha radica en su enfoque de despliegue: los pesos se distribuyen en archivos TFLite optimizados para LiteRT 2.5.0, con variantes de decodificador en fp16, int8 y cpu16, pensadas para teléfonos Android y ordenadores sin GPU dedicada. El autor reporta pruebas en un Snapdragon Galaxy S26 (SM-S942Q), donde la carga inicial de los modelos de voz tarda 1,4 s (0,3 s en arranques posteriores) y se generan 5,8 s de audio en 4,6 s de mediana.

Se trata de una versión preview (0.6b de parámetros) con licencia Apache 2.0, orientada a experimentación y aplicaciones de síntesis de voz en el borde, no a producción de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech autorregresivo con codec de audio; el repo incluye codificadores/decodificadores TFLite) |
| Parametros totales | 0,6 mil millones (0.6b, según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 posiciones por petición (cada token de texto o frame de 46 ms de audio ocupa una) |
| Tipos de cuantizacion | int8, fp16 y cpu16 (variantes TFLite); el repositorio incluye además archivos FP16 e INT8 del decodificador de códec |
| Idiomas soportados | inglés, chino, cantonés, japonés, coreano, alemán, francés, español, italiano, neerlandés, polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT); script Python de inferencia incluido |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. El pipeline declarado es text-to-speech, con soporte de voice cloning, y la model card describe dos componentes principales: un modelo autorregresivo que convierte texto en códigos de habla (tokens y frames de 46 ms) y un decodificador de códec que transforma esos códigos en audio a 44,1 kHz.

La conversión a LiteRT incluye múltiples variantes de archivos: `slow_ar_int8.tflite`, `fast_ar_int8.tflite`, decodificadores con diferentes configuraciones de deconvolución (`codec_decoder_fp16_T32_64_96_128_192_cpu16.tflite`, entre otros) y opciones de streaming en bloques de hasta 32 frames. La model card indica que, con la misma semilla, las versiones antiguas y nuevas produjeron códigos idénticos en x86-64 para 14 textos en nueve idiomas (1.300 frames, dos rondas) y que el decodificador de 32 bits coincidió con el antiguo con al menos 113 dB de margen.

## Capacidades

- Síntesis de voz a 44,1 kHz en once idiomas, incluidos inglés, chino, cantonés, japonés, coreano, alemán, francés, español, italiano, neerlandés y polaco.
- Clonación de voz a partir de un clip de referencia de 0,5 a 10 segundos, con transcripción exacta requerida para el registro de la voz.
- Ejecución local on-device en teléfonos Android y ordenadores, mediante LiteRT 2.5.0 y archivos TFLite.
- Streaming de audio en bloques de hasta 32 frames mediante la opción `--stream`.
- Control de la longitud generada con `--max-new-tokens` (por defecto 512 frames nuevos, equivalentes a 23,8 s de habla).
- Aplicación Android de ejemplo incluida en el repositorio, con límite de 80 tokens de texto en la interfaz.
- Selección automática de voz cuando no se especifica `--voice`.
- No se dispone de información sobre tool calling, agentes, visión o razonamiento multi-paso.

## Casos de uso

- Síntesis de voz en aplicaciones Android: el modelo se integra mediante LiteRT y la app de ejemplo del repositorio, con carga de 0,3 s en arranques posteriores y generación cercana al tiempo real en un Snapdragon Galaxy S26, lo que lo hace adecuado para asistentes o lectores en dispositivos móviles.
- Lectura de contenidos en pantalla para accesibilidad: la ventana de 2.048 posiciones y el streaming en bloques de 32 frames permiten narrar frases cortas y párrafos segmentados en dispositivos sin GPU.
- Clonación de voz para audiolibros o prototipos: con un clip de 0,5 a 10 segundos y su transcripción exacta se registra una voz propia y se reutiliza en múltiples textos.
- Do-blaje o prototipado multilingüe: la cobertura de once idiomas permite generar versiones en español, francés, alemán o japonés del mismo guion sin modelos adicionales.
- Integración en pipelines de generación de audio por lotes en CPU: el script Python sobre Mac M4 Max reporta 1,10 s para 2,0 s de habla y 2,57 s para 5,0 s con los archivos nuevos, con un pico de memoria de 1,53 GB en el primer uso.
- Evaluación de despliegue en el borde: las variantes int8, fp16 y cpu16 permiten comparar huella de memoria (hasta 1,05 GB con `--cpu16`) y latencia entre configuraciones antes de elegir una para producción.
- Pruebas de calidad con reconocimiento automático: la model card reporta verificaciones con Whisper sobre las frases de prueba en inglés y japonés, un flujo replicable para validar la inteligibilidad antes de integrar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones del autor:

| Plataforma | Habla generada (s) | Generación (s) |
|---|---:|---:|
| Snapdragon Galaxy S26, inglés, primera llamada | 5,8 | 4,1 |
| Snapdragon Galaxy S26, inglés, mediana de 4 llamadas | 5,8 | 4,6 |
| Snapdragon Galaxy S26, japonés, 25 caracteres | 3,2 | 2,9 |
| Snapdragon Galaxy S26, "Good morning." | 0,8 | 0,9 |
| Snapdragon Galaxy S26, "The last train leaves the station…" | 9,0 | 9,1 |

| Mac M4 Max, 4 hilos de CPU | Habla (s) | Script antiguo (s) | Archivos nuevos (s) | Nuevos con `--cpu16` (s) |
|---|---:|---:|---:|---:|
| Frase corta | 2,0 | 2,55 | 1,10 | 1,01 |
| Frase media | 5,0 | 3,91 | 2,57 | 2,30 |

Pico de memoria en macOS: 8,60 GB con el script y archivos antiguos; 1,53 GB en el primer uso con los nuevos, 1,40 GB después y 1,05 GB con `--cpu16`. La primera ejecución escribe 1,0 GB de pesos preparados en disco (1,5 GB con `--stream`).

## Requisitos de hardware

- Descarga inicial del repositorio: 4,4 GB completos; aproximadamente 1,6 GB excluyendo los archivos alternativos indicados en el comando de descarga.
- VRAM: no aplica como requisito de GPU; el modelo está diseñado para ejecución en CPU mediante LiteRT. Uso de memoria en CPU registrado: hasta 3,8 GB en la app Android y 1,05 a 1,53 GB en Mac M4 Max según configuración.
- Dispositivos probados: Snapdragon Galaxy S26 (SM-S942Q) con Android y LiteRT 2.5.0 a cuatro hilos de CPU; Mac M4 Max a cuatro hilos de CPU.
- GPU: no hay datos de ejecución en GPU dedicada; la model card menciona un modo de decodificador en GPU en el teléfono, con primera llamada de 12,4 s y posteriores de 3,7 a 4,2 s.
- Despliegue: LiteRT 2.5.0 (`ai-edge-litert==2.5.0`), script Python incluido, app Android en el directorio `android/`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en el teléfono, 5,8 s de habla en 4,6 s de mediana; en Mac M4 Max, 2,0 s de habla en 1,10 s con los archivos nuevos.
- Capacidad de entrada de la app Android: hasta 80 tokens de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Audio8-TTS-Preview-0.6b (LiteRT) | 0,6 b | 2.048 posiciones | 11 | Apache 2.0 | TFLite | Tiempos de generación en Galaxy S26 y Mac M4 Max (ver arriba) |
| Edge0/Audio8-TTS-Preview-0.6b | 0,6 b | no disponible | 11 (mismos que la versión LiteRT) | Apache 2.0 (según el modelo base) | no disponible | no disponible |
| Otros modelos TTS de 0,6 b | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre alternativas comparables para completar esta tabla con cifras verificables.

## Limitaciones y advertencias

- Es una versión preview: el nombre del modelo indica estado de previsualización y puede no ser adecuada para producción sin validación adicional.
- Ventana de 2.048 posiciones compartida entre instrucciones, texto, transcripción, grabación y habla generada: las frases largas pueden cortarse y conviene dividirlas.
- Límite por defecto de 512 frames nuevos (23,8 s) en Python, ampliable con `--max-new-tokens`.
- La clonación de voz requiere permiso del hablante y etiquetar el audio compartido como sintético; se recomienda avisar y respetar la normativa aplicable.
- El registro de voz es sensible al ruido y a errores en la transcripción de referencia, que pueden alterar la voz resultante.
- Determinismo: con la misma semilla, en x86-64 los códigos son idénticos, pero en Mac los resultados pueden variar entre arranques.
- El script sobrescribe WAV existentes y archivos de voz guardados.
- La caché de pesos preparados ocupa ~1,0 GB (1,5 GB con `--stream`); cada archivo de caché necesita el triple de su tamaño en espacio libre o el modelo omite la caché. En Windows y con `--no-cache` se omite toda caché, lo que puede aumentar la memoria.
- El modo de decodificador en GPU tuvo un arranque lento (12,4 s en la primera llamada) y el teléfono se calentó durante las pruebas, con tiempos crecientes en las últimas llamadas.
- No se han publicado resultados de benchmarks estandar ni datos sobre sesgos, alucinaciones o límites de calidad por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Audio8-TTS-Preview-0.6b
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b
- README anterior con pruebas: https://huggingface.co/litert-community/Audio8-TTS-Preview-0.6b/blob/e63b7cf854baffe93555608bb155994732fe42db/README.md
- Guía de la app Android: `android/README.md#install-and-run` (dentro del repositorio)
