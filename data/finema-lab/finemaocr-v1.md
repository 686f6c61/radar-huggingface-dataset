# finema-lab/FinemaOCR-V1

## Resumen

FinemaOCR-V1 es un modelo OCR compacto para documentos en tailandés e inglés desarrollado por Finema. Se distribuye como dos ficheros ONNX que suman 8,4 MB: un detector de líneas de texto (`det.onnx`, PP-OCRv6 tiny de PaddlePaddle, 1,8 MB, sin modificar) y un reconocedor propio (`model.onnx`, 1,64 M de parámetros, 6,6 MB) que usa decodificación CTC sobre 530 clases definidas en `charset.json`.

El modelo resuelve la lectura de páginas completas: detecta las líneas, las recorta con perspective warp, las reconoce y devuelve el texto en orden de lectura junto con la caja de cada línea y una puntuación de confianza. Su relevancia principal es la eficiencia: funciona en CPU con ONNX Runtime, con soporte de batch y tamaño dinámicos, y está entrenado exclusivamente con datos sintéticos (2,84 millones de líneas renderizadas), lo que evita depender de escaneos reales para el entrenamiento.

La versión publicada sustituye al primer reconocedor de FinemaOCR-V1 (300.000 updates) por el mismo modelo entrenado durante 600.000 updates, manteniendo sin cambios el detector, el charset, la configuración y el formato de entrada/salida, por lo que es un reemplazo directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector PP-OCRv6 tiny (PaddlePaddle) + reconocedor CNN con cabeza CTC (arquitectura exacta no disponible) |
| Parametros totales | 1,64 M en el reconocedor; el detector no detalla recuento (1,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de imagen con altura 48 px y anchura entre 16 y 3200 px, múltiplo de 16 |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX float32) |
| Idiomas soportados | Tailandés, inglés, dígitos tailandeses y arábigos, símbolos comunes |
| Licencia | finema-model-license (licencia propia, categoría "other") |
| Formato de pesos | ONNX (`model.onnx`, `det.onnx`); inferencia con ONNX Runtime en CPU o GPU |

## Arquitectura y entrenamiento

El pipeline es de dos etapas. Primero, `det.onnx` (detector PP-OCRv6 tiny sin modificar) predice un mapa de probabilidad de texto sobre la página: se añade margen blanco, se escala el lado largo a 1280 px y las regiones por encima de 0,3 se convierten en cajas rotadas; las cajas con puntuación inferior a 0,6 se descartan y el resto se expanden con DB unclip ratio 1,5. Después, cada caja se recorta con perspective warp (las cajas mucho más altas que anchas se tratan como texto vertical y se giran) y se pasa al reconocedor en lotes de anchuras similares.

El reconocedor toma una línea recortada ajustada, la redimensiona a altura 48 manteniendo proporción (anchura redondeada al alza a múltiplo de 16, mínimo 16, máximo 3200), convierte a escala de grises, aplana el fondo estimándolo por columnas a partir de los márgenes superior e inferior (para ver siempre texto oscuro sobre fondo blanco), vuelve a 3 canales, normaliza a [-1, 1] con `(pixel / 255 - 0.5) / 0.5` en formato CHW y rellena con 0 a la derecha en los lotes. La salida es `float32 [batch, width / 4, 530]` de probabilidades por frame; la decodificación es CTC greedy (argmax por frame, fusión de ids repetidos, eliminación del blank id 0 y mapeo mediante `charset.json`). La confianza es la probabilidad media de los caracteres conservados.

El entrenamiento usa exclusivamente datos sintéticos: aproximadamente 2,84 millones de líneas de texto renderizadas en diez grupos, con muestreo por grupo ajustado durante el entrenamiento. El grupo mayor es el de líneas de documentos escaneados simulados (593 k líneas, 24% de muestreo), generadas renderizando páginas, aplicando un escaneo simulado y recortándolas con el detector de líneas de producción. No se usan escaneos reales, fotos ni muestras de escritura manual en el entrenamiento. No se indica si hubo RLHF/DPO (no aplica a un modelo OCR) ni la composición completa de los diez grupos.

## Capacidades

- OCR de página completa: devuelve el texto en orden de lectura, una línea por fila, con caja de cuatro esquinas y confianza por línea.
- Reconocimiento de líneas ya recortadas sin pasar por el detector (`ocr.recognize()`).
- Detección de texto con cajas rotadas y tratamiento de texto vertical.
- Normalización automática de fondo y contraste mediante `flatten()`, válida para documentos con fondos de color.
- Idiomas: tailandés e inglés, dígitos tailandeses y arábigos, símbolos comunes.
- Filtrado de líneas por confianza mínima (`page.min_confidence`) para descartar sellos, firmas y ruido.
- Ejecución en CPU o GPU con ONNX Runtime, con batch y tamaño dinámicos.
- Interfaz de línea de comandos (`python inference.py page.jpg` o `--lines`) y API Python (`FinemaOCR`).
- No dispone de tool calling, modo de razonamiento, visión general más allá de OCR ni capacidades de agente.

## Casos de uso

- Digitalización de documentos legales y gubernamentales tailandeses: el modelo está evaluado sobre escaneos reales de este tipo (CER de 3,53% en 3.108 líneas), por lo que es adecuado para pipelines de archivo y extracción de texto en papel impreso.
- Extracción de texto en servidores sin GPU: al ocupar 8,4 MB y ejecutarse en CPU con ONNX Runtime, permite desplegar OCR en contenedores ligeros o entornos con recursos limitados.
- Procesamiento por lotes de formularios: el reconocedor admite batch de líneas de anchura similar, lo que reduce el coste por página en volúmenes altos de documentos estructurados.
- OCR de documentos fotografiados y texto en escena: el conjunto de evaluación de líneas impresas incluye documentos digitales, escaneos legales, documentos fotografiados y texto en escena, con CER del 3,6% en esa porción.
- Integración en aplicaciones de captura de documentos: la API devuelve cajas y confianza por línea, lo que permite filtrar regiones de baja confianza (sellos, firmas, ruido) antes de pasar el texto a un sistema posterior.
- Preprocesado para búsqueda o indexación: el orden de lectura (filas agrupadas por altura y ordenadas de izquierda a derecha) facilita generar texto plano indexable a partir de páginas escaneadas.

## Benchmarks y rendimiento

Evaluación sobre líneas de texto, con decodificación greedy, sin modelo de lenguaje y texto normalizado en NFC:

| Conjunto de prueba | Líneas | CER | Coincidencia exacta de línea | Tasa de error en marcas de tono |
|---|---:|---:|---:|---:|
| Escaneos reales: documentos gubernamentales y legales tailandeses (held out) | 3.108 | 3,53% | 56,0% | 9,45% |
| Conjunto sintético held out (impreso, formularios, fotos, escritura manual) | 48.039 | 1,44% | 85,1% | No disponible |

Sobre 584 recortes reales de línea con etiquetas verificadas manualmente (también held out):

| Porción | Líneas | CER |
|---|---:|---:|
| Impreso (documentos digitales, escaneos legales, documentos fotografiados, texto en escena) | 353 | 3,6% |
| Escritura manual tailandesa real | 231 | 47,2% |

Comparación con la versión anterior (300.000 updates):

| Métrica | Anterior (300k) | Esta versión (600k) |
|---|---:|---:|
| CER en escaneos reales (3.108 líneas) | 3,57% | 3,53% |
| Coincidencia exacta en escaneos reales | 55,4% | 56,0% |
| Tasa de error en marcas de tono | 10,8% | 9,45% |
| CER sintético held out | 1,64% | 1,44% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; las métricas anteriores son las únicas reportadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El reconocedor pesa 6,6 MB y el detector 1,8 MB, por lo que la huella en memoria es mínima y cabe en cualquier GPU consumer.
- GPU recomendadas: el modelo está pensado para CPU con ONNX Runtime; también admite GPU mediante ONNX Runtime sin requisitos específicos indicados.
- Cabe en GPU consumer: sí, en cualquier GPU, dado el tamaño de los ficheros (8,4 MB en total).
- Opciones de despliegue: ONNX Runtime (CPU o GPU) con `inference.py` como implementación de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR ONNX).
- Latencia y throughput: no disponibles. La model card solo indica que "runs fast on CPU" sin cifras.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos OCR en la información disponible. Los datos del propio modelo permiten situarlo frente a su versión anterior (300.000 updates), con mejoras de 0,04 puntos en CER real y 0,19 puntos en CER sintético, pero no hay cifras de alternativas como PP-OCR, Tesseract o TrOCR.

| Modelo | Parámetros | Idiomas | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| FinemaOCR-V1 (esta versión) | 1,64 M (reconocedor) | Tailandés, inglés | finema-model-license | CER 3,53% en escaneos reales tailandeses |
| FinemaOCR-V1 (versión anterior, 300k) | 1,64 M (reconocedor) | Tailandés, inglés | finema-model-license | CER 3,57% en escaneos reales tailandeses |
| Alternativas OCR (PP-OCR, Tesseract, TrOCR) | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Escritura manual: el CER en escritura manual tailandesa real es del 47,2% (231 líneas), muy superior al de texto impreso (3,6%); no es adecuado para manuscritos.
- Marcas de tono: la tasa de error en marcas de tono tailandesas es del 9,45% en escaneos reales, un punto débil relevante para texto tailandés con significado dependiente de tonos.
- Coincidencia exacta: solo el 56,0% de las líneas de escaneos reales se transcriben de forma exacta; para aplicaciones que exigen texto perfecto se necesita revisión o un modelo de lenguaje posterior.
- Confianza baja: valores por debajo de aproximadamente 0,8 suelen indicar un recorte defectuoso o texto ilegible; el filtrado por `page.min_confidence` descarta esas líneas pero también puede eliminar texto válido.
- Dependencia del preprocesado: llamar a `model.onnx` directamente exige replicar exactamente el redimensionado, el aplanado de fondo y la normalización, o la precisión cae.
- Entrenamiento solo sintético: no se usaron escaneos reales, fotos ni escritura manual, lo que puede limitar la generalización a dominios reales no representados en la síntesis.
- Licencia: la licencia es `finema-model-license` (categoría "other"); no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el texto de la licencia antes de desplegar en producción.
- Idiomas: solo tailandés e inglés; no hay soporte declarado para otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1
- Web de Finema: https://finema.co
