# mai-data-ai/complaint-distilbert

## Resumen

`mai-data-ai/complaint-distilbert` es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) de `distilbert-base-uncased` sobre el dataset público Kaggle Consumer Complaints Dataset for NLP. Su tarea es enrutar una reclamación escrita por un cliente a una de cinco categorías de producto financiero: `credit_card`, `credit_reporting`, `debt_collection`, `mortgages_and_loans` y `retail_banking`. Lo publica el usuario `mai-data-ai` con licencia Apache 2.0 y solo soporta inglés.

El modelo es relevante por su relación coste/rendimiento: con 66,9 millones de parámetros y un repositorio de 0,3 GB, supera a baselines recurrentes entrenados desde cero (SimpleRNN, LSTM y GRU de unos 3,9 millones de parámetros) en el mismo split, alcanzando un macro F1 de 0,8491 frente al 0,8184 del mejor baseline. Es un caso típico de destilación aplicada a una tarea de enrutamiento operativo, donde la latencia y el coste de inferencia importan más que la profundidad del razonamiento.

Arquitectura transformer encoder de DistilBERT, contexto de 512 tokens (el entrenamiento usó 256), cuantización estándar de la familia BERT y formato safetensors. No es un modelo generativo: no razona, no sigue instrucciones libres ni soporta tool calling. Es un clasificador puro de cinco clases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parámetros totales | 66.957.317 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con max_length 256) |
| Tipos de cuantización | no disponible en la model card; compatible con cuantización dinámica de PyTorch e int8 en text-embeddings-inference |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas y 66,9 millones de parámetros, destilado de BERT-base (12 capas, 110 millones). Sobre esa base se añadió una cabeza de clasificación lineal de 5 salidas. El preentrenamiento original de DistilBERT usó destilación de conocimiento con aproximadamente 3.000 millones de tokens (Wikipedia y BookCorpus), aunque la model card no detalla el corpus de preentrenamiento.

El ajuste fino se realizó sobre 124.300 reclamaciones tras eliminar narrativas vacías, duplicados exactos y textos con etiquetas conflictivas, partiendo de 162.421 filas. Split estratificado 80/10/10 con semilla 42: 99.440 de entrenamiento, 12.430 de validación y 12.430 de test. Se aplicó entropía cruzada ponderada por clase para compensar el desequilibrio (`credit_reporting` supone cerca del 45 % de los datos). Hiperparámetros: learning rate 2e-5, weight decay 0,01, warmup de 900 pasos, batch size 32, 3 épocas, fp16 y longitud máxima 256. El checkpoint se seleccionó por macro F1 de validación. No se menciona RLHF, DPO ni decodificación especulativa, algo esperable en un clasificador.

## Capacidades

- Clasificación de texto en 5 categorías de producto financiero: `credit_card`, `credit_reporting`, `debt_collection`, `mortgages_and_loans`, `retail_banking`.
- Salida de puntuaciones por clase mediante `top_k=None` en el pipeline de transformers.
- Procesamiento de narrativas de reclamación de hasta 256 tokens efectivos (truncado del pipeline).
- Inferencia rápida y de bajo coste apta para despliegue en CPU.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: solo inglés.
- No tiene visión, audio ni modo thinking.

## Casos de uso

- Enrutamiento automático de reclamaciones en un CRM bancario: el modelo recibe el texto limpio de la reclamación y devuelve la categoría de producto para asignarla al equipo correspondiente. Adecuado por su bajo coste por petición y su macro F1 de 0,8491.
- Triaje de tickets en un centro de atención al cliente: clasificación previa antes de la lectura humana, reduciendo el tiempo de primera asignación. El propio autor advierte que debe usarse como asistencia, no como decisión automática sin revisión.
- Preetiquetado para anotación humana: el clasificador propone la categoría y los anotadores la corrigen, acelerando la construcción de datasets etiquetados en dominios financieros.
- Monitorización de colas de soporte: agregación diaria de reclamaciones por categoría para detectar picos en `debt_collection` o `credit_reporting` y dimensionar equipos.
- Filtrado previo en pipelines de análisis de sentimiento o extracción de entidades: el clasificador acota el dominio antes de aplicar modelos más caros.
- Enrutamiento en portales web de reclamaciones: al enviar el formulario, el texto se clasifica y se redirige al flujo de resolución adecuado, con respuesta en milisegundos en CPU.
- Investigación académica sobre clasificación de reclamaciones financieras: sirve como baseline fuerte y reproducible frente a modelos recurrentes.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (12.430 reclamaciones):

| Métrica | Valor |
|---|---|
| Accuracy | 0,8612 |
| Macro precision | 0,8499 |
| Macro recall | 0,8486 |
| Macro F1 | 0,8491 |

Resultados por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| credit_card | 0,8302 | 0,7902 | 0,8097 | 1.497 |
| credit_reporting | 0,8917 | 0,8967 | 0,8942 | 5.617 |
| debt_collection | 0,7936 | 0,7871 | 0,7903 | 2.100 |
| mortgages_and_loans | 0,8555 | 0,8615 | 0,8585 | 1.870 |
| retail_banking | 0,8784 | 0,9071 | 0,8925 | 1.346 |

Comparación con baselines recurrentes entrenados desde cero en el mismo split:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| SimpleRNN | 0,7973 | 0,7747 |
| LSTM | 0,8191 | 0,8063 |
| GRU | 0,8250 | 0,8184 |
| DistilBERT (este modelo) | 0,8612 | 0,8491 |

Los baselines son modelos Keras con embedding de 128 dimensiones, 128 unidades y unos 3,9 millones de parámetros. El autor indica una variación de ±0,5 puntos entre ejecuciones y un ranking estable.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (66,9 millones de parámetros, unos 268 MB de pesos) y en torno a 70 MB en int8.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) y también en CPU.
- GPU recomendadas para alto throughput: T4, L4 o A10G para servir muchas peticiones concurrentes; A100/H100 no son necesarias.
- Despliegue: pipeline de transformers, text-embeddings-inference (tag declarado por el autor), ONNX Runtime, TorchScript o cuantización dinámica de PyTorch. Compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la model card; por el tamaño del modelo se espera latencia de pocos milisegundos por petición en GPU y decenas de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (mismo test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| complaint-distilbert (este) | 66,9 M | 512 | 0,8491 | Apache 2.0 | Hugging Face |
| GRU baseline del autor | ~3,9 M | variable | 0,8184 | no disponible | no disponible |
| LSTM baseline del autor | ~3,9 M | variable | 0,8063 | no disponible | no disponible |
| SimpleRNN baseline del autor | ~3,9 M | variable | 0,7747 | no disponible | no disponible |

No se dispone de comparación con otros clasificadores BERT o DistilBERT ajustados al mismo dataset en la información proporcionada.

## Limitaciones y advertencias

- Las categorías se solapan: la mayoría de los 1.725 errores de test implican `credit_reporting` y `debt_collection` (325 casos de `credit_reporting` a `debt_collection` y 295 en sentido inverso).
- Entrenado solo con reclamaciones en inglés de una única fuente estadounidense; el rendimiento en otros dominios o idiomas no está garantizado.
- Solo predice 5 categorías de producto; no infiere tipo de incidencia ni subproducto.
- El autor lo destina a asistir el enrutamiento, no a decisiones totalmente automáticas sin revisión humana.
- Requiere un preprocesado específico (minúsculas, sin puntuación ni números, sin stop words, lematizado con NLTK). Usar texto sin limpiar degradará las predicciones.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en textos ambiguos o fuera de distribución.
- Sesgos potenciales derivados del dataset original de reclamaciones estadounidenses, no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre decisiones automatizadas en contextos financieros regulados recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mai-data-ai/complaint-distilbert
- Demo en vivo: https://huggingface.co/spaces/mai-data-ai/complaint-classifier
- Código y notebook: https://github.com/EngMai-AI/consumer-complaint-classification
- Dataset: https://www.kaggle.com/datasets/shashwatwork/consume-complaints-dataset-fo-nlp
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
