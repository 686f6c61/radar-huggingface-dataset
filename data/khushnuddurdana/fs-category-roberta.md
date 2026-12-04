# khushnuddurdana/fs-category-roberta

## Resumen

fs-category-roberta es un clasificador de texto multi-etiqueta obtenido por fine-tuning de `roberta-base` sobre fragmentos de presentaciones financieras (SEC filings) de empresas etiquetadas como fraudulentas. Lo desarrolla el usuario khushnuddurdana como parte del proyecto *AI-Based Financial Statement Integrity Checker*, y su funcion concreta es la de etiquetador de categorias de alerta ("red flags"): recibe un fragmento de aproximadamente 200 palabras y devuelve una o varias de cuatro categorias predefinidas (`revenue_recognition`, `going_concern`, `related_party`, `liquidity`).

El modelo no es un LLM generativo sino un encoder RoBERTa de 124,6 millones de parametros con una cabeza de clasificacion de 4 salidas sigmoides. Su interes practico reside en el proceso de entrenamiento documentado: parte de un baseline con perdida BCE estandar que colapsaba la clase minoritaria `related_party` a F1 0,00, y lo corrige con `BCEWithLogitsLoss` y pesos positivos por clase, elevando el macro-F1 de 0,636 a 0,904 en el split de evaluacion y a 0,782 en el split de verificacion retenido.

Es relevante ahora por dos motivos: demuestra un patron reproducible de manejo de desequilibrio extremo de clases en dominios financieros regulados, y expone con honestidad sus limites (etiquetas derivadas de reglas, 665 fragmentos de entrenamiento, caida de rendimiento al enmascarar palabras clave). No sustituye el juicio de un auditor y solo debe aplicarse sobre fragmentos ya marcados por un clasificador de riesgo previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con cabeza de clasificacion multi-etiqueta de 4 salidas |
| Parametros totales | 124.648.708 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de truncado de RoBERTa) |
| Tipos de cuantizacion | no disponible (entrenado en fp16; admite cuantizacion estandar de PyTorch/Hugging Face, no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Tarea (pipeline) | text-classification |
| Etiquetas de salida | revenue_recognition, going_concern, related_party, liquidity |
| Modelo base | FacebookAI/roberta-base |

## Arquitectura y entrenamiento

La arquitectura es la de `roberta-base`: 12 capas de transformer encoder, 768 dimensiones ocultas, 12 cabezas de atencion y vocabulario BPE de 50.265 tokens, sobre la que se anade una capa lineal de clasificacion con cuatro logits independientes (uno por categoria) activados con sigmoide. El regimen es multi-etiqueta, no multiclase: un mismo fragmento puede recibir varias categorias simultaneamente.

Los datos provienen de fragmentos de aproximadamente 200 palabras extraidos de empresas con etiqueta de fraude en el dataset `amitkedia/Financial-Fraud-Dataset`, conservando solo aquellos que contienen al menos una etiqueta. El reparto es de 665 fragmentos de entrenamiento, 170 de evaluacion y 81 de verificacion, con separacion a nivel de empresa. Las etiquetas son debiles (weak supervision): se asignan por reglas de palabras clave ("going concern", "substantial doubt", "related party", "covenant", "revenue recognition", "channel stuffing"), sin anotacion humana. La distribucion esta fuertemente desbalanceada: `liquidity` domina con 428 ejemplos de entrenamiento frente a 39 de `related_party`.

El ajuste fino parte de un baseline con BCE estandar durante 6 epocas que alcanzo macro-F1 0,636 y colapso `related_party` a F1 0,00. La correccion consiste en `BCEWithLogitsLoss` con `pos_weight` por clase recortado al rango 1-10, 10 epocas, learning rate 2e-5, 20 pasos de warmup, batch de 16, entrenamiento en fp16 y seleccion del mejor checkpoint por macro-F1. El modelo final se entreno solo sobre fragmentos con al menos una etiqueta, por lo que no puede predecir de forma fiable la ausencia de categoria.

## Capacidades

- Clasificacion multi-etiqueta de fragmentos financieros en cuatro categorias de alerta: reconocimiento de ingresos, empresa en funcionamiento, partes relacionadas y liquidez.
- Deteccion de indicios textuales de practicas contables problematicas a partir de vocabulario tecnico ("going concern", "substantial doubt", "covenant", "channel stuffing").
- Procesamiento de fragmentos de hasta 512 tokens, suficiente para el chunk de ~200 palabras para el que fue disenado.
- Salida de probabilidades por clase mediante sigmoide, lo que permite umbralizar de forma independiente cada categoria.
- Integracion directa con `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`) en pipelines de PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triaje de alertas en auditoria: el modelo se aplica sobre los fragmentos que un clasificador de riesgo previo ya ha marcado, asignando la categoria concreta de alerta y permitiendo priorizar la revision manual por tipo de riesgo.
- Enriquecimiento de pipelines de due diligence: dado un conjunto de SEC filings de una empresa objetivo, se trocea el texto en fragmentos de ~200 palabras, se filtran los marcados por el scorer de riesgo y se etiquetan con este modelo para construir un informe de banderas rojas por categoria.
- Monitorizacion continua de carteras: procesar periodicamente los nuevos filings de las posiciones de un fondo y generar avisos cuando aparezcan fragmentos clasificados como `going_concern` o `revenue_recognition` con probabilidad alta.
- Construccion de datasets etiquetados: usar las predicciones como preetiquetado para que analistas humanos revisen y corrijan, acelerando la creacion de un corpus anotado de mayor calidad que el debil original.
- Investigacion academica sobre weak supervision: el modelo y su comparacion con TF-IDF + regresion logistica (macro-F1 0,689) sirven como referencia para estudiar cuanto aprende un transformer frente a una linea base lexica cuando las etiquetas son reglas.
- Filtrado previo en sistemas de extraccion de entidades: descartar o separar fragmentos por categoria antes de pasarlos a modelos de NER o de resumen financiero, reduciendo el volumen a procesar por los modelos mas costosos.
- Formacion y demostraciones: por su tamano (124 M de parametros) y licencia MIT, es adecuado para prototipos docentes sobre clasificacion financiera y desequilibrio de clases sin requisitos de hardware elevados.

## Benchmarks y rendimiento

| Split | n | Macro-F1 | Subset accuracy |
|---|---|---|---|
| Evaluacion (baseline) | 170 | 0,636 | 0,894 |
| Evaluacion (este modelo) | 170 | 0,904 | 0,947 |
| Verificacion (retenido) | 81 | 0,782 | 0,877 |

F1 por categoria en el split de verificacion:

| Categoria | F1 |
|---|---|
| revenue_recognition | 0,91 |
| going_concern | 0,93 |
| related_party | 0,33 |
| liquidity | 0,96 |

Comprobaciones de robustez sobre evaluacion: con las palabras clave enmascaradas, macro-F1 cae a 0,608; una linea base TF-IDF + regresion logistica alcanza macro-F1 0,689. No se han publicado resultados en benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU viable: con 124,6 M de parametros, un fragmento de 512 tokens se clasifica en decenas de milisegundos en CPU moderna; no requiere GPU.
- VRAM estimada en GPU: aproximadamente 0,5 GB en fp32 y unos 0,25 GB en fp16, incluyendo pesos y activaciones de un batch pequeno.
- Cabe en cualquier GPU consumer: GTX 1060 6 GB, RTX 3060, RTX 4090, asi como en GPUs de datacenter (A100, H100) donde el cuello de botella sera el preprocesado, no el modelo.
- Despliegue: `transformers` con PyTorch, `TextClassificationPipeline`, TorchServe, o exportacion a ONNX para inferencia de baja latencia; tambien es posible servirlo con TGI o vLLM, aunque su tamano hace innecesaria esa infraestructura.
- Throughput estimado: cientos a miles de fragmentos por segundo en GPU con batching; en CPU, del orden de decenas por segundo. No se han publicado mediciones oficiales de latencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fs-category-roberta | 124,6 M | 512 | Clasificacion multi-etiqueta de red flags financieras | MIT | Hugging Face |
| roberta-base (base) | 125 M | 512 | Encoder generico, sin cabeza de clasificacion financiera | MIT | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | Clasificacion lexica supervisada | no disponible | Referencia interna del proyecto |
| FinBERT | ~110 M | 512 | Clasificacion de sentimiento financiero (positivo/negativo/neutro) | no disponible | Hugging Face |

La comparacion directa con FinBERT no es equivalente en tarea: FinBERT clasifica sentimiento, mientras que este modelo asigna categorias de alerta contable. Frente a la linea base TF-IDF, el transformer mejora el macro-F1 de 0,689 a 0,904 en evaluacion, aunque parte de esa ventaja desaparece al enmascarar las palabras clave (0,608). No se dispone de comparaciones publicadas con otros etiquetadores de red flags en la informacion proporcionada.

## Limitaciones y advertencias

- Volumen de datos muy reducido: 665 fragmentos de entrenamiento, lo que limita la generalizacion a otras empresas, sectores o epocas.
- Las etiquetas son reglas de palabras clave, no anotacion humana; el modelo aprende esencialmente a reproducir la regla, como demuestra la caida a macro-F1 0,608 al enmascarar los terminos clave.
- El checkpoint final se selecciono sobre el split de evaluacion, por lo que la cifra de 0,904 es optimista; la referencia realista es 0,782 en verificacion.
- La clase `related_party` es poco fiable: F1 0,33 en verificacion con solo 4 positivos, insuficiente para cualquier uso con consecuencias.
- No puede predecir la ausencia de categoria: se entreno solo con fragmentos que tenian al menos una etiqueta, por lo que debe aplicarse exclusivamente sobre fragmentos ya marcados por el Risk Scorer del pipeline.
- Solo ingles: no es aplicable a presentaciones financieras en castellano u otros idiomas sin reentrenamiento.
- Riesgo de alucinacion en sentido estricto bajo (es un clasificador), pero riesgo de falsos positivos y falsos negativos por dependencia lexica.
- Sesgos potenciales derivados del dataset de empresas etiquetadas como fraudulentas: puede sobrerrepresentar patrones linguisticos de ese subconjunto y no de practicas fraudulentas en general.
- No sustituye el juicio de un auditor; el propio autor lo advierte explicitamente.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khushnuddurdana/fs-category-roberta
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset de origen: https://huggingface.co/datasets/amitkedia/Financial-Fraud-Dataset
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
