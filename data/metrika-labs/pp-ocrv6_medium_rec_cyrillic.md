# metrika-labs/PP-OCRv6_medium_rec_cyrillic

## Resumen

PP-OCRv6_medium_rec_cyrillic es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino del reconocimiento de texto PP-OCRv6_medium de PaddlePaddle. Resuelve el problema de la baja cobertura que los modelos OCR genéricos ofrecen para alfabetos cirílicos, especialmente en documentos escaneados de baja calidad, con distorsiones o defectos de impresión.

El modelo se entrenó sobre 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos reales de documentos e imágenes sintéticas. Cubre lenguas como ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol, entre otras que emplean el alfabeto cirílico.

Se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 0,1 GB, y está pensado para integrarse en pipelines de PaddleOCR (GPU) o en formato ONNX para inferencia rápida en CPU mediante RapidOCR. Es relevante para proyectos de digitalización documental, extracción de datos y procesamiento de documentos en lenguas cirílicas donde los OCR comerciales o multilingües genéricos rinden de forma insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto PP-OCRv6 (familia PaddleOCR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de líneas de texto, no generativo) |
| Tipos de cuantizacion | no disponible (existe variante ONNX para CPU) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otras lenguas cirílicas según la model card: macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | PaddlePaddle (nativo); variante ONNX disponible en repo separado |
| Tamano del repositorio | 0,1 GB |
| Modelo base | PaddlePaddle/PP-OCRv6_medium_rec |
| Pipeline | image-to-text |
| Libreria | PaddleOCR |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de la familia PP-OCRv6 de PaddlePaddle, una arquitectura ligera y rápida diseñada para extraer cadenas de texto a partir de recortes de líneas de texto previamente detectadas. Metrika Labs realizó un ajuste fino sobre el modelo base PP-OCRv6_medium_rec, adaptando su vocabulario y comportamiento al alfabeto cirílico y a una amplia variedad de lenguas que lo emplean.

El entrenamiento empleó 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos reales de documentos con imágenes sintéticas. Este enfoque mixto busca mejorar la robustez ante distorsiones, defectos de impresión y baja calidad de imagen, condiciones frecuentes en digitalización documental. La model card no detalla la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de reconocimiento).

Como innovación práctica, la model card documenta un ajuste del preprocesado de redimensionado (operación de resize) que mejora el reconocimiento en documentos con relaciones de aspecto atípicas. La versión medium se ofrece como la opción de mayor precisión frente a la variante tiny, y existe una conversión a ONNX para inferencia en CPU con RapidOCR.

## Capacidades

- Reconocimiento de texto impreso en alfabeto cirílico para múltiples lenguas (ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol y otras).
- Reconocimiento de texto manuscrito, limitado actualmente al ruso; lee bien escritura clara pero puede fallar con cursiva o caligrafía poco legible.
- Salida de texto con puntuaciones de confianza por línea reconocida (`rec_scores`).
- Integración en pipeline completo de detección + reconocimiento con PaddleOCR.
- Inferencia en GPU vía PaddlePaddle y en CPU vía ONNX/RapidOCR.
- Robustez ante imágenes de baja calidad, distorsiones y defectos de impresión, según los benchmarks del autor.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Digitalización de archivos y documentos históricos en ruso y otras lenguas cirílicas: el modelo reconoce texto impreso y manuscrito ruso claro, lo que permite convertir escaneos de baja calidad en texto editable para su indexación y búsqueda.
- Extracción de datos de facturas y formularios en países de la CEI: combinado con el detector PP-OCRv6_medium_det, permite extraer campos de texto de documentos administrativos y comerciales en kazajo, uzbeko o ruso.
- Procesamiento de prensa y publicaciones periódicas: su tolerancia a defectos de impresión y distorsiones lo hace adecuado para OCR de periódicos escaneados y revistas antiguas.
- Digitalización de documentos académicos y bibliográficos: permite convertir tesis, artículos y libros en cirílico a texto plano para su análisis, búsqueda o minería de datos.
- Automatización de la digitalización en servidores sin GPU: la variante ONNX con RapidOCR permite desplegar el reconocimiento en CPU con latencia baja, útil para lotes masivos de documentos.
- Procesamiento de documentos multilingües en la región euroasiática: cubre once lenguas declaradas y otras cirílicas, lo que simplifica pipelines que antes requerían varios modelos por idioma.
- Enriquecimiento de bases de datos documentales: la salida con puntuaciones de confianza permite filtrar líneas dudosas y marcar revisiones manuales en flujos de control de calidad.

## Benchmarks y rendimiento

La model card incluye gráficas de resultados en benchmarks OCR difíciles (con distorsiones, defectos de impresión e imágenes de baja calidad), tanto para texto cirílico multilingüe como para ruso, pero no se proporcionan valores numéricos en la información disponible. El autor publica el conjunto de evaluación `ru-ocr-benchmark-hard` para ruso. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,1 GB y se trata de un modelo ligero de reconocimiento, por lo que la huella de memoria es reducida.
- GPU recomendadas: no especificadas por el autor; al ser un modelo ligero de PP-OCRv6, cabe en GPU de consumo como RTX 4090 o incluso en GPUs de gama media, aunque no se han publicado requisitos oficiales.
- Inferencia en CPU: soportada mediante la variante ONNX y RapidOCR (recomendada por el autor para CPU).
- Opciones de despliegue: PaddleOCR con PaddlePaddle (recomendado para GPU), RapidOCR con ONNX (recomendado para CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas cirílicos | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_medium_rec_cyrillic (este) | OCR reconocimiento | Sí, amplio (11+ lenguas) | Apache 2.0 | PaddlePaddle / ONNX | Ajuste fino de Metrika Labs sobre PP-OCRv6_medium |
| PP-OCRv6_tiny_rec_cyrillic (Metrika Labs) | OCR reconocimiento | Sí | Apache 2.0 | PaddlePaddle / ONNX | Variante más pequeña y rápida, menor precisión |
| PP-OCRv6_medium_rec (PaddlePaddle) | OCR reconocimiento | Genérico, sin especialización cirílica | no disponible | PaddlePaddle | Modelo base sin ajuste fino para cirílico |
| Tesseract OCR | OCR clásico | Soporte variable por idioma | Apache 2.0 | Propio | Alternativa clásica; no se dispone de comparación numérica en la información |

No se dispone de datos de rendimiento comparativo numérico con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El reconocimiento de texto manuscrito solo está soportado en ruso; para otras lenguas cirílicas el manuscrito no está cubierto.
- Puede cometer errores con escritura cursiva o caligrafía poco legible, incluso en ruso.
- Es un modelo de reconocimiento de líneas de texto, no un modelo generativo ni conversacional; requiere un detector de texto previo (por ejemplo, PP-OCRv6_medium_det).
- No se han publicado métricas numéricas de benchmarks en la información disponible, lo que dificulta una evaluación cuantitativa previa al despliegue.
- La model card no detalla sesgos conocidos ni la composición exacta del dataset de entrenamiento.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de errores de transcripción en imágenes de baja calidad; conviene usar las puntuaciones de confianza para filtrar.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los modelos base y datasets de terceros citados (HWR200, PaddleOCR).
- La lista de idiomas de la model card incluye más lenguas que los tags de Hugging Face; conviene validar el rendimiento en la lengua concreta antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante ONNX (RapidOCR, CPU): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Variante tiny: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Variante tiny ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
