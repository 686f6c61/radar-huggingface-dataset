# Jeanievas/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado de mrm8488/electricidad-base-discriminator, un encoder de la familia ELECTRA preentrenado específicamente para español. Lo desarrolla el usuario Jeanievas y está pensado, por el nombre y la procedencia del modelo base, para tareas de clasificación de reseñas o contenidos cinematográficos, aunque la model card no documenta explícitamente el dataset ni las etiquetas utilizadas.

El modelo cuenta con 109.854.725 parámetros (aproximadamente 110 millones), un tamaño propio de un encoder base tipo BERT/ELECTRA, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU y GPU de consumo. El repositorio ocupa 0,4 GB en formato safetensors y es compatible con la librería transformers y con endpoints de inferencia.

Su relevancia es limitada y muy específica: se trata de un artefacto de fine-tuning con métricas de evaluación declaradas muy altas (accuracy de 0,9980 sobre el conjunto de validación), pero sin documentación sobre el corpus de entrenamiento, el esquema de etiquetas ni los idiomas cubiertos. Es útil como ejemplo de adaptación de ELECTRA español a una tarea concreta, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ELECTRA (discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base ELECTRA suele usar 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponible (el modelo base esta preentrenado en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mrm8488/electricidad-base-discriminator, un discriminador ELECTRA base entrenado para español. ELECTRA sustituye el enmascaramiento de tokens por detección de tokens reemplazados (replaced token detection), lo que permite un preentrenamiento más eficiente que BERT con el mismo presupuesto de cómputo. La cabeza de clasificación se añade sobre el encoder para la tarea de clasificación de secuencias.

El entrenamiento se realizó con el Trainer de transformers durante 3 épocas, con learning rate 5e-05, batch size de 64 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo técnicas de alineación como RLHF o DPO (poco habituales en modelos encoder de clasificación). Las versiones declaradas son Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto: asigna una etiqueta a una secuencia de entrada, orientada presumiblemente a reseñas o contenidos de cine (el nombre del modelo lo sugiere, aunque el esquema de clases no está documentado).
- Procesamiento de texto en español: hereda el preentrenamiento en castellano del modelo base Electricidad.
- Inferencia ligera: 110 millones de parámetros permiten ejecución rápida en CPU y en GPU de gama baja.
- Integración con transformers: pipeline text-classification y compatibilidad con endpoints de inferencia.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder discriminativo, no un modelo generativo.
- Capacidades multilingües: no confirmadas; el modelo base es monolingüe en español.

## Casos de uso

- Clasificación de reseñas cinematográficas: el modelo puede etiquetar críticas o comentarios de usuarios de plataformas de cine (por ejemplo, positiva/negativa o por géneros), dado su origen y nombre; requiere validar previamente el esquema de etiquetas real.
- Moderación de comentarios en foros de cine: filtrar o categorizar automáticamente comentarios de una comunidad, aprovechando la baja latencia de un encoder de 110M de parámetros.
- Etiquetado de catálogos editoriales: clasificar sinopsis o fichas de películas en categorías predefinidas dentro de un CMS.
- Análisis de sentimiento en encuestas: procesar respuestas abiertas de usuarios sobre estrenos o plataformas de streaming.
- Clasificación por lotes en pipelines de datos: integrar el modelo en un job de preprocesamiento que etiquete grandes volúmenes de texto en español con coste de cómputo bajo.
- Prototipado rápido de clasificadores en español: servir como punto de partida o baseline para fine-tunings adicionales sobre ELECTRA español en dominios similares.
- Filtrado previo en sistemas de recomendación: clasificar contenido textual asociado a películas para alimentar un motor de recomendación con señales adicionales.

## Benchmarks y rendimiento

La model card declara resultados sobre el conjunto de evaluación, pero el model-index no contiene entradas de benchmarks estándar (MMLU, GLUE, etc.). Los datos disponibles son los del entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de evaluacion (epoca 3) | 0,0119 |
| Accuracy de evaluacion (epoca 3) | 0,9980 |
| Loss de evaluacion (epoca 2) | 0,0248 |
| Accuracy de evaluacion (epoca 2) | 0,9946 |
| Loss de evaluacion (epoca 1) | 0,0702 |
| Accuracy de evaluacion (epoca 1) | 0,9823 |

No se han publicado resultados de benchmarks estandar en la informacion disponible. La accuracy de 0,9980 debe interpretarse con cautela: no se documenta el tamaño ni la composición del conjunto de evaluación, por lo que puede reflejar un dataset pequeño, poco variado o con posible fuga de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,45 GB de pesos más overhead de activaciones; en fp16, unos 0,22 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100). El modelo no aprovecha GPUs de gama alta por su tamaño reducido.
- CPU: viable para inferencia en producción con throughput moderado; un encoder de 110M procesa secuencias cortas en decenas de milisegundos por lote en CPU moderna.
- Opciones de despliegue: transformers (pipeline text-classification), endpoints de Hugging Face, ONNX Runtime, TorchScript y despliegue con FastAPI o similar. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos generativos, no a encoders de clasificación).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeanievas/clasificador-muchocine | 109,9M | no disponible | Clasificacion de texto (espanol) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110M | 512 (tipico en ELECTRA base) | Encoder preentrenado en espanol | no disponible en la informacion | Hugging Face |
| bert-base-spanish-wwm-cased (dccuchile) | ~110M | 512 | Encoder preentrenado en espanol | no disponible en la informacion | Hugging Face |
| roberta-base-bne (Plan TL) | ~125M | 512 | Encoder preentrenado en espanol | no disponible en la informacion | Hugging Face |

La comparación es estructural: el modelo es un fine-tuning de un encoder español de ~110M, por lo que su rendimiento en tareas específicas depende enteramente del dataset de ajuste, no documentado. Frente a los encoders preentrenados de la tabla, ofrece una tarea concreta ya ajustada, pero sin garantías de generalización.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el corpus, el esquema de etiquetas y el dominio exacto, lo que impide evaluar su validez fuera del caso previsto.
- Métricas potencialmente engañosas: la accuracy de 0,9980 sobre un conjunto de evaluación no descrito puede deberse a un dataset pequeño, desbalanceado o con fuga de datos.
- Sesgos: al heredar el preentrenamiento de Electricidad y un fine-tuning no auditado, puede reproducir sesgos presentes en los datos de origen; no hay análisis de sesgo disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Limitaciones de contexto e idioma: no se confirma la longitud máxima de entrada ni el soporte multilingüe; el modelo base es monolingüe en español.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de integrarlo en producción.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, sin documentación adicional ni issues; trátese como un artefacto experimental.
- Modelo discriminativo: no sirve para generación, diálogo, agentes ni tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeanievas/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Documentación de transformers (pipeline text-classification): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
