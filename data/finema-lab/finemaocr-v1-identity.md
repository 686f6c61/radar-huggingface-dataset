# finema-lab/FinemaOCR-V1-Identity

## Resumen

FinemaOCR-V1-Identity es un pipeline de OCR especializado en documentos de identidad desarrollado por finema-lab. Lee campos concretos de documentos tailandeses: el anverso de la tarjeta nacional de identidad de Tailandia y la pagina de datos personales de un pasaporte (formato ICAO TD3), devolviendo cada campo detectado con su caja delimitadora, el texto reconocido y una confianza tanto de deteccion como de reconocimiento.

El sistema se compone de tres modelos ONNX encadenados: un localizador basado en YOLO26s-pose (10,6 M de parametros) que detecta el documento, su tipo y sus cuatro esquinas; un detector de campos basado en YOLO26s (10,0 M de parametros, 22 clases) que localiza cada campo; y un reconocedor de texto CTC (1,73 M de parametros, 530 caracteres) que transcribe el contenido. El pipeline completo se ejecuta en CPU con ONNX Runtime, OpenCV y NumPy, sin necesidad de GPU ni acceso a red.

Es relevante porque aborda un caso de uso muy concreto del sector fintech y KYC en un idioma poco cubierto como el tailandes, con un flujo completo que incluye rectificacion de pagina por perspectiva y validacion de digitos de control MRZ segun el estandar ICAO. El modelo se entreno exclusivamente con documentos sinteticos, lo que evita problemas de privacidad en la generacion de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: localizador YOLO26s-pose + detector YOLO26s + reconocedor CTC (finema-ocr-v10.4) |
| Parametros totales | 22,33 M (10,6 M localizador + 10,0 M detector + 1,73 M reconocedor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision por objeto y reconocimiento, no texto generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandes (th), ingles (en), digitos |
| Licencia | agpl-3.0-and-finema-model-license (AGPL-3.0 combinada con licencia propia de Finema) |
| Formato de pesos | ONNX (locator.onnx 39 MB, detector.onnx 38 MB, recognizer.onnx 7 MB) |

## Arquitectura y entrenamiento

El pipeline ejecuta tres etapas secuenciales sobre cada imagen. La primera, `locator.onnx`, es un YOLO26s-pose de 10,6 M de parametros con entrada de 768 px que detecta el documento, clasifica su tipo (`thai_id_front`, `passport_biodata` o `thai_id_back`) y localiza las cuatro esquinas para aplicar una transformacion de perspectiva y rectificar la pagina a un tamano fijo. Si las esquinas no superan el umbral de confianza (`corner_conf` 0,5), el sistema lectura la imagen completa sin rectificar. La segunda etapa, `detector.onnx`, es un YOLO26s de 10,0 M de parametros con entrada de 1024 px que detecta 22 clases de campos sobre la pagina rectificada. La tercera etapa, `recognizer.onnx`, es un modelo CTC de 1,73 M de parametros con vocabulario de 530 caracteres que transcribe cada caja detectada.

El entrenamiento se realizo exclusivamente con documentos sinteticos, sin tarjetas de identidad reales, pasaportes ni fotos de rostros. La version 1 del detector de campos (finema-ocr-id-v0.2) se reentreno con datos sinteticos mas dificiles: encuadres de foto de movil, tarjetas desgastadas y descoloridas, reflejos de holograma, codigos de barras, contactos de chip, sellos y firmas, la regla de altura detras de la foto del DNI, el retrato fantasma en pasaportes y resoluciones mas bajas. Los detalles de RLHF, DPO u otros datos de entrenamiento no estan disponibles.

## Capacidades

- Deteccion y clasificacion del tipo de documento: anverso de DNI tailandes, pagina biodata de pasaporte o reverso de DNI (reconocido pero no leido).
- Localizacion de las cuatro esquinas del documento y rectificacion de perspectiva para normalizar imagenes inclinadas, pequenas o sobre fondos complejos.
- Deteccion de 22 clases de campos con caja delimitadora y confianza individual.
- Reconocimiento de texto en tailandes, ingles y digitos mediante CTC.
- Extraccion de campos especificos: numero de identidad ciudadana, nombre completo en tailandes, nombre y apellidos en ingles, fechas de nacimiento (en tailandes e ingles), direccion en dos lineas, numero de pasaporte, nacionalidad, sexo, tipo de documento, codigo de pais y autoridad emisora.
- Limpieza y validacion de las dos lineas MRZ (2 x 44 caracteres) de pasaportes, comprobando cada digito de control ICAO y devolviendo un indicador `valid` global.
- Union automatica de campos que abarcan varias cajas (lineas de direccion, autoridad emisora en dos lineas).
- Ejecucion en CPU sin GPU ni acceso a red; opcion de aceleracion CUDA con onnxruntime-gpu.

## Casos de uso

- Onboarding KYC en aplicaciones fintech: el pipeline extrae automaticamente los campos del DNI tailandes o del pasaporte durante el registro de un usuario, con validacion MRZ integrada que permite confirmar la autenticidad basica del documento antes de enviarlo a verificacion humana.
- Verificacion de identidad en Mostrador bancario: la rectificacion de perspectiva permite leer tarjetas fotografiadas en movil, inclinadas o sobre mesas desordenadas, lo que reduce la tasa de rechazo en capturas de baja calidad.
- Digitalizacion de archivos de RRHH y expedientes: procesamiento por lotes de fotos o escaneos de documentos de identidad para extraer nombre, fecha de nacimiento y direccion a bases de datos estructuradas.
- Pasarelas de viaje y aerolineas: extraccion de los campos del pasaporte y validacion de la MRZ para precargar datos de viajeros en sistemas de reserva sin intervencion manual.
- Integracion en flujos de eKYC con verificacion facial: la salida por campo con cajas delimitadoras y confianzas permite pasar los datos estructurados a un motor de comparacion facial o de liveness en un pipeline multimodal.
- Automatizacion de procesos de registro en seguros: extraccion de direccion y datos personales del DNI para poblar formularios de contratacion en un entorno de oficina con CPU, sin infraestructura GPU.
- Auditoria y revision de documentos: la salida incluye caja y confianza de cada campo, lo que facilita la revision manual selectiva de los campos con confianza baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que en las imagenes reales de prueba todas las clases de campo visibles se detectan con confianza entre 0,86 y 0,97 (frente a 0,34-0,94 en la primera version, que ademas presentaba un fallo y una caja falsa).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ejecuta en CPU por defecto; el peso total de los tres modelos ONNX es de aproximadamente 84 MB en disco (repositorio de 0,2 GB).
- GPU recomendadas: no disponible. La model card menciona soporte opcional de CUDA con onnxruntime-gpu, sin especificar modelos de GPU.
- Caben en GPU consumer y en CPU: si, el pipeline esta disenado para CPU con ONNX Runtime, OpenCV y NumPy.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), con script de inferencia propio (`inference.py`) incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ONNX de vision).
- Latencia y throughput estimados: aproximadamente 0,3 a 0,5 s por imagen en una CPU de portatil Apple M-series con ONNX Runtime CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FinemaOCR-V1-Identity | 22,33 M (3 modelos ONNX) | OCR de documentos de identidad | No aplica | th, en | AGPL-3.0 + licencia Finema | Hugging Face |
| FinemaOCR-V1-Pro-Identity | No disponible | OCR de documentos de identidad (variante con los mismos detectores) | No aplica | No disponible | No disponible | Hugging Face |
| Otros modelos de OCR de documentos de identidad | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa documentada en la model card es FinemaOCR-V1-Pro-Identity, una variante del mismo pipeline con los mismos detectores y mayor precision y tamano, cuyos detalles especificos no estan disponibles en la informacion proporcionada. No se han identificado otros modelos comparables en los datos disponibles.

## Limitaciones y advertencias

- Alcance limitado a dos tipos de documento: anverso de DNI tailandes y pagina biodata de pasaporte ICAO TD3. El reverso del DNI se reconoce pero no se lee; otros documentos no estan soportados.
- Solo soporta tailandes, ingles y digitos; no cubre otros idiomas ni otros formatos de pasaporte distintos de TD3.
- Entrenado exclusivamente con documentos sinteticos: el rendimiento sobre documentos reales de paises concretos o impresiones muy deterioradas no esta cuantificado mas alla de las pocas imagenes de prueba mencionadas.
- Riesgo de deteccion falsa de campos si se baja el umbral `detector.conf` por debajo de 0,25; la configuracion por defecto prioriza precision sobre exhaustividad.
- La validacion MRZ solo comprueba digitos de control ICAO; no verifica autenticidad fisica del documento ni deteccion de falsificaciones.
- Licencia AGPL-3.0 combinada con una licencia propia de Finema: el uso comercial en produccion puede estar sujeto a obligaciones de la AGPL (distribucion de codigo fuente) y a condiciones adicionales de la licencia de Finema, que deben revisarse antes de desplegar.
- No se publican benchmarks ni metricas agregadas de precision, por lo que la evaluacion debe hacerse con muestras propias.
- La salida de cajas por campo y su confianza facilitan revision manual, pero no sustituyen una auditoria de calidad en entornos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1-Identity
- Variante Pro: https://huggingface.co/finema-lab/FinemaOCR-V1-Pro-Identity
