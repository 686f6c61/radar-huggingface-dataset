# GarvItdby/trinetra-models

## Resumen
TriNetra ONNX models es un conjunto de modelos de vision por computador orientados a la deteccion de objetos en flujos de CCTV, publicado por el usuario GarvItdby bajo el paraguas de TriNetra, una herramienta de analitica de videovigilancia con enfoque de privacidad. El repositorio agrupa cuatro ficheros ONNX: dos detectores YOLO11n ajustados (armas y fuego/humo) en versiones FP32 y FP16, y un clasificador CNN experimental de accidentes en imagen fija.

El objetivo es servir como soporte de decision (no sustituto de operadores humanos) para sistemas que monitorizan camaras y necesitan alertar de armas, fuego, humo o posibles accidentes. Su relevancia practica esta en que los modelos se distribuyen ya exportados a ONNX con entradas y salidas documentadas, lo que facilita su integracion en pipelines de inferencia sin depender del framework original de entrenamiento.

El repositorio tiene un tamano declarado de 0.0 GB, sin descargas ni likes registrados en el momento de la consulta, y no publica datos de idiomas ni de parametros totales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics) para deteccion de objetos; CNN Keras pequena para clasificacion de accidentes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 y FP16 (los ficheros FP16 mantienen entradas y salidas en float32) |
| Idiomas soportados | no disponible |
| Licencia | Mixta: AGPL-3.0 para los YOLO11n ajustados; desconocida para `accident_cnn.onnx` |
| Formato de pesos | ONNX |

Detalle por fichero:

| Fichero | Tarea | Entrada | Salida | Licencia |
|---|---|---|---|---|
| `weapon_yolo11n_fp16.onnx` | Deteccion de gun, heavy-weapon, knife (knife poco fiable) | float32 [1,3,640,640] RGB 0..1, letterboxed | [1,7,8400] | AGPL-3.0 |
| `fire_smoke_yolo11n_fp16.onnx` | Deteccion de smoke, fire | float32 [1,3,640,640] RGB 0..1, letterboxed | [1,6,8400] | AGPL-3.0 |
| `weapon_yolo11n.onnx` / `fire_smoke_yolo11n.onnx` | Versiones FP32 de los anteriores | Igual | Igual | AGPL-3.0 |
| `accident_cnn.onnx` | Clasificador experimental de accidentes en imagen fija | float32 [1,250,250,3] RGB 0..255 | [1,2] | Desconocida |

## Arquitectura y entrenamiento
Los dos detectores se basan en YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, una arquitectura de deteccion de objetos en una sola etapa con backbone y cabeza de prediccion densa. La salida `[1,7,8400]` corresponde a 8400 anclas con 7 canales (4 de caja mas 3 clases en el modelo de armas) y `[1,6,8400]` a 8400 anclas con 6 canales (4 de caja mas 2 clases en el modelo de fuego/humo), coherente con entradas de 640x640.

Los pesos de armas se ajustaron con el conjunto `weapon-detection-m7qso` v16 de Roboflow Universe (CC BY 4.0), y los de fuego/humo con el dataset D-Fire de Venancio et al. 2022 (CC0 1.0, aunque algunas imagenes fuente conservan los terminos de sus proveedores). El clasificador `accident_cnn.onnx` es una CNN pequena de Keras entrenada a partir de un cuaderno publico de Kaggle sobre un conjunto de imagenes fijas de Kaggle. No se documentan hiperparametros, numero de epocas, aumentos de datos ni proceso de validacion en la informacion disponible.

## Capacidades
- Deteccion de objetos en imagen o fotograma de video con YOLO11n: clases gun, heavy-weapon y knife (esta ultima marcada como poco fiable por el autor).
- Deteccion de fuego y humo en imagen o fotograma.
- Clasificacion binaria experimental de accidentes en imagen fija de 250x250.
- Inferencia via runtime ONNX, sin dependencia del framework de entrenamiento.
- Entradas y salidas documentadas para integracion directa en pipelines de vision.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Monitorizacion de CCTV en tiempo real para alertas de armas: el detector `weapon_yolo11n` procesa fotogramas letterboxed a 640x640 y devuelve cajas con clase, permitiendo disparar alertas cuando aparece gun o heavy-weapon en una camara.
- Vigilancia de incendios en interiores o exteriores: `fire_smoke_yolo11n` detecta humo y fuego en fotogramas, util como primera senal para activar protocolos o notificar a seguridad.
- Triaje de grabaciones archivadas: ejecutar los detectores sobre fotogramas extraidos de video para localizar segmentos con armas o fuego y priorizar la revision humana.
- Control de accesos con analitica de riesgo: combinar la deteccion de armas con la de fuego/humo en un mismo pipeline para clasificar eventos por severidad.
- Clasificacion preliminar de accidentes en imagenes fijas: `accident_cnn.onnx` puede usarse como filtro experimental de dos clases sobre capturas de camara, siempre con revision humana posterior.
- Integracion en sistemas de privacidad por diseno: al ejecutarse en ONNX y sin componentes de reconocimiento facial, los modelos encajan en despliegues que procesan video localmente sin enviar imagenes a la nube.
- Prototipado rapido en borde: las versiones FP16 reducen el peso de los ficheros y permiten desplegar deteccion en dispositivos con recursos limitados manteniendo entradas y salidas en float32.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a `docs/metrics.md` del repositorio del proyecto para metricas medidas y modos de fallo, pero esos datos no aparecen en la model card.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; por el tamano nano de YOLO11n y entradas de 640x640, la inferencia cabe holgadamente en GPUs de consumo, aunque no se publican cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si (modelos YOLO11n en ONNX), pero sin datos confirmados por el autor.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), con soporte potencial en CPU y GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriNetra ONNX models (YOLO11n ajustados) | no disponible | no aplica | no disponible | AGPL-3.0 (YOLO11n) y desconocida (CNN) | Hugging Face, ONNX |
| YOLO11n base (Ultralytics) | no disponible en la informacion | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| YOLOv8n (Ultralytics) | no disponible en la informacion | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks ni de parametros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias
- La clase knife se marca explicitamente como poco fiable en el detector de armas.
- El clasificador `accident_cnn.onnx` es experimental y su licencia no esta confirmada; el autor indica que no debe reutilizarse fuera de TriNetra.
- Los modelos son soporte de decision, no sustituto de operadores humanos; no deben usarse como unica fuente para acciones criticas.
- Los pesos YOLO11n ajustados heredan la licencia AGPL-3.0 de Ultralytics, con las obligaciones de copyleft que ello implica para uso comercial o distribuido.
- El dataset de fuego/humo incluye imagenes fuente con terminos propios de sus proveedores, lo que puede afectar a la redistribucion.
- No se publican metricas de precision, recall ni modos de fallo en la model card; el autor remite a un documento externo.
- No hay informacion sobre sesgos, idiomas ni dominio de aplicacion mas alla de CCTV.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/GarvItdby/trinetra-models
- Ultralytics YOLO11 (licencia AGPL-3.0): https://github.com/ultralytics/ultralytics
- Dataset de armas en Roboflow Universe: weapon-detection-m7qso v16 (CC BY 4.0)
- Dataset D-Fire: Venancio et al. 2022 (CC0 1.0)
- Documento de metricas citado por el autor: `docs/metrics.md` en el repositorio del proyecto TriNetra (no se proporciona URL directa)
