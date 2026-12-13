# metrika-labs/PP-OCRv6_tiny_rec_cyrillic_safetensors

## Resumen

PP-OCRv6_tiny_rec_cyrillic_safetensors es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino del modelo base PaddlePaddle/PP-OCRv6_tiny_rec. Se trata de un modelo de reconocimiento de texto (la etapa de "rec" del pipeline OCR, que convierte recortes de imagen en cadenas de texto) orientado a documentos impresos y manuscritos en ruso y otras lenguas que emplean el alfabeto cirílico. Con apenas 623.096 parámetros, es un modelo extremadamente ligero pensado para inferencia rápida incluso en CPU.

El modelo resuelve el problema del OCR multilingüe cirílico en condiciones difíciles: escaneos de documentos reales con distorsiones, defectos de impresión e imágenes de baja calidad. Frente a los modelos OCR genéricos, que suelen estar sesgados hacia el latín, este ajuste cubre explícitamente ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol, entre otras lenguas cirílicas. Es relevante ahora porque ofrece una alternativa muy compacta y de licencia permisiva (Apache 2.0) para pipelines de digitalización de documentos en el espacio postsoviético.

La arquitectura es la de un reconocedor de texto PP-OCRv6 (red convolucional ligera con cabeza de decodificación CTC, según la familia PaddleOCR) y los pesos se distribuyen en formato safetensors para su uso con PaddleOCR y el motor de transformers. El modelo base fue entrenado por Metrika Labs sobre 27 millones de ejemplos variados de texto impreso y manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto PP-OCRv6 (CNN ligera con decodificacion CTC, familia PaddleOCR) |
| Parametros totales | 623.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision image-to-text; entrada de imagen normalizada a 3x48x640 por defecto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; se ofrecen variantes ONNX para inferencia en CPU |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (la model card menciona ademas macedonio, bashkir, osetio, chuvasio, checheno, yakuto y avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (existen variantes ONNX en otros repositorios de la misma familia) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PP-OCRv6 de PaddlePaddle, reconocedores de texto ligeros basados en una red convolucional que procesa la imagen del recorte de texto y produce una secuencia de caracteres mediante decodificación CTC. La entrada se normaliza a una forma de 3x48x640 (alto 48, ancho 640), con escalado dinámico del ancho según la relación de aspecto de la imagen.

Según la model card, los modelos de la familia fueron entrenados por Metrika Labs sobre 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos de documentos reales e imágenes sintéticas. No se detalla la composición exacta del dataset, el número de tokens ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de reconocimiento de texto). El ajuste fino parte del modelo base PaddlePaddle/PP-OCRv6_tiny_rec y añade cobertura de alfabeto cirílico. La model card advierte de que la versión actual solo soporta escritura manuscrita en ruso, y que lee bien la letra clara pero puede fallar con cursiva o caligrafía poco legible.

## Capacidades

- Reconocimiento de texto impreso en cirílico para ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol, entre otras lenguas cirílicas.
- Reconocimiento de escritura manuscrita, limitado actualmente al ruso y con mejor rendimiento en letra clara que en cursiva.
- Salida de texto con puntuación de confianza por línea (`rec_scores`), útil para filtrado y control de calidad.
- Integración con el pipeline completo de PaddleOCR (detección + reconocimiento) mediante `PaddleOCR` y el motor `transformers`.
- Funcionamiento robusto en imágenes degradadas: distorsiones, defectos de impresión y escaneos de baja calidad.
- Inferencia ligera apta para CPU mediante las variantes ONNX y RapidOCR.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo; es un modelo puramente de visión a texto.

## Casos de uso

- Digitalización masiva de documentos en ruso y otras lenguas cirílicas: el modelo reconoce líneas de texto en escaneos de archivos, facturas y formularios, y su tamaño mínimo permite procesar millones de páginas en CPU sin coste de GPU.
- Extracción de texto de documentos históricos o de baja calidad: al estar entrenado sobre escaneos reales con distorsiones y defectos de impresión, es adecuado para corpus degradados donde los OCR genéricos fallan.
- Procesamiento de correspondencia administrativa en varios países de la CEI: cubre ruso, kazajo, uzbeko, kirguís, tayiko y bielorruso en un único modelo, lo que simplifica pipelines multilingües.
- Digitalización de manuscritos rusos claros: notas, formularios rellenados a mano y documentos con letra legible se pueden transcribir automáticamente, con la advertencia de revisión humana en cursiva.
- OCR embebido o en el borde: con 623.096 parámetros y variantes ONNX, puede desplegarse en dispositivos con recursos limitados o en servidores sin GPU para tareas de preprocesado en tiempo real.
- Enriquecimiento de bases de datos documentales: combinado con la detección PP-OCRv6_small_det, permite construir índices de búsqueda de texto completo sobre archivos escaneados en cirílico.
- Automatización de la entrada de datos en back office: la puntuación de confianza por línea permite enrutar automáticamente las transcripciones dudosas a revisión manual.

## Benchmarks y rendimiento

La model card incluye gráficas de resultados en benchmarks de OCR cirílico y ruso (benchmark multilingüe cirílico y benchmark en ruso, este último sobre el dataset `metrika-labs/ru-ocr-benchmark-hard`), pero no se proporcionan los valores numéricos en el texto de la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; con 623.096 parámetros, los pesos ocupan del orden de unos pocos megabytes en precisión completa, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en dispositivos de borde.
- Opciones de despliegue: PaddleOCR con motor `transformers` (recomendado para GPU), variantes ONNX con RapidOCR (recomendado para CPU), y el pipeline completo de PaddleOCR con detección PP-OCRv6_small_det.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por línea en CPU y aún menor en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_tiny_rec_cyrillic (este) | 623.096 | Cirílico (11+ lenguas) | safetensors | Apache 2.0 | Version tiny, enfocada a velocidad |
| PP-OCRv6_small_rec_cyrillic | No disponible | Cirílico | PaddlePaddle / ONNX | Apache 2.0 | Version small de la misma familia, mayor capacidad |
| PP-OCRv6_medium_rec_cyrillic | No disponible | Cirílico | PaddlePaddle / ONNX | Apache 2.0 | Version medium, la de mayor capacidad de la familia |
| PP-OCRv6_tiny_rec (base) | No disponible | Multilingue generico | PaddlePaddle | Apache 2.0 | Modelo base sin ajuste especifico a cirilico |

Las tres variantes (tiny, small, medium) de Metrika Labs comparten licencia y cobertura idiomática; la diferencia principal es el equilibrio entre tamaño, velocidad y precisión, aunque no se dispone de los recuentos de parámetros de las variantes small y medium en la información proporcionada.

## Limitaciones y advertencias

- El reconocimiento de escritura manuscrita solo está soportado en ruso; en otras lenguas cirílicas el modelo está pensado para texto impreso.
- El rendimiento en cursiva o caligrafía poco legible puede degradarse; la model card recomienda revisión en esos casos.
- Es un modelo de reconocimiento de texto, no un OCR completo: requiere un detector de texto previo (por ejemplo, PP-OCRv6_small_det) para funcionar sobre documentos completos.
- Riesgo de errores en caracteres visualmente similares del alfabeto cirílico y en imágenes de muy baja resolución o con ruido extremo.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de los benchmarks citados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento y del modelo base PaddlePaddle.
- La información sobre cuantización y rendimiento numérico es escasa; para producción conviene validar con el benchmark `ru-ocr-benchmark-hard` antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_safetensors
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Colección OCR cirílico de Metrika Labs: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub de Metrika Labs: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Variante ONNX tiny (CPU): https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante small (GPU): https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic
- Variante medium (GPU): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio original PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
