# janakhpon/monocr

## Resumen

MonOCR es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea para texto mon, una lengua austroasiática hablada principalmente en Birmania y Tailandia y escrita con el alfabeto mon-birmano. Lo desarrolla el autor independiente janakhpon y se distribuye como artefactos de despliegue en ONNX y Core ML, sin checkpoint de PyTorch. Resuelve un problema muy concreto: leer una línea de texto mon ya recortada y devolver la cadena correspondiente, con un contrato de entrada estricto y un decodificador CTC voraz.

La arquitectura es una CRNN ligera: un backbone MobileNetV3-Large con cuello de squeeze-excitation, pooling por bandas, dos capas de BiLSTM de 512 unidades, un bloque de self-attention con cuello de botella de 256 dimensiones y 4 cabezas, y una proyección final a 277 clases (incluido el blank) decodificada con CTC. El modelo completo tiene 11.553.437 parámetros entrenables y un grafo ONNX de 46.247.040 bytes en FP32, opset 17.

Es relevante ahora porque cubre una lengua con muy pocos recursos computacionales publicados y porque su autor documenta con inusual rigor las condiciones de evaluación, incluyendo una CER de 0,0095 sobre 1.997 líneas sintéticas de mon en una tipografía no vista, al tiempo que advierte explícitamente de que esa cifra no representa el rendimiento sobre páginas fotografiadas o escaneadas. La versión actual es la v3.5, publicada en la revisión `d3d9d5e`, y no es intercambiable con la v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: MobileNetV3-Large + squeeze-excitation, band pooling, 2x BiLSTM(512), self-attention bottleneck (256 dim, 4 cabezas), Linear(1024 -> 277), CTC |
| Parametros totales | 11.553.437 (todos entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 160x1024 px, salida de hasta 277 clases CTC |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32 en ONNX y Core ML) |
| Idiomas soportados | mon (mnw); el entrenamiento incluye también birmano e inglés según la evaluación |
| Licencia | MIT |
| Formato de pesos | ONNX FP32 (opset 17) y Core ML FP32 (`.mlpackage`); sin checkpoint de PyTorch |

## Arquitectura y entrenamiento

La entrada es una imagen en escala de grises, un canal, float32, con forma `[batch, 1, 160, 1024]`. El eje de batch es dinámico, pero alto y ancho son estáticos. El preprocesado exige un redimensionado que preserve la relación de aspecto hasta altura 160 y un padding de anchura hasta 1024, con normalización `pixel / 127.5 - 1.0` y relleno en blanco, que tras normalizar equivale a `+1.0` y no a `0.0`. La decodificación es CTC voraz sobre 277 clases, con el índice 0 reservado para el blank y un conjunto de 276 caracteres cuyo primer elemento es el espacio U+0020.

El cuello de atención fija la longitud de secuencia en el momento de trazar el grafo, de ahí que la anchura sea estática en 1024: es el cambio que rompe integraciones respecto a la v2, que tenía anchura dinámica, altura 128, 316 clases de salida y 6.575.868 parámetros. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque la evaluación menciona líneas sintéticas en mon, birmano e inglés y una partición retenida por hash que no comparte ninguna secuencia de 20 puntos de código ni de 8 palabras con las líneas de entrenamiento o validación. Tampoco se documenta si hubo RLHF o DPO, algo poco habitual en un modelo OCR.

## Capacidades

- Reconocimiento de texto a nivel de línea sobre recortes de una sola línea de escritura mon.
- Salida de cadena mediante decodificación CTC voraz con 277 clases.
- Cobertura multilingüe parcial en el entrenamiento: mon, birmano e inglés, según las particiones de evaluación.
- Exportación a dos runtimes de despliegue: ONNX Runtime y Core ML, lo que permite inferencia en servidor y en dispositivo.
- Integración con SDKs de segmentación de línea y decodificación en Python, JavaScript, Go y Rust a través de MonDevHub/monocr-onnx.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo de pensamiento: es un modelo OCR especializado, no un modelo de lenguaje.

## Casos de uso

- Digitalización de documentos mon en web: el modelo se sirve ya en producción en ocr.mondevhub.com, de modo que un pipeline puede segmentar líneas y enviar cada recorte al ONNX con la forma 160x1024 para obtener texto editable.
- OCR en aplicaciones móviles sin conexión: los artefactos Core ML y ONNX se empaquetan en las apps Android e iOS, lo que permite reconocer texto mon en el dispositivo sin enviar imágenes a un servidor.
- Extracción de texto de manuscritos impresos digitalizados en tipografías habituales del mon: el modelo rinde mejor con glifos de 28 px o más, donde la CER baja a aproximadamente 0,004.
- Procesamiento por lotes de corpus mon para investigación lingüística: con el eje de batch dinámico se pueden enviar varias líneas por inferencia, siempre que todas se ajusten a la anchura estática de 1024.
- Integración en pipelines políglotas mon-birmano-inglés: las particiones de evaluación muestran CER de 0,0016 en birmano y 0,0016 en inglés, lo que permite usar el mismo modelo en documentos mixtos.
- Servicio de OCR como microservicio en Go o Rust: el wrapper monocr-onnx expone el modelo con segmentación y decodificación, lo que simplifica el despliegue en servicios de baja latencia.
- Preservación digital de material impreso en mon: útil para digitalizar publicaciones con tipografías estándar, con la advertencia de que los escaneos degradados disparan la CER hasta 0,32.

## Benchmarks y rendimiento

Evaluación ampliada sobre 3.002 líneas sintéticas en una tipografía no vista (Pyidaungsu, Regular y Bold), decodificación voraz, CER a nivel de grafema con intervalos de confianza al 95 % por bootstrap:

| Partición | Líneas | CER | IC95 |
|---|---:|---:|---|
| Mon | 1.997 | 0,0095 | [0,0079, 0,0111] |
| Todas (mon, birmano, inglés) | 3.002 | 0,0061 | [0,0053, 0,0072] |
| Birmano | 450 | 0,0016 | [0,0008, 0,0025] |
| Inglés | 451 | 0,0016 | [0,0010, 0,0023] |

Evaluación anterior del 16 de agosto de 2026, superada como cifra principal y medida una sola vez sobre el split de test:

| Partición | CER | IC95 | Exactitud de secuencia |
|---|---:|---|---:|
| Global | 0,0100 | [0,0056, 0,0147] | 85,33 % |
| Mon (n=99) | 0,0113 | [0,0050, 0,0186] | 85,86 % |
| Birmano (n=32) | 0,0027 | [0,0000, 0,0064] | 93,75 % |
| Inglés (n=14) | 0,0103 | [0,0009, ...] | no disponible |

Desgloses adicionales de la evaluación ampliada: los glifos de menos de 28 px obtienen CER de 0,0121 frente a aproximadamente 0,004 en glifos mayores; con degradación apilada tipo escaneo la CER sube a 0,32 global y 0,31 en mon, concentrada en texto pequeño. La confusión entre `င်` y `ၚ်`, que se dibujan igual en las fuentes mon habituales, explica 194 de los 391 errores; tratándolos como equivalentes, la CER en mon baja a 0,0043.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX FP32 ocupa 46,2 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de memoria; el repositorio completo pesa 1,1 GB por incluir también el paquete Core ML y los sidecars.
- GPU recomendadas: cualquier GPU moderna sirve; para servicio de alta concurrencia conviene una T4, L4, A10 o superior. En CPU, el modelo es lo bastante pequeño para ejecutarse en producción sin acelerador.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX con al menos 2 GB de VRAM, e incluso en iGPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (servidor y edge), Core ML en Apple Silicon y dispositivos iOS, y los wrappers de MonDevHub/monocr-onnx para Python, JavaScript, Go y Rust. No se publica checkpoint de PyTorch, así que no hay ruta directa a vLLM, TGI o llama.cpp, que además no aplican a un modelo OCR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales:

| Modelo | Parámetros | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| MonOCR v3.5 | 11,55 M | mon, birmano, inglés | ONNX, Core ML | MIT |
| MonOCR v2 (`a51be11`) | 6,58 M | mon, birmano, inglés | ONNX, Core ML | MIT |
| Tesseract (referencia generalista) | no disponible | muchos, mon no verificado | binario propio | Apache 2.0 |
| TrOCR (referencia generalista) | no disponible | principalmente inglés | PyTorch | MIT |

La comparación de rendimiento frente a Tesseract o TrOCR en mon no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de CER proceden de líneas sintéticas en una sola tipografía: no representan la precisión sobre páginas fotografiadas o escaneadas.
- El texto pequeño (glifos por debajo de 28 px) es el punto débil, con CER de 0,0121 frente a 0,004 en glifos mayores.
- Los renders degradados con ruido tipo escaneo disparan la CER hasta 0,32; debe tratarse como debilidad conocida, no como medida de robustez.
- Confusión inherente entre `င်` y `ၚ်`: se dibujan igual en las fuentes mon comunes y el corpus admite ambas grafías, lo que genera errores que no se pueden resolver desde los píxeles.
- El contrato de entrada es frágil: alimentar uint8 en [0, 255] produce resultados erróneos con alta confianza y sin error; el padding debe ser blanco (`+1.0` tras normalizar), no `0.0`.
- El charset debe cargarse de la misma revisión que los pesos; un charset de otra revisión decodifica todos los índices al carácter equivocado sin lanzar excepción. Además, solo deben eliminarse `\n` y `\r`, ya que un `.strip()` genérico borra el espacio inicial y desplaza todos los índices.
- La anchura de entrada es estática en 1024, lo que rompe integraciones que esperaban anchura dinámica como en la v2; la migración no es directa.
- Las apps Android e iOS no están publicadas en ninguna tienda de aplicaciones.
- Los bindings de monocr-onnx todavía no coinciden en la salida a nivel de página, según su propio README.
- La licencia MIT permite uso comercial, pero no se documentan sesgos específicos del modelo más allá de los errores de confusión gráfica descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janakhpon/monocr
- Demo en producción: https://ocr.mondevhub.com
- Wrapper y SDKs: https://github.com/MonDevHub/monocr-onnx
