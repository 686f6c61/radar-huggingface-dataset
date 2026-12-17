# Guu3t/durianlens-v2-models

## Resumen

DurianLens v2.0 es un conjunto de pesos ONNX publicados por el usuario Guu3t que dan soporte a la aplicacion web https://durianlens.pages.dev, una herramienta de vision por computador que se ejecuta integramente en el navegador del cliente mediante `onnxruntime-web`. El paquete incluye tres modelos especializados en el analisis de durian tailandes: un detector YOLOv8n de durian completo a 320x320 y dos clasificadores ConvNeXt destilados (variante Tiny a 320x320 de 106 MB y variante Nano a 288x288 de 57 MB).

El modelo resuelve un problema de nicho: la clasificacion y deteccion automatica de durian en entornos sin servidor, aprovechando la inferencia local en el navegador para evitar el envio de imagenes a la nube. Su relevancia practica radica en que demuestra un patron de despliegue 100% cliente con modelos ONNX ligeros, un enfoque cada vez mas habitual para aplicaciones de vision en produccion con requisitos de privacidad o de coste cero en inferencia.

El repositorio ocupa 0,2 GB, no registra descargas ni likes en el momento de la consulta y se distribuye bajo licencia MIT. No se dispone de informacion sobre arquitectura detallada mas alla de los nombres de los ficheros, ni sobre datos de entrenamiento o resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (deteccion) y ConvNeXt-Tiny / ConvNeXt-Nano destilados (clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se especifica si hay FP16, INT8 u otras variantes) |
| Idiomas soportados | no disponible (modelos de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Resolucion de entrada | 320x320 (YOLOv8n y ConvNeXt-Tiny), 288x288 (ConvNeXt-Nano) |
| Tamano del repo | 0,2 GB |
| Pipeline | image-classification (etiqueta tambien object-detection) |

## Arquitectura y entrenamiento

El paquete combina dos familias de arquitecturas. Por un lado, un detector YOLOv8n a resolucion 320x320 para localizar durian completo en la imagen. Por otro, dos clasificadores basados en ConvNeXt, concretamente las variantes Tiny y Nano, que segun la model card han sido obtenidos mediante destilacion de conocimiento (knowledge distillation) a partir de un modelo mayor denominado "durian_v7". El sufijo "student" en los nombres de fichero confirma este esquema profesor-alumno.

No se proporcionan datos sobre el numero de tokens de entrenamiento (no aplica), la composicion del dataset, el numero de imagenes, las clases exactas del clasificador ni si se aplico aumento de datos o tecnicas de regularizacion especificas. Tampoco se detalla el proceso de destilacion (temperatura, funcion de perdida, capas supervisadas). La unica innovacion tecnica destacable es el propio enfoque de despliegue: modelos ONNX optimizados para ejecutarse en el navegador con `onnxruntime-web`, lo que implica tamanos reducidos (57-106 MB) y resoluciones de entrada moderadas (288-320 px) para mantener latencia baja en cliente.

## Capacidades

- Deteccion de objetos: localizacion de durian completo en imagenes mediante YOLOv8n a 320x320.
- Clasificacion de imagen: clasificacion de durian (posiblemente variedad, madurez o calidad, aunque las clases no se detallan) con ConvNeXt-Tiny y ConvNeXt-Nano destilados.
- Inferencia 100% en cliente: ejecucion en navegador via `onnxruntime-web`, sin backend.
- Modelos ligeros: variante Nano de 57 MB y Tiny de 106 MB para equilibrar precision y consumo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la vision por computador clasica.

## Casos de uso

- Clasificacion de durian en aplicaciones web sin backend: el modelo ConvNeXt-Nano (57 MB) puede cargarse en el navegador y clasificar imagenes subidas por el usuario sin enviar datos a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- Deteccion de durian completo en fotos de campo: el detector YOLOv8n a 320x320 permite localizar y contar durian en imagenes capturadas con movil, util para inventario rapido en plantaciones o puntos de venta.
- Control de calidad en comercio minorista: integrado en una PWA, el clasificador puede asistir en la categorizacion visual de durian en mostrador o en linea de empaque, con inferencia local en dispositivos de gama media.
- Demostraciones educativas de vision en navegador: el paquete sirve como ejemplo reproducible de despliegue ONNX con `onnxruntime-web` para cursos o talleres de IA en cliente.
- Filtrado previo en pipelines de analisis agricola: el detector puede actuar como primera etapa que recorta regiones de interes antes de un clasificador mas pesado ejecutado en servidor.
- Aplicaciones offline en zonas rurales: al no requerir conexion a un servidor de inferencia, los modelos pueden empaquetarse en una aplicacion instalable que funcione sin red en plantaciones o mercados.
- Prototipado rapido de productos de nicho: la licencia MIT y el formato ONNX facilitan reutilizar los pesos en otras aplicaciones de vision especializada sin friccion legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de fichero, el modelo Nano (57 MB) y el Tiny (106 MB) caben holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en navegador, por lo que el objetivo es CPU/WebGPU en cliente mas que GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (incluso integradas) y en CPU moderna, dado el reducido tamano de los pesos.
- Opciones de despliegue: `onnxruntime-web` en navegador (objetivo principal), `onnxruntime` en servidor, y potencialmente conversion a otros runtimes ONNX (TensorRT, OpenVINO) aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DurianLens v2.0 (este) | Deteccion + clasificacion de durian | no disponible (repo 0,2 GB) | 288-320 px | MIT | Hugging Face, ONNX |
| YOLOv8n generico | Deteccion de objetos | ~3,2 M (referencia publica de Ultralytics) | configurable | AGPL-3.0 / comercial | Ultralytics |
| ConvNeXt-Tiny generico | Clasificacion ImageNet | ~28 M (referencia publica) | 224-320 px | MIT (codigo) | timm / Hugging Face |

La comparativa es aproximada: los modelos genericos no estan especializados en durian y los datos de parametros de DurianLens no se han publicado. No se dispone de alternativas especializadas en durian comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo especializado en durian tailandes, su rendimiento fuera de ese dominio sera probablemente pobre.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en deteccion y clasificacion, especialmente con iluminacion adversa u oclusiones.
- Limitaciones de contexto o idioma: no aplica; son modelos de vision sin capacidades linguisticas. La resolucion de entrada fija (288-320 px) limita la deteccion de objetos pequenos.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque conviene verificar la procedencia de los datos de entrenamiento y de los modelos base (YOLOv8 tiene su propia licencia AGPL en Ultralytics, lo que puede afectar a los pesos derivados).
- Caveats para produccion: no se documentan metricas de precision, recall o mAP, ni el numero de clases del clasificador; el repositorio no registra descargas ni validacion de la comunidad, por lo que se recomienda evaluar exhaustivamente antes de uso productivo.
- El modelo esta orientado a inferencia en navegador; su uso en servidor requerira validar el rendimiento de los pesos ONNX en el runtime elegido.

## Enlaces

- Hugging Face: https://huggingface.co/Guu3t/durianlens-v2-models
- Aplicacion web: https://durianlens.pages.dev
- `onnxruntime-web`: https://onnxruntime.ai/docs/tutorials/web/
