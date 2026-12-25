# litert-community/Xiaomi-OCR-0

## Resumen

Xiaomi-OCR-0 es un modelo de visión-lenguaje especializado en OCR y análisis de documentos desarrollado por Xiaomi Research, publicado originalmente el 30 de septiembre de 2026. Se ha entrenado a partir de Qwen3.5-0.8B-Base y combina un codificador visual de 12 capas con un decodificador de texto híbrido Qwen3.5 formado por 18 capas GatedDeltaNet y 6 capas de atención. Con aproximadamente 0,8 mil millones de parámetros, convierte una página de documento en Markdown (tablas en formato OTSL, fórmulas en LaTeX), lee regiones de texto, tabla y fórmula, y extrae campos con nombre como JSON.

El repositorio analizado es la conversión oficial de la comunidad LiteRT (`litert-community`) a formato `.litertlm` para ejecución local con LiteRT-LM de Google, orientada a dispositivos *edge* (móviles y ordenadores personales). Esta cuantización int8 reduce el modelo a ficheros de 1,27 GB y 1,31 GB, lo que permite ejecutar OCR documental avanzado sin conexión en un iPhone, un Galaxy S26, un Pixel 11 Pro o un Mac.

Su relevancia actual radica en que demuestra que un modelo OCR multimodal con reconocimiento de tablas y fórmulas puede caber en menos de 1,5 GB y ejecutarse en el dispositivo en tiempos de 10 a 22 segundos por página, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje híbrida: codificador visual de 12 capas + decodificador de texto Qwen3.5 (18 capas GatedDeltaNet + 6 capas de atención) |
| Parámetros totales | ~0,8B (según el autor del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa una imagen de 768 × 1344 píxeles por petición (1.008 tokens de imagen) |
| Tipos de cuantización | int8 (capas lineales del decodificador, tabla de embeddings y adaptador visual); codificador visual en fp16; las 36 proyecciones decay/gate de GatedDeltaNet permanecen en float |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); el modelo base original está en `xiaomi-research/Xiaomi-OCR-0` |

## Arquitectura y entrenamiento

Xiaomi-OCR-0 parte de Qwen3.5-0.8B-Base y sustituye o amplía su entrada con un codificador visual de 12 capas, adaptado mediante un adaptador int8. El decodificador mantiene la arquitectura híbrida de Qwen3.5: 18 capas de GatedDeltaNet (recurrencia lineal de estado) y 6 capas de atención completa, lo que reduce el coste de memoria del KV-cache frente a un transformer puro. El modelo recibe una imagen de 768 × 1344 píxeles, que se convierte en 1.008 tokens de imagen, y genera la respuesta textual (Markdown, OTSL, LaTeX o JSON) de forma autoregresiva.

No se dispone de información pública en la documentación consultada sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de etapas de RLHF o DPO. La conversión a LiteRT-LM se realizó con la herramienta `hf-to-litertlm` de John Rocky para LiteRT-LM 0.19.0, con dos variantes: una orientada a CPU (int8 estándar) y otra con operadores compuestos de GPU de LiteRT para la recurrencia GatedDeltaNet, la convolución corta, las escrituras de KV-cache y la atención (compatible con LiteRT-LM 0.20.1+).

## Capacidades

- OCR de documentos: transcripción de texto impreso a formato estructurado.
- Conversión de página a Markdown, con tablas en formato OTSL y fórmulas en LaTeX.
- Reconocimiento de regiones: lectura independiente de regiones de texto, tabla y fórmula (`--task text`, `table`, `formula`).
- Extracción de información clave (KIE): devolución de campos con nombre en JSON (`--task kie --keys ...`).
- Pipeline imagen-texto (`image-text-to-text`) con prompts de tarea predefinidos (`document`, `text`, `table`, `formula`, `kie`).
- Soporte multilingüe limitado a inglés y chino.
- Ejecución en dispositivo (*on-device*) con LiteRT-LM en CPU y GPU (Metal en Apple, GPU compuesta en Snapdragon).

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae campos con nombre (comercio, fecha, importe total) en JSON mediante la tarea `kie`, lo que permite alimentar directamente un sistema de contabilidad sin postprocesado manual.
- Archivado de documentación científica: convierte artículos con fórmulas a Markdown con LaTeX embebido, manteniendo la notación matemática utilizable en editores como Jupyter o Pandoc.
- Procesamiento de tablas financieras: reconoce tablas como OTSL, un formato intermedio que se puede transformar a CSV o Excel para análisis posterior sin rehacer la estructura.
- OCR móvil sin conexión: en un iPhone 18 Pro o Galaxy S26, la inferencia local evita enviar documentos sensibles a la nube y responde en 10-22 segundos por página con el fichero int8.
- Automatización de formularios en Android: con LiteRT-LM en CPU, permite escanear formularios en apps de campo o logística donde no hay conectividad.
- Extracción de datos en pipelines de accesibilidad: convierte capturas o documentos escaneados a texto estructurado para lectores de pantalla o sistemas de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La documentación sí incluye mediciones de latencia en dispositivos concretos:

| Dispositivo / backend | Tarea | Tiempo observado |
|---|---|---|
| Galaxy S26, CPU | Párrafo de texto | ~10 s (incluye creación del motor) |
| Galaxy S26, CPU | Página completa | ~13 s |
| Galaxy S26, GPU | Petición (rango) | 42-62 s (mediana) frente a 10-13 s en CPU |
| iPhone 18 Pro, GPU (Metal) | Petición | 20-22 s |
| Mac M4 Max, GPU (Metal) | 14 pruebas de región | 14/14 correctas (CPU: 11/14) |

## Requisitos de hardware

- VRAM/RAM: ficheros de 1,27 GB (GPU composite) y 1,31 GB (int8 estándar); el consumo real incluye el motor de ejecución LiteRT-LM y los buffers de activaciones, no desglosados en la documentación.
- GPU recomendadas: Apple Silicon (GPU Metal en Mac M4 Max; GPU en iPhone 18 Pro), Snapdragon Galaxy S26 con GPU composite y LiteRT-LM 0.20.2+, Pixel 11 Pro (GPU o CPU).
- CPU: válida para Android (Galaxy S26 y Pixel 11 Pro, donde resulta 4,3-4,9 veces más rápida que la GPU) y para ordenadores x86 Linux.
- Opciones de despliegue: LiteRT-LM 0.19.0 a 0.21.0 con Python 3.10+ en escritorio; el script de ejemplo `ocr_xiaomi.py` gestiona padding y llamada a `litert-lm`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput: no disponible más allá de los tiempos por página indicados.
- Nota de compatibilidad: `Xiaomi-OCR-0_int8_gpu_composite_litert-lm-0.20.1.litertlm` requiere LiteRT-LM 0.20.1 o superior; en CPU Linux con LiteRT-LM 0.21.0 mostró errores de duplicación de palabras y cortes en respuestas matemáticas, por lo que se recomienda el fichero `int8` estándar en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OCR / tablas / fórmulas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 (LiteRT-LM int8) | ~0,8B | no disponible (1 imagen 768×1344) | Sí (OTSL + LaTeX + KIE) | Apache 2.0 | Hugging Face, LiteRT-LM |
| Qwen3.5-0.8B-Base (modelo base) | 0,8B | no disponible | Sin capacidades OCR específicas; es texto | según Qwen | Hugging Face |
| Otros VLM de ~1B para OCR | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (OCR multimodal de menos de 2B) no está cubierta en la documentación proporcionada.

## Limitaciones y advertencias

- Fallo documentado en escritura manual: una página de derivación densa escrita a mano falla en Mac, Pixel 11 Pro e iPhone 18 Pro, y también en el modelo original a este tamaño de imagen.
- Limitación de idiomas: únicamente inglés y chino; no hay soporte declarado de castellano ni de otras lenguas.
- Tamaño de imagen fijo: LiteRT-LM redimensiona a 768 × 1344 sin preservar el ratio de aspecto ni leer la orientación EXIF; el script de ejemplo aplica padding manual, y sin él las imágenes se distorsionan.
- Riesgo de alucinación en OCR de documentos degradados o manuscritos; el fallo en la derivación manuscrita es una evidencia concreta.
- Fragilidad del backend GPU composite en CPU Linux con LiteRT-LM 0.21.0 (duplicación de palabras y respuestas truncadas o repetitivas).
- En Android la GPU es contraproducente por el coste de creación del motor; hay que usar CPU.
- Requiere Python 3.10 o superior para `litert-lm` 0.20.0/0.20.1, lo que excluye el Python 3.9.6 por defecto de macOS.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de licencia, sin garantías de exactitud para aplicaciones críticas.

## Enlaces

- Repositorio Hugging Face (conversión LiteRT-LM): https://huggingface.co/litert-community/Xiaomi-OCR-0
- Modelo base original: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Fichero `Xiaomi-OCR-0_int8_gpu_composite_litert-lm-0.20.1.litertlm`: https://huggingface.co/litert-community/Xiaomi-OCR-0/blob/main/Xiaomi-OCR-0_int8_gpu_composite_litert-lm-0.20.1.litertlm
- Fichero `Xiaomi-OCR-0_int8.litertlm`: https://huggingface.co/litert-community/Xiaomi-OCR-0/blob/main/Xiaomi-OCR-0_int8.litertlm
- Script de ejemplo `ocr_xiaomi.py`: https://github.com/john-rocky/hf-to-litertlm/blob/main/xiaomiocr_work/ocr_xiaomi.py
- Herramienta de conversión `hf-to-litertlm`: https://github.com/john-rocky/hf-to-litertlm
- Runtime LiteRT-LM de Google: https://github.com/google-ai-edge/LiteRT-LM
