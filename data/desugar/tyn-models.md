# desugar/tyn-models

## Resumen

`desugar/tyn-models` es un catalogo de modelos y activos auxiliares para Croft, un asistente de IA privado y offline para Android que funciona sobre el runtime `tyn-core`. Lo publica el usuario desugar y no es un modelo unico, sino un repositorio agregado de pesos cuantizados, codificadores extraidos y adaptadores LoRA de terceros, empaquetados para su consumo automatico mediante `catalog.json` y manifiestos por carpeta.

El catalogo reune pesos derivados de modelos de Google DeepMind (familia Gemma 4), OpenBMB (MiniCPM5), Qwen Team (Qwen3.5) y Liquid AI (LFM3), junto con componentes de infraestructura de NVIDIA, Silero y Telegram. La suma de parametros declarada en los metadatos del Hub es de 25.233.142.046 y el repositorio ocupa 38,8 GB.

Su relevancia es operativa: los pesos no estan pensados para ejecutarse en `llama.cpp`, Ollama o LM Studio, sino en el runtime propietario de Croft para Android. Varias carpetas usan formatos especificos de `tyn-core` (pesos ARM64 `Q4_0x4` y `Q4_K` repackados en tiras, drafters MTP con cabezas podadas y codificadores de vision y audio extraidos), por lo que no cargaran correctamente en runners GGUF genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (catalogo heterogeneo de modelos de terceros) |
| Parametros totales | 25.233.142.046 (suma agregada en metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0, Q4_0x4 (repack ARM64), Q4_K, Q4_K_M, Q4_K_XL, Q5_K, Q5_0, Q8_0, F16 |
| Idiomas soportados | No disponible |
| Licencia | Mixed-per-model (licencia propia por cada modelo; Apache-2.0, LicenseRef-LFM-1.0, NVIDIA Open Model License, CC-BY-4.0, MIT) |
| Formato de pesos | GGUF (variantes especificas de `tyn-core`), ONNX.gz, adaptadores LoRA FP16 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio. Su contenido es una agregacion de pesos derivados de modelos de terceros, reempaquetados para `tyn-core`. La model card no detalla arquitectura, datos de entrenamiento ni numero de tokens de los modelos subyacentes; unicamente documenta el origen y los cambios aplicados por cada carpeta.

Los cambios documentados son cuantizacion de terceros (bartowski, OrbitLabsCo, Unsloth, Liquid AI) con imatrix en algunos casos, extraccion y cuantizacion de codificadores de vision, repack en tiras `Q4_0x4` y `Q4_K` para ARM64, requantizacion de cabezas de salida, drafters MTP con lista corta de 64K en `qwen35-4b` y adaptadores LoRA FP16 propios de Croft (v3.0 y v4.0).

## Capacidades

- Generacion de texto conversacional, etiquetado como tarea `conversational`.
- Soporte multimodal en las carpetas que incluyen codificadores de vision (`26b`, `e4b`, `qwen35-4b`, `lfm3-vl-2b`) y de audio (`lfm3-omni-2b`).
- Reconocimiento de voz offline: Parakeet-TDT-0.6B-v3, TinyASR Zipformer, TinyLID e TinyPar.
- Deteccion de actividad de voz con MarbleNet VAD v2 y Silero VAD.
- Busqueda semantica local mediante EmbeddingGemma 2 en `embedder`.
- Decodificacion especulativa mediante drafters MTP en `e4b`, `gemma4-e2b` y `qwen35-4b`.
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del Hub).
- No hay informacion disponible sobre tool calling, modo de razonamiento ni capacidades de agentes.

## Casos de uso

- Asistente de voz offline en Android: el catalogo incluye Parakeet-TDT-0.6B-v3, MarbleNet VAD y Silero VAD, que permiten transcripcion y deteccion de voz en el dispositivo sin conexion a la red.
- Busqueda semantica local: EmbeddingGemma 2 en Q8_0 con tabla de embeddings Q4_0 sirve para indexar y recuperar contenido dentro de la app mediante `tyn-core`.
- Despliegue de chat privado en movil: las carpetas `e4b` y `gemma4-e2b` incorporan pesos cuantizados con LoRA v4.0 orientados a conversacion en dispositivo.
- Identificacion de idioma y paragrafado de transcripciones: TinyLID y TinyPar, empaquetados en `tinyasr`, procesan la salida de ASR para segmentar y etiquetar el idioma.
- Integracion en un pipeline de catalogo: las carpetas `manifest.json` permiten distribuir y actualizar los activos de forma automatizada según la fuente upstream.
- Evaluacion comparativa de modelos para embebido: al agrupar pesos de Gemma 4, MiniCPM5, Qwen3.5 y LFM3, es util como referencia de formatos y cuantizaciones disponibles para el runtime.
- Captura de imagen o audio en espacio reducido: los codificadores de vision y audio extraidos permiten procesar entradas multimodales cuando el modelo completo no cabe en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El catalogo suma 38,8 GB en el repositorio, pero cada modelo individual se descarga y ejecuta por separado en el dispositivo.
- La ejecucion es en Android con ARM64 sobre `tyn-core`; los pesos Q4_0x4 y Q4_K repackeados estan orientados a ese entorno.
- No hay informacion sobre VRAM, GPU recomendadas ni techo de memoria por modelo.
- No se recomienda usar estos pesos en A100, H100 ni RTX 4090: la model card advierte de que no cargan correctamente en runners GGUF genericos y recomienda descargar los GGUF estandar de los repositorios upstream para escritorio.
- El despliegue previsto es mediante Croft y `tyn-core`, no mediante vLLM, llama.cpp, Ollama ni TGI.
- No hay datos de latencia ni throughput publicados.

## Comparativa con modelos similares

| Aspecto | desugar/tyn-models | Repositorios upstream (p. ej. `google/gemma-4-E4B-it`) | GGUF de terceros (bartowski, Unsloth) |
|---|---|---|---|
| Natureza | Catalogo agregado con assets y manifiestos | Modelo individual | Modelo individual en GGUF |
| Parametros | 25.233.142.046 (suma agregada) | Variable por modelo | Variable por modelo |
| Contexto | No disponible | Consultar la model card del upstream | Consultar la model card del upstream |
| Licencia | Mixed-per-model | Licencia original de cada modelo | Licencia original de cada modelo |
| Uso previsto | Android, `tyn-core` | General | General (llama.cpp y similares) |
| Disponibilidad | Descarga desde el Hub | Hub | Hub |

La model card no compara este catalogo con otras alternativas; la tabla se limita a confrontar su naturaleza con los repositorios de origen que ella misma cita.

## Limitaciones y advertencias

- No son GGUF estandar: los pesos Q4_0x4 y Q4_K repackeados, los drafters MTP con cabezas podadas, los codificadores extraidos y los LoRA FP16 de Croft no cargaran correctamente en `llama.cpp`, Ollama ni LM Studio.
- Requiere `tyn-core` y la app Croft para consumir los manifiestos y los formatos especificos.
- La licencia es mixta por modelo; el uso comercial debe revisar el archivo `LICENSE` y `NOTICE` de cada carpeta.
- Algunos modelos subyacentes no tienen licencia permisiva para todos los fines (LicenseRef-LFM-1.0 y NVIDIA Open Model License).
- El repositorio esta marcado como "Under Development" en la model card, lo que implica que el catalogo puede cambiar.
- No hay datos de idiomas soportados ni de sesgos, alucinacion o limites de contexto publicados.
- Croft no esta afiliado a Google, NVIDIA, Liquid AI, Qwen ni OpenBMB.

## Enlaces

- Hugging Face: https://huggingface.co/desugar/tyn-models
- App Croft y politicas: https://yaremych.dev/croft/
- Google Gemma 4 26B A4B IT: https://huggingface.co/google/gemma-4-26B-A4B-it
- OpenBMB MiniCPM5 15B A2.5B: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Google Gemma 4 E4B IT: https://huggingface.co/google/gemma-4-E4B-it
- Qwen 3.5 4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Google Gemma 4 E2B IT: https://huggingface.co/google/gemma-4-E2B-it
- LiquidAI LFM3 1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- LiquidAI LFM3 Omni 2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- LiquidAI LFM3 VL 2B: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Google EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- NVIDIA MarbleNet VAD v2: https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0
- NVIDIA Parakeet-TDT-0.6B-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Silero VAD: https://github.com/snakers4/silero-vad
- Telegram TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
