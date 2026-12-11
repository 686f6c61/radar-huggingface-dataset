# eric-ml-nlp/Delveta-BGE-M3-v1

## Resumen

Delveta-BGE-M3-v1 es un modelo de recuperación densa (dense retrieval) obtenido mediante ajuste fino de BAAI/bge-m3, desarrollado por el autor eric-ml-nlp dentro del pipeline de recuperación del proyecto Delveta. No es un modelo generativo: es un codificador de frases que produce embeddings de 1024 dimensiones con pooling CLS y normalización L2, orientado a la búsqueda semántica de capacidades y consultas de corpus. Su función es mapear consultas y textos candidatos a un espacio vectorial común para recuperar el fragmento o la capacidad más relevante.

El modelo se construye sobre el encoder denso de BGE-M3 (XLM-RoBERTa-large) y se entrena con un único objetivo contrastivo unificado (query, positivo, negativos), con negativos in-batch activados por defecto y un muestreo por lotes que limita a una fila por capacidad y lote. El repositorio distribuye tres variantes autocontenidas: FP32 en safetensors como referencia maestra, FP16 derivada y una versión INT8 en ONNX para CPU. El repositorio ocupa 4,0 GB en total y el modelo base pesa 2,27 GB en FP32.

Su relevancia es acotada pero concreta: sirve como artefacto de inferencia de un pipeline de recuperación específico, con licencia MIT y soporte multilingüe heredado de BGE-M3. Al tener solo 3 descargas y 0 likes, es un modelo de nicho sin validación externa amplia; sus métricas publicadas se limitan a consistencia numérica de embeddings entre variantes, no a efectividad de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large, base de BGE-M3), dense-only |
| Parametros totales | no disponible (repo FP32 de 2,27 GB; coherente con ~568M de XLM-RoBERTa-large, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BGE-M3, no declarada en la ficha) |
| Tipos de cuantizacion | FP32 (safetensors), FP16 (safetensors), INT8 dinámica (ONNX) |
| Idiomas soportados | multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, FP16), ONNX (INT8) |
| Dimension del embedding | 1024 |
| Pooling | CLS + normalización L2 |
| Pipeline | feature-extraction |
| Modelo base | BAAI/bge-m3 (revision 5617a9f61b028005a4858fdac845db406aefb181) |
| Checkpoint de origen | checkpoint-2027 |

## Arquitectura y entrenamiento

La arquitectura es la del encoder denso de BGE-M3, es decir, un transformer XLM-RoBERTa-large que produce una representación de 1024 dimensiones. El ajuste fino es exclusivamente denso: no se entrena la cabeza dispersa (sparse) ni la multi-vector de BGE-M3, y no hay cabeza de clasificación. La salida se obtiene con pooling del token CLS seguido de normalización L2, de modo que la similitud coseno entre embeddings es directamente comparable.

El entrenamiento emplea un único objetivo contrastivo unificado con esquema de entrada query/positivo/negativos. Un positivo puede ser la descripción canónica de una capacidad o una consulta de corpus estándar, tratadas como la misma tarea para el embedder. Se activan negativos in-batch por defecto y se aplica un muestreo "capability-unique" que permite como máximo una fila de entrenamiento por capacidad y lote; el identificador de capacidad dorada se usa solo para ese muestreo y nunca entra en la pérdida. El campo de tarea es únicamente metadato. El repositorio enlaza los scripts de entrenamiento, el sampler y las pruebas en GitHub, fijados a la revisión ac873de para reproducibilidad. No se declaran en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para búsqueda semántica y recuperación de pasajes.
- Recuperación densa de capacidades: dado un texto de consulta, devuelve la capacidad o descripción canónica más próxima en el espacio vectorial.
- Similitud semántica entre frases (sentence-similarity) mediante coseno sobre embeddings normalizados.
- Extracción de características (feature-extraction) para pipelines de clasificación, clustering o deduplicación aguas abajo.
- Soporte multilingüe heredado del encoder XLM-RoBERTa-large de BGE-M3.
- Inferencia en CPU mediante la variante INT8 ONNX con ONNX Runtime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica interna sobre documentación técnica: indexar los fragmentos con el modelo y recuperar por similitud coseno los pasajes más próximos a la consulta del usuario, aprovechando el espacio de 1024 dimensiones.
- Enrutado de consultas a capacidades en un pipeline de agentes: el recuperador devuelve la capacidad canónica más cercana a la petición, que un componente posterior usa para seleccionar la herramienta adecuada; el modelo no clasifica, solo recupera.
- Deduplicación y agrupación de consultas: calcular embeddings de un histórico de preguntas y agrupar por similitud para detectar consultas equivalentes o redundantes.
- Motor de recomendación de contenidos: indexar artículos o recursos y recuperar los más afines al perfil o a la última consulta del usuario mediante vecinos más cercanos.
- Despliegue en entornos sin GPU: servir la variante INT8 ONNX en CPU con ONNX Runtime para un servicio de recuperación de baja concurrencia, con un fichero de 568,51 MB.
- Filtrado previo en pipelines RAG: usar el recuperador denso como primera etapa para reducir el corpus candidato antes de un reordenador más costoso.
- Evaluación de consistencia entre variantes: comparar embeddings FP32, FP16 e INT8 con las 12 consultas congeladas del autor para validar que una migración de formato no altera la semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de efectividad de recuperación (Recall@k, nDCG, MRR) en la información disponible. El autor solo documenta comprobaciones de consistencia numérica de embeddings sobre 12 consultas congeladas:

| Comparacion | Metrica | Resultado |
|---|---|---|
| FP16 vs FP32 | Similitud coseno | ~1,0 (mínimo 0,999999) |
| INT8 vs FP32 | Similitud coseno | mínimo 0,988 / media 0,991 |

Estas cifras son controles de consistencia de embeddings, no resultados de efectividad de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en FP32 (pesos de 2,27 GB más activaciones), alrededor de 1,5 GB en FP16 (pesos de 1,14 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100 o RTX 4090 para lotes grandes y alto throughput.
- Cabe en GPU de consumo: sí, en FP16 en tarjetas con 4 GB o más (GTX 1650, RTX 3050 y superiores); en FP32 conviene disponer de 6 GB o más.
- Despliegue en CPU: variante INT8 ONNX de 568,51 MB con ONNX Runtime y CPUExecutionProvider.
- Opciones de despliegue: transformers con AutoModel y AutoTokenizer indicando el subfolder FP32 o FP16; ONNX Runtime para INT8. No se documenta soporte específico de vLLM, TGI, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delveta-BGE-M3-v1 | no disponible (FP32 de 2,27 GB) | no disponible | 1024 | MIT | Hugging Face, 3 descargas |
| BAAI/bge-m3 | no disponible en esta ficha | no disponible en esta ficha | 1024 | MIT | Hugging Face, ampliamente usado |
| Otros recuperadores densos multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con su modelo base BAAI/bge-m3: Delveta-BGE-M3-v1 es un ajuste fino denso sobre él, por lo que hereda arquitectura, dimensión y multilingüismo, pero abandona las salidas dispersa y multi-vector del original. No se dispone de datos de efectividad comparada entre ambos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Solo genera embeddings densos; no incluye las cabezas dispersa ni multi-vector de BGE-M3, por lo que no puede replicar los modos híbridos del modelo base.
- No hay resultados publicados de efectividad de recuperación; las únicas métricas son de consistencia numérica entre variantes.
- El ajuste fino está orientado al dominio de capacidades del pipeline Delveta; su rendimiento fuera de ese dominio no está validado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de recuperaciones irrelevantes si la consulta queda fuera de la distribución de entrenamiento.
- La longitud de contexto no se declara en la ficha; debe consultarse en la documentación de BGE-M3 antes de indexar pasajes largos.
- El soporte multilingüe se declara de forma genérica, sin lista de idiomas ni evaluación por idioma.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base BAAI/bge-m3 y de los datos de ajuste.
- Modelo de nicho con 3 descargas y 0 likes: sin validación por parte de la comunidad.
- La variante INT8 pierde precisión frente a FP32 (coseno mínimo de 0,988); evaluar el impacto en la recuperación antes de usarla en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eric-ml-nlp/Delveta-BGE-M3-v1
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Paper de BGE-M3: https://arxiv.org/abs/2402.03216
- Repositorio Delveta: https://github.com/Eric-LLMs/Delveta
- Scripts de ajuste fino BGE-M3: https://github.com/Eric-LLMs/Delveta/tree/main/fine_tuning/bge_m3_finetune
- Entrada de entrenamiento: https://github.com/Eric-LLMs/Delveta/blob/ac873dedaa2f655595ee8129c7e51c1f1b629bec/fine_tuning/bge_m3_finetune/train_bge_m3_dual_target.py
- Sampler capability-unique: https://github.com/Eric-LLMs/Delveta/blob/ac873dedaa2f655595ee8129c7e51c1f1b629bec/fine_tuning/bge_m3_finetune/capability_unique_sampler.py
- Mixin del trainer: https://github.com/Eric-LLMs/Delveta/blob/ac873dedaa2f655595ee8129c7e51c1f1b629bec/fine_tuning/bge_m3_finetune/capability_unique_trainer.py
- Comprobación de alineación de filas: https://github.com/Eric-LLMs/Delveta/blob/ac873dedaa2f655595ee8129c7e51c1f1b629bec/fine_tuning/bge_m3_finetune/dual_target_alignment.py
- Pruebas del sampler: https://github.com/Eric-LLMs/Delveta/blob/ac873dedaa2f655595ee8129c7e51c1f1b629bec/fine_tuning/bge_m3_finetune/test_capability_unique_sampler.py
- Pruebas de la entrada de entrenamiento: https://github.com/Eric-LLMs/Delveta/blob/ac873dedaa2f655595ee8129c7e51c1f1b629bec/fine_tuning/bge_m3_finetune/test_dual_target_training_entry.py
- Registro del experimento: https://github.com/Eric-LLMs/Delveta/blob/ac873dedaa2f655595ee8129c7e51c1f1b629bec/docs/experiments/bge-m3-finetuning.md
