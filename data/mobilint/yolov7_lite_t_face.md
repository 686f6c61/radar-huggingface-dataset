# mobilint/YOLOv7_lite_t_face

## Resumen

YOLOv7_lite_t_face es un modelo de deteccion de rostros basado en la arquitectura YOLOv7, derivado del proyecto de codigo abierto yolov7-face de derronqi y publicado por mobilint como artefacto compilado para su plataforma de aceleracion ARIES-RB. No es un modelo de lenguaje: es un detector de objetos especializado en caras, exportado en formato ONNX y empaquetado en MXQv7, el formato propietario de mobilint para su toolchain de compilacion.

El modelo esta pensado para ejecutarse sobre el hardware de mobilint (ARIES-RB) en modos single, multi, global4 y global8, lo que sugiere despliegue en escenarios de inferencia por lotes o con paralelismo de nucleos. La evaluacion publicada se limita a un unico metrica sobre el conjunto de validacion de WIDER FACE: hard_ap de 0,69896 sobre 3226 muestras, con una retencion del 98,14 % respecto al modelo de referencia.

Su relevancia es acotada: no aporta innovacion algorítmica (es una variante de YOLOv7-lite-t con cabeza de deteccion de caras) y su utilidad practica depende de disponer del toolchain y el hardware de mobilint. La licencia GPL-3.0 impone obligaciones copyleft relevantes para integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7 (variante lite-t) con cabeza de deteccion de rostros, derivada de yolov7-face |
| Parametros totales | no disponible (peso MXQ de 1 856 286 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto MXQv7 implica compilacion cuantizada para ARIES-RB, pero no se detalla el esquema |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (tag), MXQv7 (artefacto compilado en aries-rb/) |
| Pipeline | object-detection |
| Modos soportados | single, multi, global4, global8 |
| Tamano del artefacto | 1 856 286 bytes |
| SHA-256 | d488607dc3926e9e3ce257eb6d6a932ca8d6e1be7631b3520ba3e1b0b5ad77d7 |

## Arquitectura y entrenamiento

El modelo sigue la familia YOLOv7 en su variante lite-t, una configuracion reducida orientada a baja latencia, adaptada para deteccion de rostros mediante la cabeza y el pipeline de entrenamiento de yolov7-face. La informacion disponible no detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de aumento especificas, aunque el origen (yolov7-face) apunta a entrenamiento sobre WIDER FACE y conjuntos auxiliares habituales en deteccion facial.

No se documenta el proceso de entrenamiento, el numero de imagenes, las epochs, ni si hubo destilacion o pruning para llegar a la variante lite-t. Lo unico verificable es el proceso de compilacion y evaluacion de mobilint: release check 1.5.1, run 20261205T091459Z-100c9949, toolchain 2ce0bc8a4676, con inferencia en modo "all" y evaluacion sobre widerface/val/all-3226.

## Capacidades

- Deteccion de rostros en imagenes, con salida de cajas delimitadoras y puntuaciones de confianza segun el pipeline object-detection.
- Ejecucion en cuatro modos de despliegue: single, multi, global4 y global8, orientados a distinto grado de paralelismo o agrupacion de inferencias.
- Exportacion ONNX, lo que permite inspeccion y potencial reutilizacion fuera del ecosistema mobilint.
- Compilacion a MXQv7 para el acelerador ARIES-RB de mobilint.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector visual.
- No se documentan capacidades de seguimiento entre frames, landmarks faciales, estimacion de edad/genero ni reconocimiento de identidad.

## Casos de uso

- Control de acceso y presencia: el detector puede localizar rostros en fotogramas de camara para activar flujos de verificacion o conteo de personas, aprovechando su tamano reducido (1,86 MB) para ejecucion en dispositivos embebidos con ARIES-RB.
- Anonimizacion de caras en video: integrado en un pipeline de preprocesado que detecta rostros antes de aplicar desenfoque o pixelado, con el modo multi para procesar varios frames o resoluciones en paralelo.
- Analisis de aforo en comercios: deteccion de caras como proxy de personas en imagenes de camaras fijas, con los modos global4/global8 para agrupar inferencias y reducir overhead por frame.
- Preprocesado para modelos de reconocimiento facial: el detector actua como etapa de region proposal que recorta caras antes de pasarlas a un modelo de embedding o verificacion.
- Filtrado de contenido en plataformas UGC: deteccion automatica de rostros en imagenes subidas por usuarios para aplicar politicas de privacidad o moderacion antes de la publicacion.
- Investigacion en deteccion facial en entornos edge: como baseline reproducible con metrica hard_ap publicada sobre WIDER FACE val (3226 muestras) para comparar variantes lite-t compiladas.
- Automatizacion de catalogado fotografico: etiquetado de imagenes con presencia de caras en archivos historicos, ejecutando el modelo en lote con el modo multi.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Protocolo |
|---|---|---|---|---|
| hard_ap | 0,69896 | WIDER FACE val | 3226 | widerface/widerface-hard-ap@1 |
| Retencion hard_ap | 98,14 % | WIDER FACE val | 3226 | respecto al modelo de referencia del release check |

No se han publicado resultados de easy_ap, medium_ap, latencia ni throughput en la informacion disponible. Tampoco hay comparacion con otros detectores en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 1,86 MB, lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: el modelo esta compilado para ARIES-RB de mobilint; no se documenta soporte en A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: no confirmada. La version ONNX podria ejecutarse en cualquier runtime ONNX (CPU o GPU), pero no se aportan datos de rendimiento en esas plataformas.
- Opciones de despliegue: toolchain de mobilint con modos single, multi, global4 y global8; runtime ONNX para el artefacto exportado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv7_lite_t_face (mobilint) | Detector de rostros | 1,86 MB (MXQv7) | Imagen (resolucion no disponible) | hard_ap 0,69896 en WIDER FACE val | GPL-3.0 | Hugging Face + repo arxiv mobilint |
| yolov7-face (derronqi) | Detector de rostros | no disponible | Imagen | no disponible en esta ficha | no disponible | GitHub |
| YOLOv5-face | Detector de rostros | no disponible | Imagen | no disponible en esta ficha | no disponible | GitHub |
| RetinaFace | Detector de rostros | no disponible | Imagen | no disponible en esta ficha | no disponible | Repos publicos |

La comparativa se limita a la categoria; no hay datos de rendimiento de los alternativas en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier distribucion o integracion en producto derivado obliga a liberar el codigo bajo la misma licencia; revisar compatibilidad antes de uso comercial.
- Dependencia del ecosistema mobilint: el artefacto principal (MXQv7) requiere el toolchain y el hardware ARIES-RB; el ONNX puede no reproducir el mismo rendimiento ni el mismo hard_ap.
- Evaluacion limitada: solo se publica hard_ap sobre WIDER FACE val; no hay easy_ap, medium_ap, ni evaluacion en dominios distintos (caras pequenas, oclusion, baja iluminacion).
- Riesgo de falsos positivos y negativos en escenas con caras parcialmente ocluidas o de muy baja resolucion, inherente a detectores ligeros type lite-t.
- Sesgos: no se documenta la composicion demografica del dataset de entrenamiento, por lo que no se puede evaluar sesgo por genero, edad o etnia.
- Sin informacion sobre cuantizacion exacta, no se puede garantizar la precision numerica tras la compilacion MXQv7.
- Modelo sin mantenimiento documentado: descargas y likes a 0 en el momento de la consulta; creado y actualizado el 2026-12-16.
- No apto para tareas fuera de deteccion de caras: no es un modelo multimodal ni linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv7_lite_t_face
- Repo de origen (yolov7-face): https://github.com/derronqi/yolov7-face
- Repositorio arxiv de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv7_lite_t_face
