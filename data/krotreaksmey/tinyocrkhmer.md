# krotreaksmey/TinyOCRkhmer

## Resumen

TinyOCRkhmer es un modelo de reconocimiento de líneas de texto (OCR a nivel de línea) desarrollado por krotreaksmey, orientado específicamente a la transcripción de texto jemer (khmer) combinado con fórmulas matemáticas en LaTeX procedentes de libros de texto nacionales de Camboya. El modelo adopta una arquitectura híbrida de visión y secuencia: un codificador Vision Transformer ViT-12 inicializado desde PARSeq y un decodificador transformer autorregresivo de 4 capas, con un total de 31,4 millones de parámetros.

La relevancia del modelo radica en su especialización: frente a los OCR genéricos, cubre un alfabeto jemer de 87 tokens y 157 tokens LaTeX multicarácter, con una tasa de error de caracteres (CER) del 5,24 % y una tasa de error de palabras (WER) del 16,61 % en validación. Su tamaño reducido (120 MB en pesos) y su licencia Apache 2.0 lo hacen adecuado para despliegues ligeros en pipelines de digitalización documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ViT-12 inicializado desde PARSeq + decodificador transformer autorregresivo de 4 capas |
| Parametros totales | 31.436.638 (~31,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 193 tokens (`block_size = 193`, entrenamiento con `max_length = 192`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (km) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo emplea un codificador ViT-12 preentrenado (checkpoint `parseq-bb5792a6.pt`, 21.528.192 parámetros) que procesa imágenes RGB de 64 x 256 píxeles, divididas en parches de 4 x 8 (512 parches, rejilla 16 x 32, `pos_embed` interpolado bicúbico 2D y sin `cls_token`). El estado visual latente resultante, de forma (B, 512, 384), se pasa como claves y valores a la atención cruzada de las 4 capas del decodificador autorregresivo (9.908.446 parámetros). El decodificador usa Pre-LN (`norm_first=True`, dropout 0,1), 12 cabezas de atención (d_h = 32), dimensión de embedding 384 con FFN interno de 1536 y GELU, y una normalización final RMSNorm en Float32. El vocabulario consta de 478 tokens únicos: 87 de jemer y 157 de LaTeX multicarácter, más dígitos y símbolos.

El entrenamiento se realizó sobre el conjunto `krotreaksmey/khmer-text-book` (11 subconjuntos, 41.216 muestras reducidas a 39.766 únicas tras deduplicación), con 33.801 muestras de entrenamiento y 5.965 de validación, `BATCH_SIZE = 32`, AMP FP16, `label_smoothing = 0.05` y `ignore_index = pad_id`. Se programó un calendario de 50 épocas que se detuvo en la época 37, guardándose el mejor checkpoint en la época 34 (Train Loss 0,5466; Val Loss 0,5849). La inferencia usa decodificación autorregresiva con argmax voraz y penalización de repetición de -5,0 hasta alcanzar `<EOS>`. Respecto a PARSeq original, el modelo amplía la resolución de entrada de 32 x 128 a 64 x 256, pasa de un decodificador de 1 capa a 4 capas con máscara causal triangular superior y sustituye LayerNorm por RMSNorm.

## Capacidades

- Reconocimiento de líneas de texto jemer (Unicode) en recortes de imagen de una sola línea.
- Transcripción de fórmulas matemáticas complejas en LaTeX dentro de la misma línea de texto.
- OCR imagen-a-texto mediante pipeline `image-to-text`.
- Manejo de un vocabulario mixto de 478 tokens que combina caracteres jemer, tokens LaTeX multicarácter, dígitos y símbolos.
- Procesamiento de secuencias de hasta 192 tokens de salida.
- Integración con un detector de líneas YOLO v3.1 (`krotreaksmey/Yolo_Detect_khmer_math`) para pipelines completos de detección y reconocimiento.
- No se documentan capacidades de tool calling, agentes, visión general ni audio.

## Casos de uso

- Digitalización de libros de texto de matemáticas camboyanos: el modelo transcribe líneas mixtas de texto jemer y ecuaciones LaTeX, lo que permite convertir manuales escolares impresos en contenido estructurado y reutilizable en plataformas educativas.
- Construcción de corpus de entrenamiento para modelos de lenguaje en jemer: al extraer texto y fórmulas con un CER del 5,24 %, se pueden generar datasets de calidad para modelos de PLN de bajos recursos.
- Pipelines de document AI con detección previa: combinado con el detector YOLO v3.1 del mismo autor, se segmenta la página en líneas y se reconoce cada una, cubriendo el flujo completo de OCR documental.
- Indexación y búsqueda de material académico: la conversión de fórmulas a LaTeX facilita la búsqueda por expresiones matemáticas y la integración en sistemas de recuperación de información.
- Asistencia a la accesibilidad: transcripción automática de apuntes y materiales impresos en jemer para lectores de pantalla o formatos digitales accesibles.
- Despliegue en entornos con recursos limitados: con 120 MB de pesos y 31,4 M de parámetros, el modelo puede ejecutarse en CPU o GPU de gama baja para aplicaciones de digitalización en el borde o en servidores modestos.
- Extracción de datos de exámenes y ejercicios: separación automática de enunciados y fórmulas para su posterior procesamiento o corrección automática.

## Benchmarks y rendimiento

| Metrica | TinyOCRkhmer v8.0 | TinyOCRkhmer v7.0 | TinyOCRkhmer v4.0 |
|---|---|---|---|
| CER (validación) | 5,24 % | 5,59 % | 11,11 % |
| WER (validación) | 16,61 % | 16,99 % | 24,94 % |
| CER (muestra de test) | 4,83 % | No disponible | No disponible |
| Val Loss | 0,5849 (época 34) | 0,5867 | No disponible |
| Train Loss | 0,5466 (época 34) | 0,5484 | No disponible |

Progresión del entrenamiento de v8.0: época 10 con CER 7,67 % (Val Loss 0,6409), época 20 con CER 5,99 % (Val Loss 0,5991), época 30 con CER 4,05 % (Val Loss 0,5864) y época 34 con Val Loss 0,5849. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 31,4 M de parámetros (120 MB en FP32), la inferencia requiere menos de 1 GB de VRAM en precisión completa y aproximadamente 0,3-0,5 GB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato de pesos es PyTorch (`.pt`) con código de inferencia propio del autor. Existe un Space interactivo en Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyOCRkhmer v8.0 | 31,4 M | 193 tokens | 5,24 % (val) | Apache 2.0 | Hugging Face |
| PARSeq original (ECCV 2022) | ~23,8 M | No aplica (decodificador de 1 capa) | No disponible | No disponible | Repositorio de investigación |
| TinyOCRkhmer v7.0 | No disponible | 193 tokens | 5,59 % (val) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos OCR especializados en jemer en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para líneas individuales de texto jemer y LaTeX; no está pensado para OCR de documentos completos ni para otros idiomas fuera de jemer e inglés.
- Riesgo de alucinación en fórmulas LaTeX: la decodificación autorregresiva con argmax voraz puede generar tokens LaTeX incorrectos en fórmulas ambiguas o mal segmentadas.
- Dependencia de la segmentación previa: el rendimiento depende de recortes de línea correctos; se recomienda usar el detector YOLO v3.1 del mismo autor.
- Sesgo de dominio: entrenado con libros de texto nacionales camboyanos, por lo que puede degradarse en fuentes, tipografías o calidades de imagen distintas.
- Limitación de longitud: la salida está acotada a 192 tokens, lo que puede truncar líneas muy largas o fórmulas extensas.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no documenta garantías de precisión en producción.
- No se documentan tipos de cuantización ni soporte en formatos de despliegue estándar (GGUF, safetensors), lo que puede complicar la integración en servidores de inferencia convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krotreaksmey/TinyOCRkhmer
- Dataset: https://huggingface.co/datasets/krotreaksmey/khmer-math-textbook
- Detector de líneas YOLO v3.1: https://huggingface.co/krotreaksmey/Yolo_Detect_khmer_math
- Space interactivo: https://huggingface.co/spaces/krotreaksmey/khmer-math-detector
- Paper de PARSeq (ECCV 2022): no disponible en la información proporcionada.
