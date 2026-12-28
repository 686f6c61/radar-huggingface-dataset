# muscgab/manga-ocr-charspot-small

## Resumen

manga-ocr-charspot-small es un modelo de OCR especializado en globos de texto de manga japonés, desarrollado por el usuario muscgab. Con 11,0 millones de parámetros, es la variante intermedia de la familia CharSpot, que también incluye `base` (44,2M) y `nano` (1,7M). Resuelve el problema de la lectura automática de texto en japonés dentro de viñetas de manga, un dominio caracterizado por tipografías deformadas, texto vertical, texto horizontal, furigana, onomatopeyas y ruido de fondo procedente del dibujo.

La innovación principal es que no utiliza un decodificador de texto: el modelo detecta cada carácter de la caja recortada, lo clasifica y predice el orden de lectura, devolviendo además la caja delimitadora y una puntuación de confianza por carácter. Esta arquitectura sin decodificador reduce la latencia en CPU, lo que convierte al modelo en candidato para procesamiento masivo de páginas en entornos sin GPU.

El modelo forma parte del ecosistema CharSpot, con versiones distribuidas en ONNX y PyTorch, una licencia permisiva Apache-2.0 y un vocabulario de 6.817 caracteres. Es relevante para aplicaciones de traducción automática de manga, digitalización de colecciones y pipelines de OCR con requisitos estrictos de latencia. Existe una versión posterior denominada `manga-ocr-charspot-v2-small` que el autor recomienda como reemplazo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detección y clasificación de caracteres sin decodificador de texto (CharSpot) |
| Parámetros totales | 11,0M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (presupuesto de entrada de 256 celdas según `config.json`) |
| Tipos de cuantización | FP32, FP8/int8 (`MatMulNBits` en ONNX), cascada 2×2 en variantes `*_fast` |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`, `model_q8.onnx`, `model_fast.onnx`, `model_q8_fast.onnx`, `model.onnx`) y `model.safetensors` (PyTorch FP32) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de OCR sin decodificador de secuencia: procesa la imagen de una caja de texto recortada, genera una representación por celdas (presupuesto de 256 celdas según `config.json`), detecta cada carácter, predice su clase en un vocabulario de 6.817 caracteres y deduce el orden de lectura mediante un campo de calor con umbral de decodificación `heat > 0.30`. Devuelve, por cada carácter, su identidad, la caja delimitadora y una puntuación de confianza. La entrada ONNX por defecto usa formato NHWC en FP32 sin cascada.

El entrenamiento se realizó sobre el conjunto de datos `JustANormalTinkerer/animetext-ocr`. Los detalles concretos de número de tokens, composición del dataset, fases de ajuste (RLHF, DPO u otras) y procedimiento de aumento de datos no están disponibles en la información proporcionada; el autor remite al repositorio de GitHub (`small/README.md`) y al informe técnico de la serie `nano`/v1 para obtenerlos. Las variantes `*_fast.onnx` incorporan una cascada de primera pasada con operador `If` de 2×2, lo que incrementa ligeramente precisión y velocidad en CPU x86.

## Capacidades

- OCR de texto japonés en cajas de globos de manga, con detección de cada carácter y clasificación en 6.817 clases.
- Predicción del orden de lectura dentro de la caja, cubriendo texto vertical y horizontal.
- Retorno de caja delimitadora y puntuación de confianza por carácter, útil para filtrado y verificación.
- Distinción entre texto impreso y no impreso (puntuaciones EM específicas publicadas para ambas categorías).
- Operación en CPU, GPU (PyTorch CUDA o ONNX Runtime CUDA EP) y Apple Silicon.
- API Python (`MangaOcrCharspot`) y CLI (`manga-ocr-charspot --model small crop.png`).
- Sin soporte de tool calling, agentes, visión general ni audio: el alcance se limita a reconocimiento de texto en recortes de manga.
- No es un modelo de conversación ni genera texto libre; la salida es siempre la lectura de la caja de entrada.

## Casos de uso

- Traducción automática de manga: el modelo extrae el texto japonés y el orden de lectura de cada globo para alimentar un pipeline de traducción; la salida estructurada con cajas y puntuaciones permite al traductor asistido filtrar caracteres de baja confianza.
- Digitalización de colecciones de manga: procesamiento por lotes de miles de páginas en CPU (24,7 ms por imagen en M1 Pro con 8 hilos) para generar transcripciones y metadatos textuales indexables.
- Aplicaciones de lectura asistida en dispositivos móviles o Raspberry Pi: con 11 M de parámetros y 44 MB en FP32 (13 MB en `q8`), el modelo cabe en memoria reducida y se ejecuta con descendencia de latencia en ARM64 usando `model_q8_fast.onnx` (14,1 ms en M1 Pro con 4 hilos).
- Verificación de calidad de escaneos: las puntuaciones por carácter permiten marcar páginas con texto ilegible o mal recortado para revisión manual antes de publicar una edición digital.
- Investigación en OCR de japonés: el modelo sirve como referencia para comparar técnicas sin decodificador frente a enfoques seq2seq sobre JMangaBench_Read y JMangaBench_Hard.
- Integración en pipelines de edición: la API Python devuelve un diccionario con `text`, `chars`, `box` y `score`, lo que permite construir correcciones manuales selectivas en un editor de rótulos.
- Extracción de diálogos para análisis de personajes o sentimiento en corpus de manga: el orden de lectura previsto simplifica la asociación de cada línea con su globo y su posición en la página.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre JMangaBench_Read v1.3.4 (7.745 cajas) y JMangaBench_Hard v1.2 (2.939 cajas), con el ONNX FP32 por defecto y el script oficial `eval/score.py` (RIN v1.2):

| Métrica | `base` (44,2M) | `small` (11,0M) | `nano` (1,7M) |
|---|---|---|---|
| ONNX FP32 por defecto | 176,9 MB | 44,0 MB | 6,9 MB |
| Read v1.3.4 Composite ↑ | 98,62 | 97,37 | 96,03 |
| Read v1.3.4 CER % ↓ | 0,84 | 1,28 | 2,01 |
| Read v1.3.4 EM % ↑ | 95,44 | 93,01 | 90,10 |
| EM impreso / no impreso % ↑ | 97,37 / 89,41 | 96,88 / 80,95 | 96,10 / 71,37 |
| EM horizontal % ↑ (435 cajas) | 88,05 | 76,09 | 66,21 |
| JMB-Hard v1.2 Score ↑ | 96,56 | 90,63 | 85,66 |
| JMB-Hard v1.2 CER % ↓ | 4,05 | 10,68 | 17,15 |
| JMB-Hard v1.2 EM % ↑ | 90,23 | 75,77 | 66,59 |
| CPU M1 Pro, fp32, 8T / 4T (ms) ↓ | 75,4 / — | 24,7 / 26,4 | 6,96 / 6,54 |
| CPU Xeon 6148, fp32, 8T (ms) ↓ | 68,1 | 21,9 | 6,29 |
| GPU RTX 2080 Ti, PyTorch (ms) ↓ | 3,70 | 7,2 | 5,2 |
| GPU RTX 2080 Ti, ONNX CUDA EP (ms) ↓ | 15,2 | 10,7 | 9,3 |

Rendimiento por variante de fichero en `small` (M1 Pro / Xeon 6148 / RTX 2080 Ti CUDA EP) y precisión:

| Fichero | Tamaño | Latencia | Read EM / Hard EM |
|---|---:|---|---|
| `model_fp32.onnx` | 44,0 MB | 24,7 / 21,9 / 10,7 ms | 93,01% / 75,77% |
| `model_fast.onnx` | 44,1 MB | — / 18,3 / — ms | 93,42% / 76,83% |
| `model_q8.onnx` | 13,0 MB | 19,8 (4T) / 36,1 / — ms | 92,94% / 75,60% |
| `model_q8_fast.onnx` | 13,1 MB | 14,1 / 30,2 / — ms | 93,42% / 76,76% |
| `model.safetensors` | 43,9 MB | PyTorch GPU: 7,2 ms | 93,01% / 75,77% |
| `model.onnx` (export 1.0.0) | 44,0 MB | 26,5 / 20,8 / 32,9 ms | 93,01% / 75,77% |

No se han publicado resultados de benchmarks frente a modelos externos de OCR japonés en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: mínimo 44 MB con `model_fp32.onnx` en FP32; 13 MB con `model_q8.onnx`/`model_q8_fast.onnx` en 8 bits. La VRAM real de ejecución en GPU es muy reducida al no existir decodificador.
- GPU recomendadas: RTX 2080 Ti (7,2 ms por imagen con PyTorch, 10,7 ms con ONNX CUDA EP), RTX 4070 (probada solo para ONNX CUDA EP; ver advertencia sobre cuDNN 9.10 que introduce 0,62 s por cambio de tamaño de imagen). Compatible con cualquier GPU CUDA con `onnxruntime-gpu` o PyTorch CUDA.
- Cabe en GPU de consumo: sí, con mucho margen, dado que el modelo ocupa 44 MB en FP32. También cabe en Apple Silicon y en CPU x86.
- Despliegue: ONNX Runtime (CPU, CUDA EP, ARM64), PyTorch (CUDA), paquete `manga-ocr-charspot` con extras `[cpu]`, y descarga directa de ficheros con `hf download`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, por tratarse de un modelo de visión sin decodificador de texto.
- Latencia y throughput: 24,7 ms por imagen en M1 Pro con 8 hilos (por defecto) y 14,1 ms con `model_q8_fast.onnx` en 4 hilos; 21,9 ms en Xeon 6148 con 8 hilos; entre 7,2 y 10,7 ms en RTX 2080 Ti. El throughput en CPU optimizada ronda decenas de imágenes por segundo por hilo de proceso; el autor no publica cifras agregadas.
- Requisitos de software: `onnxruntime>=1.18` para `q8`; cuDNN 9.1 recomendado para ONNX Runtime CUDA EP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Read EM | Hard EM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `manga-ocr-charspot-base` | 44,2M | 256 celdas | 95,44% | 90,23% | Apache-2.0 | Hugging Face |
| `manga-ocr-charspot-small` | 11,0M | 256 celdas | 93,01% | 75,77% | Apache-2.0 | Hugging Face |
| `manga-ocr-charspot-nano` | 1,7M | 256 celdas | 90,10% | 66,59% | Apache-2.0 | Hugging Face |
| `manga-ocr-charspot-v2-small` | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face (versión recomendada por el autor) |

No se han encontrado en la información disponible comparativas con modelos OCR externos de la misma categoría, por lo que la única referencia cuantitativa es la familia CharSpot. La versión `v2-small` se cita como reemplazo pero sin métricas publicadas en esta ficha.

## Limitaciones y advertencias

- La precisión cae de forma notable en texto no impreso (EM 80,95% frente a 96,88% en impreso) y en texto horizontal (EM 76,09% con tan solo 435 cajas de evaluación), lo que indica menor robustez en estos subdominios.
- El rendimiento en JMangaBench_Hard empeora de forma marcada respecto a `base` (CER 10,68% frente a 4,05%), por lo que en corpus con ruido o tipografías muy deformadas conviene escalar a la variante superior.
- El idioma soportado es únicamente japonés; no hay datos sobre caracteres latinos, números en texto horizontal mixto ni otros alfabetos.
- No hay evidencia publicada sobre sesgos sociales o culturales; el modelo es de reconocimiento y no genera texto libre, por lo que el riesgo de alucinación se limita a confundir caracteres gráficamente similares y a producir lecturas erróneas con puntuación baja.
- En ONNX Runtime CUDA EP con cuDNN 9.10 el coste por cambio de tamaño de imagen se multiplica (0,62 s frente a 0,02 s con cuDNN 9.1); se recomienda fijar cuDNN 9.1 o ejecutar en CPU.
- `model_q8.onnx` es más lento en CPU x86 sin VNNI; usar `model_fast.onnx` en su lugar. No se han publicado pruebas con CPU x86 de consumo con VNNI.
- Las variantes `*_fast.onnx` no deben usarse en GPU; embeben un operador `If` con cascada 2×2 probado solo en ONNX Runtime CPU de macOS y Linux.
- La licencia Apache-2.0 permite uso comercial, pero el aviso de procedencia de los datos (`NOTICE.md`) debe revisarse en el repositorio antes de desplegar en producto.
- Existe una versión posterior (`manga-ocr-charspot-v2-small`) recomendada por el autor; mantener esta versión implica asumir su obsolescencia progresiva.
- El último commit y las actualizaciones del repositorio son relativamente recientes (26 de diciembre de 2026), pero no se especifican garantías de mantenimiento futuro.

## Enlaces

- Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-small
- Versión v2-small: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Variante base: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Variante nano: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Colección CharSpot: https://huggingface.co/collections/muscgab/manga-ocr-charspot-6b2db961fcb7fc2add6020ba
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Informe técnico de la serie `nano`/v1: https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/TECHNICAL_REPORT.md
- Especificación ONNX y arquitectura: https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md
- README específico de `small`: https://github.com/muscgab/manga-ocr-charspot/blob/main/small/README.md
- Protocolos de velocidad: https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md#benchmarks
- Dataset: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
