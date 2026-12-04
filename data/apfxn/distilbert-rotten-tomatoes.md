# apfxn/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificacion de texto publicado por el usuario apfxn en Hugging Face. Se trata de un ajuste fino (fine-tuning) de distilbert-base-uncased, la version destilada de BERT desarrollada por Hugging Face, sobre un conjunto de datos no especificado que, por el nombre del repositorio, cabe suponer relacionado con resenas de la web Rotten Tomatoes, aunque el autor no lo confirma en ningun momento. El modelo resuelve la tarea generica de clasificacion de secuencias de texto y se distribuye con licencia Apache 2.0.

El modelo cuenta con 66.955.010 parametros, un tamano coherente con la arquitectura DistilBERT (6 capas, 66 millones de parametros en su version base). El repositorio ocupa aproximadamente 0,5 GB y los pesos se almacenan en formato safetensors. La model card es la generada automaticamente por la libreria Trainer de Hugging Face y no ha sido completada por el autor: no incluye descripcion del dataset, resultados de evaluacion ni limitaciones declaradas.

La relevancia de esta ficha es limitada y fundamentalmente practica: se trata de un modelo de nicho con 19 descargas y ningun "like" en el momento de la consulta, sin benchmarks publicados y sin documentacion tecnica sustantiva. Resulta util como ejemplo de ajuste fino ligero de DistilBERT para clasificacion binaria o multiclase de resenas, pero no debe considerarse un modelo validado para produccion sin una evaluacion propia por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo posicional de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles; el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parametros obtenido mediante destilacion de conocimiento de BERT-base por parte de Hugging Face. DistilBERT reduce el numero de capas a la mitad respecto a BERT-base manteniendo aproximadamente el 97 % del rendimiento en tareas de comprension del lenguaje, con una latencia inferior. El tokenizador es WordPiece con vocabulario uncased en ingles y una longitud maxima de 512 tokens.

Los hiperparametros de entrenamiento declarados en la model card son: learning rate de 2e-05, batch size de 8 (tanto en entrenamiento como en evaluacion), semilla 42, optimizador AdamW (variante fused de PyTorch) con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 2 epocas y sin argumentos adicionales de optimizacion. El autor no especifica el dataset de entrenamiento, el numero de ejemplos, la composicion de las clases ni si se aplico alguna tecnica de aumento de datos. Las versiones de framework empleadas fueron Transformers 5.24.1, PyTorch 2.15.0+cu132 y Tokenizers 0.23.3.

No se documenta ninguna innovacion tecnica adicional: no hay decodificacion especulativa, atencion lineal ni modulos hibridos. Se trata de un ajuste fino convencional con la API Trainer.

## Capacidades

- Clasificacion de texto: el pipeline declarado es text-classification, orientado a asignar una etiqueta (o distribucion de etiquetas) a una secuencia de entrada.
- Clasificacion de resenas: por el nombre del repositorio, el uso previsto es la clasificacion de resenas de peliculas, presumiblemente en positivo/negativo, aunque el numero y nombre de las etiquetas no se documenta.
- Inferencia rapida en CPU: con 66 millones de parametros, el modelo es adecuado para despliegues de baja latencia sin GPU.
- Compatibilidad con Text Embeddings Inference: la etiqueta text-embeddings-inference y endpoints_compatible indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo thinking. Es un encoder discriminativo, no un modelo generativo.
- Capacidades multilingues: no declaradas; el modelo base esta entrenado principalmente en ingles.

## Casos de uso

- Clasificacion de resenas de peliculas a escala: el modelo puede procesar lotes de resenas y asignar una polaridad, util para agregar opinion sobre estrenos en un panel de analitica. Su tamano reducido permite procesar decenas de miles de resenas por hora en CPU.
- Moderacion de comentarios en plataformas de contenido: filtrado previo de resenas potencialmente toxicas o fuera de tematica antes de la revision humana, usando la salida del clasificador como primera capa de triaje.
- Etiquetado de datasets para entrenamiento: uso del modelo como anotador automatico debil para preetiquetar grandes volumenes de resenas que luego se revisan manualmente, reduciendo el coste de anotacion.
- Enrutamiento de feedback de usuario: clasificacion de comentarios entrantes en categorias (queja, elogio, sugerencia) para dirigirlos al equipo adecuado en un sistema de soporte.
- Analisis de sentimiento en investigacion academica: linea base rapida para experimentos de procesamiento de lenguaje natural en ingles donde se necesita un clasificador ligero y reproducible con licencia permisiva.
- Servicio de inferencia en el borde: despliegue en dispositivos con recursos limitados (Raspberry Pi, contenedores pequenos) gracias a los 66 millones de parametros y a la compatibilidad con cuantizacion dinamica de PyTorch.
- Prototipado de pipelines de NLP: su integracion directa con la API pipeline de Transformers permite validar rapidamente un flujo de clasificacion antes de invertir en modelos mayores.

## Benchmarks y rendimiento

La model card declara un model-index con la entrada "distilbert-rotten-tomatoes" y una lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de precision, recall, F1, exactitud ni comparaciones con otros modelos. Tampoco se documenta el conjunto de evaluacion empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP32 (66,9 M de parametros x 4 bytes), alrededor de 0,15 GB en FP16 y menos de 0,1 GB con cuantizacion int8 dinamica.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria es suficiente; el modelo no aprovecha GPUs de gama alta como A100 o H100 por su tamano, y en esos casos el cuello de botella sera el ancho de banda de memoria, no la capacidad de computo.
- Cabe en cualquier GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, asi como en iGPU y en CPU.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (etiqueta declarada), TorchServe, ONNX Runtime, y conversion a llama.cpp no aplica (no es un modelo generativo). Ollama y vLLM no estan orientados a este tipo de encoder, aunque vLLM soporta algunos modelos de clasificacion.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones. En la practica, un DistilBERT de 66 M de parametros suele procesar cientos de secuencias por segundo en una GPU moderna y decenas por segundo en CPU, pero estos valores no estan confirmados para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apfxn/distilbert-rotten-tomatoes | 66,9 M | 512 tokens | Clasificacion de texto | Apache 2.0 | Hugging Face (19 descargas) |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Clasificacion de sentimiento | Apache 2.0 | Hugging Face (muy popular) |
| roberta-base | 125 M | 512 tokens | Clasificacion (requiere fine-tuning) | MIT | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Clasificacion (requiere fine-tuning) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este modelo concreto. La comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Model card incompleta: el autor no documenta el dataset, las etiquetas, el numero de clases ni los resultados de evaluacion. No es posible conocer que aprende exactamente el modelo ni como se comporta en datos no vistos.
- Riesgo de sobreajuste: con solo 2 epocas y sin datos de validacion publicados, no hay evidencia de que el ajuste fino generalice.
- Sesgos: al derivar de distilbert-base-uncased, hereda los sesgos del corpus de preentrenamiento (principalmente texto en ingles de web y Wikipedia), incluyendo sesgos de genero, raza y nacionalidad. El autor no documenta ninguna mitigacion.
- Alucinacion: al ser un modelo discriminativo, no genera texto y por tanto no alucina en el sentido habitual; sin embargo, puede producir clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- Limitacion de idioma: el modelo base es uncased en ingles; el rendimiento en castellano u otros idiomas es previsiblemente bajo y no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero se recomienda verificar la procedencia del dataset de ajuste fino, que el autor no declara, por posibles restricciones de los datos de origen (por ejemplo, condiciones de uso de Rotten Tomatoes).
- Falta de validacion para produccion: sin metricas publicadas, su uso en produccion requiere una evaluacion propia con datos representativos del dominio objetivo.
- Fecha de creacion futura: el repositorio figura creado el 2 de diciembre de 2026, lo que puede indicar un error en los metadatos o una fecha de sistema incorrecta; conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apfxn/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
