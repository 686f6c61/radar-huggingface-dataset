# Hooshaai/svd-linear-attention-distilbert-sst2-adaptive-sparse-attn

## Resumen

Hooshaai/svd-linear-attention-distilbert-sst2-adaptive-sparse-attn es un checkpoint de clasificación de texto derivado de distilbert/distilbert-base-uncased, ajustado sobre el corpus SST-2 (análisis de sentimiento en inglés) y sometido a un pipeline experimental de compresión mediante descomposición en valores singulares (SVD) con el módulo denominado adaptive_sparse_attn. Lo publica el usuario Hooshaai dentro de un proyecto de investigación sobre eficiencia y compresión de modelos, y se distribuye bajo licencia MIT con la librería transformers.

El modelo resuelve una tarea acotada: clasificación binaria de sentimiento sobre frases en inglés. Su interés no reside en la capacidad lingüística, sino en servir como banco de pruebas reproducible para técnicas de factorización y atención dispersa adaptativa: la model card documenta el perfil de compresión, el error de reconstrucción y las métricas de evaluación obtenidas con una configuración concreta de hiperparámetros.

El dato más relevante es que, pese al nombre y a las técnicas aplicadas, el perfil de eficiencia reportado muestra una tasa de compresión de 1.0x (0,0 % de reducción de FLOPs) y 0 capas factorizadas, es decir, el checkpoint resultante conserva esencialmente el tamaño del modelo original. Las métricas de validación son Accuracy 89,91 % y F1 0,8984 sobre SST-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, con módulo experimental adaptive_sparse_attn |
| Parametros totales | 67.544.912 (según la model card); 66.955.010 en el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; la configuración de evaluación usa seq_len de 128 tokens |
| Tipos de cuantizacion | No disponible (la configuración de entrenamiento usa fp16; se mencionan técnicas de cuantización de 4 y 8 bits en el barrido, sin confirmar el formato final) |
| Idiomas soportados | No disponible (el modelo base es distilbert-base-uncased, orientado a inglés; SST-2 es un dataset en inglés) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de tamaño 0.0 GB en la información proporcionada; librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de distilbert/distilbert-base-uncased, un transformer encoder de 6 capas y 66.955.010 parámetros, destilado de BERT-base. Sobre esa base se aplica un pipeline de compresión basado en SVD con el módulo adaptive_sparse_attn, que en la configuración documentada incluye parámetros como rank 256, asvd_dynamic_rank activado, umbral de energía 0,95, umbral de error 0,2 y varias familias de métodos (ASVD, ADASVD, ADMM, ARMOR, ASTRO, COME, CoopQ, CUR, Delta-KV, entre otros) con sus respectivos hiperparámetros de rango, dispersión y error máximo.

El ajuste se realiza sobre SST-2 con finetune_steps de 200 en modo head,场 LoRA de rango 16 y alpha 32,0, optimizador AdamW con learning rate 5e-05 (y 0,0002 en el barrido), batch size 16, precisión fp16, seed 42 y max_steps 1 en el barrido de evaluación. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO; el entrenamiento es de ajuste supervisado sobre una tarea de clasificación. La innovación técnica declarada es la atención dispersa adaptativa combinada con factorización SVD, aunque el resultado reportado no muestra reducción efectiva de parámetros ni de FLOPs.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre frases cortas, evaluada en SST-2.
- Generación de etiquetas de clasificación con probabilidades asociadas (pipeline text-classification de transformers).
- Integración con text-embeddings-inference y endpoints compatibles, según los tags del repositorio.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- Capacidades multilingües: no disponibles; el modelo base está orientado a inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en inglés con Accuracy 89,91 % y F1 0,8984 en SST-2, adecuado para filtrado rápido de opiniones en pipelines de moderación o analítica.
- Monitorización de redes sociales: clasificación por lotes de menciones o tuits en inglés para detectar polaridad negativa y activar alertas, con un throughput reportado de 31.668,82 tokens/s en la configuración de evaluación.
- Enrutamiento de tickets de soporte: usar la etiqueta de sentimiento como señal auxiliar para priorizar quejas negativas antes de que un agente humano las revise.
- Banco de pruebas de compresión de modelos: el checkpoint sirve para reproducir y comparar técnicas SVD y de atención dispersa (ASVD, ADMM, ARMOR, ASTRO, etc.) frente al DistilBERT original, dado que la model card documenta la configuración completa del barrido.
- Evaluación de eficiencia en investigación: medir VRAM pico (473,16 MB) y throughput en distintas configuraciones de hardware para validar metodologías de factorización antes de aplicarlas a modelos mayores.
- Clasificación en entornos con recursos limitados: con 67,5 M de parámetros y 473 MB de VRAM pico, puede desplegarse en CPU o GPU de gama baja para tareas de sentimiento en tiempo casi real.
- Componente de un pipeline de destilación: usar las predicciones del modelo como etiquetas blandas para entrenar clasificadores más pequeños o para calibrar modelos de sentimiento en dominios específicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 89,91 % |
| F1 | 0,8984 |
| Precision | 0,8998 |
| Recall | 0,8995 |
| Validation loss | 0,2523 |
| Verification status | PASS |
| Fecha de evaluación | 2026-09-23 |
| VRAM pico | 473,16 MB |
| Throughput de inferencia | 31.668,82 tokens/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se proporcionan comparativas con el DistilBERT base sin comprimir en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: 473,16 MB de pico según la model card, en la configuración de evaluación con seq_len 128 y fp16.
- GPU recomendadas: no se especifican modelos concretos; por tamaño (67,5 M de parámetros) cabe holgadamente en cualquier GPU consumer, incluidas RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon y CPU.
- Cabe en consumer GPU: sí, con amplio margen; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference y endpoints compatibles según los tags; no se documenta compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput: 31.668,82 tokens/s reportados en la configuración de evaluación; no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-adaptive-sparse-attn | 67,5 M | 128 (config. evaluación) | 89,91 % | MIT | Hugging Face |
| distilbert/distilbert-base-uncased (base sin ajuste SST-2) | 66,96 M | 512 | No disponible en la información | Apache 2.0 | Hugging Face |
| DistilBERT ajustado en SST-2 (referencia típica de la literatura) | ~67 M | 512 | ~91 % (referencia habitual, no verificada en esta ficha) | Apache 2.0 | Hugging Face |

La comparativa se limita a estos datos porque la información proporcionada no incluye resultados de otros modelos. El checkpoint evaluado tiene un tamaño ligeramente superior al DistilBERT base (67.544.912 frente a 66.955.010 parámetros) y una tasa de compresión declarada de 1.0x, por lo que no ofrece ventajas de tamaño frente a la base.

## Limitaciones y advertencias

- El perfil de eficiencia reportado indica compresión 1.0x, 0,0 % de reducción de FLOPs y 0 capas factorizadas: el nombre del repositorio sugiere compresión, pero el checkpoint resultante no reduce parámetros ni cómputo respecto al modelo original.
- El número de parámetros del checkpoint (67.544.912) es mayor que el del modelo original (66.955.010), lo que sugiere que el módulo adaptive_sparse_attn añade parámetros en lugar de eliminarlos.
- Tarea muy acotada: solo clasificación binaria de sentimiento en inglés; no sirve para generación, razonamiento ni otras tareas sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de productos, jerga, sarcasmo, texto largo).
- El modelo base es uncased y orientado a inglés; el rendimiento en otros idiomas no está documentado.
- La información de cuantización y formato de pesos no está disponible; el repo aparece con tamaño 0.0 GB, lo que puede indicar que los pesos no están subidos o que la metadata no refleja el contenido real.
- El checkpoint tiene 2 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente.
- La configuración de evaluación usa max_steps 1 y finetune_steps 200, lo que sugiere un barrido experimental y no un entrenamiento completo; la reproducibilidad depende de los scripts del proyecto, no incluidos en el repositorio.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el modelo base DistilBERT tiene su propia licencia Apache 2.0 que debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-adaptive-sparse-attn
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/glue (configuración sst2)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
