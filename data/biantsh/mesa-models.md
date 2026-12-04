# biantsh/mesa-models

## Resumen

`biantsh/mesa-models` es un repositorio de artefactos auxiliares publicado por el desarrollador biantsh para la aplicación Mesa (https://page.mesa.app). No se trata de un modelo de lenguaje generativo, sino de un paquete de ficheros que la aplicación descarga en tiempo de ejecución para dos funciones concretas: generación de embeddings y reconocimiento óptico de caracteres (OCR). El repositorio empaqueta variantes del modelo de embeddings Google EmbeddingGemma 2 junto con detectores y reconocedores de texto derivados de PaddleOCR PP-OCRv6 tiny.

La relevancia del repositorio es fundamentalmente de infraestructura: documenta cómo se distribuyen los pesos en cuatro rutas de ejecución distintas (llama.cpp con GGUF en escritorio, ONNX Runtime en escritorio, LiteRT en Android y LiteRT compilado para NPUs Qualcomm SM8750). Todos los ficheros se almacenan comprimidos con zstd en fragmentos de 16 MiB, lo que facilita la descarga parcial y el descomprimido en streaming en dispositivos móviles.

El tamaño total del repositorio es de 2,1 GB y la licencia declarada es Apache 2.0 tanto para los artefactos propios como para los modelos de origen (EmbeddingGemma 2 y PaddleOCR). No hay información sobre parámetros del modelo de embeddings más allá de la referencia a la variante de 740M en el nombre del fichero LiteRT para Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/embeddinggemma-2 para embeddings; PaddleOCR PP-OCRv6 tiny para OCR) |
| Parametros totales | 740M segun el nombre del fichero LiteRT de Qualcomm; no confirmado para el resto de variantes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen ficheros GGUF, ONNX y LiteRT; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, ONNX, LiteRT (.litertlm, .tflite), todos empaquetados con zstd (.zst) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: agrega y, en algunos casos, modifica artefactos de terceros. La parte de embeddings procede de Google EmbeddingGemma 2, distribuida en tres formatos: GGUF para llama.cpp en escritorio, LiteRT genérico para Android y LiteRT compilado específicamente para la NPU Qualcomm SM8750. La parte de OCR procede de PaddleOCR PP-OCRv6 en su variante tiny, con un detector y un reconocedor separados, exportados a ONNX para escritorio y convertidos a TFLite para Android.

Las modificaciones declaradas por Mesa afectan a los cuatro ficheros de OCR (detector y reconocedor en ONNX y en TFLite) y al fichero LiteRT de EmbeddingGemma 2 para Qualcomm SM8750. El resto de artefactos se distribuyen tal cual desde el origen. El empaquetado es homogéneo: cada fichero original se corta en piezas de 16 MiB y cada pieza se comprime como un frame zstd independiente, concatenados en un único `.zst`. Este diseño permite descomprimir por tramos sin necesidad de cargar el fichero completo en memoria, algo crítico en Android.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el repositorio no entrena modelos. Tampoco se describen innovaciones de inferencia más allá del empaquetado zstd por frames y la compilación específica para NPU.

## Capacidades

- Generación de embeddings de texto mediante EmbeddingGemma 2, utilizable para búsqueda semántica, recuperación aumentada y similitud entre documentos.
- Reconocimiento óptico de caracteres con PaddleOCR PP-OCRv6 tiny: detección de regiones de texto y reconocimiento del contenido en imágenes.
- Ejecución en escritorio mediante llama.cpp (embeddings, GGUF) y ONNX Runtime (OCR).
- Ejecución en Android mediante LiteRT, con una variante genérica y otra optimizada para la NPU Qualcomm SM8750.
- Descarga parcial y descompresión en streaming gracias al empaquetado zstd en frames de 16 MiB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica local en la aplicación Mesa: el modelo de embeddings en GGUF permite indexar y recuperar documentos en escritorio sin conexión, ejecutado por llama.cpp.
- Indexación de notas y documentos en Android: la variante LiteRT de EmbeddingGemma 2 permite calcular embeddings en el dispositivo, con la versión compilada para SM8750 acelerando la inferencia en la NPU de terminales compatibles.
- Digitalización de documentos escaneados: el detector y reconocedor PP-OCRv6 tiny extraen texto de imágenes en escritorio vía ONNX Runtime, habilitando la conversión de PDFs e imágenes a texto indexable.
- Captura de texto en móvil: la variante TFLite del OCR permite reconocer texto de la cámara o de capturas de pantalla directamente en Android.
- Recuperación aumentada sobre corpus personales: combinando embeddings y OCR, la aplicación puede construir un índice semántico de documentos propios y responder consultas sobre ellos.
- Distribución eficiente de artefactos en redes lentas: el empaquetado zstd por frames de 16 MiB permite reanudar descargas y descomprimir por partes, útil para dispositivos móviles con almacenamiento limitado.
- Integración en pipelines de procesamiento documental: los ficheros ONNX pueden ejecutarse con ONNX Runtime en servidores para OCR por lotes y generación de embeddings en un pipeline de ingesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo de embeddings de 740M en GGUF puede ejecutarse en CPU; en GPU, una estimación habitual para 740M en FP16 ronda 1,5 GB, pero no se confirma en la documentación.
- GPU recomendadas: no disponibles. La variante LiteRT está compilada para la NPU Qualcomm SM8750 (Android de gama alta); el resto de artefactos no especifica aceleración por GPU.
- Cabe en GPU de consumo: previsiblemente sí para el modelo de embeddings de 740M en cuantizaciones de 4-8 bits, aunque no se documenta.
- Opciones de despliegue: llama.cpp (GGUF, escritorio), ONNX Runtime (OCR, escritorio), LiteRT (Android, embeddings y OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| biantsh/mesa-models | 740M (embeddings) + PP-OCRv6 tiny | No disponible | Apache 2.0 | Hugging Face | Paquete de artefactos para app Mesa, no modelo único |
| google/embeddinggemma-2 | No disponible en esta ficha | No disponible | No disponible en esta ficha | Modelo base en Hugging Face | Origen de la parte de embeddings |
| PaddleOCR PP-OCRv6 tiny | No disponible | No aplica | Apache 2.0 segun la model card | Repositorio PaddleOCR | Origen de la parte de OCR |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: es una colección de artefactos pensada para ser consumida por la aplicación Mesa. No incluye tokenizador, configuración de inferencia ni instrucciones de uso general.
- No se documentan sesgos, riesgos de alucinación ni evaluación de calidad. Al tratarse de embeddings y OCR, los riesgos típicos son sesgos en la representación semántica y errores de reconocimiento en imágenes de baja calidad o idiomas no cubiertos.
- Los idiomas soportados no están declarados; el OCR de PaddleOCR y los embeddings de EmbeddingGemma 2 tienen coberturas propias que no se detallan aquí.
- Los ficheros están empaquetados con zstd en frames de 16 MiB; requieren un descompresor compatible con frames concatenados y no pueden cargarse directamente por llama.cpp, ONNX Runtime o LiteRT sin descomprimir antes.
- La variante LiteRT para Qualcomm SM8750 está compilada para una NPU concreta; no funcionará en otros SoC sin la variante genérica.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos de origen (EmbeddingGemma 2 y PaddleOCR) en sus repositorios originales, ya que la model card afirma que todas son Apache 2.0 sin enlazar a las fuentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria ni mantenimiento documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/biantsh/mesa-models
- Aplicación Mesa: https://page.mesa.app
- Modelo base de embeddings: https://huggingface.co/google/embeddinggemma-2
- PaddleOCR (origen del OCR): https://github.com/PaddlePaddle/PaddleOCR
