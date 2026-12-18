# modularStarEncoder/ModularStarEncoder-finetuned-4

## Resumen

ModularStarEncoder-finetuned-4 es un export intermedio del modelo de recuperación MoSE (ModularStarEncoder), desarrollado por el equipo modularStarEncoder en el marco del proyecto descrito en el paper "MoSE: Hierarchical Self-Distillation Enhances Early Layer Embeddings" (arXiv:2503.03008). Se trata de un encoder de tipo transformer bidireccional con Grouped Query Attention (GQA) que conserva únicamente los primeros 4 bloques de un checkpoint de 36 capas, junto con la cabeza de proyección 0, y omite la LayerNorm final del backbone para reproducir el estado intermedio correspondiente.

El modelo está orientado a feature-extraction y recuperación de código y texto: genera un vector normalizado de 1024 dimensiones por entrada, con una ventana de contexto de 2.048 tokens y pesos almacenados en BF16 (163.663.873 parámetros, 0,7 GB de repositorio). Su relevancia radica en que demuestra que las capas tempranas de un encoder entrenado con destilación jerárquica pueden producir embeddings de recuperación útiles con una fracción del coste computacional del modelo completo.

La versión -4 corrige la atención bidireccional en lotes con padding, la serialización de la configuración y el manejo de salidas respecto a exports anteriores. Se publica bajo licencia BigCode OpenRAIL-M v1 y requiere `trust_remote_code=True` por incluir código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con Grouped Query Attention (GQA) |
| Parametros totales | 163.663.873 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m (BigCode OpenRAIL-M v1) |
| Formato de pesos | safetensors |
| Bloques transformer | 4 |
| Ancho oculto | 1.024 |
| Ancho intermedio | 12.288 |
| Cabezas query / key-value | 16 / 4 |
| RoPE theta | 999999.4420358813 |
| Dimension de salida | 1.024 (vector normalizado) |
| Dtype almacenado | BF16 |

## Arquitectura y entrenamiento

El modelo es un export parcial de un checkpoint de recuperación de 36 capas: conserva los 4 primeros bloques transformer y la cabeza de proyección 0, y elimina la LayerNorm final del backbone para alinear el estado intermedio. La atención es bidireccional con GQA (16 cabezas query y 4 key-value), con RoPE theta de 999999.4420358813. La proyección se aplica antes del mean pooling sobre el tramo que va desde el último `<sep>` válido hasta `<cls>`, inclusive; la escala original divide cada vector por max(1, su norma L2) y la similitud se calcula con coseno. El modelo devuelve un tensor de dimensión batch × 1024.

El fine-tuning se realizó con un tamaño de lote de 2.048 muestras contrastivas durante 20.000 pasos. Preentrenamiento y fine-tuning se ejecutaron en 512 GPU NVIDIA Ampere de 64 GB en el supercomputador Leonardo, con un coste de 450.000 horas GPU. El dataset citado es `modularStarEncoder/SynthCoNL-neardedup`. El paper asociado (arXiv:2503.03008) describe el entrenamiento con destilación jerárquica y los benchmarks históricos; las métricas de recuperación no se han vuelto a medir para esta revisión. La versión -4 corrige la atención bidireccional en lotes con padding, la serialización de configuración y el manejo de salidas; al cambiar de versión deben recalcularse tanto los vectores de consulta como los del corpus.

## Capacidades

- Generación de embeddings de recuperación para código y texto (feature-extraction), con salida de 1.024 dimensiones normalizada.
- Recuperación código-a-código y texto-a-código mediante similitud coseno.
- Soporte de instrucciones específicas: para consultas de texto se usa la instrucción `Represent this code description for retrieving supporting snippets of code:` antes del segundo separador; para código, el nombre del lenguaje en minúsculas.
- Atención bidireccional con máscara de atención del tokenizador para procesar lotes con padding.
- Soporte de `pooling_mask` 2-D para seleccionar explícitamente el tramo de pooling cuando la entrada contiene separadores literales o se usan `inputs_embeds`.
- Extracción de estados ocultos crudos mediante `output_hidden_states=True`.
- Inspección de pesos de atención con `attn_implementation="eager"` y `output_attentions=True`.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Búsqueda semántica de código en repositorios: indexar funciones y fragmentos con el modelo usando el nombre del lenguaje en minúsculas y recuperar los más similares a una consulta en lenguaje natural mediante similitud coseno, aprovechando la ventana de 2.048 tokens.
- Autocompletado de código basado en recuperación (RAG): dada una descripción de tarea, recuperar snippets relevantes del corpus para alimentar a un modelo generador, con la instrucción específica de texto-a-código.
- Detección de duplicados y clones de código: comparar embeddings de funciones para identificar fragmentos casi idénticos en pipelines de revisión de código.
- Enrutamiento de consultas a documentación técnica: mapear preguntas de usuarios a entradas de documentación o ejemplos de API mediante recuperación vectorial.
- Construcción de índices vectoriales ligeros: al conservar solo 4 bloques y 163 millones de parámetros, el coste de inferencia es reducido frente al checkpoint completo de 36 capas, lo que facilita el despliegue en entornos con recursos limitados.
- Evaluación de investigación sobre capas tempranas: servir como referencia reproducible para estudiar la calidad de embeddings de recuperación en capas intermedias, dado que el export preserva los pesos de entrenamiento del modelo completo.
- Clasificación y clustering de fragmentos de código: usar los vectores de 1.024 dimensiones como características para agrupar o etiquetar código en tareas de análisis estático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas de recuperación no se han vuelto a medir para esta revisión y remite al paper arXiv:2503.03008 para los benchmarks históricos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,33 GB en BF16 para los 163,7 millones de parámetros, más el overhead de activaciones y del tokenizador; el repositorio completo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con soporte BF16 o FP16.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `attn_implementation="sdpa"` (referencia: PyTorch 2.6.0 y Transformers 4.57.6); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModularStarEncoder-finetuned-4 | 163,7 M | 2.048 | 1.024 | BigCode OpenRAIL-M v1 | Hugging Face |
| ModularStarEncoder-finetuned (checkpoint completo) | no disponible (36 capas) | no disponible | no disponible | BigCode OpenRAIL-M v1 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de otros modelos comparables de recuperacion de codigo, por lo que la comparativa se limita al checkpoint completo del que deriva este export.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo entrenado sobre un dataset sintetico (`SynthCoNL-neardedup`) y orientado a codigo, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: no aplica directamente a una tarea de extraccion de características, pero los embeddings pueden producir recuperaciones irrelevantes si la consulta no sigue el formato de instruccion esperado.
- Limitacion de contexto: la entrada completa debe limitarse a 2.048 tokens; el contenido debe truncarse antes de anadir `<cls>` y conservar los delimitadores del prompt.
- Un separador ausente es un error; si el codigo contiene un separador literal o se usan `inputs_embeds`, es obligatorio pasar un `pooling_mask` 2-D que seleccione el tramo correcto.
- Restricciones de licencia: se aplica la BigCode OpenRAIL-M v1, que incluye restricciones de uso; debe revisarse el archivo LICENSE.md antes de un uso comercial.
- Caveat de produccion: requiere `trust_remote_code=True`; conviene revisar el codigo del modelo antes de habilitarlo y fijar una revision concreta del repositorio en ambas cargas (modelo y tokenizador).
- Al cambiar de version deben recalcularse tanto los vectores de consulta como los del corpus; los exports anteriores aplicaban una normalizacion final y reutilizaban la primera cabeza.
- Idiomas soportados: no disponibles; el comportamiento multilingue no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4
- Checkpoint base: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Checkpoint fuente (revision): https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned/tree/4e674c0e12f3bd56b71d639e5b02a1e314a9380c
- Dataset: modularStarEncoder/SynthCoNL-neardedup
- Paper MoSE: https://arxiv.org/abs/2503.03008
- Paper Leonardo: https://arxiv.org/abs/2307.16885
- Licencia: LICENSE.md en el repositorio de Hugging Face
