# anan19990108/mayaku-n-det-qcs8550-htp

## Resumen

Mayaku Nano Detection es un modelo de deteccion de objetos de tipo "nano" (muy compacto) exportado y optimizado para ejecucion en el borde (edge AI). Detecta 365 categorias del dataset Objects365 a partir de una entrada RGB de 640 × 640 píxeles. El paquete, publicado por el usuario anan19990108 en Hugging Face, no contiene un transformer generativo sino un detector convolucional empaquetado en multiples formatos: ONNX FP32, TFLite de referencia (pesos FP16, E/S FP32), un contexto QNN para el HTP del SoC Qualcomm QCS8550 y una version TFLite INT8 (W8A8) para Linux aarch64.

El modelo resuelve el problema de desplegar deteccion de objetos de alta granularidad (365 clases) en hardware movil y de borde con aceleracion NPU. Su relevancia actual reside en que ofrece artefactos listos para el Qualcomm AI Runtime (QAIRT 2.47), con cuantizacion completa W8A8 y latencias medidas en el HTP del QCS8550, lo que facilita pipelines de vision por computador en dispositivos sin GPU dedicada.

La arquitectura subyacente es un detector convolucional (checkpoint `mayaku-n-det.pth` del zoo de modelos de Datamarkin Mayaku), con preprocesado y NMS ejecutados en el host. El repositorio tiene un tamano de 0.0 GB y 160 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector convolucional (checkpoint `mayaku-n-det.pth`, zoo Datamarkin Mayaku); no se especifica la topologia exacta (no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640 × 640 RGB) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (pesos TFLite de referencia), W8A8 INT8 (TFLite INT8) |
| Idiomas soportados | en (etiqueta de idioma del repo; las clases son etiquetas en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite (FP16 e INT8), contexto QNN (`context_qnn.bin`) |
| Entrada | Imagen RGB 640 × 640 |
| Clases | 365 categorias de Objects365 |
| Tamano de artefactos | ONNX FP32 21.10 MB; TFLite FP16 10.59 MB; QNN context 11.84 MB; TFLite INT8 5.74 MB |
| Hardware objetivo | Qualcomm QCS8550 HTP v73 (QAIRT 2.47); CPU para ONNX/TFLite |
| Postprocesado | Preprocesado y NMS en el host |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Se trata de un detector convolucional de objetos cuyo checkpoint original es `mayaku-n-det.pth`, procedente del zoo de modelos de Datamarkin Mayaku (revision `2026-11-03`), bajo licencia Apache-2.0. El modelo opera sobre imagenes de 640 × 640 píxeles y produce cajas, puntuaciones y clases para 365 categorias de Objects365.

El repositorio no documenta el numero de tokens, la composicion del dataset de entrenamiento ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicable a un detector). La innovacion tecnica destacable es el proceso de exportacion y cuantizacion: se ofrecen builds para ONNX Runtime (CPU), TFLite con delegado QNN para el HTP del QCS8550 y una variante INT8 W8A8 compilada con TFLite C 2.11.1 y QAIRT 2.47.0.260601. El preprocesado y el NMS se ejecutan fuera del grafo en el host.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640 × 640 píxeles.
- Clasificacion en 365 categorias de Objects365.
- Salida de cajas delimitadoras, puntuaciones de confianza y IDs de clase (documentadas en `detections.json`).
- Ejecucion en CPU via ONNX Runtime y en NPU (HTP v73 del QCS8550) via delegado QNN.
- Cuantizacion W8A8 completa con precision mantenida o ligeramente superior a la baseline flotante en el subconjunto evaluado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues mas alla de las etiquetas de clase en ingles.
- No dispone de modo "thinking", vision generativa ni audio.

## Casos de uso

- Vision embebida en dispositivos Android con QCS8550: el contexto QNN permite ejecutar inferencia en el HTP v73 sin GPU dedicada, adecuado para apps de camara o realidad aumentada que necesitan deteccion en tiempo real.
- Vigilancia y analitica de video en el borde: con 365 clases de Objects365 se pueden detectar personas, vehiculos, animales y objetos cotidianos en streams de camaras IP sin enviar video a la nube.
- Robotica movil y drones: el tamano reducido del artefacto (5.74 MB en INT8) y la latencia de ~2.7 ms p50 permiten integrar deteccion en bucles de control con requisitos estrictos de tiempo.
- Automatizacion de inventario y retail: deteccion de productos y objetos en estanterias usando las categorias de Objects365, ejecutandose en terminales de borde con Linux aarch64.
- Preprocesado en pipelines de vision industrial: el modelo puede actuar como etapa de deteccion previa a clasificadores o segmentadores mas pesados, reduciendo el coste computacional en la nube.
- Prototipado rapido en CPU: la version ONNX FP32 (21.10 MB) permite validar detecciones en portatiles sin acelerador antes de desplegar en el dispositivo final.
- Aplicaciones de accesibilidad: descripcion de escenas mediante deteccion de objetos en tiempo real en dispositivos moviles de gama media con NPU Qualcomm.

## Benchmarks y rendimiento

Resultados sobre el mismo subconjunto de 100 imagenes de COCO val2017, restringido a las 69 clases compartidas con Objects365. Mediciones de `Invoke` en Linux HTP TFLite con 10 calentamientos:

| Configuracion | AP | AP50 | AP75 | Invoke p50 (ms) | Invoke p95 (ms) |
|---|---|---|---|---|---|
| Baseline flotante | 0.3667 | 0.5022 | 0.3877 | 4.217 | 4.330 |
| Full INT8 | 0.3710 | 0.5137 | 0.3914 | 2.747 | 2.935 |

La cuantizacion INT8 no solo reduce latencia (~35 % menos en p50) sino que mantiene o mejora ligeramente las metricas de precision en este subconjunto. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a un detector) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU o NPU. El artefacto mas pequeno ocupa 5.74 MB (INT8), por lo que la huella de memoria es minima.
- GPU recomendadas: no se documentan; el diseno esta orientado a CPU y NPU Qualcomm.
- Cabe en hardware de consumo: si, en cualquier dispositivo con al menos unas decenas de MB de RAM libre; el objetivo principal es el SoC QCS8550.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite con delegado QNN (HTP v73), TFLite C 2.11.1 en Linux aarch64, QAIRT 2.47.
- Latencia: 2.747 ms p50 y 2.935 ms p95 en HTP TFLite INT8; 4.217 ms p50 y 4.330 ms p95 en baseline flotante (subconjunto de 100 imagenes).
- Throughput: no disponible de forma explicita; a partir de la latencia p50 INT8 se puede estimar del orden de 360 inferencias por segundo en el HTP, aunque el dato no se publica como tal.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, detectores nano de la familia YOLO (YOLOv8n, YOLO11n) cubren 80 clases de COCO, mientras que este modelo cubre 365 clases de Objects365, lo que amplia la granularidad pero no es directamente comparable en AP sobre el mismo conjunto de clases. No se dispone de datos de parametros, contexto ni latencias de esos modelos en la informacion disponible para establecer una comparacion cuantitativa rigurosa.

| Modelo | Clases | Formato | Licencia | Datos comparables |
|---|---|---|---|---|
| Mayaku Nano Detection | 365 (Objects365) | ONNX, TFLite, QNN | Apache-2.0 | AP 0.3710 (INT8, subconjunto 69 clases COCO) |
| Alternativas nano tipo YOLO | 80 (COCO) | ONNX, TFLite, etc. | varía (AGPL/GPL en algunos casos) | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Solo etiquetas en ingles; no hay soporte multilingue documentado.
- El rendimiento medido se limita a un subconjunto de 100 imagenes de COCO val2017 y a las 69 clases compartidas con Objects365; no hay evaluacion completa sobre las 365 clases.
- El repositorio no documenta sesgos del dataset de entrenamiento (Objects365) ni su distribucion geografica o demografica.
- Riesgo de falsos positivos y negativos inherente a un detector nano; la precision AP ~0.37 es moderada y puede no ser suficiente para aplicaciones de seguridad critica.
- La licencia Apache-2.0 permite uso comercial, pero se debe revisar `NOTICE` y `THIRD_PARTY_LICENSES.txt` por dependencias de terceros.
- La inferencia en HTP requiere hardware Qualcomm QCS8550 con QAIRT 2.47; no es portable a otras NPU sin recompilacion.
- El preprocesado y el NMS se ejecutan en el host, por lo que el rendimiento end-to-end depende tambien de la CPU.
- El enlace de descarga original del checkpoint (`mayaku-n-det.pth`) no estaba disponible en el momento de la verificacion segun la model card; la reproducibilidad del entrenamiento no esta garantizada.
- El ID de repositorio de la model card (`anan19990108/mayaku-n-det-htp`) difiere del ID del modelo consultado (`anan19990108/mayaku-n-det-qcs8550-htp`), lo que puede indicar un paquete relacionado o una redireccion; conviene verificar la revision concreta antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/mayaku-n-det-qcs8550-htp
- Model card de referencia (revision enlazada): https://huggingface.co/anan19990108/mayaku-n-det-htp/blob/05ea60ad7433b752ed7963f5e1ea756266ce9b01/README.md
- Repositorio del zoo de modelos Datamarkin Mayaku: https://github.com/emrahnazif/mayaku#models
- Ejemplo de inferencia Linux INT8: `./examples/LINUX_INT8.md` (dentro del repositorio)
- Ejemplos Android flotantes: `./examples/ANDROID.md` (dentro del repositorio)
- Resultados completos de evaluacion: `./evaluation/results.json` (dentro del repositorio)
- Configuracion de entrada/salida y postprocesado: `./config.json` (dentro del repositorio)
- Sumas de verificacion: `./SHA256SUMS` (dentro del repositorio)
