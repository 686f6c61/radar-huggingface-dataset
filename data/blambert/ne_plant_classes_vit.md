# blambert/ne_plant_classes_vit

## Resumen

NE Plant Classes ViT es un clasificador de imágenes basado en Vision Transformer, desarrollado por el usuario blambert, que ordena fotografías de plantas según el tipo de sujeto que muestran: una planta en el campo, una mano o persona en el encuadre, una vista de microscopio o macro, o algo artificial. Se trata de un fine-tuning de google/vit-base-patch16-224-in21k sobre el dataset blambert/ne_plant_classes, con 85,8 millones de parámetros y un tamaño de repositorio de 0,3 GB.

El modelo no identifica especies: su función es actuar como filtro barato previo al ensamblaje de datasets botánicos, sustituyendo a un modelo de lenguaje y visión en la tarea de separar fotografías de campo utilizables del resto. Está entrenado exclusivamente con observaciones de iNaturalist de Nueva Inglaterra y sus etiquetas proceden de Qwen/Qwen3.5-9B, no de anotación humana, lo que condiciona la interpretación de sus métricas.

Es relevante ahora porque demuestra un patrón práctico de destilación de tareas de filtrado desde un VLM a un clasificador ViT pequeño y desplegable en hardware modesto, con una licencia Apache 2.0 que facilita su reutilización. Su utilidad es acotada: filtrado grueso de imágenes, no clasificación fiable de etiquetas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224) |
| Parametros totales | 85.801.732 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-Base con parches de 16x16 sobre imágenes de 224x224, inicializado desde google/vit-base-patch16-224-in21k y fine-tuneado como clasificador de cuatro clases (nature, human, magnified, manmade). La cabeza de clasificación sustituye a la original del modelo base. No hay innovaciones arquitectónicas: es un fine-tuning estándar de clasificación de imágenes.

Los datos de entrenamiento son 151.919 fotografías del archivo abierto de iNaturalist dentro de un bounding box de Nueva Inglaterra (latitud 41 a 48, longitud -74 a -67), con una distribución muy desequilibrada: nature 114.192 (75,2 %), human 33.702 (22,2 %), manmade 2.310 (1,5 %) y magnified 1.715 (1,1 %). Las etiquetas las generó Qwen/Qwen3.5-9B y no se validaron contra una muestra anotada manualmente. El procedimiento consistió en mezcla con semilla 42, partición estratificada 60/20/20, redimensionado completo a 224x224 sin recorte (para conservar señales en los bordes como reglas o manos), volteo horizontal aleatorio, 10 épocas con batch 64, learning rate 2e-5 y precisión mixta bf16. La selección del checkpoint se hizo por macro F1 en validación cada 5 % del entrenamiento, no por accuracy, para evitar que el modelo colapsara a predecir siempre nature.

## Capacidades

- Clasificación de imágenes en cuatro categorías: planta en campo, presencia humana, vista magnificada y elementos artificiales.
- Filtrado previo de datasets fotográficos de plantas, descartando tomas con manos, reglas, laboratorio o vallas.
- Inferencia rápida y económica en CPU o GPU de gama baja, al ser un ViT-Base de 85,8 M de parámetros.
- Integración directa con el pipeline de transformers para image-classification.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües: no procesa texto.
- No dispone de modo de razonamiento, visión de documentos, audio ni otras modalidades.
- No identifica especies de plantas.

## Casos de uso

- Curación de datasets botánicos: el modelo se ejecuta sobre cada imagen descargada de iNaturalist y descarta las que se clasifican como human, magnified o manmade, dejando un subconjunto de fotografías de campo para entrenar o publicar datasets como blambert/ne_plant_photos.
- Prefiltrado antes de un VLM caro: en lugar de pasar cada imagen por un modelo de lenguaje y visión, se usa este ViT para resolver el caso mayoritario y se reserva el VLM para las imágenes ambiguas o de baja confianza.
- Control de calidad en aplicaciones de ciencia ciudadana: detectar automáticamente fotografías con manos, reglas o fondos de laboratorio que no cumplen los requisitos de una observación de campo.
- Clasificación por lotes en pipelines de datos: con 85,8 M de parámetros y entradas de 224x224, se puede procesar grandes volúmenes en una sola GPU consumer o incluso en CPU con throughput alto.
- Enrutamiento de imágenes en sistemas de herbario digital: separar hojas de herbario y material de laboratorio (manmade, magnified) de las fotos tomadas en el campo antes de asignarlas a distintos flujos de revisión.
- Prototipado rápido de filtros visuales: al estar en transformers y con licencia Apache 2.0, sirve como punto de partida para fine-tunings sobre otras regiones o dominios con pocos recursos.
- Docencia y experimentación: ejemplo reproducible de destilación de etiquetas de un VLM a un clasificador ViT, con código de entrenamiento público en el repositorio plant-pics.

## Benchmarks y rendimiento

Resultados sobre la partición de test de 30.384 fotografías (mejor checkpoint: época 3, paso 4.278 de 14.250, macro F1 de validación 0,887):

| Metrica | Valor |
|---|---|
| Accuracy | 0,984 |
| Macro F1 | 0,902 |
| Macro precision | 0,913 |
| Macro recall | 0,891 |
| Loss | 0,081 |

Por etiqueta:

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| nature | 0,990 | 0,991 | 0,990 | 22.839 |
| human | 0,982 | 0,985 | 0,984 | 6.740 |
| manmade | 0,744 | 0,686 | 0,714 | 462 |
| magnified | 0,936 | 0,901 | 0,918 | 343 |

Matriz de confusión (filas: etiqueta real; columnas: predicción):

| real \ predicho | nature | human | manmade | magnified |
|---|---|---|---|---|
| nature | 22.629 | 103 | 87 | 20 |
| human | 78 | 6.642 | 20 | 0 |
| manmade | 129 | 15 | 317 | 1 |
| magnified | 30 | 2 | 2 | 309 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos; en fp16/bf16, unos 0,17 GB, más activaciones y buffers de batch.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesar lotes grandes de imágenes en pipelines de curación de datos.
- Despliegue mediante transformers pipeline, y compatible con endpoints de Hugging Face (tag endpoints_compatible); también es viable exportarlo a ONNX o TorchScript para servir sin dependencia de transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blambert/ne_plant_classes_vit | 85,8 M | imagen 224x224 | Clasificación de 4 clases de fotos de plantas | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | imagen 224x224 | Modelo base preentrenado, sin cabeza de clasificación específica | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (usado como etiquetador) | no disponible | multimodal | Descripción y clasificación general de imágenes | no disponible | Hugging Face |

No se dispone de comparaciones de rendimiento con otros clasificadores especializados en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de test miden concordancia con las etiquetas de Qwen, no accuracy frente a verdad de referencia; no existe un conjunto de test anotado manualmente.
- La revisión de 160 de las 487 discrepancias de test sugiere que en torno a dos tercios de ellas el modelo tenía razón y la etiqueta era errónea, por lo que la accuracy real probablemente supera el 98,4 %.
- La clase manmade es la más débil (F1 0,714): cerca del 31 % de las fotos etiquetadas como manmade en test están en disputa y unas 3 de cada 10 se predicen como nature. La frontera entre manmade y nature es difusa (por ejemplo, una planta en una grieta de acera).
- manmade y magnified tienen menos de 2.500 ejemplos cada una, lo que limita el aprendizaje de esas clases.
- Todas las fotos de entrenamiento proceden de observaciones de iNaturalist de Nueva Inglaterra; imágenes de otras regiones, fuentes o configuraciones de cámara pueden degradar la accuracy.
- El modelo no identifica especies y no debe usarse para esa tarea.
- Riesgo de alucinación en el sentido de clasificaciones erróneas confiadas, especialmente en las clases minoritarias; no se han documentado sesgos demográficos o geográficos más allá del origen de los datos.
- Licencia de los pesos: Apache 2.0, lo que permite uso comercial. Las fotografías de entrenamiento conservan sus licencias de iNaturalist (mayoritariamente CC-BY-NC, con CC-BY, CC0, CC-BY-NC-SA y CC-BY-SA), lo que puede afectar a la redistribución de datos derivados, no a los pesos.
- Para producción donde una etiqueta concreta deba ser correcta, especialmente manmade, el modelo no es suficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blambert/ne_plant_classes_vit
- Dataset de entrenamiento: https://huggingface.co/datasets/blambert/ne_plant_classes
- Dataset derivado: https://huggingface.co/datasets/blambert/ne_plant_photos
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Modelo etiquetador: https://huggingface.co/Qwen/Qwen3.5-9B
- Código de entrenamiento: https://github.com/belambert/plant-pics
