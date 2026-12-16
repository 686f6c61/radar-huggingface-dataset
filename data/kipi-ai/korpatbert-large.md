# KIPI-ai/KorPatBERT-large

## Resumen
KorPatBERT-large es un modelo publicado por KIPI-ai en Hugging Face. Por su nombre, se trata de un modelo basado en BERT orientado al coreano (prefijo "Kor") y de tipo "PatBERT" (modelo con conocimiento de patentes, por la nomenclatura habitual de este tipo de modelos), en su variante "large". El identificador del repositorio es KIPI-ai/KorPatBERT-large y la ficha se ha creado el 16 de diciembre de 2026.

La información disponible en Hugging Face es mínima: no se indican pipeline, licencia, idiomas ni descripción técnica. El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que sugiere un modelo recién publicado o con muy poca difusión.

A pesar de la escasez de metadatos, la ficha se redacta a partir de la información disponible, marcando explícitamente como "no disponible" todo dato que no consta en la fuente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), variante "large" según el nombre del modelo; no disponible en detalle |
| Parámetros totales | no disponible (por la nomenclatura "large", típicamente en el rango de 300M-350M en modelos BERT-large, pero no confirmado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el prefijo "Kor" sugiere coreano, no confirmado en la ficha) |
| Licencia | no disponible |
| Formato de pesos | no disponible (probablemente safetensors o PyTorch bin, no confirmado) |

## Arquitectura y entrenamiento
El nombre del modelo indica una arquitectura BERT, es decir, un transformer encoder bidireccional sin componente generativo. El sufijo "Pat" sugiere especialización en el dominio de patentes, y el prefijo "Kor" sugiere entrenamiento o ajuste sobre textos en coreano. La variante "large" indica un tamaño mayor dentro de la familia, pero no se proporcionan cifras concretas de capas, dimensión oculta ni cabezas de atención.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste (RLHF, DPO, fine-tuning supervisado) ni innovaciones técnicas específicas. Tampoco se indica si el modelo es solo preentrenado o si ha recibido fine-tuning para tareas concretas.

## Capacidades
- Procesamiento de lenguaje natural de tipo encoder: clasificación, extracción de información y representaciones de texto, coherente con una arquitectura BERT.
- Posible especialización en dominio de patentes (según el nombre "PatBERT"), no confirmada en la ficha.
- Posible soporte del idioma coreano (según el prefijo "Kor"), no confirmado.
- Generación de texto: no es una capacidad esperable en un modelo BERT encoder; no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Clasificación de documentos en coreano: si el modelo está efectivamente entrenado en coreano, podría usarse para clasificar textos por categoría mediante fine-tuning de la cabeza de clasificación sobre las representaciones del encoder.
- Búsqueda semántica en corpus de patentes: un modelo tipo PatBERT puede generar embeddings de fragmentos de patentes para recuperación por similitud semántica, aunque no se confirma el dominio exacto.
- Extracción de entidades en textos técnicos o legales: la arquitectura encoder permite fine-tuning para NER sobre documentos especializados.
- Reranking en pipelines de recuperación: los embeddings del modelo podrían usarse para reordenar resultados de un buscador en un dominio concreto.
- Análisis de similitud entre documentos: comparar representaciones vectoriales para detectar duplicados o documentos relacionados en un corpus.
- Clasificación de solicitudes o reclamaciones: en un escenario de atención al cliente en coreano, el modelo podría clasificar tickets por temática tras fine-tuning.
- Moderación o filtrado de contenido: con fine-tuning, un encoder BERT puede clasificar textos según políticas de contenido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con exactitud; para un BERT-large típico (~340M parámetros) en fp32 se requieren aproximadamente 1,3-1,5 GB, y en fp16 alrededor de 0,7-0,8 GB, pero estos valores son estimaciones basadas en la nomenclatura y no en datos confirmados.
- GPU recomendadas: no disponible. Un modelo de este tamaño cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño típico de un BERT-large, aunque no confirmado.
- Opciones de despliegue: no disponible. Para modelos BERT son habituales Transformers, ONNX Runtime, TorchScript o TensorRT, pero no consta en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KIPI-ai/KorPatBERT-large | no disponible | no disponible | no disponible | Hugging Face |
| klue/bert-base (coreano) | ~110M | 512 tokens (típico) | no disponible en esta ficha | Hugging Face |
| monologg/kobert | ~92M | 512 tokens (típico) | no disponible en esta ficha | Hugging Face |

La comparativa es orientativa: no se dispone de datos confirmados de KorPatBERT-large ni de los modelos alternativos en la información proporcionada, por lo que las cifras de los comparadores se basan en conocimiento general de la familia BERT y deben verificarse.

## Limitaciones y advertencias
- No se ha publicado información sobre sesgos del modelo.
- Riesgo de alucinación: no aplica de forma directa a un encoder, pero si se usa en tareas generativas mediante cabezas añadidas, el riesgo existe y no está evaluado.
- Limitaciones de contexto e idioma: no disponibles; el nombre sugiere coreano, pero no se confirma.
- Restricciones de licencia: la licencia no está indicada, por lo que no se puede asumir uso comercial sin verificar con el autor.
- El repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validación comunitaria.
- No hay model card técnica ni documentación de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Al no conocerse el formato de pesos ni el pipeline, la integración con frameworks estándar requiere inspección manual del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/KIPI-ai/KorPatBERT-large
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
