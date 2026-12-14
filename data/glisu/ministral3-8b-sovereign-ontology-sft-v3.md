# Glisu/ministral3-8b-sovereign-ontology-sft-v3

## Resumen

Ministral3-8b-sovereign-ontology-sft-v3 es un ajuste fino supervisado (SFT) de tipo LoRA fusionado sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario Glisu. El modelo está especializado en extracción de ontologías y construcción de grafos de conocimiento (knowledge graph), dentro del contexto de la competición WhiteCircle Halo (categoría ft-mistral, rama work). Se trata de un checkpoint de etapa 1 (Stage-1 SFT) que sirve como inicialización exacta para un modelo posterior afinado con GRPO offline (Stage-2).

El modelo emplea la arquitectura Mistral 3 del modelo base (transformer decoder-only de 8.000 millones de parámetros según la nomenclatura del nombre, aunque el recuento de parámetros no está verificado) y se ha entrenado con el framework Halo usando LoRA con rango 32 y alpha 64, sobre una mezcla de un dataset propio de ETL de ontologías y el dataset público HuggingFaceH4/ultrachat_200k. Los pesos se distribuyen en safetensors en BF16 y el repositorio ocupa 17,9 GB.

Su relevancia radica en ser un ejemplo de flujo de trabajo de ajuste fino en dos etapas (SFT + RL) orientado a una tarea estructurada muy concreta: transformar texto no estructurado en ontologías y grafos de conocimiento. La licencia Apache 2.0 facilita su reutilización comercial, aunque la información publicada sobre rendimiento, idiomas y contexto es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3, según modelo base) |
| Parametros totales | 8B según nomenclatura del modelo (recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de la familia Mistral 3. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 32 y alpha 64, entrenado con el framework Halo y posteriormente fusionado en un checkpoint BF16. La etapa 1 (SFT) se entrenó con múltiples profesores (multi-teacher) según la model card, sobre una mezcla del dataset propio Glisu/sovereign-ontology-etl-v3 y el dataset público HuggingFaceH4/ultrachat_200k.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset propio ni si hubo etapas de RLHF o DPO en esta fase. La innovación destacable del proyecto es el pipeline en dos etapas: este checkpoint SFT sirve como inicialización exacta para un modelo posterior afinado con GRPO offline (Glisu/ministral3-8b-sovereign-ontology-grpo-v3), lo que sugiere un flujo de alineación mediante refuerzo orientado a la calidad de la extracción ontológica.

## Capacidades

- Extracción de ontologías: transformación de texto no estructurado en estructuras ontológicas y componentes de grafos de conocimiento.
- Construcción de knowledge graphs: generación de entidades y relaciones a partir de documentos.
- Generación de texto instructivo: heredada del ajuste sobre ultrachat_200k.
- Conversación multi-turno: capacidad de diálogo del modelo base Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo se describe como "ETL worker", lo que sugiere uso en pipelines automatizados.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Extracción de ontologías en pipelines ETL: el modelo puede procesar lotes de documentos y devolver estructuras ontológicas normalizadas, integrándose como "worker" en un pipeline de datos gracias a su especialización SFT.
- Construcción automatizada de grafos de conocimiento: a partir de corpus textuales (informes, artículos, documentación), el modelo extrae entidades y relaciones para poblar una base de datos de grafos.
- Normalización de vocabularios controlados: mapeo de términos libres a una ontología predefinida en dominios como salud, legal o industrial.
- Enriquecimiento de catálogos y metadatos: generación de metadatos estructurados a partir de descripciones en lenguaje natural para sistemas de búsqueda semántica.
- Preprocesamiento para sistemas RAG: extracción de estructura semántica que mejora la indexación y recuperación en arquitecturas de generación aumentada por recuperación.
- Base para ajuste con RL: al ser la inicialización exacta del modelo GRPO de etapa 2, sirve como punto de partida reproducible para experimentos de alineación con refuerzo en tareas de extracción estructurada.
- Investigación en ajuste fino eficiente: ejemplo documentado de LoRA multi-teacher con Halo, útil para estudiar flujos SFT + GRPO en modelos de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 17,9 GB en BF16. Como referencia orientativa, un modelo de 8B en BF16 requiere del orden de 16 GB solo para pesos, más memoria para KV cache y activaciones; en cuantización de 8 bits o 4 bits el requisito baja sustancialmente, pero no se confirman cuantizaciones publicadas.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; un modelo de 8B en cuantización de 4 bits suele caber en GPUs de consumo con 8-12 GB, pero no hay datos verificados para este checkpoint.
- Opciones de despliegue: no disponible explícitamente; al ser un modelo Mistral 3 en safetensors, es compatible en principio con frameworks estándar (vLLM, TGI, llama.cpp tras conversión), aunque no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Glisu/ministral3-8b-sovereign-ontology-sft-v3 | 8B (no verificado) | no disponible | apache-2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8B (no verificado) | no disponible | no disponible en la información | Hugging Face |
| Glisu/ministral3-8b-sovereign-ontology-grpo-v3 (etapa 2) | 8B (no verificado) | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar del modelo base y de ultrachat_200k, puede reproducir sesgos presentes en esos datos.
- Riesgo de alucinación: relevante en tareas de extracción estructurada, donde el modelo podría inventar entidades o relaciones no presentes en el texto fuente; se recomienda validación posterior.
- Limitaciones de contexto o idioma: no disponibles; la model card no especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets empleados.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin validación comunitaria; el recuento de parámetros no está verificado; la información sobre cuantizaciones, tool calling y despliegue es inexistente, por lo que requiere evaluación propia antes de uso en producción.
- Es un checkpoint de etapa 1 (SFT) pensado como inicialización; para el resultado final de la competición se referencia el modelo GRPO de etapa 2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Glisu/ministral3-8b-sovereign-ontology-sft-v3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Checkpoint etapa 2 (GRPO): https://huggingface.co/Glisu/ministral3-8b-sovereign-ontology-grpo-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Glisu/sovereign-ontology-etl-v3
- Framework Halo: https://github.com/whitecircle/halo
- Código de la submission (rama work): https://github.com/glinerosuarez/halo/tree/work
- Writeup interactivo: https://fine-tune-field-notes.lovable.app/
