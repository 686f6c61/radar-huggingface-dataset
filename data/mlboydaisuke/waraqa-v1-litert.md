# mlboydaisuke/waraqa-v1-LiteRT

## Resumen

Waraqa v1 line reader LiteRT es una conversión a formato LiteRT (`.tflite`) del lector de líneas del modelo OCR Waraqa v1, desarrollado por iEasyBooks para reconocimiento de texto impreso en libros árabes. El paquete original `mlboydaisuke/waraqa-v1-LiteRT` contiene únicamente el componente de lectura de línea aislada: recibe una imagen de una sola línea de texto y devuelve la transcripción en orden de lectura, incluyendo texto mixto árabe-latino.

La relevancia de esta ficha radica en que permite ejecutar el lector OCR en dispositivos de borde (edge) sin dependencias de PyTorch ni ONNX Runtime: el archivo `reader-f32.tflite` (47,4 MB, pesos float32) expone dos firmas de tamaño fijo, `line` (64 × 1.024 píxeles) y `long_line` (64 × 2.048 píxeles), y ha sido verificado en CPU Linux x86-64 y en la GPU de un Pixel 8a.

El modelo base es `ieasybooks-org/waraqa` (revisión `e483289`), convertido mediante la herramienta `hf-to-litertlm`. Se distribuye bajo licencia Apache-2.0 y está orientado exclusivamente al idioma árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es un OCR image-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible (el archivo `reader-f32.tflite` pesa 47,4 MB en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto por línea; entrada fija de 64 × 1.024 o 64 × 2.048 píxeles) |
| Tipos de cuantizacion | Solo float32 en esta conversión |
| Idiomas soportados | Árabe (`ar`), con soporte para texto mixto árabe-latino y dígitos árabe-índicos y latinos |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (`reader-f32.tflite`), con dos firmas: `line` y `long_line` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del lector (no se indica si es un transformer encoder-decoder, un modelo CNN+CTC o híbrido). Lo que sí se documenta es la interfaz de inferencia: la entrada es un tensor float32 `image` de forma `[1, 1, 64, W]` (con `W` = 1.024 para `line` y 2.048 para `long_line`), con tinta codificada como 1 y papel como 0, relleno de ceros a la derecha, y un tensor int32 `width` de forma `[1]` con la anchura previa al relleno. La salida proporciona log-probabilidades sobre 224 clases por cada 4 píxeles de anchura.

El post-procesado documentado consiste en conservar los primeros `ceil(width / 4)` pasos, tomar la clase más probable en cada uno, fusionar repeticiones contiguas de la misma clase, descartar la clase 0 y mapear cada clase restante menos uno contra `alphabet.json` (223 caracteres conocidos). La función `logical_from_visual` de `bidi.py` reordena el texto al orden de lectura.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La conversión se realizó desde `pytorch/v1.safetensors` en la revisión `e483289` del modelo base mediante `hf-to-litertlm`.

## Capacidades

- Reconocimiento de texto impreso en árabe a partir de una imagen de una sola línea.
- Manejo de texto mixto árabe-latino en la misma línea.
- Reconocimiento de dígitos árabe-índicos y latinos.
- Soporte de signos diacríticos (vowel marks) y signos de puntuación ASCII, como corchetes.
- Reordenación bidireccional del texto al orden de lectura mediante `bidi.py`.
- Dos modos de entrada: `line` (hasta 1.024 píxeles de anchura) y `long_line` (hasta 2.048 píxeles).
- No detecta ni segmenta líneas dentro de una página: esa tarea corresponde al paquete original `waraqa`.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales más allá de imagen a texto.

## Casos de uso

- Digitalización de libros árabes impresos en dispositivos de borde: el archivo `.tflite` de 47,4 MB puede ejecutarse en un móvil o en una Raspberry Pi; el pipeline segmenta cada línea de la página y llama al lector línea a línea.
- Aplicaciones móviles de lectura asistida: integración en apps Android mediante LiteRT para transcribir una línea fotografiada por el usuario y mostrarla en orden de lectura correcto.
- Procesamiento de documentos históricos o escaneados: extracción de texto de líneas con mezcla de árabe y latino (por ejemplo, citas o términos técnicos en inglés dentro de texto árabe).
- Indexación y búsqueda en corpus árabes: conversión de páginas escaneadas a texto plano para alimentar motores de búsqueda o bases de datos documentales.
- Verificación de calidad OCR en pipelines editoriales: uso del lector como componente de referencia para comparar transcripciones y detectar líneas mal segmentadas.
- Digitalización de material educativo en árabe: extracción de texto de libros de texto impresos para generar versiones accesibles o reeditables.
- Ejecución offline en entornos sin conectividad: al ser un archivo LiteRT autocontenido, permite OCR local sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card reporta una comprobación de fidelidad frente al lector original (`models/v1.onnx` con ONNX Runtime en CPU Linux x86-64) sobre 16 líneas sintéticas renderizadas en Noto Naskh Arabic (con Noto Sans para la palabra latina y los corchetes), que incluían frases árabes, signos diacríticos, dígitos árabe-índicos y latinos, corchetes ASCII, una palabra latina, una línea con solo un punto y una línea lo bastante larga para `long_line`. El lector original acertó los 465 caracteres tras normalización Unicode y eliminación de diacríticos.

| Entorno | Líneas con la misma secuencia de caracteres | Mayor diferencia absoluta de log-probabilidad respecto al original |
|---|---:|---:|
| Linux x86-64, CPU | 16 de 16 | 0,014 |
| Pixel 8a, GPU (todas las operaciones), float32 | 16 de 16 | 0,014 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite al modelo base para resultados del pipeline completo de Waraqa sobre páginas reales de libros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo pesa 47,4 MB en float32, por lo que la huella en memoria es reducida y compatible con dispositivos móviles.
- GPU recomendadas: no se especifican; verificado en la GPU de un Pixel 8a y en CPU Linux x86-64.
- Cabe en GPU de consumo: sí, dado el tamaño del archivo (47,4 MB) y la naturaleza del modelo.
- Opciones de despliegue: LiteRT (antes TensorFlow Lite) en Android, Linux y otros entornos compatibles; el paquete incluye `read_lines.py`, `preprocess.py` y `bidi.py` para ejecución en CPU con Python 3.12 y `uv`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waraqa v1 line reader LiteRT | No disponible (47,4 MB en float32) | Imagen de línea, 64 × 1.024 o 64 × 2.048 píxeles | 16/16 líneas idénticas al original en la comprobación sintética | Apache-2.0 | Hugging Face (`mlboydaisuke/waraqa-v1-LiteRT`) |
| Waraqa v1 original (`ieasybooks-org/waraqa`) | No disponible | Pipeline completo de página/libro | Resultados publicados en la model card original | Apache-2.0 | Hugging Face |
| Otros OCR árabes (p. ej. Tesseract, EasyOCR) | No disponible | Variable | No disponible en la información proporcionada | Variable | Variable |

No se dispone de datos comparativos de benchmarks frente a otros modelos OCR en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo lee líneas ya segmentadas: no localiza ni separa líneas dentro de una página; para páginas completas hay que usar el paquete original `waraqa`.
- Entrada de tamaño fijo: las líneas se escalan a 64 píxeles de alto y, si superan 2.048 píxeles de anchura, se comprimen a esa anchura, lo que puede degradar la precisión en líneas muy largas.
- La comprobación de precisión se realizó sobre 16 líneas sintéticas y limpiamente renderizadas; no hay datos de rendimiento sobre páginas reales de libros en esta conversión.
- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado para libros árabes impresos puede tener un rendimiento inferior en otros estilos tipográficos, escritura manuscrita o textos no árabes.
- Riesgo de alucinación: no se documenta; en OCR, los errores se manifiestan como sustituciones de caracteres en lugar de texto inventado, pero no hay datos específicos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; se incluyen `LICENSE` y `NOTICE`.
- Caveat para producción: esta conversión solo expone pesos float32; no hay versiones cuantizadas (int8, int4) en el paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/waraqa-v1-LiteRT
- Modelo base: https://huggingface.co/ieasybooks-org/waraqa
- Revisión del modelo base usada en la conversión: https://huggingface.co/ieasybooks-org/waraqa/tree/e4832897906b6de6fdbe4245653031ddc70ede33
- LiteRT (Google AI Edge): https://github.com/google-ai-edge/LiteRT
- Herramienta de conversión `hf-to-litertlm`: https://github.com/john-rocky/hf-to-litertlm
- Documentación de `uv`: https://docs.astral.sh/uv/
