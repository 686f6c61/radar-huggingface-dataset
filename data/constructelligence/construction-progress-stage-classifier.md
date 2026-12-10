# constructelligence/construction-progress-stage-classifier

## Resumen

El construction-progress-stage-classifier es un modelo de clasificación de imágenes desarrollado por Constructelligence que identifica la fase de obra de un edificio a partir de una única fotografía de la obra. Se trata de un fine-tuning de facebook/dinov2-base, un vision transformer de 86,6 millones de parámetros, adaptado para distinguir entre cinco etapas constructivas (movimiento de tierras, cimentación, estructura, envolvente y edificio terminado) más una clase residual "other" para escenas no relacionadas.

El modelo resuelve un problema concreto del sector AEC (arquitectura, ingeniería y construcción): etiquetar y ordenar fotografías de obra por fase sin necesidad de cámaras 360°, drones ni modelos BIM. Con una foto convencional de móvil como entrada, devuelve una etiqueta de etapa, lo que permite construir líneas temporales de proyecto, detectar fotos mal archivadas y alimentar sistemas de seguimiento de avance.

Es relevante por su enfoque abierto y ligero: licencia Apache 2.0, pesos en safetensors y ONNX, y una copia cuantizada a 4 bits de 73 MB que puede ejecutarse íntegramente en el navegador mediante transformers.js, sin enviar datos a ningún servidor. Su contexto de uso es la clasificación de imagen individual, no el razonamiento multimodal ni la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv2-base) con cabeza de clasificación |
| Parametros totales | 86.589.702 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, entrada 224x224) |
| Tipos de cuantizacion | ONNX full precision y ONNX 4-bit (73 MB) |
| Idiomas soportados | no disponible (sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_q4.onnx) |

## Arquitectura y entrenamiento

El modelo parte de facebook/dinov2-base, un vision transformer auto-supervisado, al que se le añade una cabeza de clasificación y se afina para la tarea de etapas constructivas. La entrada es un tensor pixel_values de forma [N, 3, 224, 224], con redimensionado del lado corto a 256 píxeles (bicúbico), recorte central a 224 y normalización con media y desviación típica de ImageNet.

El entrenamiento utiliza fotografías de Wikimedia Commons procedentes de categorías de construcción, mapeadas a las etapas según el nombre de la categoría antes del entrenamiento. Se excluyen las fotografías en blanco y negro. La partición de test se realiza por categoría, de modo que las fotos de test provienen de categorías que el modelo nunca vio en entrenamiento, evitando que imágenes casi duplicadas de una misma obra queden repartidas entre train y test. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable a un clasificador de imagen).

## Capacidades

- Clasificación de imágenes de obra en cinco etapas: site_earthworks, foundation, structure, envelope y finished_building.
- Clase adicional "other" para descartar escenas no relacionadas con una etapa constructiva (vehículos, herramientas, personas, escenas ajenas).
- Funciona con una única fotografía convencional, sin necesidad de cámara 360°, dron ni modelo BIM.
- Ejecución en navegador mediante transformers.js y ONNX 4-bit, con inferencia local sin envío de datos.
- Ejecución en servidor con onnxruntime o con el pipeline de transformers.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen puro.
- No dispone de capacidades multilingües ni de procesamiento de lenguaje.

## Casos de uso

- Etiquetado y ordenación de fotos de obra: procesar un archivo fotográfico de proyecto y asignar a cada imagen su etapa, facilitando la búsqueda y el archivo por fase.
- Construcción de líneas temporales de proyecto: ordenar cronológicamente las fotos clasificadas para reconstruir la evolución visual de la obra sin trabajo manual.
- Detección de fotos mal archivadas: identificar imágenes cuya etapa clasificada no coincide con la carpeta o fase en la que fueron registradas, como control de calidad documental.
- Alimentación de sistemas de seguimiento de avance: usar la etiqueta de etapa como señal de entrada para paneles de progreso, sin que el modelo mida porcentaje completado por sí mismo.
- Aplicaciones de campo sin conectividad: desplegar la copia ONNX 4-bit (73 MB) en el navegador o en dispositivos ligeros para clasificar fotos in situ sin enviar imágenes a servidores.
- Preprocesado para pipelines de inspección: filtrar automáticamente fotos irrelevantes (clase "other") antes de pasarlas a otros modelos de visión, como el detector de seguridad del mismo autor.
- Documentación de obra para clientes: generar informes visuales agrupados por etapa a partir de fotos tomadas con móvil.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Prueba | Puntuación |
|---|---|
| Fotos held-out, macro-F1 sobre las 5 etapas | 0,734 |
| Fotos held-out, macro-F1 sobre las 6 clases (incl. other) | 0,698 |
| Copia ONNX 4-bit (73 MB) frente al modelo completo, 288 fotos | misma respuesta el 95 % de las veces, aproximadamente 0,01 inferior |

El conjunto de test procede de categorías de Wikimedia Commons no vistas en entrenamiento, con partición por categoría. El autor advierte que las etiquetas provienen de nombres de categoría ruidosos, por lo que la puntuación debe interpretarse como un suelo más que como una cifra exacta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para el modelo de 86,6 millones de parámetros; la copia ONNX 4-bit ocupa 73 MB en disco.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU sin problema por el reducido tamaño del modelo.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en navegador con WebGPU/WebAssembly.
- Opciones de despliegue: transformers (pipeline image-classification), onnxruntime en servidor, onnxruntime-web y transformers.js en navegador o Node.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| construction-progress-stage-classifier | 86,6 M | Clasificación de etapa constructiva (6 clases) | Apache 2.0 | Hugging Face, ONNX, navegador |
| facebook/dinov2-base (modelo base) | 86,6 M | Embeddings visuales genéricos | Apache 2.0 | Hugging Face |
| construction-site-safety-hazards (mismo autor) | no disponible | Detección de riesgos de seguridad en obra | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de nombres de categoría de Wikimedia Commons, que son ruidosos; la puntuación de test es un suelo, no una medida exacta.
- Los errores suelen ser de una etapa de diferencia (por ejemplo, cimentación frente a estructura).
- El modelo ve una foto a la vez: no compara visitas, no lee un cronograma ni mide porcentaje completado.
- Entrenado mayoritariamente con fotos de exterior; el interiorismo (tabiquería, instalaciones MEP) no es una clase disponible.
- No procesa lenguaje ni mantiene conversaciones; no debe usarse como modelo multimodal.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificación errónea en escenas ambiguas o no representativas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las licencias individuales de las fotos de Wikimedia Commons usadas en entrenamiento si se redistribuyen datos.
- Para producción, conviene validar el modelo con fotos del dominio concreto del proyecto, dado el posible desajuste entre Commons y las obras reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-progress-stage-classifier
- Demo en navegador: https://huggingface.co/spaces/constructelligence/construction-progress-stage-classifier
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Detector de seguridad del mismo autor: https://huggingface.co/constructelligence/construction-site-safety-hazards
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Colección de modelos del autor: https://huggingface.co/collections/constructelligence/construction-ai-open-models-and-benchmark-6b19cf9dd68000bcfe66f1c7
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Sitio del autor: https://constructelligence.co/
