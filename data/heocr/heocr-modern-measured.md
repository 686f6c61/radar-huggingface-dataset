# HeOCR/heocr-modern-measured

## Resumen

heocr-tess-modern v1.0 (publicado originalmente como `heocr-modern-measured`) es un modelo de reconocimiento óptico de caracteres (OCR) basado en Tesseract LSTM, afinado para hebreo impreso moderno. Lo desarrolla el proyecto HeOCR y parte del modelo base Rivok/tesseract-heb-rivok (Rivok Full), sobre el que aplica un ajuste fino corto con datos propios de capturas de teléfono de páginas impresas.

El modelo se distribuye como un único fichero `modern_measured.traineddata` en formato int8 para el motor Tesseract (OEM 1, PSM 3). Su relevancia es metodológica: el autor publica una evaluación pre-registrada y congelada antes de ejecutar ningún lector, con intervalos de confianza por bootstrap pareado, lo que permite interpretar con rigor si la mejora es real. El resultado declarado es un empate estadístico con su modelo base (14,77 % CER frente a 14,80 %), aunque claramente mejor que el Tesseract estándar para hebreo.

No es un modelo de lenguaje ni un transformer: es un reconocedor de líneas de texto para un pipeline OCR clásico, pensado para integrarse en la herramienta `heocr` o en Tesseract directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de Tesseract (motor `lstmtraining`, OEM 1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (reconocimiento por línea de imagen) |
| Tipos de cuantizacion | int8 (exportación nativa de Tesseract) |
| Idiomas soportados | hebreo (`he`), impreso moderno |
| Licencia | Apache-2.0 |
| Formato de pesos | `modern_measured.traineddata` (Tesseract; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo TRAIN-only sobre Rivok Full en punto flotante (`heb_rivok`, Apache-2.0), manteniendo su códec sin cambios. El entrenamiento se realizó con `lstmtraining`, con una tasa de aprendizaje de 1e-5 y una dosis de 1.000 visitas de línea, exportando después a int8. Esta configuración de 1k forma parte de una rejilla pre-registrada de cortes (500 / 1k / 2k / 3k / 5k), seleccionada sobre un conjunto de desarrollo antes de la única ejecución sobre el conjunto de test congelado.

Los datos de entrenamiento son exclusivamente TRAIN: capturas de teléfono de páginas impresas del conjunto público de HeOCR, con repetición corregida de Rivok v2. El conjunto de entrenamiento está marcado como TRAIN CLEAN y se comprobó mediante un join de píxeles exactos contra el conjunto de evaluación, con 0 coincidencias. La exposición a nivel de texto y la reutilización léxica se etiquetan, no se excluyen: se eliminan en la vista filtrada de la evaluación y se conservan en la vista de todas las líneas. El fichero evaluado tiene `sha256:17b957f3998d334efda3208bdd49e334e7c4d4da760291e73fec7b013d5ca680`.

## Capacidades

- Reconocimiento de texto impreso en hebreo moderno a partir de imágenes de página o líneas, incluyendo escaneos de placa plana y PDF generados con teléfono.
- Funciona como reconocedor de líneas dentro de Tesseract (`--oem 1 --psm 3`) o como reconocedor por defecto de la herramienta `heocr` (incluida en la rueda `heocr 0.4.4`).
- Segmentación de líneas, lectura de líneas y orden de lectura delegados a Tesseract o a `heocr`; el modelo en sí solo reconoce.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No es multimodal en el sentido de VLM: no genera descripciones, solo transcribe texto.
- Monolingüe: únicamente hebreo.

## Casos de uso

- Digitalización de archivos y publicaciones periódicas en hebreo: el modelo reconoce páginas impresas modernas con un CER del 14,77 % en la vista filtrada, adecuado para pipelines de indexación y búsqueda sobre corpus históricos o de prensa.
- Procesamiento de PDF escaneados con el móvil: está entrenado específicamente con capturas de teléfono de páginas impresas, por lo que cubre el caso de digitalización ad hoc con calidad inferior a un escáner de placa plana.
- Integración en `heocr 0.4.4`: al ser el reconocedor por defecto de esa herramienta, se usa junto con su detección de líneas y orden de lectura para obtener un CER de 12,30 % en P-mod-open v0.1.
- Extracción de texto en servidores sin GPU: al ser un modelo Tesseract int8, se ejecuta en CPU con el binario `tesseract` y no requiere acelerador.
- Baseline reproducible para investigación en OCR hebreo: el autor publica el hash exacto de los bytes evaluados y un recibo de puntuación, lo que permite replicar la medición sobre el conjunto congelado P-mod-open v0.
- Filtrado y pre-procesado de corpus: transcripción inicial de páginas para posterior corrección humana o para alimentar un VLM de mayor calidad en una segunda pasada, dado que los VLM generales obtienen CER mucho menores en este dominio.

## Benchmarks y rendimiento

Evaluación sobre P-mod-open v0 (31 páginas impresas en hebreo moderno, 65 entradas, 14 clústeres de número, referencias verificadas por humanos). Métrica: CER a nivel de página con normalización `line_fold_v1`. Vista filtrada: 70.545 caracteres de referencia; todas las líneas: 93.728 caracteres.

| Lector | CER filtrado (%) | CER todas las líneas (%) | WER filtrado (%) |
|---|---:|---:|---:|
| heocr-tess-modern v1.0 | 14,77 | 19,68 | 23,4 |
| Rivok Tesseract Full | 14,80 | 19,71 | 23,4 |
| Rivok Tesseract Lite | 15,44 | 20,37 | 25,7 |
| Tesseract `heb` fast (stock) | 15,74 | 20,88 | 29,8 |
| Tesseract `heb` best (stock) | 15,95 | 21,16 | 30,6 |
| Rivok PaddleOCR | 17,85 | 20,87 | 43,8 |
| Kraken 7.2, reconocedor genérico | 79,06 | 78,64 | no disponible |
| Qwen3-VL-2B-Instruct, MLX 4-bit | 217,39 | 227,50 | no disponible |

Lectura declarada por el autor: empate con Rivok Tesseract Full (el test registrado exige un límite superior por debajo de −3 % frente a cada comparador para declarar victoria); mejora clara frente a Tesseract stock (`heb` fast y best) y frente a Rivok Lite. En un subconjunto de 56 entradas no puntuado por este modelo, Claude Haiku 5.5 obtuvo 8,3 % y Gemini 3.8 Flash 12,9 %, frente al 14,0 % de Rivok Full en ese mismo subconjunto; esas cifras no son comparables con las de la tabla.

## Requisitos de hardware

- Inferencia en CPU: es un modelo Tesseract int8; no requiere GPU.
- VRAM estimada: no aplica (ejecución en CPU con `tesseract`).
- GPU recomendadas: no aplica; no hay backend GPU documentado para este formato.
- Cabe en cualquier equipo con CPU x86 o ARM capaz de ejecutar Tesseract.
- Despliegue: binario `tesseract` con `--oem 1 --psm 3 --tessdata-dir`, o la herramienta `heocr` (rueda `heocr 0.4.4`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | CER filtrado (%) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| heocr-tess-modern v1.0 | Tesseract LSTM int8 | 14,77 | Apache-2.0 | Hugging Face, Zenodo |
| Rivok Tesseract Full | Tesseract LSTM | 14,80 | Apache-2.0 | Hugging Face |
| Rivok Tesseract Lite | Tesseract LSTM | 15,44 | no disponible | Hugging Face |
| Tesseract `heb` best (stock) | Tesseract LSTM | 15,95 | Apache-2.0 | `tessdata_best` |
| Rivok PaddleOCR | PaddleOCR | 17,85 | no disponible | Hugging Face |

Frente a los VLM generales (Claude Haiku 5.5, Gemini 3.8 Flash, Qwen3-VL-2B-Instruct) la comparación no es directa: los primeros se midieron en un subconjunto de 56 entradas distinto del conjunto de 65 usado aquí, y Qwen3-VL-2B-Instruct obtiene un CER superior al 100 % por inserción de texto.

## Limitaciones y advertencias

- Empate estadístico con su modelo base: no hay evidencia registrada de mejora sobre Rivok Full; el límite superior unilateral del 97,5 % es +0,2 %.
- Dosis de entrenamiento pequeña (1.000 visitas de línea) y un único corte seleccionado sobre desarrollo.
- Solo hebreo impreso moderno; no cubre hebreo manuscrito, tipografías antiguas ni otros idiomas.
- La exposición a nivel de texto y la reutilización léxica están etiquetadas pero no excluidas del conjunto de entrenamiento; la vista filtrada las elimina en la evaluación.
- Los datos de entrenamiento de los comparadores son desconocidos y las páginas pueden estar en la web pública.
- CER del 14,77 % implica una tasa de error sustancial para producción sin revisión humana; los VLM generales rinden mejor en este dominio.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Rivok Full también es Apache-2.0 y debe conservarse la atribución indicada en el fichero NOTICE.
- El repositorio figura con tamaño 0,0 GB y 0 descargas; el artefacto real es el `traineddata` referenciado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-modern-measured
- Versión v1.0: https://huggingface.co/HeOCR/heocr-tess-modern/tree/v1.0
- Modelo base: https://huggingface.co/Rivok/tesseract-heb-rivok
- Benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Leaderboard de OCR hebreo: https://huggingface.co/spaces/HeOCR/hebrew-ocr-leaderboard
- Archivo en Zenodo: https://doi.org/10.5281/zenodo.24615080
