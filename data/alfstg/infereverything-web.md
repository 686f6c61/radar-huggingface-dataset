# alfstg/infereverything-web

## Resumen

InferEverything web models es una coleccion de modelos ONNX empaquetados por el desarrollador independiente alfstg para alimentar la version de navegador de su aplicacion InferEverything, un demostrador de inferencia en cliente mediante WebGPU. No se trata de un modelo de lenguaje ni de un modelo unico entrenado desde cero, sino de un paquete de seis artefactos de vision por computador procedentes de terceros (Ultralytics, OpenCV, Google MediaPipe, HSEmotion, MiVOLO y OpenCLIP), exportados o convertidos a ONNX y, en varios casos, a float16 para reducir el peso de descarga.

El paquete cubre estimacion de pose corporal (YOLO11s-pose), deteccion de rostros (YuNet), malla facial de 468 puntos (MediaPipe Face Landmarker), reconocimiento de emociones (HSEmotion enet_b0_8_va_mtl), estimacion de edad y genero a partir de cara y cuerpo (MiVOLO v2) y embeddings de imagen y texto para clasificacion de complexiones corporales (CLIP ViT-B/32 LAION-2B). El repositorio ocupa 0,3 GB y la pagina web verifica cada fichero contra un SHA-256 declarado en `manifest.json` antes de usarlo; no se sube nada desde el navegador.

Su relevancia es acotada pero concreta: demuestra un pipeline completo de vision multimodal ejecutandose integramente en el navegador via ONNX Runtime WebGPU, sin backend. Es util como referencia de exportacion (incluye una adaptacion tecnica de MiVOLO para sustituir `F.fold` por una convolucion transpuesta agrupada equivalente) y como base para prototipos de analisis corporal y facial en cliente. No es un modelo generativo ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: CNN (YOLO11s-pose, YuNet, HSEmotion), grafo MediaPipe (Face Landmarker), transformer ViT (MiVOLO v2, CLIP ViT-B/32) |
| Parametros totales | no disponible (no se declara por componente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, sin contexto textual) |
| Tipos de cuantizacion | float16 en `yolo11s-pose.fp16.onnx`, `mivolo_v2.fp16.onnx` y `clip_vision.fp16.onnx`; precision original en `yunet.onnx`, `face_landmarker.task` y `emotion.onnx` |
| Idiomas soportados | no disponible (sin capacidades linguisticas; CLIP usa embeddings de texto en ingles para cuatro clases de complexion) |
| Licencia | mixta: AGPL-3.0 (YOLO11s-pose), MIT (YuNet, CLIP), Apache-2.0 (MediaPipe, HSEmotion), CC BY-NC 4.0 (MiVOLO v2) |
| Formato de pesos | ONNX (`.onnx`), MediaPipe task bundle (`.task`) y JSON auxiliar (`mivolo_v2.json`, `bmi_text.json`, `manifest.json`) |

## Arquitectura y entrenamiento

El paquete no entrena nada: agrega pesos preentrenados de terceros y los reexporta a ONNX para su ejecucion en WebGPU. YOLO11s-pose es un detector de un solo paso con cabeza de keypoints (17 puntos COCO) exportado con altura y anchura dinamicas en float16. YuNet es la CNN ligera de deteccion facial de OpenCV Zoo (version 2023mar) con entrada convertida a dinamica. MediaPipe Face Landmarker se incluye sin modificar y produce la malla facial de 468 vertices. HSEmotion `enet_b0_8_va_mtl` es una EfficientNet-B0 con cabezas multiples para ocho emociones mas valencia y activacion. MiVOLO v2 combina cara y cuerpo para estimar edad y genero. CLIP ViT-B/32 LAION-2B aporta la torre de imagen y los embeddings de texto de cuatro clases de complexion.

La innovacion tecnica documentada es la adaptacion de MiVOLO: su mecanismo de outlook attention usa `F.fold`, que el backend WebGPU de ONNX Runtime no soporta; el autor lo sustituye por la misma suma expresada como convolucion transpuesta agrupada, con salidas identicas. El autor declara que cada exportacion se valida contra el modelo PyTorch de origen (`web/export.py`) y que las salidas del navegador se comparan con la aplicacion Python (`web/app/parity.html`). No se publican detalles sobre datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, porque son modelos preentrenados de terceros.

## Capacidades

- Estimacion de pose corporal multi-persona con 17 keypoints (YOLO11s-pose).
- Deteccion de rostros en tiempo real (YuNet), con entrada dinamica.
- Malla facial densa de 468 puntos (MediaPipe Face Landmarker).
- Reconocimiento de ocho emociones faciales, mas prediccion continua de valencia y activacion (HSEmotion).
- Estimacion de edad y genero combinando region facial y corporal (MiVOLO v2).
- Extraccion de embeddings de imagen y comparacion con embeddings de texto de cuatro clases de complexion (CLIP ViT-B/32).
- Inferencia en cliente en el navegador mediante ONNX Runtime WebGPU, sin subir datos al servidor.
- Verificacion de integridad de cada fichero por SHA-256 antes de su uso.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Demostrador educativo de vision en navegador: la aplicacion InferEverything sirve como referencia de como cargar y ejecutar seis modelos ONNX en WebGPU con verificacion de integridad, util para quien quiera replicar el patron en su propio frontend.
- Analisis de forma fisica en cliente: combinando YOLO11s-pose, MiVOLO v2 y CLIP se puede estimar pose, edad aproximada y complexion sin enviar imagenes a un servidor, lo que reduce el riesgo de privacidad en aplicaciones de fitness o nutricion.
- Prototipos de analitica de aforo y comportamiento: YuNet y YOLO11s-pose permiten contar personas y detectar posturas en retransmisiones o grabaciones dentro del navegador, sin infraestructura de GPU en servidor.
- Filtros y efectos faciales: la malla de 468 puntos de MediaPipe y la deteccion de emociones de HSEmotion sirven para animar avatares o aplicar efectos reactivos a la expresion del usuario en tiempo real.
- Investigacion en interaccion humano-computador: el paquete permite recoger senales de valencia y activacion facial junto con pose corporal en estudios con consentimiento, ejecutando todo en el dispositivo del participante.
- Validacion de exportaciones ONNX: los scripts `web/export.py` y `web/app/parity.html` sirven como plantilla para verificar que una exportacion a ONNX (incluida la sustitucion de operadores no soportados por WebGPU) reproduce fielmente el modelo PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada; el repositorio completo ocupa 0,3 GB, por lo que la huella en memoria de los pesos es del orden de cientos de MB, inferior al tamano del repo por el empaquetado.
- GPU: al ejecutarse en el navegador mediante WebGPU, requiere un navegador con soporte WebGPU (Chrome o Edge recientes, Safari 18+) y una GPU integrada o dedicada compatible; no se documentan modelos concretos.
- GPU de consumo: el diseno apunta a GPUs de consumo e integradas, dado que el objetivo es la inferencia en cliente; no se publican requisitos minimos ni modelos validados.
- Despliegue: ONNX Runtime Web con backend WebGPU; tambien puede ejecutarse en servidor con ONNX Runtime, pero no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InferEverything web models | Paquete ONNX de vision (pose, rostro, emocion, edad, CLIP) | no disponible | no aplica | Mixta (AGPL-3.0, MIT, Apache-2.0, CC BY-NC 4.0) | Hugging Face, 0 descargas |
| YOLO11s-pose (Ultralytics) | Deteccion de pose | no disponible en la informacion | no aplica | AGPL-3.0 | Repositorio Ultralytics |
| MediaPipe Face Landmarker (Google) | Malla facial | no disponible en la informacion | no aplica | Apache-2.0 | Google AI Edge |
| MiVOLO v2 (iitolstykh) | Edad y genero | no disponible en la informacion | no aplica | CC BY-NC 4.0 | Hugging Face |

La comparativa se limita a los componentes de origen, ya que el paquete no tiene un equivalente directo como conjunto; no se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- La licencia es mixta y la mas restrictiva condiciona el conjunto: MiVOLO v2 es CC BY-NC 4.0, por lo que el paquete no puede usarse comercialmente tal cual; YOLO11s-pose es AGPL-3.0, lo que impone obligaciones de copyleft en servicios en red.
- La estimacion de edad y genero (MiVOLO) y el reconocimiento de emociones (HSEmotion) son tareas sensibles: pueden producir sesgos demograficos y su uso en decision automatizada sobre personas plantea riesgos legales y eticos (RGPD, AI Act).
- La deteccion de emociones a partir de expresion facial no mide estados internos de forma fiable; no debe usarse para diagnostico ni para evaluacion de personas.
- El modelo no genera texto ni razona: no admite tool calling, agentes ni contexto conversacional.
- La precision depende de la calidad de las exportaciones; aunque el autor declara paridad con PyTorch, no se publican metricas de error.
- Requiere un navegador con WebGPU; en entornos sin soporte el paquete no funciona.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se declaran idiomas ni datos de entrenamiento propios, por lo que no hay garantias de generalizacion mas alla de los modelos originales.

## Enlaces

- Hugging Face: https://huggingface.co/alfstg/infereverything-web
- Repositorio GitHub: https://github.com/alfonsostg/InferEverything
- Demo web: https://alfonsosantiago.me/InferEverything/
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- OpenCV Zoo YuNet: https://github.com/opencv/opencv_zoo
- Google MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- HSEmotion (A. Savchenko): https://github.com/HSE-asavchenko/face-emotion-recognition
- MiVOLO v2: https://huggingface.co/iitolstykh/mivolo_v2
- OpenCLIP (LAION-2B): https://github.com/mlfoundations/open_clip
