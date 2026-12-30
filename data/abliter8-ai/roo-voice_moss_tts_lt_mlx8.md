# abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8

## Resumen

Roo-Voice MOSS_TTS_LT_mlx8 es una cuantizacion de 8 bits en formato MLX de un ajuste fino supervisado (SFT) de modelo completo sobre MOSS-TTS-Local-Transformer, un modelo text-to-speech de OpenMOSS de 3,06 mil millones de parametros. El resultado es un sistema de sintesis de voz de un unico hablante (Roo, baritono con acento estuary, 24 kHz mono) optimizado para ejecutarse en Apple Silicon.

El modelo es relevante porque demuestra un flujo de trabajo reproducible de fine-tuning de voz propietaria combined con cuantizacion MLX, reduciendo el peso de 5,70 GiB (pesos originales en FP32/BF16) a 3,38 GiB, manteniendo el modelo activo en memoria unificada de chips Apple M-series. Incorpora pesos de 8 bits con cuantizacion afin de grupo 64 y BF16 retenido (W8Abf16), y es un modelo condicionado por referencia: requiere un archivo `reference.wav` para producir la voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MOSS-TTS-Local-Transformer), text-to-speech condicionado por referencia |
| Parametros totales | 3,06 mil millones (modelo base); tamaño del repo 3,6 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin (group size 64), BF16 retenido (W8Abf16) en formato MLX |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 556 tensores |

## Arquitectura y entrenamiento

El modelo base, MOSS-TTS-Local-Transformer de OpenMOSS, es un transformer de 3,06 mil millones de parametros disenado para sintesis de texto a voz. Sobre el se realizo un ajuste fino supervisado (SFT) de modelo completo (no LoRA ni adaptadores) con grabaciones de un unico hablante (Roo). Posteriormente se cuantizo a 8 bits afines con grupo 64 en MLX, reteniendo BF16 en los tensores no cuantizados, lo que produce 556 tensores con un peso total aproximado de 3,6 GB.

El modelo es **condicionado por referencia**: el fine-tune fija la identidad vocal (timbre, acento), pero en inferencia se requiere un `reference.wav` incluido en el repositorio para completar la entrega. No existe una ruta de solo texto. El codec de audio utilizado es MOSS-Audio-Tokenizer de OpenMOSS, descargado por la libreria `mlx-audio` en tiempo de ejecucion.

## Capacidades

- Sintesis de voz (text-to-speech) de un unico hablante, 24 kHz mono.
- Voz baritono con acento estuary, definida por el fine-tune sobre grabaciones del hablante.
- Condicionamiento por referencia: consume un clip de audio de referencia (`reference.wav`) para guiar la prosodia y entrega.
- No es un clonador de voz generico: cambiar el clip de referencia no reproduce la voz de Roo.
- No hay modo de solo texto.
- No cuenta con capacidades de vision, audio de entrada mas alla de la referencia, tool calling ni razonamiento multi-paso.

## Casos de uso

- Narracion de contenido en ingles para dispositivos Apple: el modelo se ejecuta en Apple Silicon via `mlx-audio` y permite generar locuciones de voz unica con prosodia controlada por un clip de referencia.
- Asistentes de voz locales con voz de marca propia: al estar cuantizado en 8 bits y ocupar 3,38 GiB, puede integrarse en aplicaciones de macOS/iOS que requieran inferencia local sin depender de la nube.
- Prototipado de experiencias conversacionales: aunque no es multi-turno ni un LLM, sirve como capa de sintesis para pipelines donde un LLM genera texto y este modelo lo vocaliza con una identidad de voz fija.
- Contenido accesible en ingles: generacion de audio para personas con discapacidad visual o para lectura de articulos, con una voz de timbre concreto y 24 kHz de muestreo.
- Assets de audio para juegos o multimedia: produccion de lineas de dialogo de un personaje concreto (Roo) con una sola voz consistente en el tiempo.
- Investigacion en fine-tuning y cuantizacion de TTS: el repositorio documenta el proceso de SFT y cuantizacion MLX 8-bit con mediciones de latencia, sirviendo como referencia reproducible para experimentos con otros hablantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; se trata de un modelo TTS, no de un LLM. Las unicas mediciones publicadas son de latencia en Apple M1 Max (32-core GPU), macOS 26.5 arm64:

| Dispositivo | Fecha | Build del motor | Latencia por linea (ms) |
|---|---|---|---|
| Apple M1 Max (32-core GPU) | 2026-07-14 | no registrado | 24.000 |

Condiciones del test: 5 prompts, media de 20 tokens de prompt y 200 tokens de respuesta, temperatura 0, 1 peticion a la vez, 1 repeticion. Carga en frio ~1,9 s; generacion de ~18-30 s por linea para 3,6-4,1 s de audio. La media de 24.000 ms corresponde a la generacion completa de una respuesta de ~3,6-4,1 s de audio en el dispositivo citado.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3,38 GiB en disco; la memoria en ejecucion es superior por la cache de contexto y los buffers del motor.
- Dispositivo probado: Apple M1 Max (32-core GPU) con 64 GB de memoria unificada, macOS 26.5 arm64. Un unico run registrado.
- No hay datos de ejecucion en GPU NVIDIA, CUDA ni en GPUs de consumo como RTX 4090; el formato MLX solo es compatible con Apple Silicon.
- Opciones de despliegue: libreria `mlx-audio` (requiere `mlx` y `mlx_audio.tts.utils`) en Apple Silicon. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un LLM y estar en formato MLX.
- Latencia y throughput: ~24 s para generar ~3,6-4,1 s de audio por linea en M1 Max (single request). No se han publicado mediciones en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roo-Voice MOSS_TTS_LT_mlx8 | 3,06 B (base) | no disponible | 24 s / linea en M1 Max (run unico) | Apache 2.0 | MLX, Apple Silicon |
| MOSS-TTS-Local-Transformer (base) | 3,06 B | no disponible | no disponible | Apache 2.0 | safetensors (5,70 GiB) |
| MOSS-TTS-Local-Transformer + reference.wav de Roo | 3,06 B | no disponible | no reproduce la voz de Roo | Apache 2.0 | no disponible |

El modelo base con un clip de referencia no reproduce la voz de Roo (la identidad vocal vive en los pesos del fine-tune), y este checkpoint sin `reference.wav` tampoco la reproduce. No se conocen otros modelos comparables de la misma categoria con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Condicionado por referencia: el `reference.wav` incluido es obligatorio; no existe ruta de solo texto.
- Voz unica por diseno: no es un sistema multi-hablante ni un clonador generico. Cambiar el clip de referencia no produce la voz de Roo.
- Solo idioma ingles.
- Cuantizacion a 8 bits: puede existir una pequena perdida de calidad frente a la fuente FP32/BF16.
- El modelo base tiene 3,06 B de parametros; no se debe inferir tamano de pesos ni VRAM a partir del recuento de parametros sin verificar.
- Solo probado en Apple M1 Max con 64 GB de memoria unificada y un unico run registrado; el resto de hardware Apple Silicon esta sin probar (no descartado).
- Contexto maximo no disponible; no apto para entradas largas sin validacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta pensado para una voz concreta; verificar derechos sobre las grabaciones del hablante antes de uso en produccion.
- No compatible con ecosistema CUDA/NVIDIA ni con motores de inferencia de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer
- Codec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer
- Repositorio `mlx-audio`: https://github.com/Blaizzy/mlx-audio
- Revision de pesos: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8/tree/e4fcc80513b51e009cfddb5a9c0a60aadfddbedb
- `card.json`: incluido en el repositorio
