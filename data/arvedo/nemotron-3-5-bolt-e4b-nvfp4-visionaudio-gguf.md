# arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF es una exportacion cuantizada en formato GGUF del modelo multimodal nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, publicada por el usuario arvedo. Emplea cuantizacion NVFP4 (GGML_TYPE_NVFP4 / E2M1) para los pesos del modelo de lenguaje, junto con una tabla de embeddings por capa (PLE) en Q8_0 o IQ4_NL, y proyectores multimodales separados para vision y audio. El modelo base tiene 7.518.069.878 parametros y una ventana de contexto nativa de 131.072 tokens.

La relevancia de esta release radica en que permite ejecutar un modelo multimodal (image-text-to-text con soporte de audio) en entornos locales mediante llama.cpp, sin requerir Linux ni vLLM, con variantes de 6,06 GB (escritorio/GPU) y 4,65 GB (movil/baja RAM), mas un proyector multimodal Q8_0 de 557 MB. Incluye ademas modelos borrador DFlash para decodificacion especulativa, que segun el autor aceleran la generacion un 50 % sin perdida de precision.

Un caveat importante indicado por el propio autor: llama.cpp emula GGML_TYPE_NVFP4 mediante tablas de busqueda por software durante la decodificacion por lotes, en lugar de usar los Tensor Cores FP4 nativos de Blackwell, por lo que este GGUF no ofrece mejora de velocidad frente a un Q4_K_M estandar en llama.cpp; para maximo rendimiento en GPU Blackwell/Rubin hay que usar las ediciones vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base NVIDIA-Nemotron-3.5-Bolt-E4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 7.518.069.878 |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (contexto nativo completo en la variante de escritorio) |
| Tipos de cuantizacion | NVFP4 (GGML_TYPE_NVFP4 / E2M1) con PLE en Q8_0 (escritorio) o IQ4_NL (movil); mmproj en Q8_0 o BF16; borrador DFlash en Q8_0 o BF16 |
| Idiomas soportados | en, de, fr, es, it, ja |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base NVIDIA-Nemotron-3.5-Bolt-E4B (tipo de transformer, atencion, capas, etc.) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Tampoco se especifica si el modelo base es denso o MoE, aunque el sufijo "E4B" y el conteo de 7.518 millones de parametros totales no permiten confirmarlo con la informacion disponible.

Las innovaciones tecnicas documentadas se refieren al formato de cuantizacion y al ecosistema de inferencia, no al entrenamiento: cuantizacion NVFP4 nativa con tabla PLE separada, proyectores multimodales independientes para vision y audio, y modelos borrador DFlash para decodificacion especulativa. Segun el autor, los tokens visuales y de audio se codifican unicamente durante el prefill del prompt mediante el proyector multimodal, y la decodificacion autorregresiva es puramente textual sobre un vocabulario de 262k tokens, lo que permite que el borrador DFlash opere directamente sobre los estados ocultos del modelo de lenguaje.

La release v2 mejora respecto a la v1 (legacy) en +1,15 pp de media en 18 suites compartidas, con +5,90 pp en seguimiento de instrucciones en aleman, +5,62 pp en MathArena y +3,50 pp en contexto largo de 128K, y retiene el 99,01 % del rendimiento del modelo BF16 original en 16 suites compartidas.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Comprension de imagenes (vision) mediante el proyector multimodal mmproj.
- Comprension de audio mediante el mismo proyector multimodal.
- Razonamiento, codigo y matematicas: la model card menciona mejoras en codigo, matematicas y contexto largo de 128K en la v2.
- Multilingue en seis idiomas: ingles, aleman, frances, espanol, italiano y japones.
- Contexto largo de hasta 131.072 tokens (variante de escritorio).
- Decodificacion especulativa con modelos borrador DFlash (aceleracion declarada del +50 % sin perdida de precision).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.

## Casos de uso

- Asistente multimodal local en escritorio: con la variante de 6,06 GB y el mmproj Q8_0 de 557 MB, se puede desplegar un asistente que responde preguntas sobre imagenes y audio sin salir del equipo, usando llama-server como backend compatible con API.
- Analisis de imagenes en movil o dispositivos de baja RAM: la variante Mobile IQ4NL-PLE de 4,65 GB, con la tabla PLE mantenida en flash mediante mmap, permite ejecutar el modelo en telefonos o equipos con poca memoria.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Generacion de codigo asistida en local: la model card reporta mejoras en codigo en la v2; el modelo puede integrarse en flujos de edicion de codigo con llama.cpp como motor de inferencia.
- Atencion al cliente multilingue: con soporte de seis idiomas y conversacion multi-turno, puede gestionar consultas en ingles, aleman, frances, espanol, italiano y japones.
- Aceleracion de inferencia con decodificacion especulativa: usando el borrador DFlash Q8_0 de 399 MB junto al modelo principal, se puede reducir la latencia de generacion en aproximadamente un 50 % segun el autor, sin perdida de precision.
- Transcripcion y analisis de audio junto con imagenes: el proyector multimodal cubre vision y audio, lo que permite aplicaciones que combinen capturas y grabaciones, como analisis de reuniones con material visual.

## Benchmarks y rendimiento

La model card menciona resultados agregados de la comparativa v2 frente a v1 y frente al modelo BF16 original, pero no incluye la tabla detallada de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Comparativa | Resultado |
|---|---|
| v2 frente a v1 (18 suites compartidas) | +1,15 pp de media |
| v2 frente a v1 en seguimiento de instrucciones en aleman | +5,90 pp |
| v2 frente a v1 en MathArena | +5,62 pp |
| v2 frente a v1 en contexto largo 128K | +3,50 pp |
| v2 frente a BF16 original (16 suites compartidas) | 99,01 % retenido |
| Aceleracion con decodificacion especulativa DFlash | +50 % de velocidad, 0,00 % de perdida de precision (segun el autor) |

No se han publicado resultados de benchmarks individuales detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante de escritorio ocupa 6,06 GB en disco (mas 557 MB del mmproj Q8_0); la variante movil ocupa 4,65 GB; la edicion vLLM LowMemory ocupa 4,73 GiB en VRAM (5,08 GB en disco) y la Standard 5,92 GiB (6,35 GB en disco).
- GPU recomendadas: el autor orienta las ediciones vLLM a GPU Blackwell/Rubin (por ejemplo RTX 5090) para aprovechar los Tensor Cores FP4 nativos; la edicion vLLM LowMemory esta recomendada para GPU de 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con la edicion LowMemory; la variante GGUF de escritorio cabe en torno a 8 GB de VRAM con el mmproj.
- Opciones de despliegue: llama.cpp (llama-cli / llama-server) para los GGUF; vLLM para las ediciones safetensors NVFP4; Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras absolutas; solo la mejora relativa del +50 % con decodificacion especulativa DFlash. El autor advierte que en llama.cpp la emulacion software de NVFP4 no aporta mejora de velocidad frente a un Q4_K_M estandar.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la propia release compara sus variantes:

| Variante | Tamano | Formato | Uso previsto |
|---|---|---|---|
| GGUF Desktop | 6,06 GB | NVFP4 + PLE Q8_0 | Escritorio / GPU con llama.cpp |
| GGUF Mobile | 4,65 GB | NVFP4 + PLE IQ4_NL | Movil / baja RAM con llama.cpp |
| vLLM Standard | 5,92 GiB VRAM | NVFP4 safetensors | GPU Blackwell/Rubin con vLLM |
| vLLM LowMemory | 4,73 GiB VRAM | NVFP4 safetensors | GPU de 6-8 GB con vLLM |
| Modelo base BF16 | No disponible | BF16 | Referencia de precision |

## Limitaciones y advertencias

- En llama.cpp la cuantizacion NVFP4 se emula por software mediante tablas de busqueda, por lo que no se aprovechan los Tensor Cores FP4 de Blackwell y no hay ganancia de velocidad frente a un Q4_K_M estandar; para rendimiento maximo hay que usar vLLM en GPU Blackwell/Rubin.
- La model card no documenta sesgos conocidos ni tasas de alucinacion.
- La informacion sobre la arquitectura y el entrenamiento del modelo base es escasa; no se puede verificar el proceso de alineacion ni la composicion del dataset.
- La licencia openmdw-1.1 (etiquetada como "other" en el Hub) debe revisarse antes de uso comercial; las condiciones concretas no se detallan en la informacion disponible.
- El soporte de tool calling y de agentes no esta confirmado en la informacion disponible.
- El contexto completo de 131.072 tokens solo se indica para la variante de escritorio; el comportamiento de las variantes moviles con contexto largo no se especifica.
- La decodificacion especulativa DFlash requiere cargar un modelo borrador adicional (399 MB en Q8_0 o 737 MB en BF16).
- Los archivos v1 (legacy) estan archivados en la rama v1-gen1-legacy y no deben usarse para nuevas integraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF
- Rama legacy v1: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF/tree/v1-gen1-legacy
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Edicion vLLM Standard: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio
- Edicion vLLM LowMemory: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio/tree/low-memory
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Patrocinador cDemy: https://cdemy.de/
