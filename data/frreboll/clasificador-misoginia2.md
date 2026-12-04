# frreboll/clasificador-misoginia2

## Resumen

clasificador-misoginia2 es un modelo de clasificación de texto en español obtenido mediante fine-tuning supervisado de bgonzalezbustamante/bert-spanish-toxicity, un BERT orientado a la detección de toxicidad en castellano. Lo publica el usuario frreboll en Hugging Face bajo licencia MIT y su propósito declarado es la clasificación de contenido misógino. El repositorio tiene un tamaño de 0,4 GB y acumula 19 descargas desde su publicación.

Técnicamente es un transformer encoder de tipo BERT con 109.852.418 parámetros totales, pesos en safetensors y pipeline text-classification. El entrenamiento se realizó con el Trainer de Hugging Face durante 3 épocas, learning rate 5e-05, batch size 8 y optimizador AdamW fused, sobre un dataset que el autor no documenta ("unknown dataset" en la model card).

Su relevancia es limitada y experimental: la model card es un artefacto autogenerado sin descripción de datos, usos previstos ni limitaciones, y el conjunto de evaluación reporta accuracy 1.0, un resultado que en un problema de clasificación binaria de toxicidad sugiere sobreajuste o un conjunto de validación trivial. Debe tratarse como un prototipo, no como un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (fine-tune de bgonzalezbustamante/bert-spanish-toxicity) |
| Parametros totales | 109.852.418 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no declarada en la model card; el modelo base es BERT, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización dinámica estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible en la model card; por el modelo base, español |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | no disponibles (la model card no especifica el mapeo id2label) |
| Descargas / likes | 19 / 0 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (no LoRA ni adaptadores) de un BERT en español especializado en toxicidad. La arquitectura subyacente es un transformer encoder bidireccional con 109,8 millones de parámetros, coherente con un BERT-base multilingüe o español. La cabeza de clasificación se reentrena para la tarea de misoginia, aunque la model card no especifica si es binaria o multiclase ni el mapeo de etiquetas.

El entrenamiento se ejecutó con el Trainer de Hugging Face: 3 épocas, learning rate lineal de 5e-05, batch size de 8 en entrenamiento y evaluación, semilla 42 y AdamW fused. El registro muestra 16 pasos por época (48 pasos totales), lo que implica un dataset de entrenamiento de aproximadamente 128 ejemplos con batch 8, un volumen muy reducido. La pérdida de validación cae de 0,0183 a 0,0010 y la accuracy pasa de 0,9767 a 1,0 en la segunda época. No se documenta composición del dataset, procedencia de las anotaciones, ni si hubo aumentación de datos. Las versiones declaradas (Transformers 5.24.1, PyTorch 2.14.1+cpu) no se corresponden con versiones publicadas reales en el momento de la ficha, lo que refuerza la naturaleza experimental del artefacto.

## Capacidades

- Clasificación de texto en español orientada a detectar contenido misógino o tóxico, heredando el dominio del modelo base bert-spanish-toxicity.
- Inferencia de etiqueta única por secuencia (pipeline text-classification); no genera texto.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (tags text-embeddings-inference y endpoints_compatible).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder de clasificación, no un modelo generativo.
- Capacidades multilingües no documentadas; el modelo base está orientado al español.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación de comentarios en foros y redes: el modelo puede puntuar cada mensaje como misógino o no misógino y encolar los positivos para revisión humana, aprovechando que la inferencia de un BERT-base es de milisegundos en GPU.
- Filtrado previo en pipelines de contenido generado por usuarios: actuar como primera capa de un sistema de moderación antes de modelos más caros, con umbral de confianza configurable.
- Investigación en lingüística de género: clasificar corpus de redes sociales para cuantificar la prevalencia de discurso misógino en un periodo o comunidad, siempre con validación manual de una muestra.
- Etiquetado asistido de datasets: preanotar grandes volúmenes de texto en español para que anotadores humanos corrijan, reduciendo el coste de construcción de corpus de toxicidad.
- Monitorización de comunidades online: integrar el clasificador en un dashboard que agregue tasas de misoginia por canal o hilo y dispare alertas cuando superen un umbral.
- Evaluación de sistemas de diálogo: comprobar si las respuestas de un chatbot contienen sesgos misóginos antes de desplegarlo, usando el modelo como filtro de calidad en el pipeline de evaluación.
- Prototipado rápido en investigación: dado su tamaño (0,4 GB) y licencia MIT, sirve para experimentar con clasificación de toxicidad en español en una sola GPU consumer sin coste de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no descrito):

| Metrica | Valor |
|---|---|
| Loss (validacion, epoca 3) | 0,0010 |
| Accuracy (validacion, epoca 3) | 1,0 |
| Loss (validacion, epoca 1) | 0,0183 |
| Accuracy (validacion, epoca 1) | 0,9767 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GLUE, etc.) en la información disponible. El model-index del repositorio está vacío. Los valores de accuracy 1.0 deben interpretarse con cautela: sin descripción del conjunto de evaluación ni de su tamaño, no son comparables con métricas publicadas de otros clasificadores.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; con batch pequeño cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16 o bf16: alrededor de 0,22 GB de pesos, ejecutable en GPUs integradas o incluso CPU con latencia aceptable para volúmenes moderados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, RTX 4060) es suficiente; A100 o H100 solo tienen sentido para servir grandes volúmenes en paralelo.
- Cabe en GPU consumer y en CPU: sí, en todas las gamas actuales.
- Despliegue: transformers con pipeline text-classification, Text Embeddings Inference (tag declarado), endpoints de Hugging Face; también puede exportarse a ONNX para inferencia optimizada.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de pocos milisegundos por secuencia en GPU, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-misoginia2 (frreboll) | 109,8 M | no disponible | Clasificacion de misoginia en espanol | MIT | Hugging Face, 19 descargas |
| bgonzalezbustamante/bert-spanish-toxicity (modelo base) | BERT-base (~110 M) | BERT estandar | Deteccion de toxicidad en espanol | no disponible en esta ficha | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Representaciones generales en espanol, base para fine-tunes | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Modelos de toxicidad multilingues tipo XLM-R fine-tuneados | ~278 M | 512 tokens | Toxicidad multilingue | variable | Hugging Face |

La comparación de rendimiento con alternativas no es posible: no hay métricas publicadas comparables del clasificador ni del modelo base en la información disponible. La ventaja principal de este modelo frente a alternativas es la licencia MIT explícita; su desventaja es la ausencia de documentación y de un conjunto de evaluación creíble.

## Limitaciones y advertencias

- Accuracy de validación 1.0 con pérdida 0,0010: indicio fuerte de sobreajuste o de un conjunto de validación trivial; no debe tomarse como estimación realista de rendimiento en producción.
- Dataset de entrenamiento no documentado ("unknown dataset") y de tamaño aparentemente muy reducido (~128 ejemplos según los pasos registrados): riesgo alto de sesgos de anotación y de baja generalización.
- No se especifica el mapeo de etiquetas ni si la clasificación es binaria o multiclase, lo que dificulta la integración correcta del pipeline.
- Riesgo de falsos positivos y negativos en contextos irónicos, citas, discurso académico o recuperación de discurso ajeno; un clasificador de toxicidad fine-tuneado con pocos datos suele fallar en estos casos.
- Sesgos conocidos: no documentados por el autor; los clasificadores de toxicidad en español tienden a sobrerreaccionar ante variedades dialectales y lenguaje coloquial.
- Limitación de contexto: al ser BERT, la ventana típica es de 512 tokens; textos más largos requieren truncado o segmentación, con pérdida de información.
- Idiomas: no se declaran; probablemente solo español, sin garantías para otras lenguas.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo base puede tener condiciones adicionales que conviene revisar antes de un despliegue comercial.
- No apto para decisiones automatizadas de moderación sin revisión humana: el estado del arte en detección de toxicidad exige supervisión por el riesgo de censura indebida.
- Versiones de framework declaradas (Transformers 5.24.1, PyTorch 2.14.1) no verificables, lo que puede complicar la reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frreboll/clasificador-misoginia2
- Modelo base: https://huggingface.co/bgonzalezbustamante/bert-spanish-toxicity
- BETO (referencia de BERT en español): https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Documentación de pipelines de clasificación de texto: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
