# finema-lab/FinemaOCR-V1-Pro-Identity

## Resumen

FinemaOCR-V1-Pro-Identity es un pipeline de OCR documental especializado en dos tipos de documento de identidad: el anverso de la tarjeta nacional de identidad tailandesa y la página de datos biográficos del pasaporte (formato ICAO TD3). Lo desarrolla finema-lab y se publica en Hugging Face con licencia AGPL-3.0 combinada con una licencia propia del modelo. No es un modelo de lenguaje: es una cadena de tres modelos ONNX (localizador, detector de campos y reconocedor de texto) que convierte una foto o un escaneo en campos etiquetados con caja, texto y confianza.

El pipeline se ejecuta en CPU con ONNX Runtime, OpenCV y NumPy, sin acceso a red, en aproximadamente 0,9 a 2,3 segundos por imagen en CPU de portátil (Apple M-series). La variante Pro se diferencia de FinemaOCR-V1-Identity únicamente en el reconocedor: `finema-ocr-v10.4-pro` con 33,2 M de parámetros (133 MB) frente a 1,7 M del modelo estándar, a cambio de mayor precisión y más coste computacional.

Su relevancia práctica radica en que todo el entrenamiento se realizó exclusivamente con documentos sintéticos (sin tarjetas reales, pasaportes reales ni fotos de caras), lo que facilita el cumplimiento de normativas de privacidad en despliegues de verificación de identidad. El repositorio ocupa 0,3 GB y la inferencia está pensada para integrarse en flujos de KYC y digitalización documental en entorno local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 modelos ONNX: localizador YOLO26s-pose (pose/keypoints) + detector de campos YOLO26s (object detection) + reconocedor CTC |
| Parametros totales | Localizador: 10,6 M; detector: 10,0 M; reconocedor: 33,2 M (total aproximado 53,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión documental, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Tailandés, inglés y dígitos |
| Licencia | `agpl-3.0-and-finema-model-license` (AGPL-3.0 más licencia específica de Finema) |
| Formato de pesos | ONNX (`locator.onnx` 39 MB, `detector.onnx` 38 MB, `recognizer.onnx` 133 MB) |

## Arquitectura y entrenamiento

El sistema se organiza en tres etapas secuenciales sobre imágenes de documento. La primera, `locator.onnx`, es un YOLO26s-pose de 10,6 M de parámetros y entrada de 768 px que detecta el documento, clasifica su tipo (`thai_id_front`, `passport_biodata`, `thai_id_back` o `unknown`) y localiza sus cuatro esquinas. Con esas esquinas la página se rectifica a un tamaño fijo antes de pasar a la etapa siguiente; cuando las esquinas no alcanzan la confianza configurada (`corner_conf` 0,5) o el documento no supera `locator.conf` 0,5, el pipeline cae a lectura sobre la imagen completa. La segunda etapa, `detector.onnx`, es un YOLO26s de 10,0 M de parámetros y entrada de 1024 px que localiza 22 clases de campo. La tercera, `recognizer.onnx` (`finema-ocr-v10.4-pro`), es un reconocedor CTC de 33,2 M de parámetros sobre un vocabulario de 530 caracteres que transcribe cada caja.

Los datos de entrenamiento son exclusivamente documentos sintéticos tipo mock-up, sin tarjetas ni pasaportes reales ni fotografías de rostro. El detector de campos se reintrenó en su versión `finema-ocr-id-v0.2` con datos sintéticos de mayor dureza: encuadres de foto con móvil, tarjetas desgastadas y descoloridas, brillos de holograma, códigos de barras, contactos de chip, sellos y firmas, la regla de altura del fondo de la foto del DNI, retrato fantasma en pasaportes y resoluciones más bajas. No se documenta número de tokens ni uso de RLHF/DPO, al no tratarse de un modelo generativo de texto. Para pasaportes, el pipeline limpia las dos líneas MRZ de 44 caracteres y verifica sus dígitos de control ICAO.

## Capacidades

- Detección y clasificación del tipo de documento: anverso de DNI tailandés, página biodata de pasaporte y reverso de DNI (reconocido pero no leído).
- Localización de las cuatro esquinas del documento y rectificación por matriz de perspectiva (`image_to_page`, 3 x 3), con caída a lectura de imagen completa cuando la localización es dudosa.
- Detección de 22 clases de campo con caja delimitadora y confianza del detector.
- Reconocimiento de texto en tailandés, inglés y dígitos, con confianza media por carácter por campo.
- Agregación de valores por campo (`values`), uniendo automáticamente campos repartidos en varias cajas, como líneas de dirección o autoridad emisora en dos líneas.
- Limpieza y validación de MRZ de pasaporte: dos líneas de 44 caracteres, campos parseados, verificación de cada dígito de control y validez global (`valid`).
- Ejecución local sin red, en CPU, con soporte opcional de GPU mediante el proveedor CUDA de ONNX Runtime.
- Configuración por `config.json` con umbrales ajustables (`detector.conf` 0,25, `locator.conf` 0,5, `locator.corner_conf` 0,5, `locator.margin` 0,03) y opción de desactivar el bloque `locator` para modo de una sola etapa.
- API de Python (`inference.FinemaOCRID`) y modo línea de comandos (`python inference.py imagen.jpg`), ambos devolviendo JSON.
- No incluye generación de texto, tool calling, agentes, visión genérica ni capacidades multilingües fuera de tailandés e inglés.

## Casos de uso

- Onboarding KYC con foto móvil: el localizador rectifica tarjetas fotografiadas en pequeño, inclinadas o sobre una mesa con objetos, y el detector extrae los campos con caja y confianza; los umbrales de confianza permiten marcar manualmente las lecturas dudosas antes de aceptar al usuario.
- Verificación de pasaportes en mostrador: la validación de los dígitos de control ICAO sobre las dos líneas MRZ de 44 caracteres detecta alteraciones o lecturas erróneas sin necesidad de consultar bases de datos externas.
- Digitalización masiva de archivos de identidad: el pipeline admite lotes por línea de comandos con salida JSON por imagen y funciona en CPU a 0,9-2,3 s por imagen, suficiente para procesos nocturnos sin GPU.
- Despliegue en infraestructura aislada: al no requerir acceso a red y ejecutarse con ONNX Runtime local, encaja en entornos con requisitos de soberanía de datos o sin conectividad, como kioscos de registro.
- Entrenamiento y evaluación de sistemas posteriores: la salida estructurada (tipo de documento, cajas, textos, confianzas, matriz de perspectiva) sirve como entrada etiquetada para pipelines de gestión documental o para auditar la calidad de lecturas.
- Control de calidad de captura en aplicaciones móviles: las confianzas de esquinas, de detección de campo y de reconocimiento permiten decidir en cliente si se pide una nueva foto en lugar de enviar una imagen ilegible.
- Automatización de formularios de registro civil o financiero: los valores agregados por campo (`values`) se pueden mapear directamente a un esquema de formulario, con las líneas de dirección unidas en orden vertical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta mediciones sobre imagen de prueba real: todos los campos visibles se detectan con confianza entre 0,86 y 0,97, frente a 0,34-0,94 con un fallo y una caja falsa en la primera versión. Como métricas de velocidad, se indica un tiempo de 0,9 a 2,3 s por imagen en CPU de portátil Apple M-series con ONNX Runtime CPU.

## Requisitos de hardware

- Almacenamiento: repositorio de 0,3 GB (los tres modelos suman 39 + 38 + 133 MB).
- VRAM estimada: no disponible en la documentación; al ejecutarse en ONNX Runtime, el consumo depende del proveedor elegido. La entrada del detector es de 1024 px y la del reconocedor de 33,2 M de parámetros, por lo que la GPU es opcional pero recomendada para volumen.
- GPU recomendadas: no se listan modelos concretos; la model card indica que una GPU ayuda y que se selecciona con `providers=("CUDAExecutionProvider", "CPUExecutionProvider")` usando `onnxruntime-gpu`.
- CPU: el pipeline funciona íntegramente en CPU; las pruebas reportadas son en Apple M-series, sin datos publicados de latencia en x86.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA) con OpenCV, NumPy y `huggingface_hub` para descargar el snapshot. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de detección/OCR de este tipo.
- Latencia: 0,9-2,3 s por imagen en CPU de portátil; throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FinemaOCR-V1-Pro-Identity | Pipeline OCR documental (3 modelos ONNX) | ~53,8 M en total (localizador 10,6 M, detector 10,0 M, reconocedor 33,2 M) | Entradas de 768 px y 1024 px; sin ventana de texto | Tailandés, inglés, dígitos | AGPL-3.0 + licencia Finema | Hugging Face |
| FinemaOCR-V1-Identity (estándar) | Mismo pipeline, reconocedor menor | Reconocedor de 1,7 M (mismo localizador y detector) | Igual que la variante Pro | Tailandés, inglés, dígitos | AGPL-3.0 + licencia Finema | Hugging Face |
| Primera versión Finema (`finema-ocr-id-v0.1`) | Detector de campos de una etapa | No disponible | Sin etapa de localización ni rectificación | No disponible | No disponible | Referenciado en la model card |

No se dispone de datos comparativos de rendimiento numérico con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre dos documentos y un lado: anverso de DNI tailandés y página biodata de pasaporte TD3. El reverso del DNI se clasifica pero no se leen campos; otros documentos devuelven `unknown`.
- Solo reconoce tailandés, inglés y dígitos; no hay soporte para otros alfabetos.
- Entrenado solo con documentos sintéticos, por lo que no hay evidencia publicada de su comportamiento sobre distribuciones reales de captura, impresoras o países distintos.
- No hay benchmarks públicos ni métricas de exactitud por campo, lo que impide estimar la tasa de error en producción.
- El reconocedor Pro tiene 33,2 M de parámetros y la propia model card recomienda GPU para volumen; en CPU la latencia puede ser limitante en flujos de alta concurrencia.
- Riesgo de cajas falsas y campos perdidos si se baja `detector.conf` por debajo de 0,25; los umbrales deben calibrarse con datos propios.
- La licencia combina AGPL-3.0 con una licencia específica de Finema: el uso comercial y la redistribución están sujetos a condiciones adicionales que deben revisarse antes de integrar el modelo en un producto.
- Cuando el localizador no alcanza confianza, las cajas devueltas están en coordenadas de la imagen de entrada en lugar de la página rectificada; el código de integración debe comprobar el campo `page` antes de aplicar la transformación inversa.
- Al ser un modelo de visión entrenado con datos sintéticos, puede presentar sesgos derivados de la generación de los mock-ups (iluminación, tipografías, tipos de tarjeta) no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1-Pro-Identity
- Variante estándar: https://huggingface.co/finema-lab/FinemaOCR-V1-Identity
