# edwinsalcedo/blpr_lpd

## Resumen

BLPR (`edwinsalcedo/blpr_lpd`) es un repositorio de checkpoints YOLO entrenados para deteccion de matricula de vehiculo dentro del pipeline BLPR (licence plate detection and recognition). Lo publica el autor edwinsalcedo como parte del trabajo academico "BLPR: Robust License Plate Recognition Under Viewpoint and Illumination Variations via Confidence-Driven VLM Fallback" (MICAI 2026, LNCS vol. 17150). El repositorio agrupa dos pesos: `lpd.pt`, un detector YOLO26n de vehiculos y matriculas con dos clases (`car` y `plate`), y `lpr.pt`, un detector YOLO26x de caracteres con 32 clases de caracteres y marcas de matricula.

El problema que aborda es la lectura de matriculas en condiciones degradadas de punto de vista e iluminacion, combinando deteccion clasica con un mecanismo de fallback a un VLM guiado por confianza. Por la naturaleza del modelo (deteccion de objetos, no un LLM), esta ficha se centra en sus especificaciones como detector y en su encaje en pipelines de vision por computador, no en contexto, cuantizacion de LLM ni capacidades generativas.

Es relevante ahora porque los modelos de deteccion especializados de pocos parametros siguen siendo la via mas eficiente para tareas de OCR estructurado en produccion, reservando modelos generativos solo para los casos ambiguos que el detector marca con baja confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO (Ultralytics): `lpd.pt` basado en YOLO26n y `lpr.pt` basado en YOLO26x |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BLPR Academic Research License (`blpr-academic-research`); uso comercial requiere permiso escrito previo |
| Formato de pesos | checkpoints PyTorch `.pt` (Ultralytics) |
| Tarea (pipeline) | object-detection |
| Clases | `lpd.pt`: 2 (`car`, `plate`); `lpr.pt`: 32 (caracteres y marcas de matricula) |
| Tamano del repositorio | 0,1 GB |
| Libreria | ultralytics |
| Descargas | 195 |
| Likes | 0 |
| Fecha de creacion | 2026-12-15 |
| Fecha de actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

El repositorio contiene dos detectores independientes de la familia YOLO (Ultralytics). El primero, `lpd.pt`, es un YOLO26n (variante nano) que localiza vehiculos y matriculas con dos clases. El segundo, `lpr.pt`, es un YOLO26x (variante extra grande) que detecta caracteres individuales y marcas de matricula repartidos en 32 clases. La combinacion de un detector ligero para localizar la region de interes y un detector de mayor capacidad para los glifos es un patron habitual en pipelines OCR de dos etapas.

El trabajo asociado propone un esquema de reconocimiento robusto frente a variaciones de punto de vista e iluminacion mediante un fallback a un VLM activado por confianza: cuando la confianza de la deteccion de caracteres cae por debajo de un umbral, la region se deriva a un modelo de vision-lenguaje. La model card no detalla el numero de imagenes de entrenamiento, la composicion del dataset, las tecnicas de aumento ni si hubo etapas de ajuste fino adicionales; esos datos deben consultarse en el articulo citado.

## Capacidades

- Deteccion de vehiculos y de matriculas en imagen (`lpd.pt`, clases `car` y `plate`).
- Deteccion de caracteres de matricula y marcas de matricula en 32 clases (`lpr.pt`).
- Encadenamiento en pipeline de dos etapas: localizacion de la matricula y posterior lectura de glifos.
- Integracion con el ecosistema Ultralytics (carga directa de checkpoints `.pt`, inferencia por linea de comandos y API Python).
- Mecanismo de fallback a VLM guiado por confianza descrito en el articulo asociado (no implementado en los checkpoints en si).
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Control de acceso en parkings y garajes: `lpd.pt` localiza la matricula y `lpr.pt` extrae los caracteres; con el par de checkpoints se puede construir un lector de matricula en tiempo real sobre video de camaras fijas.
- Peaje y gestion de trafico: deteccion de vehiculos y lectura de matricula en imagenes de camaras de carretera, donde la variacion de iluminacion y angulo es la norma y el fallback a VLM cubre los casos de baja confianza.
- Auditoria de flotas y logistica: registro automatico de matriculas en accesos a muelles de carga, con almacenamiento de la lectura y la confianza asociada para revision manual posterior.
- Verificacion documental: comprobacion de que la matricula visible en una fotografia de vehiculo coincide con la declarada en un formulario o parte de siniestro.
- Analisis forense y de videovigilancia: extraccion de matriculas de fotogramas concretos para busqueda retrospectiva, aprovechando que el detector nano es lo bastante ligero para procesar lotes grandes de imagenes.
- Investigacion academica en reconocimiento de matricula: reproduccion de los resultados del articulo MICAI 2026 usando exactamente los checkpoints publicados, con la opcion de sustituir la etapa de fallback por otro VLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (mAP, precision, recall, exactitud de lectura de matricula) ni comparaciones numericas; los resultados del sistema completo deben consultarse en el articulo citado (DOI 10.1007/978-3-032-44179-9_28).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano del repositorio (0,1 GB para ambos checkpoints) y las variantes YOLO26n y YOLO26x, la inferencia cabe holgadamente en GPUs de consumo; `lpd.pt` (nano) es apto incluso para CPU en lotes pequenos.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para inferencia en tiempo real; para procesamiento por lotes de alto volumen, A100 o H100 no aportan ventaja significativa frente a una RTX 4090 en un modelo de este tamano.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; el cuello de botella sera el pipeline de video, no la memoria.
- Opciones de despliegue: Ultralytics (CLI y API Python), exportacion a ONNX, TensorRT y OpenVINO mediante las utilidades de Ultralytics, y despliegue como servicio detras de FastAPI o similar. No hay soporte nativo de vLLM, llama.cpp ni Ollama, que no aplican a detectores YOLO.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| BLPR (`edwinsalcedo/blpr_lpd`) | YOLO26n + YOLO26x en dos etapas | 2 (`car`, `plate`) y 32 (caracteres) | BLPR Academic Research (uso comercial con permiso) | Hugging Face, 195 descargas |
| YOLOv8 / YOLO11 preentrenados (Ultralytics) | Detector generico | 80 clases COCO (incluye `car` pero no `plate`) | AGPL-3.0 o licencia comercial Ultralytics | Ampliamente disponible |
| LPRNet y detectores OCR de matricula de la literatura | Deteccion + reconocimiento especifico de matricula | Variable segun dataset | Variable (MIT, Apache o academica) | Repositorios academicos y GitHub |

La ventaja de BLPR frente a un YOLO generico es que ya incluye la clase `plate` y un detector de caracteres especifico, evitando entrenamiento desde cero. Frente a otras soluciones academicas de LPR, aporta el esquema de fallback a VLM, aunque con una licencia restrictiva para uso comercial. No se dispone de datos numericos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia academica: el uso comercial requiere permiso escrito previo de los titulares de derechos; no es apta para productos comerciales sin gestion de licencia.
- El acceso y uso del dataset BLPR esta gobernado por un acuerdo separado, distinto de la licencia de los checkpoints.
- Los checkpoints estan entrenados para matriculas del dominio del dataset BLPR; el rendimiento en formatos de matricula de otros paises o regiones no esta documentado.
- No se publican metricas de precision ni de exactitud de lectura, por lo que el rendimiento en produccion debe validarse con un conjunto propio.
- El fallback a VLM descrito en el articulo no forma parte de los checkpoints: hay que implementarlo aparte si se quiere el comportamiento completo del sistema.
- Los detectores de caracteres pueden confundir glifos visualmente similares (por ejemplo, O/0, I/1, B/8) en condiciones de baja resolucion o desenfoque; se recomienda validacion por formato y checksum cuando exista.
- Repositorio con 0 likes y 195 descargas, creado y actualizado el mismo dia: no hay historial de mantenimiento ni comunidad que respalde su estabilidad.
- La model card menciona el comando `hf download edwinsalcedo/blpr-models`, que apunta a un ID de repositorio distinto del publicado (`edwinsalcedo/blpr_lpd`); conviene verificar la ruta correcta antes de automatizar descargas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/edwinsalcedo/blpr_lpd
- Licencia BLPR Academic Research: https://github.com/EdwinTSalcedo/BLPR/blob/main/LICENSE
- Repositorio BLPR en GitHub: https://github.com/EdwinTSalcedo/BLPR
- Articulo asociado (MICAI 2026, LNCS vol. 17150): https://doi.org/10.1007/978-3-032-44179-9_28
- Documentacion de Ultralytics: https://docs.ultralytics.com
