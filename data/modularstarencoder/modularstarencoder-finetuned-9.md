# modularStarEncoder/ModularStarEncoder-finetuned-9

## Resumen

ModularStarEncoder-finetuned-9 es una exportación intermedia del modelo de recuperación ModularStarEncoder, desarrollado en el marco del proyecto MoSE (Hierarchical Self-Distillation Enhances Early Layer Embeddings). Se trata de un encoder transformer bidireccional de 302,7 millones de parámetros que conserva únicamente los primeros 9 bloques de un backbone de 36 capas, junto con la cabeza de proyección 1, y que produce embeddings normalizados de 1024 dimensiones para tareas de recuperación (retrieval) de código y texto.

El modelo resuelve el problema de generar representaciones densas de alta calidad en capas tempranas del transformer, algo relevante para reducir coste computacional en pipelines de búsqueda semántica y RAG sobre repositorios de código. Su contexto está limitado a 2048 tokens y se distribuye en formato safetensors con código personalizado (`trust_remote_code`), bajo licencia BigCode OpenRAIL-M.

La relevancia actual radica en que permite evaluar y desplegar un encoder de recuperación de tamaño medio (302,7 M de parámetros, 1,2 GB en BF16) sin necesidad de cargar el modelo completo de 36 capas, manteniendo los pesos de entrenamiento del checkpoint original de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional con GQA (9 bloques) y cabeza de proyección |
| Parametros totales | 302.700.033 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m (BigCode OpenRAIL-M v1) |
| Formato de pesos | safetensors |

Especificaciones adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Bloques transformer | 9 |
| Ancho oculto | 1.024 |
| Ancho intermedio | 12.288 |
| Cabezas query / key-value | 16 / 4 |
| Atención | GQA bidireccional |
| RoPE theta | 999999.4420358813 |
| Dtype almacenado | BF16 |
| Dimensión de salida | 1.024 (batch × 1024) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional con atención de tipo GQA (16 cabezas query y 4 cabezas key-value), posición codificada mediante RoPE con theta 999999.4420358813 y ancho intermedio de 12.288. Esta exportación conserva los primeros 9 bloques del backbone de 36 capas del checkpoint de recuperación y la cabeza de proyección 1, y omite la LayerNorm final del backbone para coincidir con el estado intermedio correspondiente. La proyección se aplica antes de un mean pooling que abarca desde el último separador `<sep>` válido hasta `<cls>`, inclusive, y cada vector se escala dividiéndolo por max(1, su norma L2).

El fine-tuning se realizó sobre el dataset modularStarEncoder/SynthCoNL-neardedup con un tamaño de batch de 2048 muestras contrastivas durante 20.000 pasos de entrenamiento. El preentrenamiento y el fine-tuning se llevaron a cabo en 512 GPU NVIDIA Ampere de 64 GB en el supercomputador Leonardo, con un coste aproximado de 450.000 horas GPU. El modelo base es modularStarEncoder/ModularStarEncoder-finetuned. Esta revisión corrige la atención bidireccional en lotes con padding, la serialización de configuración y el manejo de salidas; recomienda recalcular los vectores de consulta y de corpus al cambiar de versión.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para recuperación de código y texto (pipeline `feature-extraction`).
- Recuperación de fragmentos de código a partir de descripciones en lenguaje natural, mediante la instrucción `Represent this code description for retrieving supporting snippets of code:` antes del segundo separador.
- Recuperación de código a partir de código, usando el nombre del lenguaje en minúsculas como instrucción.
- Atención bidireccional con GQA y soporte de `attn_implementation="sdpa"` (y `"eager"` para inspeccionar pesos de atención).
- Soporte de máscaras de atención para lotes con padding y de `pooling_mask` 2D para seleccionar explícitamente el span cuando el input contiene un separador literal.
- Salida de `raw_hidden_states` mediante `output_hidden_states=True`.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Búsqueda semántica sobre repositorios de código: indexar funciones y fragmentos como vectores de 1024 dimensiones y recuperar los más similares por similitud coseno ante consultas en lenguaje natural, usando el prompt de descripción de código.
- RAG para asistentes de programación: servir como retriever en pipelines que alimentan a un LLM generador con fragmentos relevantes del codebase, limitando cada entrada a 2048 tokens.
- Deduplicación y clustering de código: generar embeddings de funciones o ficheros y agrupar por similitud coseno para detectar duplicados o familias de implementaciones.
- Enrutamiento de consultas a documentación: mapear preguntas de usuarios a fragmentos de documentación técnica mediante recuperación densa.
- Evaluación de embeddings de capas tempranas: usar esta exportación de 9 bloques como referencia para estudiar la calidad de representaciones intermedias frente al modelo completo de 36 capas en tareas de recuperación.
- Filtrado de candidatos en pipelines de revisión de código: recuperar fragmentos similares a un cambio propuesto para localizar código relacionado antes de una revisión manual.
- Búsqueda interna en bases de conocimiento técnicas: indexar descripciones y snippets con el mismo encoder y consultar por similitud coseno en un servicio de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas de recuperación no se han vuelto a medir para esta revisión; el paper de MoSE (arXiv:2503.03008) describe el entrenamiento y benchmarks históricos del modelo, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en BF16 para los pesos (tamaño del repo), más overhead de activaciones; el uso real depende del tamaño de lote y de la longitud de entrada (hasta 2048 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para inferencia en BF16; para lotes grandes, GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con suficiente VRAM para el lote elegido.
- Opciones de despliegue: la model card documenta el uso con `transformers` (PyTorch 2.6.0 y Transformers 4.57.6 como referencia) y `trust_remote_code=True`, con `attn_implementation="sdpa"` o `"eager"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas. Como referencia estructural, el propio modelo base modularStarEncoder/ModularStarEncoder-finetuned (36 bloques) es la alternativa directa dentro de la misma familia, con mayor coste computacional y representaciones de capas finales en lugar de intermedias.

| Modelo | Parametros | Contexto | Bloques | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModularStarEncoder-finetuned-9 | 302.700.033 | 2.048 | 9 | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned (base) | no disponible | no disponible | 36 | bigcode-openrail-m | Hugging Face |
| Otras alternativas de retrieval de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto máximo de 2048 tokens: las entradas más largas deben truncarse antes de añadir `<cls>`, conservando los delimitadores del prompt.
- Requiere `trust_remote_code=True` y código personalizado; la model card recomienda revisar el código del modelo antes de habilitarlo y fijar una revisión concreta del repositorio en el Hub.
- Un separador ausente es un error; si el código contiene un separador literal o se usan `inputs_embeds`, debe pasarse una `pooling_mask` 2D que seleccione explícitamente el span.
- Al cambiar de versión deben recalcularse tanto los vectores de consulta como los del corpus, ya que las revisiones anteriores aplicaban una normalización final y reutilizaban la primera cabeza.
- Las métricas de recuperación no se han vuelto a medir para esta revisión, por lo que no hay garantía cuantitativa de rendimiento publicada para estos pesos.
- Licencia BigCode OpenRAIL-M v1 con restricciones de uso; es necesario revisar el acuerdo antes de un uso comercial.
- Idiomas soportados no disponibles; el entrenamiento se centra en recuperación de código y descripciones, por lo que el rendimiento multilingüe no está documentado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un encoder de recuperación, no genera texto, pero los embeddings pueden heredar sesgos del dataset SynthCoNL-neardedup.
- El modelo no es un generador: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9
- Modelo base: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Checkpoint fuente: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned/tree/4e674c0e12f3bd56b71d639e5b02a1e314a9380c
- Dataset: modularStarEncoder/SynthCoNL-neardedup
- Paper MoSE: https://arxiv.org/abs/2503.03008
- Paper del supercomputador Leonardo: https://arxiv.org/abs/2307.16885
- Licencia: LICENSE.md en el repositorio del modelo
