# disavowed913/ByteInk

## Resumen

ByteInk es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto impreso en inglés, publicado por el usuario disavowed913 en Hugging Face. Se distribuye como un único fichero ONNX cuantizado a INT8 de apenas 6,1 MB (5,82 MiB), lo que lo convierte en una opción extremadamente ligera para inferencia en CPU y en entornos con recursos muy limitados.

El modelo sigue un enfoque CTC (Connectionist Temporal Classification) sobre una entrada de imagen en escala de grises de 32x640 píxeles, produciendo 160 pasos temporales y 118 clases de salida (un token blank más 117 caracteres). Su vocabulario cubre ASCII básico (dígitos, letras, puntuación y espacio) junto con símbolos tipográficos, monetarios y matemáticos habituales, como ₹, €, £, ¥, ×, ÷, ±, ≤, ≥, °, ©, ®, ™, •, →, ✓, comillas tipográficas y guiones largos.

Es relevante porque demuestra que es posible empaquetar un OCR de líneas funcional en menos de 6 MB con cuantización INT8 y runtime ONNX, sin dependencias de GPU ni de frameworks pesados. Está pensado para pipelines de OCR en producción donde el coste por inferencia, el tamaño del binario o la portabilidad entre plataformas son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR de líneas basado en CTC (entrada 32x640, 160 pasos temporales, 118 clases) |
| Parametros totales | no disponible (tamaño del fichero ONNX: 6.107.225 bytes, ~5,82 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 32x640 píxeles, 160 timesteps de salida) |
| Tipos de cuantizacion | INT8 (único formato publicado) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime), fichero `byteink.onnx` |

## Arquitectura y entrenamiento

ByteInk es un reconocedor de líneas de texto con decodificación CTC. La entrada es una imagen en escala de grises de un solo canal, normalizada por imagen con la fórmula `(x/255 - mean) / (std + 0.05)`, con forma `[batch, 1, 32, 640]` en float32. La salida son logits de forma `[batch, 160, 118]` en float32, donde 118 corresponde a 1 token blank más 117 caracteres. El modelo se distribuye ya cuantizado a INT8 en un único grafo ONNX, lo que reduce el tamaño a 6,1 MB y permite ejecución en CPU.

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de bloques convolucionales o recurrentes), el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documenta ningún mecanismo de decodificación especulativa ni atención lineal. El único dato técnico verificable es el esquema de entrada/salida descrito en la model card y el conjunto de 117 caracteres que el modelo puede emitir.

## Capacidades

- Reconocimiento de líneas de texto impreso en inglés a partir de recortes de imagen en escala de grises.
- Salida con puntuación de confianza por línea mediante la función `read_line` del script `infer.py`.
- Vocabulario de 117 caracteres: dígitos ASCII, letras, puntuación, espacio y símbolos especiales (₹, €, £, ¥, ×, ÷, ±, ≤, ≥, °, ©, ®, ™, •, →, ✓, comillas tipográficas ‘ ’ “ ”, guiones – y —).
- Ejecución en CPU mediante ONNX Runtime, con soporte multiplataforma derivado del formato ONNX.
- Inferencia por lotes (dimensión `batch` en la entrada y la salida).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general (más allá de OCR de líneas), audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de documentos escaneados en servidores sin GPU: al ser un ONNX INT8 de 6 MB ejecutable en CPU, se puede desplegar en contenedores ligeros para extraer líneas de texto de facturas, formularios o informes escaneados sin aprovisionar aceleradores.
- OCR en dispositivos de borde (edge computing): su tamaño reducido y la ausencia de dependencias de CUDA permiten integrarlo en Raspberry Pi, mini-PC industriales o dispositivos móviles con ONNX Runtime para leer etiquetas, tickets o carteles en campo.
- Extracción de líneas en pipelines de procesamiento de PDF: combinado con un detector de líneas previo (por ejemplo, un modelo de detección de texto), ByteInk reconoce cada recorte de línea y devuelve texto con confianza, útil para indexar documentos en buscadores internos.
- Procesamiento de documentos con símbolos monetarios y matemáticos: su vocabulario incluye ₹, €, £, ¥, ×, ÷, ±, ≤, ≥ y °, lo que lo hace adecuado para extraer importes, expresiones y unidades de informes financieros o técnicos en inglés.
- Verificación de calidad en líneas de impresión: al devolver una puntuación de confianza por línea, puede usarse en control de calidad para marcar etiquetas o códigos impresos con baja confianza y enviarlos a revisión humana.
- Prototipado rápido de aplicaciones OCR: el script `infer.py` y el `requirements.txt` mínimos permiten poner en marcha un OCR de líneas en pocos minutos, útil para validar ideas antes de invertir en modelos mayores.
- Preprocesado para sistemas RAG sobre documentos escaneados: extraer el texto línea a línea de PDFs no nativos en inglés y alimentar un índice vectorial, con la ventaja de que el modelo cabe en cualquier entorno de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el fichero ONNX ocupa 6,1 MB y la activación dominante es la salida `[batch, 160, 118]` en float32 (aproximadamente 75 KB por elemento del lote), por lo que el consumo de memoria es de decenas de megabytes como máximo.
- GPU recomendadas: no se requieren; el modelo está diseñado para CPU. Cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) podría ejecutarlo, pero no aporta ventajas significativas dado el tamaño.
- Cabe en cualquier GPU consumer y en CPU de gama baja; no se necesita una RTX 4090 ni aceleradores de datacenter.
- Opciones de despliegue: ONNX Runtime (librería declarada en la model card), con posibilidad de usar los execution providers de ONNX Runtime (CPU, CUDA, DirectML, CoreML, etc.). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo INT8 de 6 MB en CPU, se espera una latencia baja por línea, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ByteInk | OCR de líneas CTC, ONNX INT8 | 6,1 MB | Imagen 32x640, 160 timesteps | MIT | Hugging Face (disavowed913/ByteInk) |
| Tesseract (LSTM) | OCR clásico | Decenas de MB | Imagen de línea o página | Apache 2.0 | Repositorio oficial / paquetes del sistema |
| EasyOCR | OCR basado en deep learning | Cientos de MB | Imagen de texto | Apache 2.0 | PyPI / GitHub |
| PaddleOCR (modelos ligeros) | OCR deep learning | Decenas de MB | Imagen de texto | Apache 2.0 | GitHub / PaddlePaddle |

La comparación se basa en características generales de la categoría; no hay datos de benchmarks publicados para ByteInk que permitan comparar precisión frente a estas alternativas. La ventaja diferencial de ByteInk es su tamaño (6,1 MB en un único fichero ONNX INT8) y su licencia MIT permisiva, mientras que Tesseract, EasyOCR y PaddleOCR ofrecen ecosistemas más maduros y soporte multilingüe.

## Limitaciones y advertencias

- Solo soporta inglés; no reconoce otros idiomas ni alfabetos no latinos.
- Está limitado a texto impreso; no se documenta rendimiento en escritura manuscrita.
- La entrada es una línea de texto recortada de 32x640 píxeles; no procesa páginas completas ni detecta regiones de texto por sí mismo, por lo que requiere un detector de líneas previo.
- El vocabulario de 117 caracteres es fijo; caracteres fuera de ese conjunto (por ejemplo, acentos no incluidos, alfabetos no latinos o emojis) no pueden generarse.
- Riesgo de alucinación en OCR: como todo modelo generativo CTC, puede producir caracteres plausibles pero incorrectos en imágenes borrosas o con ruido; la puntuación de confianza devuelta por `read_line` ayuda a filtrar, pero no elimina el riesgo.
- No hay información publicada sobre sesgos, datos de entrenamiento ni evaluación de precisión, lo que dificulta estimar su comportamiento en dominios concretos.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se publica sin garantías y con cero descargas y cero likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- El repositorio tiene un tamaño declarado de 0.0 GB, aunque el fichero ONNX pesa 6,1 MB; conviene verificar la integridad de los ficheros al descargar.
- No se documenta el proceso de cuantización ni la pérdida de precisión asociada al paso a INT8.

## Enlaces

- Hugging Face: https://huggingface.co/disavowed913/ByteInk
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
