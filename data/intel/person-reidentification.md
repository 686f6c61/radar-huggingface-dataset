# Intel/person-reidentification

## Resumen

Intel/person-reidentification es un paquete de modelos de vision por computador para reidentificacion de personas (person re-ID) publicado por Intel en Hugging Face bajo licencia MIT. No es un modelo generativo ni un LLM: es un pipeline de dos etapas compuesto por `person-detection-retail-0013` (deteccion de personas) y `person-reidentification-retail-0287` (extraccion de embeddings de apariencia de 256 dimensiones), ambos procedentes del Open Model Zoo y distribuidos en formato OpenVINO IR en precisiones FP32 y FP16.

El pipeline detecta todas las personas de una escena y calcula un vector de apariencia por persona, robusto a cambios de punto de vista e iluminacion. La reidentificacion entre camaras se resuelve comparando el embedding de una persona de referencia (enrolada en una camara A) con los embeddings de las detecciones en una camara B mediante similitud coseno. Al basarse en apariencia de cuerpo completo (ropa, complexion, indicios de marcha) en lugar de reconocimiento facial, funciona a distancias de vigilancia donde el rostro no es visible.

El caso de uso declarado es analitica de metro y entornos de transporte: seguimiento multi-camara, busqueda de personas de interes, analitica de trayectos y control de zonas. Su relevancia actual reside en que se ejecuta con OpenVINO sobre CPU, GPU integrada o NPU en hardware Intel, lo que permite despliegues de edge AI sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector `person-detection-retail-0013` + extractor de embeddings `person-reidentification-retail-0287` (redes convolucionales del Open Model Zoo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32, FP16 |
| Idiomas soportados | en (etiqueta de idioma declarada; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (.xml + .bin) |
| Framework de origen | Caffe / PyTorch (Open Model Zoo) |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU |
| Salida | Detecciones de persona + embeddings de apariencia de 256 dimensiones |
| Libreria | openvino |
| Pipeline en Hugging Face | image-classification |
| Tamano del repo | 0.0 GB (los pesos se descargan mediante script desde el Open Model Zoo) |
| Descargas / likes | 64 descargas, 1 like |

## Arquitectura y entrenamiento

La solucion es un pipeline en cascada de dos redes convolucionales. La primera, `person-detection-retail-0013`, localiza y delimita cada persona presente en el fotograma. La segunda, `person-reidentification-retail-0287`, recibe cada recorte de persona y produce un embedding de apariencia de 256 dimensiones diseñado para ser invariante a cambios de angulo de vision e iluminacion. La asociacion entre identidades se realiza por similitud coseno entre el embedding de referencia y los embeddings de las detecciones candidatas, con un umbral de coincidencia configurable (0.6 en el ejemplo oficial) y un umbral de confianza de deteccion tambien de 0.6.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de tecnicas de ajuste fino como RLHF o DPO; estos conceptos no aplican a un modelo de vision de este tipo. La innovacion practica del paquete es la integracion lista para usar con OpenVINO y DLStreamer: los modelos se descargan y exportan mediante el script `export_and_quantize.sh`, y la inferencia se ejecuta con el runtime de OpenVINO cambiando una cadena de dispositivo (`CPU`, `GPU` o `NPU`). El ejemplo oficial emula dos camaras a partir de un unico video de vigilancia dividido por ventanas temporales: una ventana inicial de enrolamiento (camara A) y una ventana posterior de consulta (camara B).

## Capacidades

- Deteccion de personas en imagenes y fotogramas de video.
- Extraccion de embeddings de apariencia de 256 dimensiones por persona detectada.
- Reidentificacion entre camaras o entre ventanas temporales mediante similitud coseno.
- Funcionamiento con cambios de pose, escala y angulo de vision.
- Operacion a distancias de vigilancia donde el rostro no es identificable (re-ID por cuerpo completo).
- Inferencia en CPU, GPU integrada y NPU mediante OpenVINO.
- Integracion con DLStreamer para pipelines de video en edge.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Seguimiento multi-camara en transporte publico: detectar a una persona en la camara de acceso y localizarla en camaras interiores comparando embeddings de apariencia, lo que permite reconstruir su recorrido en estaciones de metro o aeropuertos.
- Busqueda de personas de interes o objetos perdidos: enrolar el recorte de una persona senalada y rastrear en que camaras y franjas horarias aparece, usando el umbral de similitud coseno para filtrar falsos positivos.
- Analitica de trayectos (journey analytics): encadenar coincidencias entre camaras para estimar el camino de un individuo por un recinto y calcular tiempos de permanencia o transbordo.
- Control de tailgating y zonas restringidas: confirmar que la persona que entra por una puerta es la misma que aparece en camaras interiores, comparando embeddings entre el punto de acceso y el interior.
- Aforo y analitica de flujos en retail: combinar la deteccion de personas con el conteo de identidades unicas reidentificadas para estimar visitantes distintos frente a repeticiones.
- Despliegue en edge sin GPU dedicada: ejecutar el pipeline en equipos Intel con CPU, iGPU o NPU usando OpenVINO y DLStreamer, adecuado para camaras inteligentes y pasarelas de video en campo.
- Prototipado rapido de sistemas de re-ID: usar el ejemplo `openvino_sample.py` y el video de prueba incluido para validar umbrales de deteccion y coincidencia antes de integrar en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser modelos de deteccion y re-ID de tamano reducido en FP16, la huella de memoria es pequena y cabe holgadamente en memoria de CPU o en iGPU/NPU.
- GPU recomendadas: no se especifican modelos concretos; el modelo declara soporte para CPU, GPU y NPU mediante OpenVINO, lo que cubre GPU integradas Intel y aceleradores NPU de Intel.
- Cabe en hardware consumer: si, al ejecutarse en CPU, GPU integrada o NPU de plataformas Intel con OpenVINO, sin necesidad de GPU dedicada.
- Opciones de despliegue: OpenVINO Runtime, OpenVINO GenAI (guia de instalacion citada), DLStreamer para pipelines de video, y el script `export_and_quantize.sh` para descarga y exportacion de modelos.
- Latencia y throughput estimados: no disponible.
- Requisitos de software: Python 3.11+, entorno virtual con `--system-site-packages` para acceder a los paquetes de OpenVINO y DLStreamer instalados en el sistema; la validacion previa uso la pila de desarrollo RC1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de re-ID (por ejemplo, modelos de la familia OSNet o Torchreid). A modo cualitativo, este paquete se diferencia por estar empaquetado como pipeline completo detector + re-ID en formato OpenVINO IR con licencia MIT y soporte declarado de CPU, GPU y NPU, mientras que la mayoria de alternativas de re-ID se distribuyen como checkpoints PyTorch aislados y requieren un detector externo. Los datos concretos de parametros, contexto y rendimiento de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al basarse en apariencia de cuerpo completo, el rendimiento puede degradarse con cambios de ropa, oclusiones o condiciones de iluminacion extremas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la asociacion de identidades segun el umbral de similitud coseno elegido.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; la etiqueta de idioma `en` es meramente declarativa. No procesa texto ni mantiene contexto conversacional.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de conservar el aviso de copyright y la licencia.
- Advertencia de privacidad: el propio autor indica que la reidentificacion procesa datos de apariencia adyacentes a datos biometricos; el despliegue debe cumplir la normativa aplicable (GDPR, BIPA, etc.) y contar con politicas de consentimiento y retencion adecuadas.
- Caveat de produccion: los pesos no se incluyen en el repositorio (tamano 0.0 GB); deben descargarse del Open Model Zoo mediante el script proporcionado. La validacion previa se realizo con la pila RC1, por lo que conviene verificar compatibilidad de versiones de OpenVINO y DLStreamer.
- La emulacion de dos camaras del ejemplo se basa en ventanas temporales de un unico video, no en una red multi-camara real; en produccion habra que gestionar sincronizacion, calibracion y latencias entre camaras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/person-reidentification
- Modelo base de deteccion (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_person_detection_retail_0013.html
- Modelo base de reidentificacion (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_person_reidentification_retail_0287.html
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de descarga y cuantizacion: https://huggingface.co/Intel/person-reidentification/resolve/main/export_and_quantize.sh
- Ejemplo de inferencia: https://huggingface.co/Intel/person-reidentification/blob/main/openvino_sample.py
