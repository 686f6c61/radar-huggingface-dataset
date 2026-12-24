# InsightUX/Insight_UX_1.0

## Resumen

InsightUX 1.0 es un sistema de seguimiento ocular basado en webcam que convierte cualquier portatil de consumo en una herramienta de investigacion de experiencia de usuario (UX). El modelo subido a Hugging Face (`InsightUX/Insight_UX_1.0`) es el componente central de estimacion de la mirada: una CNN binocular con backbone EfficientNet-B0 que procesa parches de ambos ojos junto con la pose de la cabeza y genera una prediccion de punto de mirada. El proyecto lo desarrolla el usuario InsightUX y se distribuye bajo licencia MIT.

El modelo resuelve el problema de obtener metricas de atencion visual (mapas de calor, linea temporal de fijaciones y ranking de elementos que captaron la mirada) sin hardware especializado de eye-tracking. El flujo completo es una aplicacion de escritorio local para Windows que captura la webcam, calibra al usuario y mapea la mirada a coordenadas de pantalla mediante una transformacion RBF. Es relevante porque democratiza la investigacion de UX a coste cero en hardware, aunque requiere calibracion obligatoria por persona y por configuracion.

El repositorio ocupa 1,5 GB e incluye el modelo exportado a ONNX (`models/gaze_cnn_v4.onnx` con su fichero `.onnx.data`), el checkpoint de PyTorch para fine-tuning, la definicion de arquitectura, las utilidades de calibracion/validacion y el codigo del navegador de sesiones. No se publican parametros totales ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN binocular con backbone EfficientNet-B0; entradas de parches de ambos ojos + pose de la cabeza; salida de punto de mirada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | no disponible (aplicacion con interfaz en ingles segun la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (`gaze_cnn_v4.onnx` + `.onnx.data`) y checkpoint PyTorch (`best_model_v4.pt`) |
| Pipeline en Hugging Face | image-classification |
| Tamano del repositorio | 1,5 GB |
| Libreria | ONNX (ejecucion con `onnxruntime`) |
| Plataforma de ejecucion | Aplicacion de escritorio local en Windows con Python 3.11 exacto |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional binocular de estimacion de mirada. Toma como entrada dos parches oculares (uno por ojo) y la pose de la cabeza, y utiliza un backbone EfficientNet-B0 para extraer caracteristicas antes de predecir el punto de mirada. El pipeline de preprocesamiento incluye normalizacion de parches oculares, estimacion de pose de la cabeza y correccion de iluminacion (`preprocessing/preprocessing_pipeline.py`).

La inferencia se ejecuta en ONNX Runtime y la prediccion del modelo se convierte en coordenadas de pantalla mediante un mapeo de calibracion RBF (`core/inference_pipeline.py`). La calibracion se realiza con 16 puntos y es obligatoria por persona y por configuracion; el proceso imprime correlaciones de calidad por eje (yaw frente a eje X de pantalla y pitch frente a eje Y) para verificar que el modelo percibe correctamente ambos ejes. No se dispone de datos sobre el numero de ejemplos de entrenamiento, la composicion del dataset ni si se uso RLHF/DPO (no aplica a un modelo de vision). El proyecto incluye herramientas de validacion (`python -m calibration.validate`) que miden el error real en pixeles con 9 puntos de prueba.

## Capacidades

- Estimacion binocular de la mirada a partir de video de webcam en tiempo real.
- Transformacion de la prediccion del modelo a coordenadas de pantalla mediante calibracion RBF.
- Generacion de mapas de calor superpuestos sobre capturas reales de la pagina web.
- Ranking de elementos de la pagina ordenados por tiempo/atencion captada.
- Linea temporal de fijaciones y permanencia (dwell timeline).
- Informe automatico de la sesion generado por el analisis del modelo y, opcionalmente, por un asistente de IA externo ("Drishti AI", que requiere una `GEMINI_API_KEY` del usuario).
- Validacion de calidad de calibracion con metricas por eje y error en pixeles.
- Fine-tuning posible a partir del checkpoint PyTorch incluido.
- No se documenta soporte de tool calling, agentes, modo thinking, vision general (solo parches de ojos y pose de cabeza) ni capacidades multilingues.

## Casos de uso

- Pruebas de usabilidad de paginas web: el investigador navega a la pagina objetivo, pulsa S para iniciar la captura y E para detenerla; el sistema genera un mapa de calor sobre capturas reales, util para detectar elementos ignorados o zonas calientes sin comprar un eye-tracker.
- Optimizacion de paginas de aterrizaje y diseno: el ranking de elementos por atencion permite comparar dos variantes de una misma pagina y decidir que bloques llevan la mirada del usuario.
- Evaluacion de materiales docentes o slides: el timeline de fijaciones revela si los alumnos miran las areas relevantes o se distraen con elementos secundarios.
- Investigacion academica de bajo presupuesto: la calibracion con correlation readout por eje y la validacion con error en pixeles permiten documentar la fiabilidad del instrumento en estudios formales.
- Analisis de publicidad o newsletters en pantalla: el flujo navega por URL, captura la pagina y produce un informe reutilizable como entregable para el cliente.
- Desarrollo y ajuste del propio modelo: el checkpoint `best_model_v4.pt` permite reentrenar el estimador de mirada con datos propios (por ejemplo, distancias de pantalla o iluminacion especificas) y reexportarlo a ONNX.
- Integracion en pipelines de auditoria de UX a nivel interno: se puede automatizar la generacion del informe (heatmap + ranking + timeline) y despues procesarlo con el asistente de IA configurado con la clave del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente menciona metricas de ejemplo del valor informado en su propia calibracion (correlaciones r = +0.995 en horizontal y r = +0.883 en vertical), que son medidas del usuario concreto en su setup y no un benchmark comparativo del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo es EfficientNet-B0 binocular exportado a ONNX; por su tamano (repositorio de 1,5 GB, influido sobre todo por el checkpoint PyTorch y las dependencias) cabe sobradamente en cualquier GPU de escritorio o incluso en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; cualquier GPU consumer con soporte CUDA (por ejemplo RTX 3060 o superior) es mas que suficiente, y el modelo puede ejecutarse en CPU.
- Cabe en consumer GPU: si. Ademas, el checkout incluye dependencias pesadas (OpenCV, MediaPipe, PyTorch) que se usan para calibracion y fine-tuning, no para inferencia pura.
- Opciones de despliegue: aplicacion de escritorio en Windows con `browser_session.py`; inferencia con ONNX Runtime; browser embebido con pywebview (version fijada `4.4.1`) y captura con Playwright (Chromium); instalador Windows con PyInstaller/Inno Setup.
- Requisitos no hardware: webcam funcional, Windows (WebView2), Python 3.11 exacto (MediaPipe legacy face-mesh no existe en 3.12+), y calibracion por persona y setup.
- Latencia y throughput: no disponibles de forma explicita. La model card indica que la inferencia ONNX se ejecuta en tiempo real en una sesion de navegador, pero no da milisegundos por frame ni FPS.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables ni resultados cuantitativos frente a otras soluciones de gaze estimation (GazeCapture, MPIIFaceGaze u otras). La comparacion mas honesta que puede hacerse con los datos disponibles es funcional, no numerica:

| Aspecto | InsightUX 1.0 | Eye-trackers comerciales | Librerias de gaze estimation | Modelos fundacionales de vision |
|---|---|---|---|---|
| Coste de hardware | Webcam integrada (0 EUR) | 150-1000+ EUR | Variable, requiere modelo preentrenado | Variable |
| Calibracion | Obligatoria por persona y setup (16 puntos) | Obligatoria, simplificada | Habitualmente si | Habitualmente no |
| Precisicion | Depende de la calibracion; se mide en pixeles con `validate` | Alta y certificada | Variable | Variable |
| Integracion UX | Aplicacion completa (heatmap, timeline, ranking) | Software propietario del fabricante | Hay que construir la integracion | No especializada en mirada |
| Licencia | MIT | Propietaria | Segun libreria | Segun modelo |
| Disponibilidad | Repositorio en Hugging Face (0 descargas, 1 like) | Comercial | Amplia | Amplia |

## Limitaciones y advertencias

- Es una aplicacion de escritorio local, no un servicio hosteado: requiere webcam fisica, ventana nativa y captura a pantalla completa; no puede ejecutarse como Hugging Face Space.
- Dependencia estricta de Windows y Python 3.11 exacto; en Python 3.12+ falla por la API legacy de MediaPipe.
- Las versiones `pywebview==4.4.1` y `pythonnet==3.0.3` estan fijadas deliberadamente; actualizarlas provoca un bloqueo de la ventana y una inundacion de errores en la consola.
- La calibracion es obligatoria, personal y dependiente del setup (ojos, camera, tamano de pantalla, iluminacion, postura); si la correlacion por eje es baja, la model card advierte que el modelo no ve ese eje y recalibrar no lo soluciona.
- La precision real en pixeles depende del usuario y del setup; debe medirse antes de confiar en una sesion mediante `calibration.validate`. Existen resultados de correlacion de ejemplo (r = 0,995 horizontal, r = 0,883 vertical) pero corresponden a un usuario concreto y no garantizan rendimiento general.
- Riesgo de error por iluminacion, pose de la cabeza o distancias de visionamento distintas a las de calibracion; hay que recalibrar si cambian.
- La integracion de "Drishti AI" requiere una `GEMINI_API_KEY` propia del usuario y la envia a un servicio externo (Google Gemini); la clave no se incluye y no debe compartirse ni commitear.
- La captura de paginas y capturas usa Microlink, tambien con clave propia del usuario segun la model card.
- El modelo solo procesa parches de ojos y pose de la cabeza; no es un modelo de vision general ni de lenguaje, por lo que no debe usarse para tareas de clasificacion de imagenes distintas de la estimacion de mirada.
- Licencia MIT: permite uso comercial y modificaciones manteniendo el aviso de copyright; no impone restricciones por region ni por uso.
- No se documentan idiomas soportados; la interfaz y los informes estan en ingles segun la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada (los sesgos tipicos de eye-tracking con webcam dependen de la distribucion de usuarios y setups de calibracion, pero no hay datos publicados).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/InsightUX/Insight_UX_1.0
- Model card: https://huggingface.co/InsightUX/Insight_UX_1.0/blob/main/README.md
- Fichero ONNX del modelo: https://huggingface.co/InsightUX/Insight_UX_1.0/tree/main/models (ruta `models/gaze_cnn_v4.onnx` y `models/gaze_cnn_v4.onnx.data` segun la model card)
- Checkpoint PyTorch: https://huggingface.co/InsightUX/Insight_UX_1.0/tree/main/checkpoints (ruta `checkpoints/best_model_v4.pt`)
- Instrucciones de empaquetado: ruta `packaging/README.md` dentro del repositorio
- No se encontraron papers, blogs, demos ni repositorios adicionales en la busqueda web proporcionada.
