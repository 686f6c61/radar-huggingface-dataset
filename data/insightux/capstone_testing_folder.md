# InsightUX/capstone_testing_folder

## Resumen

InsightUX/capstone_testing_folder no es un modelo de lenguaje, sino un paquete de proyecto completo publicado en Hugging Face que contiene el codigo fuente de una aplicacion de escritorio para Windows, herramientas de evaluacion guiada, tests automatizados y un modelo ONNX de seguimiento ocular (gaze tracking) junto con un checkpoint de calibracion. Lo desarrolla el usuario InsightUX y se distribuye bajo licencia MIT.

El componente de aprendizaje automatico es `models/gaze_cnn_v4.onnx` (con datos externos) y su checkpoint `checkpoints/best_model_v4.pt`, orientados a estimar la direccion de la mirada a partir de la webcam. El repositorio resuelve el problema de reproducir un entorno de investigacion UX: incluye un lanzador guiado con 16 comprobaciones, calibracion y validacion con nueve objetivos, y un conjunto de pruebas de regresion con pytest.

Es relevante como ejemplo de empaquetado reproducible de un pipeline de investigacion con vision por computador en local, no como un modelo generativo. El tamano del repositorio es de aproximadamente 0,1 GB y no se proporcionan datos de arquitectura, parametros ni contexto del modelo CNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de seguimiento ocular (gaze), exportada a ONNX; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | ONNX (`models/gaze_cnn_v4.onnx` con datos externos) y checkpoint PyTorch (`checkpoints/best_model_v4.pt`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo de gaze. Se infiere del nombre de los ficheros (`gaze_cnn_v4.onnx`, `best_model_v4.pt`) que se trata de una red neuronal convolucional entrenada en PyTorch y exportada a ONNX para inferencia. No se especifican capas, resolucion de entrada, numero de parametros, dataset de entrenamiento, numero de tokens ni si se aplico algun tipo de ajuste fino o RLHF.

El resto del paquete corresponde a la aplicacion InsightUX: codigo fuente para Windows, instalacion con Python 3.11 y Microsoft Edge WebView2 Runtime, un lanzador guiado (`START_GUIDED_TESTING.cmd`), pruebas unitarias e de integracion con pytest, y un proxy opcional para Drishti AI que utiliza Gemini sin requerir clave de API del usuario.

## Capacidades

- Estimacion de la direccion de la mirada a partir de imagenes de webcam mediante el modelo ONNX de gaze.
- Calibracion del usuario y validacion con nueve objetivos.
- Evaluacion guiada con 16 comprobaciones, incluidas cinco pruebas unitarias y una de integracion (TC12/13).
- Grabacion de sesiones de navegacion de al menos 30 segundos con comprobaciones de tiempos y recursos.
- Gestion de participantes y perfiles dentro de la aplicacion.
- Generacion de informes en HTML y CSV (tablas 5.1 a 5.5) con evidencias asociadas.
- Integracion opcional con Drishti AI a traves de un proxy con Gemini.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Investigacion UX con seguimiento ocular: el modelo ONNX estima puntos de mirada sobre la pantalla y la aplicacion registra sesiones de navegacion para analizar atencion visual en interfaces.
- Validacion de calibracion en estudios con participantes: el flujo guiado exige recalibracion y validacion con nueve objetivos antes de registrar datos, lo que permite comprobar la fiabilidad de las mediciones.
- Reproduccion de experimentos academicos: el paquete incluye tests de regresion y comprobaciones de copia de codigo fuente, lo que facilita verificar que una instalacion nueva se comporta igual que la referencia.
- Evaluacion automatizada de pipelines de vision: las pruebas pytest y las comprobaciones TC12/13 permiten detectar regresiones en la captura y el procesamiento de imagenes sin intervencion humana.
- Auditoria de rendimiento de una aplicacion de escritorio: las comprobaciones de tiempos y recursos confirman que la recogida de datos se completa, aunque no imponen limites de velocidad ni de memoria.
- Prototipado de asistencia con IA en investigacion UX: Drishti AI puede consultarse a traves del proxy configurado sin que el usuario final gestione claves de API, util para resumir o interpretar sesiones.
- Docencia en vision por computador: el codigo fuente, el modelo ONNX y el checkpoint permiten estudiar un pipeline completo de captura, inferencia y evaluacion en un entorno Windows reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una CNN pequena exportada a ONNX y el repositorio completo ocupa 0,1 GB, por lo que es probable que quepa en GPU de consumo, aunque no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el modelo ONNX puede ejecutarse en CPU mediante ONNX Runtime.
- Requisitos de sistema: Windows, Python 3.11 con soporte Tcl/Tk, Microsoft Edge WebView2 Runtime, Chromium para Playwright y acceso a webcam.
- Opciones de despliegue: aplicacion de escritorio empaquetada con script de arranque (`START_GUIDED_TESTING.cmd`), entorno virtual con `requirements.txt` y pruebas mediante pytest.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de seguimiento ocular ni paquetes equivalentes de evaluacion UX.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo ni soporte multilingue.
- No se documentan sesgos, datos de entrenamiento ni metricas de error del modelo de gaze.
- Riesgo de alucinacion no aplicable al componente CNN, pero la integracion con Drishti AI (Gemini) si puede producir respuestas imprecisas.
- La aplicacion esta orientada exclusivamente a Windows; no se menciona soporte para Linux o macOS.
- Requiere descargar los ficheros reales del modelo y no los punteros de Git LFS, lo que puede provocar fallos si se clona sin LFS.
- Las comprobaciones de tiempos y recursos solo confirman que la recogida se completa; no garantizan velocidad ni consumo de memoria.
- El test de comparacion de copia de codigo fuente se omite si no existe la carpeta de referencia, por lo que la cobertura puede variar.
- Las rutas temporales largas de Windows pueden afectar a algunas pruebas.
- No se incluyen cuentas locales, sesiones ni calibraciones previas; los datos deben generarse de nuevo.
- El proxy de Drishti AI puede no estar disponible y debe marcarse como bloqueado en la guia si no responde.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/InsightUX/capstone_testing_folder
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
