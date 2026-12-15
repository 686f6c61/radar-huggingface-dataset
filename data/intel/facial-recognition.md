# Intel/facial-recognition

## Resumen

Intel/facial-recognition es un paquete de inferencia publicado por Intel en Hugging Face que compone dos modelos del Open Model Zoo para construir un sistema completo de reconocimiento facial: deteccion de rostros y re-identificacion mediante embeddings. No es un modelo generativo ni un transformer de lenguaje, sino un pipeline de vision por computador optimizado para el runtime OpenVINO y orientado a despliegues de analitica en el borde (edge AI), con casos de uso declarados como control de accesos, identificacion de personas VIP, busqueda forense y control de asistencia.

La deteccion la realiza face-detection-adas-0001, un detector SSD con entrada de 384x672 optimizado para camaras de automocion y vigilancia, mientras que face-reidentification-retail-0095 es una CNN compacta que proyecta cada rostro recortado a un vector de 256 dimensiones; la identidad se decide por similitud coseno entre embeddings. El paquete soporta precisiones FP32 y FP16 y puede ejecutarse sobre CPU, GPU integrada o NPU de Intel a traves de OpenVINO, e integra con el pipeline `gvadetect` + `gvaclassify` de DLStreamer.

Su relevancia actual radica en que ofrece una alternativa reproducible y de codigo abierto (licencia MIT) para biometria facial en hardware Intel, con scripts de descarga y cuantizacion incluidos, sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: SSD (face-detection-adas-0001) + CNN de embeddings (face-reidentification-retail-0095) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 384x672 en deteccion) |
| Tipos de cuantizacion | FP32, FP16 |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (.xml/.bin); modelos base en Caffe/PyTorch descargados desde Open Model Zoo |

## Arquitectura y entrenamiento

El pipeline encadena dos redes convolucionales independientes. La primera, face-detection-adas-0001, es un detector basado en SSD con entrada fija de 384x672 pixeles que devuelve cajas delimitadoras con puntuacion de confianza; el codigo de ejemplo aplica un umbral de confianza de 0,6. La segunda, face-reidentification-retail-0095, recibe el recorte del rostro redimensionado a su resolucion de entrada y produce un embedding normalizado de 256 dimensiones; la coincidencia contra una galeria se resuelve con similitud coseno y un umbral de 0,5 en el ejemplo proporcionado.

Ambos modelos provienen del Open Model Zoo de Intel y fueron desarrollados originalmente en Caffe y PyTorch respectivamente. La model card no documenta el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste fino o aprendizaje contrastivo; esos datos no estan disponibles en la informacion proporcionada. La innovacion practica del paquete es la orquestacion: un script `export_and_quantize.sh` descarga ambos modelos en FP16, y el codigo de ejemplo implementa enrolamiento incremental con identificadores numericos persistentes para cada persona detectada en video.

## Capacidades

- Deteccion de rostros humanos en imagenes y video con cajas delimitadoras y puntuacion de confianza.
- Extraccion de embeddings faciales de 256 dimensiones para re-identificacion.
- Enrolamiento incremental: asigna un ID numerico a cada nueva persona y lo recupera cuando vuelve a aparecer.
- Busqueda e identificacion contra una galeria conocida mediante similitud coseno.
- Procesamiento de video con anotacion de resultados (`output_openvino.mp4` en el ejemplo).
- Ejecucion en CPU, GPU integrada y NPU de Intel mediante OpenVINO Runtime.
- Integracion con DLStreamer (`gvadetect` + `gvaclassify`) para pipelines de analitica de video.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Control de accesos en instalaciones: el pipeline detecta rostros en la camara de entrada y compara el embedding contra una galeria de empleados autorizados; el umbral de similitud coseno configurable permite ajustar la tasa de falsos positivos y falsos negativos segun el riesgo del emplazamiento.
- Identificacion de personas VIP en entornos de multitud: la deteccion SSD procesa fotogramas de camaras de vigilancia y la re-identificacion compara cada rostro contra una lista reducida de personas conocidas, aprovechando la baja latencia de la inferencia en CPU o NPU.
- Busqueda forense entre multiples camaras: los embeddings de 256 dimensiones se almacenan por fotograma y se consultan por similitud coseno para localizar a una persona de interes a lo largo de varias fuentes de video.
- Control de asistencia: el enrolamiento incremental asigna un ID a cada persona nueva y registra las apariciones posteriores, lo que permite construir un historial de entradas y salidas sin base de datos biometrica preexistente.
- Analitica de aforo y flujos en transporte publico (caso "Metro" declarado en las etiquetas): la deteccion y el seguimiento por embedding permiten contar personas unicas y estimar trayectos dentro de una estacion.
- Despliegue en dispositivos de borde sin nube: al ejecutarse con OpenVINO sobre CPU, GPU integrada o NPU, el pipeline puede correr en equipos industriales o mini-PC Intel sin enviar video a servidores externos, lo que simplifica el cumplimiento de normativa de privacidad.
- Prototipado rapido de sistemas biometricos: el script de descarga y el ejemplo de Python autocontenido permiten validar el pipeline completo con un video de prueba en pocos minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, tasa de falsos positivos ni comparativas con otros sistemas de reconocimiento facial.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al tratarse de dos CNN compactas en FP16, la huella de memoria es reducida y el ejemplo oficial las ejecuta en CPU.
- GPU recomendadas: no se especifican modelos concretos; la model card declara soporte para CPU, GPU integrada y NPU de Intel a traves de OpenVINO.
- Cabe en hardware consumer: si, en equipos Intel con CPU, GPU integrada o NPU; el ejemplo cambia el dispositivo con la cadena `"CPU"`, `"GPU"` o `"NPU"`.
- Opciones de despliegue: OpenVINO Runtime, DLStreamer (`gvadetect` + `gvaclassify`), script `openvino_sample.py` y `export_and_quantize.sh` incluidos en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisitos de software: Python 3.11+, entorno virtual con `--system-site-packages` para acceder a los paquetes de OpenVINO y DLStreamer instalados en el sistema; validado con el stack de desarrollo RC1.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el paquete compite con otros pipelines de deteccion y re-identificacion facial del propio Open Model Zoo (por ejemplo, combinaciones alternativas de detectores y modelos de re-identificacion), pero no se dispone de cifras de rendimiento para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/facial-recognition | no disponible | no aplica | no disponible | MIT | Hugging Face + Open Model Zoo |
| Alternativas de Open Model Zoo | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; los sistemas de reconocimiento facial entrenados con datasets no balanceados suelen mostrar sesgos por edad, genero y tono de piel, pero no hay datos especificos para este pipeline.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsas identificaciones por umbral de similitud mal calibrado; el ejemplo usa 0,5 y debe ajustarse por escenario.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; la etiqueta de idioma "en" es administrativa. La deteccion asume rostros razonablemente frontales y con resolucion suficiente tras el redimensionado a 384x672.
- Restricciones de licencia: MIT permite uso comercial, pero la model card advierte explicitamente de que el reconocimiento facial implica datos biometricos y exige cumplir normativa aplicable (GDPR, BIPA y similares) y disponer de mecanismos de consentimiento.
- Caveats para produccion: la validacion se realizo con el stack RC1 de OpenVINO GenAI y DLStreamer; conviene fijar versiones. El repositorio tiene tamano 0.0 GB porque los pesos se descargan en tiempo de ejecucion mediante `export_and_quantize.sh`, no estan incluidos en Hugging Face.
- El codigo de ejemplo es una referencia funcional, no un sistema endurecido: no incluye gestion de galerias persistentes, cifrado de embeddings ni control de acceso a la base de datos biometrica.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/facial-recognition
- face-detection-adas-0001 (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_face_detection_adas_0001.html
- face-reidentification-retail-0095 (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_face_reidentification_retail_0095.html
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de descarga y cuantizacion: https://huggingface.co/Intel/facial-recognition/resolve/main/export_and_quantize.sh
- Pagina principal de Intel: https://www.intel.com/content/www/us/en/homepage.html
