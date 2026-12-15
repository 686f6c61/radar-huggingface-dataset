# Intel/worker-safety-detection

## Resumen

Worker Safety Detection es un modelo de deteccion de objetos desarrollado por Intel, orientado a la verificacion del cumplimiento de equipos de proteccion individual (EPP) en entornos laborales. Detecta dos clases concretas: `safety_jacket` (chaleco de alta visibilidad, clase 0) y `safety_helmet` (casco de seguridad, clase 1). No es un modelo de lenguaje ni un transformer generativo: es un detector de objetos en formato OpenVINO IR exportado desde Intel Geti, la plataforma de entrenamiento de vision por computador de Intel.

El modelo se distribuye como OpenVINO IR en precision FP32, listo para inferencia en CPU, GPU y NPU de Intel sin pasos adicionales de conversion. Su relevancia practica radica en que permite desplegar vigilancia de seguridad laboral en el edge con hardware Intel, integrándose con DLStreamer (`gvadetect`, `gvawatermark`) para construir pipelines de video en tiempo real. El repositorio ocupa aproximadamente 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos (modelo Geti exportado a OpenVINO IR); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32 (distribuido); variante INT8 disponible en el directorio INT8 de Intel Edge AI Resources |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`model.xml` + pesos binarios) |
| Clases detectadas | `safety_jacket` (clase 0), `safety_helmet` (clase 1) |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU (Intel) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un detector de objetos entrenado con Intel Geti sobre imagenes de seguridad laboral y exportado como OpenVINO IR. La model card no detalla la arquitectura interna (backbone, cabezas de deteccion, resolucion de entrada) ni el numero de parametros. El modelo base es "Worker Safety Gear Detection", publicado en el repositorio Intel Edge AI Resources y entrenado con Geti.

El IR exportado por Geti incorpora el post-procesado y las etiquetas de forma interna, de modo que `gvadetect` autodetecta el tipo de modelo y no requiere un fichero `model-proc` JSON externo. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional.

## Capacidades

- Deteccion de objetos de dos clases EPP: chaleco de alta visibilidad y casco de seguridad.
- Inferencia en CPU, GPU y NPU de Intel mediante OpenVINO.
- Integracion con DLStreamer mediante `gvadetect` y visualizacion con `gvawatermark`.
- Post-procesado y etiquetas embebidos en el propio IR (sin `model-proc` externo).
- Procesamiento de video en pipeline GStreamer (`filesrc`, `decodebin3`, `videoconvert`, `openh264enc`, `mp4mux`).
- Deteccion de no cumplimiento: la ausencia de detecciones esperadas en personas detectadas indica incumplimiento de EPP.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Seguridad en obras de construccion: verificar que todos los trabajadores llevan casco y chaleco antes de entrar en zonas activas, procesando el video de camaras fijas con `gvadetect` en GPU o NPU.
- Cumplimiento en almacenes: aplicar politicas de EPP en muelles de carga y zonas de carretillas elevadoras mediante pipelines DLStreamer sobre video en directo.
- Monitorizacion de zonas industriales: escaneo continuo de cumplimiento en puntos de entrada de instalaciones, con inferencia en CPU cuando no hay GPU disponible.
- Generacion automatizada de alertas e informes de incidentes: emitir avisos cuando no se detecten `safety_helmet` o `safety_jacket` asociados a personas detectadas.
- Analisis forense de video grabado: procesar `test_video.avi` o grabaciones almacenadas para auditar el cumplimiento EPP a posteriori.
- Despliegue en edge con hardware Intel: ejecutar el detector en equipos con CPU, GPU integrada o NPU sin necesidad de GPU dedicada, gracias al formato OpenVINO IR.
- Integracion en pipelines de video GStreamer: encadenar deteccion, marca de agua y codificacion H.264 para generar video anotado (`output_dlstreamer.mp4`) en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la model card; el repo ocupa 0,1 GB en FP32.
- GPU recomendadas: GPU integradas o dedicadas de Intel compatibles con OpenVINO; el ejemplo usa `device=GPU`.
- CPU: soportada (`device=CPU`); NPU soportada (`device=NPU`, con `batch-size=1` y `nireq=4` recomendados).
- Cabe en hardware consumer Intel: si, al ser un IR FP32 de ~0,1 GB ejecutable en CPU, GPU integrada y NPU.
- Opciones de despliegue: OpenVINO, DLStreamer (`gvadetect`), pipelines GStreamer; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles; se menciona que la variante INT8 ofrece mayor throughput.
- Requisitos de software: Python 3.11+, OpenVINO GenAI, DLStreamer (guia de instalacion en Ubuntu), entorno virtual con `--system-site-packages`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de EPP ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Solo detecta dos clases (`safety_jacket`, `safety_helmet`); no cubre otros EPP como guantes, gafas o calzado.
- La ausencia de deteccion se interpreta como incumplimiento, lo que puede generar falsos positivos por oclusiones, angulos de camara o condiciones de iluminacion adversas.
- No se dispone de datos sobre sesgos del dataset de entrenamiento (demografia, condiciones de captura, tipos de obra).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de falsos positivos/negativos en deteccion.
- La model card no documenta metricas de precision (mAP, recall) ni umbrales recomendados mas alla de `threshold=0.4` en el ejemplo.
- La validacion previa se realizo con el stack de desarrollo RC1; pueden existir diferencias con versiones estables.
- Licencia MIT: permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio.
- El modelo esta orientado a hardware Intel; el rendimiento en otros aceleradores no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/worker-safety-detection
- Intel Edge AI Resources (modelo base FP32): https://github.com/open-edge-platform/edge-ai-resources/blob/main/models/FP32/worker-safety-gear-detection.zip
- Directorio de modelos INT8: https://github.com/open-edge-platform/edge-ai-resources/tree/main/models/INT8
- Intel Geti: https://geti.intel.com/
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
