# edwinsalcedo/blpr-models

## Resumen

BLPR es un conjunto de checkpoints YOLO para un pipeline de deteccion y reconocimiento de matricula de vehiculos (license plate recognition). El repositorio lo publica el usuario edwinsalcedo y contiene dos detectores: `lpd.pt`, un YOLO26n que localiza vehiculos y matriculas en dos clases (`car` y `plate`), y `lpr.pt`, un YOLO26x que detecta caracteres y marcas de matricula en 32 clases. Ambos se cargan mediante la libreria Ultralytics y forman parte del sistema BLPR descrito en un articulo de MICAI 2026.

El modelo no es un LLM ni un modelo generativo: es un par de detectores de objetos orientados a vision por computador. Su relevancia radica en que aborda el reconocimiento de matriculas bajo variaciones de punto de vista e iluminacion, con un mecanismo de respaldo basado en un modelo de vision-lenguaje (VLM) activado por confianza, segun el titulo de la publicacion asociada. El repositorio ocupa aproximadamente 0,1 GB y no registra descargas ni likes en el momento de la consulta.

La licencia es academica y restringe el uso comercial, lo que condiciona su adopcion en produccion sin permiso previo por escrito de los titulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics); `lpd.pt` basado en YOLO26n y `lpr.pt` basado en YOLO26x |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BLPR Academic Research License (`blpr-academic-research`); uso comercial requiere permiso escrito |
| Formato de pesos | checkpoints `.pt` de Ultralytics (`lpd.pt`, `lpr.pt`) |

## Arquitectura y entrenamiento

El pipeline se compone de dos detectores YOLO en cascada. El primer checkpoint, `lpd.pt`, es un detector YOLO26n con dos clases (`car` y `plate`) que localiza vehiculos y matriculas. El segundo, `lpr.pt`, es un detector YOLO26x con 32 clases correspondientes a caracteres y marcas de matricula, que se aplica sobre las regiones de matricula detectadas para leer el texto. La combinacion de un modelo nano para la localizacion y un modelo extra-large para el reconocimiento de caracteres sugiere un compromiso entre coste computacional en la etapa de deteccion y precision en la lectura.

La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de ajuste fino especificas. La publicacion asociada (MICAI 2026) propone un mecanismo de respaldo con un VLM guiado por confianza para robustecer el reconocimiento ante variaciones de punto de vista e iluminacion, pero los detalles de entrenamiento de los checkpoints no estan disponibles en la informacion proporcionada.

## Capacidades

- Deteccion de vehiculos y matriculas en imagenes (`lpd.pt`, clases `car` y `plate`).
- Deteccion de caracteres y marcas de matricula en 32 clases (`lpr.pt`).
- Reconocimiento de matriculas en pipeline de dos etapas (localizacion y lectura).
- Integracion con la libreria Ultralytics para inferencia y entrenamiento.
- Mecanismo de respaldo con VLM guiado por confianza, segun la publicacion asociada (no incluido en los checkpoints del repositorio).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Control de acceso en parkings: `lpd.pt` localiza la matricula y `lpr.pt` lee los caracteres para comparar contra una lista de vehiculos autorizados, con la ventaja de que el pipeline esta disenado para condiciones de iluminacion variables.
- Peajes y vias de pago automatico: la deteccion en dos etapas permite identificar el vehiculo y su matricula en una sola pasada de inferencia, reduciendo la latencia frente a pipelines con OCR generico.
- Auditoria de flotas: procesamiento por lotes de imagenes de vehiculos para extraer matriculas y registrar entradas y salidas en un sistema de gestion.
- Vigilancia y seguridad: analisis de grabaciones o imagenes fijas para localizar matriculas de interes, aprovechando el respaldo VLM cuando la confianza del detector de caracteres es baja.
- Investigacion academica en vision por computador: el repositorio y su licencia academica estan orientados a experimentacion y reproduccion de resultados del articulo MICAI 2026.
- Prototipos de movilidad y smart city: integracion en sistemas de conteo o clasificacion de trafico que requieran identificar vehiculos por matricula.
- Validacion de datasets de matriculas: uso de los checkpoints como etiquetadores automaticos para generar anotaciones preliminares en nuevos conjuntos de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los modelos (YOLO26n y YOLO26x) y el repo de 0,1 GB, la inferencia cabe holgadamente en GPU consumer, aunque no se especifican cifras.
- GPU recomendadas: no disponible; cualquier GPU compatible con Ultralytics (CUDA) o CPU para inferencia en tiempo no real.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de los checkpoints, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: Ultralytics (libreria nativa), exportacion a formatos soportados por Ultralytics (no detallados en la informacion disponible); descarga mediante `hf download edwinsalcedo/blpr-models lpd.pt lpr.pt --local-dir models`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el pipeline BLPR se apoya en la familia YOLO de Ultralytics, por lo que podria compararse con otros detectores YOLO de la misma libreria, pero no hay cifras publicadas que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLPR (`lpd.pt` + `lpr.pt`) | no disponible | no aplica | no disponible | BLPR Academic Research | Hugging Face (0 descargas) |
| Otros detectores YOLO de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 / comercial Ultralytics | Amplia |
| Modelos OCR genericos | no disponible | no aplica | no disponible | variable | Amplia |

## Limitaciones y advertencias

- Licencia academica: el uso comercial requiere permiso previo por escrito de los titulares; no es apta para produccion sin acuerdo.
- El acuerdo del dataset BLPR es independiente y regula el acceso y uso de los datos.
- No hay informacion sobre sesgos, composicion del dataset ni cobertura geografica de las matriculas soportadas.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de falsos positivos y errores de lectura de caracteres en condiciones adversas.
- El mecanismo de respaldo VLM descrito en la publicacion no forma parte de los checkpoints del repositorio, por lo que el pipeline completo requiere componentes adicionales no incluidos.
- El repositorio no registra descargas ni likes, lo que limita la evidencia de validacion por la comunidad.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/edwinsalcedo/blpr-models
- Repositorio BLPR y licencia: https://github.com/EdwinTSalcedo/BLPR/blob/main/LICENSE
- Publicacion: Auza Banegas, G. J., Calvimontes Vera, D. A., Condori Peredo, N. L., Salcedo, E., and Castro Sandoval, S. S. (2027). BLPR: Robust License Plate Recognition Under Viewpoint and Illumination Variations via Confidence-Driven VLM Fallback. *Advances in Soft Computing, MICAI 2026*, LNCS vol. 17150, pp. 458-484. https://doi.org/10.1007/978-3-032-44179-9_28
