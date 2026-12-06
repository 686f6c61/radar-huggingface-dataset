# haruaki-lab/ruri-v3-reranker-310m-for-multihop

## Resumen

Ruri-v3-reranker-310m-for-multihop es un modelo de reordenación (reranker) de tipo cross-encoder en japonés, desarrollado por haruaki-lab como un ajuste fino del modelo cl-nagoya/ruri-v3-reranker-310m. Resuelve un problema concreto: la reordenación de candidatos en pipelines de RAG multi-hop (recuperación en dos pasadas) sobre corpus en japonés, donde los rerankers genéricos pierden precisión al tener que identificar evidencias puente entre documentos. El modelo se ha entrenado específicamente para puntuar pares consulta-pasaje tanto en la primera búsqueda (Pass-1) como en las búsquedas adicionales (Pass-2).

Arquitectónicamente es un ModernBERT de 315 millones de parámetros con licencia Apache 2.0, pensado para clasificación de pares y con una ventana de entrada de 512 tokens. Su relevancia actual radica en que mejora la precisión top-1 de validación del modelo base del 0,677 al 0,754 (+7,7 puntos) y el MRR de 0,7531 a 0,8045, sin añadir coste de inferencia respecto al modelo original. Forma parte de un sistema de cuatro modelos ligeros que alcanzó 0,84385 en la tabla pública del reto (301 preguntas).

El modelo está pensado para integrarse en pipelines de recuperación aumentada en producción, especialmente cuando el corpus es japonés y las preguntas requieren razonamiento sobre múltiples documentos. No es un modelo generativo: solo produce una puntuación de relevancia por par consulta-pasaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT, cross-encoder (clasificación de secuencias) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrada) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors bf16 es convertible a GGUF/ONNX por herramientas externas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT que recibe un par formado por la consulta y un pasaje con el formato `título del artículo\ncuerpo del chunk`, con truncación a 512 tokens, y devuelve una puntuación de relevancia en la primera dimensión del logit. Mantiene exactamente la misma estructura y formato de entrada que el modelo base cl-nagoya/ruri-v3-reranker-310m, por lo que es sustituible sin cambios en el código de inferencia.

El ajuste fino se realizó sobre 49.876 grupos de entrenamiento (34.306 de primera búsqueda y 15.570 de segunda búsqueda), lo que suma 1.114.760 pares, con un conjunto de validación de 1.000 grupos sin solapamiento con el conjunto de evaluación. La función de pérdida combina Listwise InfoNCE (τ=1,0) con 0,5 × Pairwise MarginMSE, usando como objetivo una destilación suave mutua desde un ensemble de dos profesores (0,55 × z_ruri + 0,45 × z_bge, teacher_scale=2,0). Se aplicó un filtrado de falsos negativos que eliminó 174.393 pares del pool de negativos. Hiperparámetros: bfloat16, lr=2,0e-5, best_step=2.750 de 6.235, max_length=512.

## Capacidades

- Puntuación de relevancia consulta-pasaje en japonés mediante cross-encoder.
- Reordenación de candidatos en primera pasada (Pass-1) de recuperación híbrida (BM25 + dense).
- Reordenación de candidatos en pasadas adicionales (Pass-2) para preguntas multi-hop.
- Manejo de evidencia puente entre documentos, incluyendo comparaciones y vocabulario específico japonés.
- Integración con formatos de entrada que incluyen título de artículo y cuerpo del chunk.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generación de texto, tool calling, agentes ni multimodalidad.

## Casos de uso

- Reordenación en RAG sobre Wikipedia japonesa: el modelo puntúa los 100 candidatos recuperados por RRF híbrido y selecciona los más relevantes antes de pasarlos al generador, mejorando la precisión top-1 en 7,7 puntos respecto al base.
- Sistemas de pregunta-respuesta multi-hop en japonés: para preguntas que requieren combinar dos o más documentos, el modelo reordena también los candidatos de la segunda pasada de búsqueda, donde los rerankers genéricos suelen fallar.
- Atención al cliente sobre base documental japonesa: se puede usar como etapa de filtrado entre la recuperación y el LLM generador para reducir contexto irrelevante y alucinaciones.
- Búsqueda empresarial interna en japonés: reordenación de resultados de motores híbridos (BM25 + embeddings) con coste de inferencia nulo respecto al modelo base, lo que permite desplegarlo en GPUs modestas.
- Construcción de pipelines de evaluación de recuperación: sirve como componente de referencia para medir mejoras de reordenación en conjuntos de validación con grupos etiquetados.
- Investigación en destilación de rerankers: el modelo documenta una receta reproducible de destilación suave con ensemble de profesores y filtrado de falsos negativos, útil como base para experimentos en otros idiomas.

## Benchmarks y rendimiento

| Modelo | val_top1_acc | val_mrr | val_loss |
|---|---|---|---|
| Base cl-nagoya/ruri-v3-reranker-310m | 0,677 | 0,7531 | 12,236 |
| Fine-tuned Ruri (step 2.750) | 0,754 (+7,7 pt) | 0,8045 (+0,0515) | 1,930 |

Impacto en pipeline completo (301 preguntas, tabla pública): línea base 0,70930; RL intermedio 0,73256; configuración final con este reranker 0,84385. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en bfloat16 (315 M de parámetros); alrededor de 0,3 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta inferencia en T4 sin sobrecoste respecto al modelo base.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints de Hugging Face; conversión a ONNX o GGUF posible con herramientas externas.
- Latencia y throughput: no disponible de forma numérica; el autor indica que el incremento de tiempo de inferencia en T4 es de +0 segundos respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haruaki-lab/ruri-v3-reranker-310m-for-multihop | 315 M | 512 | Cross-encoder japonés multi-hop | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-reranker-310m (base) | 315 M | 512 | Cross-encoder japonés general | Apache 2.0 | Hugging Face |
| haruaki-lab/bge-reranker-v2-m3-for-multihop | no disponible | no disponible | Cross-encoder multilingüe multi-hop | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta japonés; su rendimiento en otros idiomas no está documentado.
- Es un modelo de puntuación, no generativo: no produce respuestas, solo relevancia.
- Ventana de entrada limitada a 512 tokens; pasajes más largos se truncan.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento usa Wikipedia, JaQuAD y JSQuAD, con los sesgos propios de esas fuentes.
- Riesgo de alucinación: no aplica directamente al no generar texto, pero una mala reordenación puede degradar la calidad del pipeline completo.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias CC BY-SA (3.0 y 4.0) que conviene revisar según el uso previsto.
- El modelo está especializado en el pipeline de cuatro modelos del autor; su comportamiento fuera de ese contexto (por ejemplo, con formatos de entrada distintos) no está validado.
- No se han publicado resultados en benchmarks estándar ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruaki-lab/ruri-v3-reranker-310m-for-multihop
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Reranker complementario: https://huggingface.co/haruaki-lab/bge-reranker-v2-m3-for-multihop
- Generador de consultas Pass-2: https://huggingface.co/haruaki-lab/qwen3.5-0.8b-rag-q2-generator
- Modelo de respuesta: https://huggingface.co/haruaki-lab/qwen3.5-0.8b-rag-answerer
- Dataset de corpus: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishoya/JEMHopQA
