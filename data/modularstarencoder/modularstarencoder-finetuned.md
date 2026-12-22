# modularStarEncoder/ModularStarEncoder-finetuned

## Resumen

ModularStarEncoder-finetuned (también conocido como MoSE, Multi-exit retrieval) es un encoder de 36 capas y aproximadamente 1.062 millones de parámetros desarrollado por el usuario modularStarEncoder, derivado del modelo base ModularStarEncoder. Su función principal es la extracción de características para recuperación de información, con especial énfasis en tareas de text-to-code y code-to-code retrieval.

La innovación principal del modelo es su arquitectura multi-exit: cada una de las cinco salidas (capas 4, 9, 18, 27 y 36) dispone de una cabeza de proyección propia de dos capas que produce un embedding de 1.024 dimensiones. Esto permite comparar el rendimiento de distintas profundidades de la red en un único forward pass, lo que resulta útil para investigar el trade-off entre coste computacional y calidad de recuperación.

El modelo fue afinado sobre el dataset SynthCoNL-neardedup y se distribuye bajo licencia bigcode-openrail-m, lo que lo hace relevante para aplicaciones de recuperación de código en entornos con requisitos de licencia permisivos. Su contexto máximo es de 2.048 tokens, con un formato de entrada específico basado en tokens `<sep>` y `<cls>`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 36 capas con cabezas de proyección multi-exit |
| Parametros totales | 1.061.894.145 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder de 36 bloques. Sobre el backbone se añaden cinco cabezas de proyección de dos capas, una por cada salida en las capas 4, 9, 18, 27 y 36. Cada cabeza proyecta los estados ocultos a un vector de 1.024 dimensiones. El pooling se realiza mediante media de los estados proyectados desde el último token `<sep>` válido hasta el `<cls>` inclusive, y cada vector se normaliza dividiéndolo por el máximo entre 1 y su norma L2.

El entrenamiento se realizó mediante fine-tuning del modelo base ModularStarEncoder sobre el dataset SynthCoNL-neardedup. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card referencia dos artículos de arXiv (2307.16885 y 2503.03008), aunque no se detalla en la información proporcionada su relación concreta con el entrenamiento. El modelo utiliza atención con `attn_implementation="sdpa"` y requiere `trust_remote_code=True` para cargar el código personalizado.

## Capacidades

- Extracción de embeddings para recuperación de información (feature-extraction).
- Recuperación text-to-code: genera embeddings de descripciones en lenguaje natural y de fragmentos de código para emparejarlos por similitud coseno.
- Recuperación code-to-code: permite recuperar implementaciones en un lenguaje a partir de código en otro lenguaje.
- Multi-exit retrieval: produce cinco vectores de 1.024 dimensiones por entrada (capas 4, 9, 18, 27 y 36) en un único forward pass.
- Soporte de pooling personalizado mediante `pooling_mask` bidimensional cuando el contenido incluye literales `<sep>`.
- Compatibilidad con `inputs_embeds` (requiere `pooling_mask`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Búsqueda semántica de código en repositorios: el modelo permite indexar fragmentos de código como vectores de 1.024 dimensiones y recuperar los más relevantes ante una consulta en lenguaje natural, usando la similitud coseno entre embeddings del mismo exit.
- Asistentes de programación con recuperación aumentada (RAG): integrar el encoder en un pipeline que recupere fragmentos de código relevantes antes de pasarlos a un modelo generador, mejorando la precisión de las respuestas.
- Traducción de código entre lenguajes asistida por recuperación: dada una función en Java, recuperar implementaciones equivalentes en Python mediante la modalidad code-to-code, útil en migraciones de código.
- Sistemas de recomendación de snippets: en entornos de documentación o foros técnicos, recuperar ejemplos de código relevantes para una descripción dada.
- Investigación sobre eficiencia de encoders: comparar el rendimiento de recuperación en las capas 4, 9, 18, 27 y 36 en un único forward pass para estudiar el trade-off entre profundidad y calidad, y decidir qué checkpoint standalone desplegar.
- Deduplicación y clustering de código: generar embeddings de fragmentos de código para agrupar implementaciones similares o detectar duplicados en bases de código grandes.
- Evaluación de modelos de recuperación: usar los cinco exits como referencia para comparar estrategias de pooling o de selección de capa en experimentos de retrieval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 4,2 GB solo para pesos, más overhead de activaciones y batch.
- VRAM estimada en fp16/bf16: aproximadamente 2,1 GB para pesos, más overhead.
- El tamaño del repositorio es de 2,1 GB, lo que sugiere pesos en fp16 o bf16.
- GPU recomendadas: el modelo cabe en GPUs consumer como RTX 3090, RTX 4090 o RTX A5000 en fp16 con batches moderados; para batches grandes o fp32 se recomienda A100 o H100.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` (versión 4.57.6) con `trust_remote_code=True` y `attn_implementation="sdpa"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Existen checkpoints standalone más pequeños (4, 9 y 18 capas) que reducen los requisitos de VRAM y cómputo si no se necesita comparar exits.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModularStarEncoder-finetuned | 1.061.894.145 | 2.048 | 5 vectores (capas 4, 9, 18, 27, 36) | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder (base) | 1.104.091.214 | No disponible | Token states y logits de pretraining | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned-4 | 163.663.873 | No disponible | 1 vector (capa 4) | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned-9 | 302.700.033 | No disponible | 1 vector (capa 9) | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned-18 | 552.965.12x (dato truncado en la información) | No disponible | 1 vector (capa 18) | bigcode-openrail-m | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinación: al ser un encoder de recuperación, no genera texto, pero puede devolver recuperaciones poco relevantes si la consulta o el candidato no siguen el formato esperado.
- El contexto máximo es de 2.048 tokens, incluyendo las instrucciones y ambos separadores; las entradas más largas se truncan.
- El formato de entrada es estricto: requiere los tokens `<sep>` y `<cls>` con el prompt específico según la modalidad (text-to-code o code-to-code); el tokenizador no inserta automáticamente el prompt ni el token final.
- Si el contenido incluye un literal `<sep>`, es obligatorio pasar un `pooling_mask` bidimensional para seleccionar el span correcto.
- Es necesario comparar siempre vectores de consulta y candidato del mismo exit y de la misma revisión del modelo.
- La licencia bigcode-openrail-m impone restricciones específicas para uso comercial que deben revisarse antes de desplegar en producción.
- Requiere `trust_remote_code=True` para cargar el código personalizado, lo que implica revisar `modularStarEncoder.py` y `config.py` antes de habilitarlo.
- En Transformers 4.57.6, el pipeline por defecto `feature-extraction` intenta convertir la lista de vectores con `.tolist()`, lo que puede fallar; se recomienda usar `AutoModel` directamente o `pipe(..., return_tensors=True)`.
- Seleccionar un exit concreto sigue ejecutando los 36 bloques; para reducir cómputo hay que cargar uno de los checkpoints standalone.
- No se documentan idiomas soportados ni tipos de cuantización disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Modelo base: https://huggingface.co/modularStarEncoder/ModularStarEncoder
- Checkpoint de 4 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4
- Checkpoint de 9 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9
- Checkpoint de 18 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18
- Código del modelo: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned/blob/main/modularStarEncoder.py
- Configuración: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned/blob/main/config.py
- Artículo arXiv 2307.16885: https://arxiv.org/abs/2307.16885
- Artículo arXiv 2503.03008: https://arxiv.org/abs/2503.03008
- Dataset SynthCoNL-neardedup: https://huggingface.co/datasets/modularStarEncoder/SynthCoNL-neardedup
