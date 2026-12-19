# constructelligence/construction-progress-stage-classifier

## Resumen

Construction progress stage classifier es un modelo de clasificacion de imagenes desarrollado por Constructelligence, un proyecto especializado en IA abierta para el sector AEC (arquitectura, ingenieria y construccion). Se trata de un fine-tuning de facebook/dinov2-base, un vision transformer de 86,6 millones de parametros, que clasifica una fotografia de obra en una de seis categorias: preparacion del terreno, cimentacion, estructura, envolvente, edificio terminado u "other".

El modelo resuelve un problema concreto de monitorizacion de obra: etiquetar y ordenar fotografias de proyecto por fase constructiva sin necesidad de camaras 360 grados, drones ni modelos BIM. Basta una fotografia convencional, por ejemplo tomada con un movil, para obtener una etapa como salida. Esta disenado como bloque de construccion para sistemas de seguimiento de progreso, no como un tracker completo.

Su relevancia practica radica en que se distribuye en formatos ligeros (ONNX de 73 MB en cuantizacion de 4 bits y version completa en safetensors) y puede ejecutarse en el navegador con transformers.js sin enviar imagenes a ningun servidor, lo que facilita su integracion en flujos de inspeccion y documentacion de obra con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv2-base, fine-tuned) |
| Parametros totales | 86.589.702 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen 224x224 px, tensor pixel_values [N, 3, 224, 224]) |
| Tipos de cuantizacion | ONNX full precision y ONNX q4 (4 bits, 73 MB) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX (model.onnx y model_q4.onnx) |

## Arquitectura y entrenamiento

El modelo parte de facebook/dinov2-base, un vision transformer preentrenado con aprendizaje autosupervisado por Meta AI, y se ha sometido a un fine-tuning supervisado para clasificacion de imagenes en seis clases. La entrada se preprocesa con redimensionado del lado corto a 256 px (bicubico), recorte central a 224x224 y normalizacion con media y desviacion estandar de ImageNet.

Los datos de entrenamiento proceden de fotografias de Wikimedia Commons de categorias relacionadas con construccion, mapeadas a etapas segun el nombre de la categoria. Se excluyeron las fotografias en blanco y negro. La evaluacion se realizo sobre categorias de Wikimedia Commons que el modelo nunca vio en entrenamiento, con particion por categoria para evitar que fotos casi duplicadas de una misma obra aparecieran en train y test. No se dispone de informacion sobre el numero exacto de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino con regularizacion especifica.

## Capacidades

- Clasificacion de imagenes de obra en seis clases: site_earthworks, foundation, structure, envelope, finished_building y other.
- Deteccion de fotografias que no corresponden a una etapa constructiva (vehiculos, herramientas, personas, escenas no relacionadas) mediante la clase "other".
- Funcionamiento con fotografias convencionales de exterior, sin requerir camaras 360 grados, drones ni modelos BIM.
- Ejecucion en navegador y en Node.js mediante transformers.js con el modelo ONNX cuantizado a 4 bits.
- Ejecucion en servidor con onnxruntime o con la libreria transformers de Python.
- Inferencia offline sin envio de datos a servicios externos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision para clasificacion.

## Casos de uso

- Etiquetado y ordenacion de fotografias de obra: el modelo asigna una etapa a cada imagen, lo que permite clasificar automaticamente archivos de inspeccion y construir un archivo cronologico de proyecto sin revision manual.
- Deteccion de fotografias mal archivadas: al comparar la etapa predicha con la fase en la que se subio la imagen, se pueden identificar fotos asignadas al periodo equivocado en un sistema de documentacion.
- Linea temporal visual de un proyecto: procesando lotes de fotos por fecha, el modelo ayuda a reconstruir la secuencia de fases de una obra y a verificar que el avance documentado es coherente.
- Control de calidad documental en inspecciones: integrado en una aplicacion movil que sube fotos de campo, el modelo puede etiquetar cada imagen al instante y evitar que se mezclen fases en los informes.
- Clasificacion previa en pipelines de vision mayores: como primer filtro para separar imagenes de exterior de obra de otras imagenes antes de aplicar modelos mas costosos de deteccion de riesgos o de progreso.
- Demo y validacion en navegador sin infraestructura: con el ONNX q4 de 73 MB y transformers.js, se puede desplegar una herramienta de clasificacion que funciona en el cliente y cumple requisitos de privacidad al no enviar imagenes a servidores.
- Investigacion en monitorizacion de obra: como linea base reproducible con licencia Apache 2.0 para comparar metodos de clasificacion de etapas constructivas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Prueba | Metrica | Valor |
|---|---|---|
| Fotos held-out de Wikimedia Commons (categorias no vistas) | Macro-F1 sobre las 5 etapas | 0,734 |
| Fotos held-out de Wikimedia Commons (categorias no vistas) | Macro-F1 sobre las 6 clases (incluida "other") | 0,698 |
| ONNX q4 (73 MB) frente al modelo completo, 288 fotos | Coincidencia de respuesta | 95 % |
| ONNX q4 frente al modelo completo, 288 fotos | Diferencia de rendimiento | Aproximadamente 0,01 inferior |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en safetensors ocupa aproximadamente 0,35 GB en fp32 (86,6 M de parametros); en fp16 alrededor de 0,17 GB. El ONNX q4 ocupa 73 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve, dado el tamano reducido. Una RTX 3060, RTX 4060 o superior ejecuta la inferencia con holgura. En entornos de servidor, A100, H100 o L4 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de image-classification), onnxruntime en servidor, onnxruntime-web o transformers.js en navegador y Node.js. No se mencionan integraciones especificas con vLLM, Ollama o TGI, que no aplican a un modelo de clasificacion de imagenes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables especificos de clasificacion de etapas constructivas. Como referencia estructural, el modelo se basa en facebook/dinov2-base (86,6 M de parametros, licencia Apache 2.0 en su version original), que es el backbone sobre el que se ha ajustado y que no realiza esta tarea de clasificacion de etapas por si mismo.

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia |
|---|---|---|---|---|
| construction-progress-stage-classifier | 86,6 M | Imagen 224x224 | Clasificacion en 6 etapas de obra | Apache 2.0 |
| facebook/dinov2-base | 86,6 M | Imagen 224x224 | Backbone de vision autosupervisado, sin cabeza de clasificacion de etapas | Apache 2.0 (segun el modelo base) |
| Alternativas especificas de clasificacion de etapas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de nombres de categorias de Wikimedia Commons, que son ruidosas (por ejemplo, "Steel beams" mezcla vigas en estructura con vigas en un camion), por lo que la puntuacion de test debe interpretarse como un suelo mas que como una cifra exacta.
- Los errores suelen ser de una etapa de diferencia (por ejemplo, cimentacion frente a estructura).
- El modelo analiza una fotografia cada vez: no compara visitas, no lee un calendario de obra ni mide porcentaje de completado.
- Entrenado principalmente con fotos de exterior; los interiores y el acondicionamiento (placas de yeso, instalaciones MEP) no forman parte de las clases.
- Sesgos conocidos: no se documentan sesgos especificos mas alla del sesgo de las categorias de Wikimedia Commons, que pueden sobrerrepresentar ciertos tipos de obra o regiones.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se manifiesta como clasificaciones erroneas con alta confianza, especialmente en imagenes ambiguas o fuera de distribucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia.
- Caveat para produccion: el rendimiento en fotos reales de obra (moviles, condiciones de iluminacion variables) no esta cuantificado en la informacion disponible; conviene validar con un conjunto propio antes de desplegarlo en un flujo critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-progress-stage-classifier
- Demo en navegador: https://huggingface.co/spaces/constructelligence/construction-progress-stage-classifier
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Detector de seguridad de Constructelligence: https://huggingface.co/constructelligence/construction-site-safety-hazards
- Keystone AEC 27B (GGUF): https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- ConstructBench (dataset): https://huggingface.co/datasets/constructelligence/ConstructBench
- Sitio web de Constructelligence: https://constructelligence.co/
- Coleccion de modelos de Constructelligence: https://huggingface.co/collections/constructelligence/construction-ai-open-models-and-benchmark-6b19cf9dd68000bcfe66f1c7
