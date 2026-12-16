# mobilint/YOLOv8l-face

## Resumen

YOLOv8l-face es un modelo de deteccion de rostros basado en la arquitectura YOLOv8 en su variante "large" (l), derivado del proyecto yolo-face de akanametov y distribuido por Mobilint como un artefacto cuantizado y compilado para su toolchain y aceleradores ARIES-RB. El modelo original se entrena para localizar caras en imagenes con bounding boxes, y esta version concreta se publica en formato MXQv7 (un formato propietario de Mobilint) con modos de ejecucion `single`, `multi`, `global4` y `global8`.

La relevancia de esta ficha radica en que no es un checkpoint generativo de proposito general, sino un modelo de vision por computador optimizado para despliegue en hardware especifico. El repositorio ocupa 0,5 GB y el artefacto MXQ pesa 48.591.272 bytes. La evaluacion publicada por el autor reporta un `hard_ap` de 0,87674 sobre WIDER FACE (3226 muestras), con una retencion del 98,7 % respecto al modelo de referencia.

La licencia GPL-3.0 condiciona fuertemente su uso en productos comerciales cerrados, y la ausencia de pesos en formatos estandar (safetensors, ONNX, GGUF) limita su portabilidad fuera del ecosistema Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8l (variante large de YOLOv8), deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | Cuantizacion propia del toolchain Mobilint (variante `c0923-nobc`); no se detallan bit-widths |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo original de yolo-face usa pesos PyTorch/ONNX |

## Arquitectura y entrenamiento

YOLOv8l-face es un detector de objetos de una sola etapa basado en la familia YOLOv8 de Ultralytics, adaptado por akanametov (proyecto yolo-face) para la tarea especifica de deteccion de rostros. La variante "l" (large) emplea un backbone CSPDarknet con modulos C2f y una cabeza de deteccion desacoplada (anchor-free) que predice simultaneamente cajas y clases. El modelo original se entrena sobre conjuntos de datos de deteccion facial como WIDER FACE, con aumentos de datos propios de la familia YOLO.

La version publicada por Mobilint no incluye los pesos originales en PyTorch ni ONNX: se distribuye unicamente como artefacto MXQv7 compilado para los aceleradores ARIES-RB de Mobilint, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que corresponden a distintas configuraciones de paralelismo o agregacion de inferencia en el hardware. El proceso de compilacion se realizo con el toolchain hash `2ce0bc8a4676` y la release check 1.5.1. No se documentan en la informacion disponible detalles sobre el numero de tokens, composicion del dataset de entrenamiento, ni si hubo etapas de ajuste fino o destilacion.

## Capacidades

- Deteccion de rostros en imagenes: localizacion de caras mediante bounding boxes, con metrica `hard_ap` reportada sobre WIDER FACE.
- Inferencia en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que permiten ajustar el esquema de paralelismo en hardware ARIES-RB.
- Ejecucion compilada para aceleradores Mobilint ARIES-RB mediante el formato MXQv7.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos de vision.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Control de acceso y verificacion de presencia: el modelo puede procesar fotogramas de camaras para detectar rostros y activar flujos de identificacion o apertura de puertas, aprovechando su `hard_ap` de 0,87674 en escenarios dificiles de WIDER FACE.
- Analitica de aforo y conteo de personas: integrado en pipelines de video, permite contar caras por frame en espacios comerciales o transporte publico; los modos `global4` y `global8` facilitan el procesamiento por lotes en hardware ARIES-RB.
- Anonimizacion automatica de rostros: en pipelines de publicacion de video o imagenes, el detector localiza caras para aplicar desenfoque o pixelado antes de difundir el contenido.
- Moderacion de contenido en plataformas: deteccion de rostros para marcar imagenes que requieren revision humana o para aplicar politicas de privacidad.
- Sistemas de videovigilancia en el borde (edge): al estar compilado para ARIES-RB, puede desplegarse en dispositivos de borde con aceleracion dedicada, reduciendo la dependencia de la nube.
- Preprocesado para reconocimiento facial: como etapa previa a un modelo de embeddings faciales, el detector recorta las regiones de interes para alimentar al reconocedor.
- Automatizacion de flujos de fotografia: en aplicaciones de edicion o catalogacion, el modelo permite agrupar y recortar automaticamente retratos en lotes de imagenes.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| hard_ap | 0,87674 | WIDER FACE (3226 muestras, val/all-3226) | widerface/widerface-hard-ap@1 |
| Retencion hard_ap | 98,705 % | WIDER FACE | respecto al modelo de referencia |
| Release check | 1.5.1 | run `20261205T102842Z-c7813b56` | toolchain `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de easy_ap, medium_ap, latencia ni throughput. Tampoco se comparan resultados con otros detectores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa 48.591.272 bytes (aproximadamente 46,3 MiB), lo que sugiere un modelo compacto, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: el modelo esta compilado para aceleradores Mobilint ARIES-RB; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni AMD.
- Cabe en GPU consumer: no disponible; la distribucion es para hardware ARIES-RB, no para GPU de proposito general.
- Opciones de despliegue: toolchain Mobilint con libreria `mobilint` y formato MXQv7. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM y no aplican a este detector).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8l-face (este) | no disponible | no aplica | hard_ap 0,87674 en WIDER FACE | GPL-3.0 | MXQv7 para ARIES-RB |
| YOLOv8l-face original (akanametov/yolo-face) | no disponible | no aplica | no disponible en la informacion | no disponible | PyTorch/ONNX en GitHub |
| RetinaFace | no disponible | no aplica | no disponible en la informacion | no disponible | pesos publicos en distintos repos |
| SCRFD | no disponible | no aplica | no disponible en la informacion | no disponible | pesos publicos en distintos repos |

La comparativa se limita a senalar la existencia de alternativas de la misma categoria (detectores faciales); no se dispone de datos numericos de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso comercial o distribucion de productos derivados obliga a liberar el codigo fuente bajo la misma licencia, lo que puede ser incompatible con productos cerrados.
- Formato propietario MXQv7: no hay pesos en safetensors, ONNX ni GGUF, por lo que el modelo no es portable a otros runtimes sin pasar por el toolchain de Mobilint.
- Dependencia de hardware ARIES-RB: la inferencia esta ligada a los aceleradores Mobilint; no se documenta ejecucion en GPU estandar.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los detectores faciales suelen presentar sesgos de rendimiento segun iluminacion, oclusion, resolucion y demografia, pero no se documentan metricas desagregadas.
- Riesgo de falsos positivos y negativos en escenarios de oclusion o caras de muy baja resolucion, coherente con la metrica `hard_ap` reportada.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin capacidades linguisticas).
- Caveat para produccion: la evaluacion se limita a `hard_ap` sobre WIDER FACE; no se reportan metricas de latencia, throughput ni comportamiento en dominios distintos al de entrenamiento.
- El modelo card no documenta el proceso de entrenamiento, la composicion del dataset ni el numero de parametros, lo que dificulta evaluar su reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8l-face
- Repositorio fuente yolo-face: https://github.com/akanametov/yolo-face
- Archivo de modelos Mobilint (arxiv_folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv8l_face
