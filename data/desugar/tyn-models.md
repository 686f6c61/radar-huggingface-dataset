# desugar/tyn-models

## Resumen

`desugar/tyn-models` es un catalogo de modelos y activos para Croft, un asistente de IA privado y offline para Android que funciona con el runtime `tyn-core`. Publicado por el usuario `desugar` en diciembre de 2026, el repositorio reune pesos de terceros ya cuantizados y adaptados (Gemma 4 26B A4B, Gemma 4 E4B, Gemma 4 E2B, MiniCPM5 15B, Qwen3.5 4B, LFM3 1.7B, LFM3 Omni 2B y LFM3 VL 2B), junto con packs de infraestructura para embeddings, deteccion de actividad de voz y reconocimiento del habla. El repositorio no es un modelo unico: es un espejo interno de activos que la aplicacion Croft consume automaticamente mediante `catalog.json` y manifiestos por carpeta.

El problema que resuelve es el despliegue de modelos conversacionales, multimodales y de voz en telefonos ARM64 sin conexion, con una huella de memoria controlada. Para ello aplica cuantizaciones especificas del runtime (`Q4_0x4`, `Q4_K` reempaquetados en tiras, cabezas de salida requantizadas, borradores MTP podados y codificadores de vision/audio extraidos), ademas de adaptadores LoRA FP16 propios de Croft. El repositorio ocupa 37,5 GB y sus metadatos del Hub suman 25.233.142.046 parametros, aunque esa cifra agrega todos los modelos y activos del catalogo, no un unico modelo.

Es relevante ahora porque muestra un patron de distribucion alternativo para IA en el dispositivo: catalogos de activos optimizados por runtime en lugar de GGUF genericos, con licencias heterogeneas por carpeta y soporte de conversacion multimodal y voz completamente local. Conviene subrayar que estos pesos no estan pensados para cargarse en `llama.cpp`, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Catalogo de modelos transformer y multimodales de terceros (Gemma 4, MiniCPM5, Qwen3.5, LFM3) adaptados al runtime `tyn-core`; no disponible la arquitectura detallada de cada carpeta |
| Parametros totales | 25.233.142.046 en el conjunto del repositorio (metadatos del Hub); no disponible por modelo individual |
| Parametros activos | no disponible (Gemma 4 26B A4B indica 4B activos en su nombre; MiniCPM5 15B A2.5B indica 2,5B activos en su nombre) |
| Longitud de contexto | no disponible (se menciona un cabecera MTP de 64K en `qwen35-4b`, sin especificar la ventana del modelo) |
| Tipos de cuantizacion | `Q4_0x4` y `Q4_K` reempaquetados en tiras para ARM64; `Q4_K_XL`, `Q4_K_M`, `Q4_K` (cabeceras), `Q8_0`, `Q5_0`, `Q4_0`, `IQ3_XXS`, F16 y FP16 (LoRA) |
| Idiomas soportados | no disponible |
| Licencia | mixta por modelo (`mixed-per-model`): Apache-2.0, LicenseRef-LFM-1.0, CC-BY-4.0 y NVIDIA Open Model License segun la carpeta |
| Formato de pesos | GGUF modificado y formatos propios de `tyn-core` (pesos reempaquetados, borradores MTP, codificadores extraidos y adaptadores LoRA FP16) |

Desglose de carpetas del catalogo:

| Carpeta | Modelo | Autor original | Licencia | Adaptaciones |
|---|---|---|---|---|
| `26b` | Gemma 4 26B A4B | Google DeepMind | Apache-2.0 | Cuantizado por bartowski (IQ3_XXS, imatrix); codificador de vision extraido y cuantizado |
| `minicpm5-15b` | MiniCPM5 15B A2.5B | OpenBMB | Apache-2.0 | GGUF heterogeneo de OrbitLabsCo (OL-Q5_K-Q4_K) |
| `e4b` | Gemma 4 E4B | Google DeepMind | Apache-2.0 | Cuantizado por Unsloth (Q4_K_XL desde QAT; borrador Q4_0); reempaquetado y con LoRA v4.0 |
| `qwen35-4b` | Qwen3.5 4B | Qwen Team | Apache-2.0 | Q4_K_M con imatrix; cabecera Q4_K, vision Q8_0, borrador MTP Q8_0 (subconjunto de 64K) y LoRA v4.0 |
| `gemma4-e2b` | Gemma 4 E2B | Google DeepMind | Apache-2.0 | Q4_K_XL desde QAT; borrador Q4_0; reempaquetado en tiras Q4_0 con LoRA v4.0 |
| `lfm3-1.7b` | LFM3 1.7B | Liquid AI | LicenseRef-LFM-1.0 | QAD-Q4_0 de Liquid AI; cabecera Q4_K; reempaquetado y con LoRA v4.0 |
| `lfm3-omni-2b` | LFM3 Omni 2B | Liquid AI | LicenseRef-LFM-1.0 | Q4_0; codificadores de vision y audio Q8_0; LoRA v3.0 |
| `lfm3-vl-2b` | LFM3 VL 2B | Liquid AI | LicenseRef-LFM-1.0 | QAD-Q4_0; codificador de vision Q8_0; cabecera Q4_K; LoRA v3.0 |
| `embedder` | EmbeddingGemma 2 | Google DeepMind | Apache-2.0 | Q8_0 con tabla de embeddings de tokens Q4_0 |
| `asr` | MarbleNet VAD v2 | NVIDIA | NVIDIA Open Model License | Convertido a GGUF F16 |
| `asr` | Parakeet-TDT-0.6B-v3 | NVIDIA | CC-BY-4.0 | Convertido a GGUF Q5_0 con ultima capa Q8_0 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios ni documenta datos de entrenamiento, RLHF o DPO. Su funcion es empaquetar pesos ya entrenados por terceros y adaptarlos al runtime `tyn-core`. Las tecnicas de optimizacion descritas son de inferencia: cuantizacion con imatrix (bartowski, Unsloth), cuantizacion asistida por destilacion o concienciacion de cuantizacion (QAD de Liquid AI), cuantizacion consciente de entrenamiento (QAT de Google en Gemma 4 E2B y E4B), reempaquetado de pesos `Q4_0`/`Q4_K` en tiras para ARM64, requantizacion de cabeceras de salida a `Q4_K`, separacion de codificadores de vision y audio en `Q8_0`, y borradores MTP (multi-token prediction) podados para decodificacion especulativa, incluido uno con subconjunto de 64K en Qwen3.5 4B.

Tambien se incluyen adaptadores LoRA en FP16 propios de Croft: version v4.0 para `26b`/`e4b`/`gemma4-e2b`/`qwen35-4b`/`lfm3-1.7b` y version v3.0 para `lfm3-omni-2b` y `lfm3-vl-2b`. La informacion no detalla los datos de entrenamiento de esos adaptadores ni el proceso de poda de las cabezas MTP.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del Hub.
- Modelos con capacidad multimodal de vision (`26b`, `e4b`, `qwen35-4b`, `lfm3-vl-2b`, `lfm3-omni-2b`) mediante codificadores de vision extraidos y cuantizados.
- Modelo con capacidad de audio (`lfm3-omni-2b`) mediante codificador de audio `Q8_0`.
- Entrada y salida de voz en el dispositivo: deteccion de actividad de voz con MarbleNet VAD v2 y reconocimiento del habla multilingue con Parakeet-TDT-0.6B-v3.
- Busqueda semantica local con EmbeddingGemma 2 cuantizado.
- Decodificacion especulativa mediante borradores MTP en `qwen35-4b` y borradores `Q4_0` en Gemma 4.
- Endpoints compatibles (`endpoints_compatible` en los metadatos del Hub).
- Soporte de tool calling, agentes, razonamiento explicito o modo thinking: no disponible en la informacion proporcionada.
- Idiomas concretos soportados: no disponible (el ASR se describe como multilingue).

## Casos de uso

- Asistente personal offline en Android: Croft descarga las carpetas mediante `catalog.json` y ejecuta el modelo elegido (por ejemplo `qwen35-4b` o `gemma4-e2b`) en local, sin enviar conversaciones a la nube; es adecuado por el reempaquetado ARM64 y los limites de memoria del runtime.
- Dictado y entrada de voz sin conexion: el pack `asr` combina MarbleNet VAD v2 para segmentar voz y Parakeet-TDT-0.6B-v3 para transcribir; al ser GGUF locales se integran en el pipeline de captura del telefono.
- Analisis de imagenes en el dispositivo: `lfm3-vl-2b` o `lfm3-omni-2b` con codificador de vision `Q8_0` permiten describir fotos, leer pantallas o extraer texto de imagenes sin salida de datos.
- Busqueda local en notas y documentos: EmbeddingGemma 2 en `Q8_0` con tabla de embeddings de tokens `Q4_0` sirve para indexar y recuperar contenido por similitud semantica dentro de la aplicacion.
- Seleccion de modelo segun hardware: el catalogo ofrece variantes de 1,7B a 26B (A4B) que permiten a un mismo runtime escalar entre telefonos de gama media y alta sin cambiar la aplicacion.
- Investigacion sobre cuantizacion y decodificacion especulativa en ARM64: los pesos `Q4_0x4`/`Q4_K` reempaquetados y los borradores MTP sirven para medir latencia y throughput de tecnicas de compresion en dispositivos reales.
- Integracion mediante API compatible con endpoints: el tag `endpoints_compatible` sugiere que los modelos pueden exponerse a clientes locales que hablen ese protocolo, aunque la documentacion no detalla el contrato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: Android con ARM64; el reempaquetado `Q4_0x4`/`Q4_K` en tiras y los borradores MTP estan disenados para ese runtime, no para GPU de escritorio.
- VRAM o memoria estimada: no disponible de forma explicita. El repositorio completo ocupa 37,5 GB, pero cada carpeta es un modelo independiente y la memoria de inferencia depende del modelo elegido (desde un LFM3 de 1,7B en Q4_0 hasta un Gemma 4 26B A4B con 4B activos en IQ3_XXS).
- GPU recomendadas: no disponible. No se mencionan modelos de GPU; se describe un entorno movil.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime `tyn-core` con la aplicacion Croft. No son compatibles con `llama.cpp`, Ollama ni LM Studio; la model card recomienda descargar GGUF estandar de los repositorios originales para escritorio y otras aplicaciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La informacion no compara el catalogo con alternativas equivalentes. Como referencia, el propio repositorio apunta a los modelos originales de los que derivan los pesos:

| Modelo del catalogo | Origen | Licencia | Parametros (segun nombre) | Contexto | Formato en el catalogo | Formato estandar recomendado |
|---|---|---|---|---|---|---|
| Gemma 4 26B A4B | google/gemma-4-26B-A4B-it | Apache-2.0 | 26B totales, 4B activos | no disponible | IQ3_XXS adaptado a `tyn-core` | GGUF estandar del origen |
| MiniCPM5 15B A2.5B | openbmb/MiniCPM5-15B-A2.5B | Apache-2.0 | 15B totales, 2,5B activos | no disponible | OL-Q5_K-Q4_K | GGUF estandar del origen |
| Qwen3.5 4B | Qwen/Qwen3.5-4B | Apache-2.0 | 4B | no disponible (borrador MTP con subconjunto de 64K) | Q4_K_M adaptado | GGUF estandar del origen |
| Gemma 4 E4B | google/gemma-4-E4B-it | Apache-2.0 | 4B (E indica variante efectiva) | no disponible | Q4_K_XL adaptado | GGUF estandar del origen |
| Gemma 4 E2B | google/gemma-4-E2B-it | Apache-2.0 | 2B | no disponible | Q4_0 reempaquetado | GGUF estandar del origen |
| LFM3 1.7B | LiquidAI/LFM3-1.7B | LicenseRef-LFM-1.0 | 1,7B | no disponible | QAD-Q4_0 adaptado | GGUF estandar del origen |
| LFM3 Omni 2B | LiquidAI/LFM3-Omni-2B | LicenseRef-LFM-1.0 | 2B (omnimodal) | no disponible | Q4_0 con vision/audio Q8_0 | GGUF estandar del origen |

No hay datos de rendimiento ni de calidad comparativa entre estas variantes en el catalogo.

## Limitaciones y advertencias

- Los pesos no son GGUF estandar: los formatos propietarios de `tyn-core` (tiras `Q4_0x4`/`Q4_K`, borradores MTP podados, codificadores extraidos y LoRA FP16) no cargaran correctamente en `llama.cpp`, Ollama, LM Studiou otros runners genericos.
- Licencia mixta: cada carpeta conserva la licencia de su autor original. Las variantes de Liquid AI usan `LicenseRef-LFM-1.0`, MarbleNet usa la NVIDIA Open Model License y Parakeet usa CC-BY-4.0; hay que revisar las condiciones de cada una antes de uso comercial o redistribucion, y conservar los archivos `LICENSE` y `NOTICE`.
- Repositorio marcado como "Under Development": la estructura del catalogo, los manifiestos y los adaptadores LoRA (v3.0 y v4.0) pueden cambiar sin aviso.
- El campo de idiomas del Hub figura como no disponible; el alcance linguistico de cada modelo depende de su modelo original y no se documenta aqui.
- No hay informacion sobre longitudes de contexto, calidad tras cuantizaciones agresivas como IQ3_XXS o Q4_0, ni sobre tasas de alucinacion o sesgos.
- Los adaptadores LoRA FP16 propios de Croft alteran los pesos originales: su efecto sobre el comportamiento del modelo no se describe.
- El repositorio agrega modelos de distintos autores y tamanos; no debe interpretarse como un unico modelo de 25.233.142.046 parametros.
- La model card aclara que Croft no esta afiliado ni respaldado por Google, NVIDIA, Liquid AI, Qwen ni OpenBMB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/desugar/tyn-models
- Aplicacion Croft: https://yaremych.dev/croft/
- Modelos originales citados:
  - https://huggingface.co/google/gemma-4-26B-A4B-it
  - https://huggingface.co/google/gemma-4-E4B-it
  - https://huggingface.co/google/gemma-4-E2B-it
  - https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
  - https://huggingface.co/Qwen/Qwen3.5-4B
  - https://huggingface.co/LiquidAI/LFM3-1.7B
  - https://huggingface.co/LiquidAI/LFM3-Omni-2B
  - https://huggingface.co/LiquidAI/LFM3-VL-2B
  - https://huggingface.co/google/embeddinggemma-2
  - https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0
  - https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
