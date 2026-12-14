# 00hanas/geoguessr-coach-clip-b32-10c

## Resumen

GeoGuessr Coach es un modelo de clasificacion de imagenes basado en el encoder visual de `openai/clip-vit-base-patch32`, afinado por 00hanas (Juhanara Saluta, CSC173 Intelligent Systems, MSU-IIT) para predecir el pais de origen de una imagen de Street View entre diez paises de seis continentes: Filipinas, Indonesia, Tailandia, Japon, Brasil, Noruega, Francia, Estados Unidos, Australia y Sudafrica.

El modelo reutiliza el backbone ViT-B/32 de CLIP (87,46 millones de parametros totales en el checkpoint) y sustituye la cabeza contrastiva original por un clasificador lineal de 10 clases sobre el embedding de 768 dimensiones. Se entreno sobre un subconjunto equilibrado y agrupado por creador de OpenStreetView-5M (OSV-5M), con el objetivo de servir como asistente de geolocalizacion en el contexto del juego GeoGuessr.

Su relevancia es acotada pero clara: demuestra que un ajuste fino ligero (solo los dos ultimos bloques del transformer visual mas la capa de normalizacion y una cabeza lineal) sobre un dataset geolocalizado mejora de forma medible al baseline congelado de CLIP, con una ganancia de +2,95 puntos porcentuales en exactitud y un McNemar exacto con p = 0,000186. Es un ejemplo reproducible de transferencia de un modelo multimodal generalista a una tarea de clasificacion geografica cerrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/32 (encoder visual de CLIP) con cabeza de clasificacion lineal (768 -> 10) |
| Parametros totales | 87.463.690 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de clasificacion de imagenes) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/clip-vit-base-patch32` y congela la mayor parte del encoder visual. Solo se descongelan los dos ultimos bloques del transformer, la capa `post_layernorm`, un `Dropout(0.1)` y una capa `Linear(768, 10)` que produce las diez clases de pais. El resultado es un clasificador de imagenes con backbone ViT-B/32, parches de 32x32 y embedding de 768 dimensiones.

El entrenamiento se realizo sobre un subconjunto de OpenStreetView-5M (OSV-5M) balanceado, con limite por creador y agrupacion por creador para evitar fuga de datos entre particiones. Las clases cubren diez paises: PH, ID, TH, JP, BR, NO, FR, US, AU y ZA. La model card no detalla el numero exacto de imagenes de entrenamiento, la tasa de aprendizaje, el numero de epocas ni si se aplico aumento de datos; esos datos figuran como no disponibles.

## Capacidades

- Clasificacion de imagenes de Street View en diez clases de pais.
- Prediccion de top-1, top-2 y top-3 (la model card reporta 88,30 % y 94,40 % respectivamente en top-2 y top-3).
- Extraccion de embeddings visuales de 768 dimensiones a traves del encoder ViT-B/32 subyacente.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente discriminativo.
- No tiene capacidades multilingues ni de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Asistente de entrenamiento para GeoGuessr: dado un fotograma de Street View, el modelo devuelve el pais mas probable y las dos alternativas siguientes, lo que permite al jugador validar su intuicion y practicar la asociacion entre senales visuales y paises.
- Clasificacion automatica de imagenes de paisaje en pipelines de catalogacion: util para etiquetar lotes de imagenes de carretera o via publica con un pais probable antes de una revision humana.
- Filtrado previo en datasets de vision geolocalizada: descartar o agrupar imagenes por pais antes de entrenar otros modelos, reduciendo el coste de anotacion manual.
- Demo educativa de transferencia de aprendizaje: el ajuste ligero sobre CLIP sirve como caso practico en cursos de sistemas inteligentes para mostrar fine-tuning de encoders visuales preentrenados.
- Analisis de sesgo geografico en modelos de vision: comparar la precision por pais (por ejemplo, paises con senales visuales muy distintivas frente a otros mas ambiguos) para estudiar que regiones reconoce mejor el modelo.
- Prototipado rapido de clasificadores geograficos: al ser un checkpoint de 0,3 GB, se puede desplegar en entornos con recursos limitados y servir de base para ampliar el numero de clases.

## Benchmarks y rendimiento

Resultados medidos en el conjunto de test oficial (n = 2.000 imagenes, azar = 10,0 %):

| Metrica | Modelo afinado | Baseline CLIP congelado | Diferencia |
|---|---|---|---|
| Exactitud top-1 | 73,60 % | 70,65 % | +2,95 pp |
| Macro-F1 | 0,7342 | 0,7027 | +0,0315 |
| Exactitud top-2 | 88,30 % | no disponible | no disponible |
| Exactitud top-3 | 94,40 % | no disponible | no disponible |

La mejora en exactitud top-1 es estadisticamente significativa segun la prueba de McNemar exacta (p = 0,000186). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza de clasificador visual del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,35 GB para los pesos mas el overhead de activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: en torno a 0,18 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU consumer sin problema, incluidas GPUs integradas modestas y portatiles.
- Opciones de despliegue: inferencia directa con `transformers` (clase `AutoModelForImageClassification`), exportacion a ONNX o TorchScript, y servidores de inferencia genericos como TorchServe o BentoML. No aplica vLLM ni llama.cpp por no ser un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un ViT-B/32, se espera inferencia en decenas de milisegundos por imagen en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoGuessr Coach CLIP ViT-B/32 (este modelo) | 87,46 M | imagen (ViT-B/32) | 73,60 % top-1 en 10 paises | cc-by-sa-4.0 | Hugging Face, 0 descargas |
| openai/clip-vit-base-patch32 (baseline congelado) | ~87,5 M | imagen (ViT-B/32) | 70,65 % top-1 en el mismo test | MIT (pesos base) | Hugging Face, muy popular |
| CLIP ViT-L/14 | ~428 M | imagen (ViT-L/14) | no disponible para esta tarea | MIT (pesos base) | Hugging Face |
| Modelos de geolocalizacion tipo Plonk / StreetCLIP | no disponible | imagen | no disponible | no disponible | repositorios publicos |

La comparativa directa mas solida es contra el baseline congelado de CLIP ViT-B/32, sobre el que este modelo gana 2,95 puntos porcentuales. Frente a encoders mas grandes como ViT-L/14 o modelos especializados de geolocalizacion, no hay datos comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo distingue diez paises; cualquier imagen de otro pais se clasificara forzosamente en una de esas diez clases, con riesgo alto de error.
- La exactitud del 73,60 % implica que aproximadamente una de cada cuatro imagenes se clasifica mal en top-1, lo que limita su uso en aplicaciones donde el error tenga coste.
- Sesgos conocidos: no se documentan analisis por pais ni por tipo de paisaje; el subconjunto de OSV-5M puede sobrerrepresentar ciertos entornos urbanos o rurales.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe el riesgo de asignar con alta confianza un pais incorrecto cuando la imagen no pertenece a ninguna de las diez clases.
- Restricciones de licencia: el modelo se distribuye bajo CC BY-SA 4.0, lo que obliga a atribucion y a compartir derivados bajo la misma licencia; las imagenes de entrenamiento de OSV-5M tambien son CC BY-SA 4.0 (Mapillary contributors), por lo que el uso comercial requiere revisar las condiciones de atribucion y share-alike.
- Los pesos base de CLIP son MIT (OpenAI), pero la licencia efectiva del checkpoint afinado es CC BY-SA 4.0.
- No hay informacion sobre cuantizacion, latencia ni requisitos de produccion; el modelo tiene 0 descargas y 0 likes en el Hub, por lo que no cuenta con validacion de la comunidad.
- No se especifican idiomas soportados porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/00hanas/geoguessr-coach-clip-b32-10c
- Demo en Colab + Gradio: https://colab.research.google.com/github/00hanas/saluta-csc173-repository/blob/master/final-project/notebooks/04_launch_demo.ipynb
- Documentacion y codigo del proyecto: https://00hanas.github.io/saluta-csc173-repository/final-project/
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Dataset OSV-5M: https://huggingface.co/datasets/osv5m/osv5m
