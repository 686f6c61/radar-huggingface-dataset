# fdd27-gr3/ana-distilbert-base-uncased-ra539692c-b411-48bf-9183-6c711d6377f5

## Resumen

`ana-distilbert-base-uncased-ra539692c-b411-48bf-9183-6c711d6377f5` es un clasificador binario de discurso de odio en ingles obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased`. Lo desarrolla el grupo 3 de FDD (UDC, curso 2026/2027) y se publica en Hugging Face con licencia Apache 2.0.

El modelo resuelve una tarea concreta de moderacion de contenido: dada una frase, devuelve la etiqueta `1` (discurso de odio) o `0` (no discurso de odio). Se ha entrenado con 2391 filas de un dataset interno identificado por UUID y ajustado con LoRA fusionado en los pesos finales.

Es relevante como ejemplo de modelo pequeno, ligero (66,9 millones de parametros, 0,3 GB de repo) y desplegable en CPU o GPU de consumo, aunque su utilidad en produccion esta limitada por su ventana de 256 tokens, su dominio exclusivamente ingles y la ausencia de informacion sobre el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; compatible con cuantizacion posterior via librerias externas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un encoder transformer de 6 capas obtenido por destilacion de BERT-base, con vocabulario uncased en ingles. Sobre esa base se anade una cabeza de clasificacion binaria para la tarea de hate speech.

El ajuste fino se realizo con LoRA, fusionando posteriormente los adaptadores en los pesos del modelo. Los hiperparametros documentados son 3 epocas, tasa de aprendizaje 2e-05 y uso del 80 % de las filas para entrenamiento. El dataset empleado se identifica por UUID (`74d44fc9-c2a8-4022-abca-846ce73c2bf0`, version `v2`) con 2391 filas de entrenamiento; no se detalla su composicion, fuente ni proceso de anotacion. No se menciona RLHF, DPO ni tecnicas adicionales de alineamiento.

## Capacidades

- Clasificacion binaria de texto en ingles: etiqueta `1` para discurso de odio y `0` para contenido no ofensivo.
- Entrada truncada a 256 tokens, adecuada para comentarios, titulos y mensajes cortos.
- Inferencia mediante `transformers` pipeline de `text-classification`.
- Compatible con Text Embeddings Inference y endpoints compatibles segun los tags del Hub.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de comentarios en foros y redes: el modelo clasifica cada mensaje corto en una unica pasada, con coste bajo en CPU, y permite filtrar automaticamente contenido potencialmente ofensivo antes de la revision humana.
- Prefiltrado en pipelines de moderacion a gran escala: al ser un modelo de 67 millones de parametros, puede procesar lotes elevados en una sola GPU de consumo y reducir el volumen que llega a clasificadores mas caros.
- Analisis de toxicidad en encuestas abiertas: clasifica respuestas de texto libre en ingles para cuantificar la prevalencia de discurso de odio en un corpus.
- Etiquetado asistido para anotadores: genera una primera etiqueta que el anotador humano revisa, acelerando la creacion de nuevos conjuntos de datos.
- Filtrado de datasets de entrenamiento: descarta muestras ofensivas antes de usar un corpus en el entrenamiento de otros modelos.
- Demo educativa de clasificacion de texto: sirve como ejemplo reproducible de ajuste fino con LoRA sobre DistilBERT en un contexto docente.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre un split de test de 299 filas no usado en entrenamiento ni en seleccion de epoca:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8127 |
| F1 macro | 0,8046 |
| F1 clase 1 | 0,7647 |
| Precision clase 1 | 0,8053 |
| Recall clase 1 | 0,7280 |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,3 GB de pesos mas overhead de activaciones; cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1650 o superior es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (TEI) y endpoints compatibles con el Hub; tambien es posible exportarlo a ONNX o cuantizarlo con librerias externas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | 256 tokens | Clasificacion hate speech (binaria) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (sin cabeza de clasificacion) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros clasificadores de hate speech en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; no se garantiza su comportamiento en otros idiomas.
- Ventana de 256 tokens: los textos mas largos se truncan, lo que puede perder la parte ofensiva del mensaje.
- El dataset de entrenamiento (2391 filas) es pequeno y no se documenta su composicion ni su procedencia, lo que limita la evaluacion de sesgos y generalizacion.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de falsos positivos y falsos negativos; el recall de la clase 1 es 0,7280, por lo que se escapan aproximadamente un 27 % de los casos positivos.
- No hay informacion sobre sesgos por grupo demografico, dialecto o registro.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el autor no ofrece garantias sobre el modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- No se especifica la version exacta del modelo base ni el proceso de anotacion del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/fdd27-gr3/ana-distilbert-base-uncased-ra539692c-b411-48bf-9183-6c711d6377f5
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
