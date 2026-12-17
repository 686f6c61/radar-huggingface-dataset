# finema-lab/FinemaOCR-V1

## Resumen

FinemaOCR-V1 es un modelo OCR compacto para documentos en tailandes e ingles, desarrollado por Finema. Convierte una imagen de pagina en texto en orden de lectura, devolviendo para cada linea su caja delimitadora y una puntuacion de confianza. Se distribuye como dos ficheros ONNX que suman 8,4 MB y funciona en CPU, lo que lo hace adecuado para entornos con recursos limitados.

La arquitectura combina un detector de texto PP-OCRv6 tiny (1,8 MB, sin modificar) con un reconocedor propio de 1,64 millones de parametros y 6,6 MB que emplea decodificacion CTC sobre 530 clases. El reconocedor parte de un backbone convolucional inicializado desde el reconocedor PP-OCRv6 tiny de PaddlePaddle y anade una cabeza secuencial de Finema con salida CTC a 1/4 del ancho de entrada.

Su relevancia actual radica en la combinacion de tamano minimo, ejecucion en CPU y soporte especifico para tailandes, un idioma con relativamente pocas herramientas OCR open source de calidad. El modelo se entreno exclusivamente con datos sinteticos (unos 2,84 millones de lineas renderizadas) y reporta un CER del 3,57% en escaneos reales de documentos legales y gubernamentales tailandeses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector PP-OCRv6 tiny (PaddlePaddle) + reconocedor convolucional con cabeza secuencial y salida CTC |
| Parametros totales | 1,64 M (reconocedor); detector de 1,8 MB sin parametros detallados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada de linea hasta 3200 px de ancho tras escalar a altura 48 |
| Tipos de cuantizacion | No disponible (pesos ONNX; el modelo ya es de 8,4 MB en total) |
| Idiomas soportados | Tailandes, ingles, digitos tailandeses y arabigos, simbolos comunes |
| Licencia | finema-model-license (licencia propia de Finema, etiquetada como "other") |
| Formato de pesos | ONNX (`model.onnx` reconocedor, `det.onnx` detector) con batch y tamano dinamicos |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, `det.onnx` (detector PP-OCRv6 tiny) predice un mapa de probabilidad de texto sobre la pagina: se anade margen blanco, se escala el lado largo a 1280 px, las regiones por encima de 0,3 se convierten en cajas rotadas, se descartan las de puntuacion inferior a 0,6 y el resto se expande con ratio de unclip 1,5. Despues, cada caja se recorta con warp de perspectiva (las cajas mas altas que anchas se tratan como texto vertical y se giran) y se pasa al reconocedor en lotes de anchura similar. Finalmente las lineas se ordenan de arriba abajo, agrupando en filas las que tienen centros a menos de media altura de linea.

El reconocedor `model.onnx` recibe `float32 [batch, 3, 48, width]` y produce `float32 [batch, width/4, 530]` de probabilidades por fotograma. El preprocesado es estricto: redimensionar a altura 48 manteniendo aspecto, redondear la anchura hacia arriba a multiplo de 16 (minimo 16, maximo 3200), convertir a escala de grises y aplanar el fondo estimando el fondo por columnas desde los margenes superior e inferior, volver a 3 canales, escalar a `[-1, 1]` con `(pixel/255 - 0.5)/0.5` en formato CHW y rellenar con 0 a la derecha en lotes. La decodificacion es CTC voraz: argmax por fotograma, fusionar ids repetidos, eliminar el blank (id 0) y mapear con `charset.json["chars"]`; la confianza es la probabilidad media de los caracteres conservados.

El entrenamiento uso solo datos sinteticos: unos 2,84 millones de lineas de texto renderizadas que cubren documentos escaneados y fotografiados, formularios y recibos, texto en escena, fuentes tailandesas impresas y de estilo manuscrito, y un conjunto centrado en marcas de tono tailandesas. El schedule fue de 300.000 actualizaciones con batch 64, AdamW con decaimiento coseno y EMA de pesos; la release corresponde al checkpoint con menor CER en escaneos reales (paso 300.000).

## Capacidades

- OCR de pagina completa: deteccion de lineas, recorte, reconocimiento y orden de lectura, devolviendo texto, caja de 4 esquinas y confianza por linea.
- Reconocimiento de lineas sueltas mediante `recognize()`, saltando la etapa de deteccion.
- Soporte de tailandes (incluidas marcas de tono), ingles, digitos tailandeses y arabigos y simbolos comunes.
- Filtrado por umbral de confianza (`page.min_confidence`) para descartar sellos, firmas y ruido.
- Manejo de texto vertical: las cajas mucho mas altas que anchas se giran antes de reconocer.
- Ejecucion en CPU o GPU con ONNX Runtime, con batch y tamano dinamicos.
- No dispone de tool calling, modo de razonamiento, vision general ni capacidades de agente; es exclusivamente un modelo de reconocimiento de texto en imagen.

## Casos de uso

- Digitalizacion de documentos legales y gubernamentales tailandeses: el modelo reporta un CER del 3,57% en escaneos reales de este dominio, por lo que es adecuado para extraer texto de expedientes y formularios administrativos en lotes.
- Procesamiento de recibos y facturas: el entrenamiento incluye recibos y formularios sinteticos; el pipeline devuelve lineas con cajas, utiles para extraer importes, fechas y conceptos por posicion.
- OCR en dispositivos sin GPU: al ocupar 8,4 MB y ejecutarse en ONNX Runtime sobre CPU, puede integrarse en aplicaciones de escritorio, servidores modestos o entornos embebidos.
- Etapa de reconocimiento en pipelines OCR propios: `recognize()` acepta recortes de linea ya segmentados, de modo que un sistema con su propia logica de layout puede reutilizar solo el reconocedor.
- Indexacion y busqueda de archivos escaneados: el texto en orden de lectura permite alimentar indices de busqueda full-text sobre acervos documentales en tailandes e ingles.
- Extraccion de texto en escena con dominios mixtos: el entrenamiento cubre texto en escena y fuentes manuscritas, aunque con menor fiabilidad en manuscrito, por lo que sirve para triaje o prellenado con revision humana.
- Procesamiento por lotes con control de calidad: la confianza media por linea permite descartar automaticamente lecturas por debajo de 0,8 y enviarlas a revision manual.

## Benchmarks y rendimiento

| Conjunto de prueba | Lineas | CER | Coincidencia exacta de linea |
|---|---:|---:|---:|
| Escaneos reales: documentos gubernamentales y legales tailandeses (held out, nunca usados en entrenamiento) | 3.108 | 3,57% | 55,4% |
| Conjunto sintetico held out (impreso, formularios, fotos, manuscrito) | 48.039 | 1,64% | 84,6% |

CER = distancia de edicion de caracteres / longitud de referencia, sobre texto normalizado NFC, decodificacion voraz y sin modelo de lenguaje. La cifra de escaneos reales se reprodujo con el `inference.py` del repositorio. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minimo; el modelo completo pesa 8,4 MB en ONNX y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona con ONNX Runtime en CPU o GPU (cualquier GPU compatible con ONNX Runtime sirve).
- Cabe en cualquier GPU consumer y en equipos sin GPU dedicada; el cuello de botella es la CPU y la resolucion de la pagina (el lado largo se escala a 1280 px para deteccion).
- Opciones de despliegue: ONNX Runtime (CPU o GPU) con el `inference.py` de referencia; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que "runs fast on CPU".

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos similares en la informacion proporcionada. Como referencia estructural, el detector empleado es PP-OCRv6 tiny de PaddlePaddle, pero no se han aportado metricas comparativas frente a otros OCR tailandeses.

| Modelo | Parametros | Idiomas | Formato | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| FinemaOCR-V1 | 1,64 M (reconocedor) + detector 1,8 MB | Tailandes, ingles | ONNX | finema-model-license | CER 3,57% en escaneos reales tailandeses |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Orden de lectura simple: las paginas a varias columnas se leen fila a fila cruzando columnas, y las tablas salen como filas de celdas sin estructura de tabla; para logica de layout propia deben usarse las cajas de linea.
- Solo paginas en posicion vertical: las paginas rotadas 90 o 180 grados, o muy inclinadas, deben enderezarse antes.
- El manuscrito se lee con mucha menos fiabilidad que el texto impreso.
- Las marcas de tono tailandesas son el error mas frecuente (marcas omitidas o intercambiadas, por ejemplo las marcas de tono equivalentes a ่ y ้).
- Las lineas muy largas (mas de 3200 px de ancho tras escalar a altura 48) se comprimen y pierden precision; hay que dividirlas antes.
- No soporta texto vertical, lineas rotadas ni idiomas distintos de tailandes e ingles.
- Entrenamiento solo con datos sinteticos: puede degradarse en dominios reales alejados de los documentos cubiertos.
- Licencia propia `finema-model-license` etiquetada como "other": deben revisarse los terminos antes de uso comercial.
- El detector `det.onnx` es PP-OCRv6 tiny sin modificar, por lo que sus limitaciones de deteccion se heredan.
- Riesgo de alucinacion en lineas con recortes deficientes o texto ilegible; la confianza media por debajo de aproximadamente 0,8 suele indicar recorte malo o texto no legible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1
- Finema (organizacion): https://finema.co
