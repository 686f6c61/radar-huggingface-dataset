# aaroncool9/phishing-email-detection-distilbert_v2.4.1

## Resumen

El modelo `aaroncool9/phishing-email-detection-distilbert_v2.4.1` es un clasificador de texto basado en DistilBERT, afinado por el usuario aaroncool9 para la deteccion de correos electronicos y URL de phishing. Se trata de un fine-tuning de `distilbert/distilbert-base-uncased` sobre el dataset `cybersectony/PhishingEmailDetectionv2.0`, y resuelve un problema concreto de seguridad: distinguir entre correos legitimos, correos de phishing, URL legitimas y URL de phishing.

El modelo emplea una cabeza de clasificacion multilabel sobre la arquitectura DistilBERT, con 66,96 millones de parametros totales y un tamano de repositorio de 0,3 GB en formato safetensors. Su relevancia practica radica en que ofrece un clasificador ligero, desplegable en CPU, con metricas reportadas muy altas (accuracy 99,58 %, F1 99,579 %) sobre el dataset de entrenamiento, lo que lo hace atractivo como primera capa de filtrado en pipelines de correo.

Es importante senalar que el modelo tiene un uso muy limitado en el Hub (2 descargas, 0 likes), que la model card contiene una referencia a un ID distinto (`cybersectony/...`) en los ejemplos de codigo, y que las metricas reportadas no especifican conjunto de validacion independiente, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parametros, destilado a partir de BERT-base. Sobre esa base se anade una cabeza de clasificacion de secuencia (`AutoModelForSequenceClassification`) con cuatro etiquetas: `legitimate_email`, `phishing_url`, `legitimate_url` y `phishing_url_alt`. La model card describe la tarea como "multilabel classification", aunque el codigo de ejemplo aplica `softmax` sobre los logits, lo que sugiere una formulacion multiclase en la practica; esta ambiguedad no queda resuelta en la documentacion.

El fine-tuning se realizo con la Hugging Face Trainer API durante 3 epocas sobre el dataset `cybersectony/PhishingEmailDetectionv2.0`, compuesto por correos y URL etiquetados como legitimos o de phishing. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de tecnicas de RLHF/DPO (poco habituales en un clasificador) ni hiperparametros como learning rate, batch size o warmup. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio fine-tuning.

## Capacidades

- Clasificacion de texto en cuatro categorias: correo legitimo, URL de phishing, URL legitima y una cuarta etiqueta `phishing_url_alt` de proposito no detallado.
- Deteccion de phishing en correos electronicos y en URL incrustadas en el texto.
- Devuelve probabilidades por clase (via softmax) y permite extraer la etiqueta mas probable con su confianza.
- Procesamiento de entradas de hasta 512 tokens (truncado automatico en el ejemplo).
- Soporte de inferencia con `transformers` y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles (`language: en`).

## Casos de uso

- Filtrado previo de correo entrante en una pasarela SMTP: el modelo clasifica cada mensaje como legitimo o phishing antes de entregarlo al buzon, aprovechando su bajo coste computacional y su capacidad de ejecutarse en CPU.
- Analisis de URL en enlaces recibidos por correo: la etiqueta `phishing_url` permite marcar enlaces sospechosos dentro del cuerpo del mensaje, integrándose en un sistema de reescritura de enlaces.
- Clasificacion por lotes de correos historicos para auditoria de seguridad: al ser un modelo de 67 M de parametros, se puede procesar un archivo de miles de mensajes en minutos en una sola GPU o incluso en CPU.
- Senal adicional en un ensemble antiphishing: combinado con reglas heuristicas (SPF/DKIM/DMARC, listas negras) y con un modelo generativo de analisis, aporta una probabilidad calibrada de phishing.
- Microservicio de inferencia via Text Embeddings Inference: el tag `text-embeddings-inference` y `endpoints_compatible` permiten desplegarlo detras de una API compatible con endpoints estandar.
- Prototipado academico o de investigacion en deteccion de phishing: util como baseline rapido para comparar con modelos mas grandes (RoBERTa, DeBERTa) en el mismo dataset.
- Clasificacion de URL en un navegador o extension: el tamano reducido (0,3 GB en disco, ~67 M de parametros) permite empaquetarlo en un entorno de escritorio con cuantizacion.

## Benchmarks y rendimiento

Metricas reportadas en la model card (no se especifica el conjunto de evaluacion ni si es train/validation/test):

| Metrica | Valor |
|---|---|
| Accuracy | 99,58 |
| F1-score | 99,579 |
| Precision | 99,583 |
| Recall | 99,58 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. Las cifras anteriores proceden unicamente de la model card y no estan acompanadas de desglose por clase, matriz de confusion ni validacion cruzada, por lo que no son directamente comparables con resultados de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB para los pesos (67 M parametros x 4 bytes) mas overhead de activaciones; en FP16, alrededor de 135 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores; tambien funciona en CPU sin problemas.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10G o A100, aunque el modelo esta sobredimensionado para estas tarjetas y se aprovecha mejor en despliegues con muchas instancias pequenas.
- Opciones de despliegue: `transformers` (Python), Text Embeddings Inference (soportado por los tags del repo), ONNX Runtime, y potencialmente llama.cpp/Ollama no estan documentados para este modelo concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, en una GPU moderna se espera del orden de milisegundos por inferencia individual, pero no hay mediciones publicadas.
- El modelo trunca a 512 tokens, por lo que correos mas largos requieren troceado previo o estrategia de agregacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aaroncool9/phishing-email-detection-distilbert_v2.4.1 | 66,96 M | 512 tokens | Clasificacion phishing (4 etiquetas) | Apache 2.0 | Hugging Face Hub |
| cybersectony/phishing-email-detection-distilbert_v2.4.1 | no disponible | no disponible | Clasificacion phishing | no disponible | Hugging Face Hub (referenciado en la model card) |
| distilbert/distilbert-base-uncased | 66 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face Hub |
| bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face Hub |

La comparativa con otros clasificadores especificos de phishing no esta disponible en la informacion proporcionada. El modelo es esencialmente un fine-tuning de `distilbert-base-uncased`, por lo que su rendimiento frente a alternativas como RoBERTa o DeBERTa afinados para la misma tarea no puede evaluarse con los datos disponibles.

## Limitaciones y advertencias

- Las metricas de la model card (accuracy 99,58 %) no especifican conjunto de evaluacion; es probable que procedan del propio conjunto de entrenamiento o validacion, por lo que el rendimiento real en produccion puede ser inferior.
- El modelo solo soporta ingles (`language: en`); correos en castellano u otros idiomas no estan cubiertos.
- La model card describe la tarea como "multilabel" pero el codigo de ejemplo aplica `softmax`, lo que implica una formulacion multiclase excluyente; esta inconsistencia puede afectar a la interpretacion de las probabilidades.
- El ejemplo de codigo de la model card hace referencia al ID `cybersectony/phishing-email-detection-distilbert_v2.4.1`, no al ID del repositorio actual (`aaroncool9/...`), lo que puede provocar errores al copiar el snippet.
- La cuarta etiqueta `phishing_url_alt` no esta documentada en cuanto a su definicion ni a su diferencia con `phishing_url`.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, con impacto directo en la experiencia del usuario (correos legitimos bloqueados) o en la seguridad (phishing no detectado).
- El modelo tiene un uso muy limitado en el Hub (2 descargas, 0 likes) y no se ha validado de forma independiente; se recomienda evaluarlo en un conjunto propio antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento (`cybersectony/PhishingEmailDetectionv2.0`), cuya licencia no se detalla en la informacion disponible.
- El truncado a 512 tokens puede perder informacion relevante en correos largos con encabezados, firmas o cadenas de reenvio.

## Enlaces

- Hugging Face: https://huggingface.co/aaroncool9/phishing-email-detection-distilbert_v2.4.1
- Dataset de entrenamiento: https://huggingface.co/datasets/cybersectony/PhishingEmailDetectionv2.0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio referenciado en la model card (ID distinto): https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1
