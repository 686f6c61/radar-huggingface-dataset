# Chungulus/Qwen4-35B-A3B-Uncensored-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q8_0-GGUF es una cuantización en formato GGUF, concreta­mente en Q8_0, del modelo multimodal OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 de Alibaba. La ficha corresponde al trabajo de cuantización publicado por el usuario Chungulus, no al desarrollo del modelo original: el valor añadido de este repositorio es empaquetar los pesos en un formato apto para llama.cpp con una precisión de 8 bits por peso, lo que reduce el espacio en disco y facilita la inferencia local sin depender de GPUs de datacenter.

El modelo base se presenta como una variante "uncensored" (sin los filtros de rechazo habituales del modelo original) y con pipeline image-text-to-text, es decir, acepta tanto texto como imágenes de entrada. La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque los datos reales del repositorio en safetensors indican 20.480.458.752 parámetros totales, cifra que no coincide con la etiqueta del nombre y que conviene tratar con cautela.

La relevancia de esta ficha es doble: por un lado, permite ejecutar en local un modelo multimodal de gran tamaño en hardware de consumo razonablemente equipado; por otro, ilustra el ecosistema de cuantizaciones comunitarias que rodea a las familias Qwen, con la advertencia de que se trata de un artefacto derivado, sin benchmarks publicados y con cero descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE, sin confirmar) |
| Parámetros totales | 20.480.458.752 (según safetensors del repo); la etiqueta del nombre indica 35B |
| Parámetros activos | No disponible (la etiqueta "A3B" sugiere ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (GGUF); incluye mmproj en F16 para visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6 shards) + fichero PLE/n-gram embedding separado + mmproj F16 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. El nombre "35B-A3B" y la referencia a un "n-gram embedding" de Qwen4 almacenado en un fichero independiente (denominado `ple` en el comando de ejemplo) apuntan a una arquitectura con componentes de embedding de n-gramas y, probablemente, mezcla de expertos, pero no hay confirmación técnica en la model card.

El proceso de cuantización sí está documentado: se generó directamente desde OpenUncensored/Qwen4-35B-A3B-Uncensored mediante llama.cpp (commit 59b7165), verificando codificaciones de tensores, estructura de ficheros y digests SHA-256, y validando con una prueba corta de generación de texto. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen4.
- Entrada multimodal imagen-texto: acepta imágenes junto a texto mediante el fichero `mmproj` en F16.
- Modo "uncensored": el modelo base está ajustado para reducir los rechazos ante peticiones que el modelo original filtraría.
- Compatibilidad con llama.cpp, lo que permite ejecución local en CPU y GPU.
- Soporte de razonamiento con conmutador (`--reasoning off` en el ejemplo), lo que implica que existe un modo de razonamiento activable.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local multimodal: usar el modelo con `llama-cli` o `llama-server` para describir imágenes, responder preguntas sobre capturas de pantalla o extraer información de documentos escaneados, aprovechando el fichero `mmproj` F16.
- Prototipado de asistentes sin filtros editoriales: en entornos de investigación donde se necesita estudiar el comportamiento del modelo ante contenido sensible sin que el sistema rechace la petición de forma automática.
- Evaluación de cuantizaciones: comparar la calidad de Q8_0 frente al modelo original en safetensors para medir la degradación introducida por la cuantización en tareas de texto e imagen.
- Despliegue en estaciones de trabajo con GPU única: al estar en GGUF y Q8_0, puede servirse con llama.cpp en una GPU de 24-48 GB, sin necesidad de infraestructura de datacenter.
- Generación de descripciones de imágenes en pipelines offline: procesar lotes de imágenes con el binario de llama.cpp en máquinas sin conexión, ya que el formato GGUF no requiere descargar dependencias en tiempo de ejecución.
- Experimentación con arquitecturas MoE en local: si se confirma la naturaleza MoE, sirve para estudiar el comportamiento de los expertos y el enrutamiento en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que "una prueba corta de generación de texto pasó" con llama.cpp, sin cifras de MMLU, HumanEval, GSM8K ni métricas multimodales.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 60 GB en total, incluyendo los 6 shards Q8_0, el fichero PLE y el `mmproj` F16. Para cargar los pesos principales en GPU se necesitan del orden de 55-60 GB de VRAM, aunque parte puede residir en RAM del sistema mediante offloading de llama.cpp.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× RTX 4090 de 24 GB, 2× RTX 3090). Una única RTX 4090 de 24 GB no es suficiente para Q8_0 completo sin offloading agresivo a RAM.
- GPU de consumo: posible en RTX 4090/3090 solo con offloading parcial, con penalización notable de latencia; en GPUs de 16 GB o menos, inviable sin cuantizaciones menores (no publicadas en este repo).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, KoboldCpp). vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Q8_0 GGUF) | 20,48B (según safetensors) | No disponible | Apache 2.0 | GGUF | Cuantización comunitaria, sin benchmarks |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | Apache 2.0 | Safetensors | Modelo base del que deriva |
| Familia Qwen4 original (Alibaba) | No disponible | No disponible | No disponible | Safetensors | Modelo de referencia con filtros |
| Otras cuantizaciones GGUF de Qwen4 | No disponible | No disponible | Apache 2.0 | GGUF | Alternativas comunitarias no identificadas en la búsqueda |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- El modelo es "uncensored": puede generar contenido sensible, ofensivo o inapropiado sin los filtros del modelo original; no es apto para producción orientada al público sin una capa de moderación externa.
- No hay benchmarks publicados: no se puede afirmar nada sobre su calidad real frente al modelo original ni frente a alternativas.
- Discrepancia entre el nombre (35B-A3B) y los parámetros reales en safetensors (20,48B): conviene verificar la arquitectura antes de planificar el despliegue.
- Cero descargas y cero likes en el momento de la consulta: repositorio sin validación por parte de la comunidad.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial del contenido generado por una variante "uncensored" puede acarrear riesgos legales y reputacionales según la jurisdicción.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento aceptable en castellano.
- El fichero PLE (n-gram embedding) debe colocarse explícitamente con `--shard`; un uso incorrecto del comando de ejemplo puede provocar fallos de carga.
- Riesgo de alucinación: no cuantificado, pero habitual en modelos de esta familia sin benchmarks de veracidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q8_0-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión concreta del modelo base usada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
