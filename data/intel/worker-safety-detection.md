# Intel/worker-safety-detection

## Resumen

Worker Safety Detection es un modelo de deteccion de objetos desarrollado por Intel y publicado en Hugging Face, orientado a la verificacion de equipos de proteccion individual (EPI) en entornos industriales. Detecta dos clases concretas: chaleco de alta visibilidad (`safety_jacket`, clase 0) y casco de seguridad (`safety_helmet`, clase 1). Cuando en un fotograma no se detecta el EPI esperado sobre una persona, se interpreta como un incumplimiento de la normativa de seguridad.

El modelo se distribuye como OpenVINO IR en precision FP32, listo para inferencia en CPU, GPU y NPU de Intel sin pasos adicionales de conversion. Procede de Intel Geti, la plataforma de entrenamiento con anotacion asistida de Intel, y esta pensado para su uso dentro de pipelines de video con DLStreamer (elemento `gvadetect`). No es un modelo generativo ni un LLM: es un detector visual especializado, de ahi que su ficha se centre en despliegue, latencia y precision de deteccion y no en capacidades linguisticas.

Su relevancia practica esta en el despliegue en el borde (edge): al ejecutarse sobre hardware Intel con OpenVINO, permite montar sistemas de monitorizacion de seguridad en obra, almacen o planta sin depender de GPU dedicadas ni de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB y la licencia es MIT, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos (familia no especificada; exportado desde Intel Geti a OpenVINO IR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32 (publicado); variante INT8 disponible en el directorio INT8 de Intel Edge AI Resources |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`model.xml` + binarios); no se publican safetensors ni GGUF |
| Clases detectadas | `safety_jacket` (0), `safety_helmet` (1) |
| Framework de origen | Intel Geti |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU y NPU de Intel |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (no se especifica si es una familia YOLO, SSD, Faster R-CNN u otra). Lo que si se documenta es el flujo de produccion: el modelo se entreno con Intel Geti sobre imagenes de seguridad laboral y se exporto a OpenVINO IR en FP32. El artefacto exportado incorpora internamente el post-procesado y las etiquetas de clase, de modo que DLStreamer autodetecta el tipo de modelo y no requiere un fichero `model-proc` JSON externo.

No se han publicado datos sobre el numero de imagenes de entrenamiento, la composicion del dataset, el esquema de aumento de datos ni si hubo ajuste fino posterior. Tampoco se documentan innovaciones tecnicas mas alla de la propia cadena de exportacion de Geti a OpenVINO y de la disponibilidad de una variante INT8 para mayor throughput.

## Capacidades

- Deteccion de dos clases de EPI: chaleco de alta visibilidad y casco de seguridad.
- Deteccion de objetos por fotograma con cajas delimitadoras y puntuacion de confianza (el ejemplo usa un umbral de 0,4).
- Inferencia sobre video en tiempo real mediante el elemento `gvadetect` de DLStreamer, con superposicion de cajas mediante `gvawatermark`.
- Ejecucion en CPU, GPU y NPU de Intel a traves de OpenVINO.
- Integracion en pipelines de GStreamer con exportacion de resultados en formato MP4 anotado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.
- No dispone de capacidades multilingues; las etiquetas de clase estan en ingles.

## Casos de uso

- Seguridad en obra: verificar que todos los trabajadores llevan casco y chaleco antes de entrar en zonas activas. El modelo se ejecuta sobre el flujo de camaras de acceso con `gvadetect` y emite alertas cuando falta el EPI esperado.
- Cumplimiento en almacenes: aplicar politicas de EPI en muelles de carga y zonas de carretillas elevadoras, procesando video en el borde con hardware Intel y sin enviar imagenes a la nube.
- Monitorizacion de zonas industriales: escaneo continuo de cumplimiento en puntos de entrada de la planta, con la variante INT8 para maximizar fotogramas por segundo en CPU.
- Generacion automatizada de informes de incidentes: registrar eventos cuando no se detecta `safety_helmet` o `safety_jacket` sobre personas detectadas, alimentando un sistema de ticketing o un panel de control.
- Prototipado rapido en el borde: al distribuirse como OpenVINO IR FP32 listo para usar, permite validar un caso de uso de seguridad en CPU o NPU sin entrenamiento previo ni conversion de formato.
- Integracion en soluciones de videovigilancia existentes: el pipeline de GStreamer con `filesrc`, `decodebin3` y `gvadetect` encaja en infraestructuras de video ya basadas en GStreamer/DLStreamer.
- Analisis offline de grabaciones: procesar videos almacenados para auditar el cumplimiento de EPI en turnos pasados y comparar con los registros de incidentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, precision/recall por clase), latencia ni throughput.

## Requisitos de hardware

- Inferencia en CPU, GPU y NPU de Intel mediante OpenVINO; no requiere GPU dedicada.
- El modelo FP32 esta listo para produccion en CPU y GPU; la variante INT8 ofrece mayor throughput.
- Para NPU se recomienda `batch-size=1` y `nireq=4` segun la model card.
- El repositorio ocupa unos 0,1 GB, por lo que el peso en disco es minimo; la VRAM/RAM necesaria depende del backend y del tamano de lote, no especificado.
- Opciones de despliegue: OpenVINO Runtime, DLStreamer (pipeline de GStreamer con `gvadetect` y `gvawatermark`) y scripts Python con Python 3.11 o superior.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de EPI ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo detecta dos clases (`safety_jacket` y `safety_helmet`); no cubre otros EPI como guantes, gafas o calzado de seguridad.
- La ausencia de deteccion se interpreta como incumplimiento, pero el modelo no esta documentado para distinguir entre una persona sin EPI y un fallo de deteccion (falso negativo), lo que puede generar falsas alertas.
- No se han publicado metricas de precision ni de sesgo; el rendimiento real en dominios distintos al dataset de entrenamiento (iluminacion, angulos, oclusiones) es desconocido.
- El umbral de confianza del ejemplo (0,4) es un valor de partida, no un valor calibrado; en produccion conviene ajustarlo con datos propios.
- Etiquetas y documentacion en ingles; no hay soporte multilingue.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de los artefactos descargados desde Intel Edge AI Resources.
- Depende del ecosistema OpenVINO y DLStreamer; el despliegue fuera de hardware Intel no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/worker-safety-detection
- Intel Edge AI Resources (modelo base y variante INT8): https://github.com/open-edge-platform/edge-ai-resources
- Intel Geti: https://geti.intel.com/
- Script de descarga y cuantizacion: https://huggingface.co/Intel/worker-safety-detection/resolve/main/export_and_quantize.sh
- Pagina corporativa de Intel: https://www.intel.com/content/www/us/en/homepage.html
- Centro de descargas de Intel: https://www.intel.fr/content/www/fr/fr/download-center/home.html
