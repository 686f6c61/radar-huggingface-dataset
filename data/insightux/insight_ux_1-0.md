# InsightUX/Insight_UX_1.0

## Resumen

InsightUX 1.0 es un sistema de seguimiento ocular (eye-tracking) basado en webcam que convierte un portátil convencional en una herramienta de investigación UX. Lo desarrolla InsightUX y se distribuye como aplicación de escritorio local, no como demo alojada: requiere cámara física, ventana nativa y captura a pantalla completa, por lo que no puede ejecutarse como Hugging Face Space. El modelo publicado en el repositorio es la red neuronal de estimación de mirada que alimenta el sistema.

El componente principal es `models/gaze_cnn_v4.onnx`, una CNN binocular de estimación de mirada con backbone EfficientNet-B0 que combina parches de ambos ojos con la pose de la cabeza. Se exporta a ONNX para inferencia en local y se acompaña de un checkpoint PyTorch (`checkpoints/best_model_v4.pt`) para ajuste fino durante la calibración. El sistema completo añade un mapeo RBF de mirada a coordenadas de pantalla, captura de pantalla real del navegador y generación de informes con mapas de calor y líneas temporales de atención.

La relevancia del proyecto está en que sustituye hardware especializado de eye-tracking por una webcam de consumo, con una calibración obligatoria por persona y por configuración (16 puntos, aproximadamente un minuto). El repositorio ocupa 0,5 GB y se publica bajo licencia MIT. La información disponible no detalla el número de parámetros, la longitud de contexto ni los idiomas soportados, ya que no es un modelo de lenguaje sino un clasificador de imagen orientado a una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN binocular de estimacion de mirada con backbone EfficientNet-B0 (parches de ambos ojos + pose de cabeza) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (interfaz en ingles; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`gaze_cnn_v4.onnx` + `.onnx.data`) y checkpoint PyTorch (`best_model_v4.pt`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional binocular de estimacion de mirada. Usa EfficientNet-B0 como backbone y recibe como entrada parches normalizados de ambos ojos junto con la estimacion de pose de la cabeza; el pipeline de preprocesamiento (`preprocessing/preprocessing_pipeline.py`) se encarga de la normalizacion de parches, la estimacion de pose y la correccion de iluminacion. La salida del modelo se transforma en coordenadas de pantalla mediante un mapeo de calibracion RBF implementado en `core/inference_pipeline.py`.

No se documentan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a esta tarea). El flujo de calibracion ajusta finamente el checkpoint PyTorch por persona y configuracion, y el script `calibration/calibrate.py` exporta el modelo resultante a ONNX. La calibracion imprime una lectura de calidad con correlaciones por eje (por ejemplo, `r = +0.995` en horizontal y `r = +0.883` en vertical en el ejemplo de la model card), lo que permite detectar si el modelo no esta viendo un eje concreto.

## Capacidades

- Estimacion de mirada en tiempo real a partir de imagen de webcam, con seguimiento binocular y correccion por pose de cabeza.
- Calibracion por persona y por configuracion mediante 16 puntos, con validacion opcional de 9 puntos que reporta el error real en pixeles.
- Generacion de mapas de calor de atencion superpuestos a capturas reales de la pagina.
- Linea temporal de permanencia (dwell timeline) y lista ordenada de elementos de la pagina que retuvieron la mirada.
- Navegador de investigacion integrado con busqueda en Google y carga de URL directa.
- Integracion con Drishti AI para generacion de informes asistidos, usando la clave `GEMINI_API_KEY` del propio usuario.
- Captura de pantalla mediante runtimes de Chrome/Microlink incluidos en `screenshots/`.
- No soporta tool calling, agentes multi-paso ni procesamiento de lenguaje: es un modelo de vision para una tarea acotada.

## Casos de uso

- Investigacion UX en equipos pequenos: un disenador puede abrir una pagina en el navegador de InsightUX, calibrar y obtener un mapa de calor real de donde mira un usuario, sin contratar servicios de eye-tracking.
- Test de usabilidad presencial: durante una sesion moderada, el investigador lanza la captura con la tecla S y obtiene al pulsar E un informe con mapa de calor, timeline y ranking de elementos, lo que reduce el trabajo de analisis posterior.
- Evaluacion de jerarquia visual de landing pages: el ranking de elementos que retuvieron la mirada permite comprobar si el CTA principal o el titular captan atencion antes que el resto de bloques.
- Comparativa A/B de disenos: al ejecutar sesiones separadas sobre dos variantes de una misma pagina y comparar mapas de calor y tiempos de permanencia, se obtiene evidencia cuantitativa de que version concentra mejor la atencion.
- Docencia e investigacion academica: al ser local, con licencia MIT y sin hardware especializado, encaja en laboratorios con presupuesto limitado que necesiten recoger datos de atencion visual de forma reproducible.
- Analisis de legibilidad y densidad de contenido: la timeline de permanencia ayuda a detectar zonas de la pagina donde la mirada se dispersa o se detiene demasiado, senal de confusion o de exceso de texto.
- Prototipado interno de producto: equipos que iteran sobre wireframes o prototipos web pueden validar rapidamente si los elementos clave reciben atencion antes de pasar a pruebas con usuarios reales a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento documentada es la calidad de calibracion por eje que imprime `calibration/calibrate.py`, con valores de ejemplo (`r = +0.995` horizontal, `r = +0.883` vertical) que no constituyen un benchmark comparable entre modelos.

## Requisitos de hardware

- Entorno: Windows obligatorio (usa WebView2 mediante el backend WinForms de pywebview) y Python 3.11 exacto, porque la API legacy de face-mesh de mediapipe que usa el proyecto no existe en Python 3.12 o superior.
- Webcam funcional y captura a pantalla completa; el sistema no funciona en servidores ni en entornos sin camara fisica.
- VRAM estimada: no disponible. El backbone es EfficientNet-B0 y el repositorio completo ocupa 0,5 GB, por lo que la inferencia ONNX es ligera, pero no se publican cifras de VRAM ni de latencia.
- GPU recomendadas: no disponible. No se documenta si la inferencia se ejecuta en CPU o GPU, ni que proveedor de ejecucion ONNX se usa en produccion.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del backbone, pero no se confirma en la informacion disponible.
- Opciones de despliegue: aplicacion de escritorio local con ONNX Runtime; se incluye un instalador de Windows (`insightux-setup-2.0.0-updated.exe`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Dependencias criticas: `pywebview==4.4.1` y `pythonnet==3.0.3` fijadas deliberadamente; versiones mas nuevas congelan la ventana y llenan la consola con errores `AccessibilityObject.Bounds.Empty.Empty.Empty.Empty...`. El binario de Playwright se instala aparte con `python -m playwright install chromium`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de estimacion de mirada por webcam, ni datos de rendimiento que permitan establecer una comparacion rigurosa con alternativas como las soluciones comerciales de eye-tracking o librerias genericas de face-mesh.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InsightUX 1.0 | no disponible | no aplica | no disponible | MIT | Hugging Face + instalador Windows |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La calibracion es obligatoria, por persona y por configuracion: no se puede copiar de otro usuario, y hay que repetirla si cambian la iluminacion, la postura o la posicion de la camara.
- Si la correlacion por eje es baja, la propia herramienta advierte de que el modelo no esta viendo ese eje y que recalibrar no lo soluciona; la precision vertical puede ser notablemente peor que la horizontal.
- Dependencia fuerte de Windows y Python 3.11: no hay soporte documentado para macOS, Linux ni versiones recientes de Python.
- Requiere webcam, ventana nativa y captura a pantalla completa; no es desplegable como servicio alojado ni como Hugging Face Space.
- El proyecto depende de la API legacy de face-mesh de mediapipe, lo que limita su mantenimiento a largo plazo si esa API desaparece.
- Drishti AI necesita una `GEMINI_API_KEY` propia del usuario; no se incluye ninguna clave con InsightUX.
- La model card esta redactada en ingles y no documenta sesgos demograficos, robustez frente a gafas, tonos de piel o condiciones de iluminacion adversas.
- No se documentan riesgos de alucinacion porque el modelo no genera lenguaje; los informes asistidos por IA dependen de un modelo externo (Gemini) y heredan sus limitaciones.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de las dependencias (mediapipe, pywebview, Playwright, OpenCV) antes de distribuirlo en producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InsightUX/Insight_UX_1.0
- Instalador de Windows (InsightUX 2.0.0): https://huggingface.co/InsightUX/Insight_UX_1.0/resolve/main/packaging/dist_installer/insightux-setup-2.0.0-updated.exe
- Repositorio para clonar (segun la model card): https://huggingface.co/<your-username>/insightux
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos publicas.
