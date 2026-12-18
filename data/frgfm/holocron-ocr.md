# frgfm/holocron-ocr

## Resumen

HolOCRon v0.1.0 es un sistema de OCR y comprensión de documentos desarrollado por frgfm, orientado a la lectura offline de documentos impresos en inglés y francés. El modelo convierte una imagen de página en texto estructurado con posiciones (bounding boxes) y orden de lectura, combinando tres componentes especializados: un detector de líneas, un lector de caracteres y un modelo de orden de lectura.

Su principal peculiaridad es el tamaño extremadamente reducido: 292.083 parámetros en total, lo que permite ejecutarlo en CPU, en un iPhone mediante Core ML o en entornos con recursos muy limitados sin GPU. Todo el entrenamiento se realizó desde pesos aleatorios con datos sintéticos (dataset PleIAs/SYNTH-OCR), sin usar predicciones de profesores ni escaneos reales, lo que simplifica el análisis de sesgos y la reproducibilidad del pipeline.

Es relevante para desarrolladores que necesitan OCR ligero, privado y ejecutable en dispositivo (edge), con salida estructurada lista para pipelines de extracción documental, y para investigadores interesados en entrenamiento puramente sintético de sistemas de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos: detector de líneas (40.956 parámetros), lector de caracteres (238.269 parámetros) y modelo de orden de lectura (12.858 parámetros) |
| Parametros totales | 292.083 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo image-to-text, no basado en secuencias de texto) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 (ONNX), FP16 con compresión a 8 bits en Core ML para programas convolucionales |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (.onnx, FP32 e INT8), Core ML (.mlpackage) |

Tamaños de los artefactos publicados:

| Formato | Tamano |
|---|---|
| PyTorch FP32 (checkpoint completo) | 1.311.755 B |
| ONNX FP32 (detector + reader + layout + metadata) | 1.203.858 B |
| ONNX INT8 (detector + reader + layout + metadata) | 388.717 B |
| Core ML (tres .mlpackage + Swift + proyecto Xcode) | 419.294 B |

## Arquitectura y entrenamiento

El sistema no es un transformer generativo, sino un pipeline de visión compuesto por tres redes pequeñas: un detector que localiza líneas de texto en la página, un lector que reconoce los caracteres de cada línea y un modelo de layout que predice el orden de lectura y roles (cabeceras, pies, cuerpo). El checkpoint de PyTorch contiene tres state dictionaries independientes (`detector`, `reader`, `layout`), todos en FP32.

El entrenamiento partió de pesos aleatorios y usó exclusivamente datos sintéticos: 252 páginas renderizadas localmente y 984 páginas elegibles del dataset SYNTH-OCR de PleIAs, además de tiras de texto en vivo. El lector muestreó 4.576.000 líneas (incluyendo recortes repetidos). No se usaron predicciones de modelos profesores ni escaneos reales. La receta completa (generación sintética, entrenamiento, calibración y evaluación) está documentada en el repositorio Holocron. La conversión a Core ML usa inferencia en CPU con programas convolucionales en FP16 y pesos elegibles comprimidos a 8 bits, y layout en FP32.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos impresos en inglés y francés.
- Detección de líneas de texto con bounding boxes en píxeles de la imagen de entrada.
- Reconstrucción del orden de lectura en páginas de varias columnas (el ejemplo incluido procesa una página a dos columnas).
- Clasificación de roles de línea (cabeceras, pies de página, cuerpo) y opción de excluir cabeceras y pies en la salida Markdown (`--body-only`).
- Salida en texto plano, Markdown y JSON con líneas, roles y coordenadas.
- Modo `--scan` para imágenes con perspectiva o rotación (corrección de escaneo).
- Ejecución offline en CPU (ONNX INT8 sin PyTorch) y en dispositivo Apple (Core ML en iPhone con iOS 17 o superior, y en macOS con Apple Silicon).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales más allá de imagen a texto.

## Casos de uso

- Digitalización de documentos en dispositivo: el modelo ONNX INT8 ocupa 388.717 B y se ejecuta en CPU sin PyTorch, lo que permite integrar OCR en aplicaciones de escritorio o servidores ligeros sin GPU para extraer texto de facturas, informes o artículos impresos.
- Aplicaciones iOS de lectura asistida: el paquete Core ML incluye un proyecto Xcode con modos Photo y Live; el modo Live resalta líneas reconocidas en tiempo real con la cámara, útil para accesibilidad o lectura de documentos en movilidad.
- Extracción estructurada en pipelines documentales: la salida JSON con bounding boxes y roles permite alimentar sistemas de extracción de campos (por ejemplo, cabeceras de informe o tablas de dos columnas) sin depender de servicios en la nube.
- Procesamiento por lotes de archivos históricos o internos: al ser Apache 2.0 y ejecutarse offline, es adecuado para digitalizar documentos confidenciales que no pueden salir de la infraestructura propia.
- Investigación en OCR sintético: el checkpoint PyTorch incluye metadatos de entrenamiento y la receta está publicada, lo que permite reproducir o extender el entrenamiento con nuevos idiomas o dominios usando el generador sintético.
- Prototipado rápido en entornos sin GPU: con `uv` y el runner de Python incluido se puede probar una página en CPU en segundos, útil para validar la calidad del OCR antes de invertir en infraestructura.
- Digitalización de documentos bilingües inglés-francés: el soporte nativo de ambos idiomas cubre documentos administrativos o científicos europeos sin necesidad de modelos separados.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación del modelo ONNX INT8 con la métrica Character Error Rate (CER), pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de OCR.

Dato cualitativo disponible: en la imagen de ejemplo incluida (página a dos columnas), las tres rutas de inferencia en Python detectaron 53 líneas; Core ML detectó 54 porque contó una barra en la cabecera como línea separada.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo está diseñado para CPU. El checkpoint FP32 completo ocupa 1,3 MB y el ONNX INT8 389 KB, por lo que cabe en cualquier memoria disponible.
- GPU recomendadas: no se requieren GPU. Cualquier CPU moderna es suficiente; en Apple Silicon se puede usar Core ML en CPU.
- Compatibilidad con GPU de consumo: irrelevante por el tamaño; funciona en cualquier equipo, incluidos portátiles básicos y teléfonos iPhone con iOS 17 o superior.
- Opciones de despliegue: ONNX Runtime (INT8 o FP32) mediante el runner `ocr.py` incluido; PyTorch FP32 desde el repositorio Holocron; Core ML en iOS y macOS con Xcode. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numérica. La model card indica que la inferencia ONNX INT8 funciona offline en CPU y que el runner declara sus propias dependencias.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Como referencia estructural, los sistemas OCR clásicos basados en deep learning (por ejemplo, detectores y reconocedores tipo CRNN o DBNet) suelen tener entre varios millones y decenas de millones de parámetros, mientras que HolOCRon totaliza 292.083 parámetros, un orden de magnitud menor. No se han encontrado en la información disponible comparativas directas con alternativas concretas de OCR ligero.

| Modelo | Parametros | Idiomas | Licencia | Formatos |
|---|---|---|---|---|
| HolOCRon v0.1.0 | 292.083 | en, fr | Apache 2.0 | PyTorch, ONNX, Core ML |
| Alternativas OCR ligeras | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés y francés; otros idiomas o alfabetos no están cubiertos.
- Entrenado exclusivamente con datos sintéticos y sin escaneos reales, por lo que el rendimiento en documentos reales con ruido, degradación, sellos o caligrafía puede degradarse respecto a los datos sintéticos.
- El modelo es OCR de texto impreso; no se documentan capacidades para manuscrito, tablas complejas ni fórmulas matemáticas.
- Riesgo de errores de reconocimiento en caracteres ambiguos; la model card muestra un caso en que Core ML contó una barra de cabecera como línea separada, lo que indica sensibilidad del pipeline a elementos gráficos.
- La evaluación publicada usa CER sobre ONNX INT8, pero los valores no están disponibles en la información proporcionada; no hay garantías cuantitativas de precisión en producción.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de aviso de licencia en la distribución.
- El ejemplo de PyTorch requiere clonar el repositorio Holocron en un commit concreto y usar `uv`; el runner ONNX y la app Apple son autocontenidos.
- La implementación Core ML usa preprocesamiento distinto al de Python, lo que puede producir diferencias en el número de líneas detectadas.
- No dispone de mecanismos de razonamiento, tool calling ni agentes; su uso debe limitarse a la tarea de imagen a texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frgfm/holocron-ocr
- Checkpoint PyTorch FP32: https://huggingface.co/frgfm/holocron-ocr/resolve/main/ocr.pth
- Detector ONNX FP32: https://huggingface.co/frgfm/holocron-ocr/resolve/main/detector.onnx
- Reader ONNX FP32: https://huggingface.co/frgfm/holocron-ocr/resolve/main/reader.onnx
- Detector ONNX INT8: https://huggingface.co/frgfm/holocron-ocr/resolve/main/detector.int8.onnx
- Reader ONNX INT8: https://huggingface.co/frgfm/holocron-ocr/resolve/main/reader.int8.onnx
- Modelo de layout ONNX: https://huggingface.co/frgfm/holocron-ocr/resolve/main/layout.onnx
- Metadatos: https://huggingface.co/frgfm/holocron-ocr/resolve/main/metadata.json
- Paquete Core ML: https://huggingface.co/frgfm/holocron-ocr/resolve/main/coreml.zip
- Imagen de ejemplo: https://huggingface.co/frgfm/holocron-ocr/resolve/main/page.png
- Repositorio Holocron: https://github.com/frgfm/holocron
- Receta de entrenamiento (COMPACT.md): https://github.com/frgfm/holocron/blob/915b003332c382a05b67497c9c6838a96e9ca547/references/recognition/COMPACT.md
- Dataset SYNTH-OCR: https://huggingface.co/datasets/PleIAs/SYNTH-OCR
- Documentación de uv: https://docs.astral.sh/uv/
