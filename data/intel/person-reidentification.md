# Intel/person-reidentification

## Resumen

Person Re-Identification es un paquete de inferencia publicado por Intel en Hugging Face que implementa un caso de uso de analitica para entornos de metro: el seguimiento de una misma persona a traves de varias camaras. No se trata de un modelo unico entrenado de cero, sino de una pipeline de dos etapas que combina dos modelos del Open Model Zoo de OpenVINO: person-detection-retail-0013, que detecta personas en la escena, y person-reidentification-retail-0287, que calcula un embedding de apariencia de 256 dimensiones por persona para comparar identidades mediante similitud coseno.

La propuesta es relevante para despliegues en el borde (edge AI): ambos modelos se ejecutan con OpenVINO sobre CPU, GPU integrada o NPU, con precisiones FP32 y FP16, sin necesidad de GPU dedicada. El repositorio incluye scripts de descarga y cuantizacion, un ejemplo en Python y un clip de vigilancia de demostracion en el que se emulan dos camaras virtuales mediante ventanas temporales (Camera A de enrolamiento y Camera B de consulta).

El modelo esta orientado a reidentificacion de cuerpo completo, no facial, por lo que funciona a distancias de vigilancia donde el rostro no es nitido. La licencia es MIT y el idioma declarado es ingles, aunque la tarea en si no depende del idioma. El tamano del repositorio es practicamente nulo (0.0 GB), ya que los pesos se descargan aparte desde el Open Model Zoo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de personas (person-detection-retail-0013) + extractor de embeddings de apariencia (person-reidentification-retail-0287) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16 (segun model card); el script de exportacion descarga FP16 |
| Idiomas soportados | en (declarado); la tarea de vision no depende del idioma |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (.xml + .bin); modelos originales en Caffe / PyTorch del Open Model Zoo |
| Dimension del embedding | 256 dimensiones por persona |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU |
| Clases detectadas | Personas (deteccion) + embeddings de apariencia (reidentificacion) |
| Libreria | openvino |
| Pipeline en Hugging Face | image-classification |

## Arquitectura y entrenamiento

La pipeline encadena dos redes convolucionales procedentes del Open Model Zoo. La primera, person-detection-retail-0013, es un detector de personas entrenado sobre escenas de retail; la segunda, person-reidentification-retail-0287, es un extractor de caracteristicas que produce un vector de 256 dimensiones robusto a cambios de punto de vista e iluminacion. La comparacion entre identidades se realiza por similitud coseno entre el embedding de referencia (obtenido en la ventana de enrolamiento) y los embeddings de cada persona detectada en los fotogramas de consulta.

Los modelos originales se distribuyen en Caffe y PyTorch dentro del Open Model Zoo y se convierten a formato OpenVINO IR. La model card no detalla el numero de tokens ni la composicion del dataset de entrenamiento, ni menciona fases de RLHF o DPO, algo esperable al no tratarse de un modelo generativo. La innovacion practica del paquete es la integracion con DLStreamer y el soporte de ejecucion en NPU y GPU integrada, ademas de la emulacion de dos camaras mediante ventanas temporales sobre un unico clip de vigilancia.

## Capacidades

- Deteccion de personas en fotogramas de video de vigilancia.
- Extraccion de embeddings de apariencia de 256 dimensiones por persona.
- Reidentificacion entre camaras mediante similitud coseno, robusta a cambios de pose, escala y angulo de vision.
- Funcionamiento a distancias de vigilancia donde el rostro no es visible, al basarse en apariencia de cuerpo completo (ropa, complexion, indicios de marcha).
- Ejecucion en CPU, GPU integrada y NPU mediante OpenVINO.
- Integracion con DLStreamer para pipelines de video.
- Soporte de precisiones FP32 y FP16.
- No dispone de tool calling, function calling, razonamiento multi-paso ni generacion de texto: es un modelo de vision para clasificacion/reidentificacion.

## Casos de uso

- Seguimiento multi-camara en estaciones de metro y aeropuertos: el modelo permite enlazar la misma identidad entre camaras de acceso y camaras interiores comparando embeddings de 256 dimensiones, sin depender de reconocimiento facial.
- Objetos perdidos y personas de interes: dada una referencia capturada en una camara, se puede rastrear en que momentos y en que camaras aparece esa persona dentro de la red de vigilancia.
- Analitica de recorridos: reconstruir la trayectoria de un individuo por las instalaciones encadenando coincidencias entre camaras sucesivas.
- Analitica de colas y control de acceso: confirmar que la misma persona que entra por una puerta aparece en camaras interiores, util para detectar tailgating.
- Despliegue en el borde sin GPU dedicada: al ejecutarse en CPU, GPU integrada o NPU con OpenVINO, es adecuado para dispositivos de vigilancia con recursos limitados.
- Prototipado rapido de sistemas de reidentificacion: el repositorio incluye scripts de descarga, cuantizacion y un ejemplo en Python que sirve como base para integrar la pipeline en un producto mayor.
- Investigacion en vision por computador: referencia reproducible para comparar tecnicas de reidentificacion basadas en apariencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos del Open Model Zoo son ligeros y estan pensados para ejecucion en CPU, GPU integrada y NPU, por lo que no requieren VRAM dedicada significativa.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para CPU, GPU y NPU a traves de OpenVINO, incluyendo GPU integrada Intel.
- Compatibilidad con GPU de consumo: si, al ejecutarse sobre GPU integrada Intel y CPU; no se detallan requisitos para GPU dedicadas.
- Opciones de despliegue: OpenVINO Runtime (CPU, GPU, NPU) y DLStreamer para pipelines de video.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de reidentificacion de personas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La reidentificacion de personas procesa datos de apariencia biometricamente proximos; es obligatorio cumplir con la normativa de privacidad aplicable (GDPR, BIPA y similares) y disponer de consentimiento y politicas de retencion adecuadas.
- La model card no detalla sesgos conocidos del dataset de entrenamiento; al proceder de escenas de retail, el rendimiento puede degradarse en dominios distintos (exteriores, iluminacion nocturna, aglomeraciones).
- Riesgo de falsos positivos y negativos en la coincidencia por similitud coseno, especialmente con personas de apariencia similar o con oclusiones; el umbral de coincidencia es un parametro critico que debe calibrarse.
- El idioma declarado es ingles y la documentacion esta en ese idioma.
- La licencia MIT permite uso comercial, pero el cumplimiento normativo en materia de privacidad recae en el desplegador.
- El repositorio no incluye los pesos directamente: requiere ejecutar el script de descarga contra el Open Model Zoo, lo que anade una dependencia externa.
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni razonamiento; su uso esta acotado a deteccion y reidentificacion visual.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/person-reidentification
- person-detection-retail-0013 (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_person_detection_retail_0013.html
- person-reidentification-retail-0287 (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_person_reidentification_retail_0287.html
- OpenVINO: https://www.intel.com/content/www/us/en/homepage.html
- Intel Driver & Support Assistant: https://www.intel.com/content/www/us/en/support/detect.html
