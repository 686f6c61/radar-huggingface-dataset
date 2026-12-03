# lion-ai/Tectal

## Resumen

Tectal es un modelo de decisión y extracción de características publicado por lion-ai, construido a partir de google/gemma-4-31b-it mediante un adaptador LoRA. Su pipeline declarado en Hugging Face es `multiple-choice` y está orientado a tareas de razonamiento con formato de selección entre opciones, además de servir como extractor de representaciones. El repositorio combina pesos en safetensors y GGUF, lo que permite tanto inferencia con transformers como despliegue en llama.cpp.

El dato de parámetros en safetensors (122.429.440) corresponde al adaptador LoRA más cabeceras, no al modelo base completo, que es un Gemma 4 de 31 mil millones de parámetros. Esto es relevante para dimensionar el despliegue: el adaptador es ligero, pero requiere cargar el modelo base para funcionar.

El modelo está en fase research-preview, con acceso restringido (gated) y licencia de tipo "other". Solo declara soporte para polaco e inglés, lo que limita su uso en castellano sin evaluación adicional. Su relevancia actual es acotada: es un artefacto de investigación especializado, no un modelo generalista de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4) con adaptador LoRA |
| Parametros totales | 122.429.440 (adaptador LoRA en safetensors); modelo base: 31B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (niveles concretos no especificados) |
| Idiomas soportados | pl, en |
| Licencia | research-preview (license:other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se apoya en google/gemma-4-31b-it, un transformer decoder-only de 31B parámetros, sobre el que se aplica un adaptador LoRA. La pipeline `multiple-choice` sugiere un ajuste orientado a puntuar opciones candidatas, típico de tareas de razonamiento tipo benchmark (MMLU, ARC, HellaSwag) o de selección de respuesta en sistemas de decisión. También se declara `feature-extraction`, por lo que el modelo puede emplearse para obtener embeddings.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá del uso de LoRA sobre el modelo base. El tag `custom_code` indica que la carga requiere código propio del repositorio, no solo transformers estándar.

## Capacidades

- Razonamiento con formato de selección múltiple: puntuación y elección entre opciones candidatas.
- Extracción de características y embeddings para downstream tasks.
- Generación de texto heredada del modelo base Gemma 4 (31B).
- Soporte multilingüe limitado a polaco e inglés según la model card.
- Compatibilidad con llama.cpp y GGUF para inferencia local.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-step: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática de benchmarks de razonamiento: el modelo puede puntuar opciones en tareas tipo MMLU o ARC, aprovechando su pipeline `multiple-choice` para clasificar respuestas candidatas en pipelines de evaluación de LLMs.
- Sistemas de decisión con opciones discretas: en entornos donde hay que elegir entre un conjunto cerrado de acciones (enrutamiento de consultas, clasificación de intenciones), el adaptador está específicamente ajustado para esta tarea.
- Extracción de embeddings para búsqueda semántica: usando la pipeline `feature-extraction`, puede generar representaciones vectoriales para índices de recuperación en inglés y polaco.
- Investigación sobre adaptadores LoRA: sirve como caso de estudio de fine-tuning de Gemma 4 para tareas de decisión, con pesos ligeros y reproducibles.
- Prototipado en llama.cpp: gracias a los pesos GGUF, puede desplegarse en entornos locales para experimentación sin infraestructura GPU de gran escala (sujeto a la viabilidad de cargar el base de 31B).
- Filtrado y ranking de respuestas en inglés/polaco: en pipelines de generación con reranking, el modelo puede ordenar candidatos según su probabilidad de ser correctos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en safetensors ocupa unos 122M parámetros (~0,5 GB en fp16), pero requiere cargar el modelo base Gemma 4 de 31B.
- VRAM estimada para el base en fp16: aproximadamente 62 GB; en cuantización de 8 bits, ~31 GB; en 4 bits, ~16-18 GB.
- GPU recomendadas para el base completo en precisión nativa: A100 80GB, H100 80GB, o múltiples GPU.
- En consumer GPU: viable solo con cuantización agresiva (4 bits) en tarjetas de 24 GB como RTX 3090/4090, con margen ajustado para contexto.
- Opciones de despliegue: transformers (con `custom_code` del repo), llama.cpp y Ollama vía GGUF, vLLM si se adapta el adaptador al base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lion-ai/Tectal | 122M (LoRA) + base 31B | no disponible | research-preview, gated | Hugging Face (gated) |
| google/gemma-4-31b-it | 31B | no disponible | Gemma license | Hugging Face |
| Adaptadores LoRA genéricos sobre Gemma | variable | depende del base | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia research-preview: no apta para uso comercial sin revisión legal explícita.
- Idiomas limitados a polaco e inglés; el rendimiento en castellano no está validado.
- Al ser un adaptador sobre un base de 31B, el coste de despliegue es alto pese al tamaño reducido del adaptador.
- Riesgo de alucinación inherente al modelo base Gemma 4, no mitigado específicamente en la información disponible.
- Sesgos: no documentados en la model card proporcionada.
- El tag `custom_code` implica dependencia de código del repositorio; posibles problemas de compatibilidad con versiones futuras de transformers.
- Sin benchmarks publicados, no es posible validar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/lion-ai/Tectal
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
