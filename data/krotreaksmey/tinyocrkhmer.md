# krotreaksmey/TinyOCRkhmer

## Resumen

TinyOCRkhmer es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto que combinan escritura jemer (khmer) con fórmulas matemáticas en LaTeX, entrenado sobre libros de texto del sistema educativo de Camboya. Lo desarrolla el usuario krotreaksmey y se publica en Hugging Face bajo licencia Apache 2.0, con un tamaño de repositorio de 0,5 GB y 216 descargas registradas.

El modelo sigue la arquitectura PARSeq (Permutation Autoregressive Sequence), compuesta por un codificador ViT-12 de 21,5 millones de parámetros y un decodificador autorregresivo de transformer de 4 capas con 9,9 millones de parámetros, sumando 31,4 millones de parámetros entrenables en total. Procesa recortes de una sola línea a resolución 64 x 256 píxeles y genera secuencias de hasta 193 tokens sobre un vocabulario de 478 tokens que incluye caracteres jemeres y comandos LaTeX multi-carácter.

Su relevancia radica en que cubre un nicho poco atendido: el OCR de documentación matemática en jemer, un idioma con escasa representación en modelos multimodales. La versión v8.0 declarada por el autor alcanza un CER del 5,24 % y un WER del 16,61 % en validación, lo que supone una mejora sustancial frente a las versiones anteriores del mismo modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PARSeq: codificador ViT-12 + decodificador transformer autorregresivo de 4 capas |
| Parámetros totales | 31.436.638 (~31,4 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 193 tokens (block size); imagen de entrada 64 x 256 píxeles |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Jemer (km) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

Datos adicionales de arquitectura: tamaño de parche 4 x 8, dimensión de embedding 384, 6 cabezas de atención en el codificador y 12 en el decodificador, vocabulario de 478 tokens únicos, fichero de pesos de 120,01 MB.

## Arquitectura y entrenamiento

El modelo es un PARSeq, una variante de reconocimiento de texto en escena que combina un codificador de visión transformer (ViT-12, 21.528.192 parámetros) con un decodificador autorregresivo de transformer de 4 capas (9.908.446 parámetros). El decodificador emplea RMSNorm, activación GELU y `norm_first=True`, con 12 cabezas de atención y un tamaño de bloque de 193 tokens. La imagen de entrada se redimensiona a 64 x 256 píxeles RGB, lo que produce 512 parches con parche de 4 x 8.

El entrenamiento se realizó sobre el conjunto `krotreaksmey/khmer-text-book`, con 11 subconjuntos y 41.216 muestras que quedaron en 39.766 líneas únicas tras deduplicación, divididas en 33.801 muestras de entrenamiento y 5.965 de validación, con `BATCH_SIZE = 32`. Se usó precisión mixta AMP FP16 y un plan de 50 épocas que se detuvo en la época 37, guardándose el mejor punto en la época 34 (Train Loss 0,5466; Val Loss 0,5849). La progresión de validación fue de CER 7,67 % en la época 10 a CER 4,05 % en la época 30. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento de texto en una sola línea en escritura jemer (Unicode) y en inglés.
- Reconocimiento de fórmulas matemáticas complejas y su transcripción a LaTeX.
- Vocabulario mixto de 478 tokens que incluye tokens LaTeX multi-carácter, caracteres jemeres y símbolos matemáticos.
- Procesamiento de imagen a texto (pipeline `image-to-text`) sobre recortes de línea ya detectados.
- Integración con un detector de líneas YOLO v3.1 publicado por el mismo autor para construir un pipeline completo de OCR de documentos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento, visión general, audio ni otras modalidades.

## Casos de uso

- Digitalización de libros de texto matemáticos camboyanos: el modelo convierte recortes de línea de manuales nacionales en texto jemer con fórmulas LaTeX, lo que permite construir corpus estructurados y buscables a partir de material impreso.
- Extracción de fórmulas para editores científicos: al transcribir directamente a LaTeX, la salida puede insertarse en documentos, wikis o plataformas de composición matemática sin retipeo manual.
- Pipeline OCR completo con detección previa: combinado con el detector YOLO v3.1 del mismo autor, se segmenta la página en líneas y se reconocen una a una, lo que permite procesar páginas completas de exámenes o apuntes.
- Archivado y búsqueda de documentación educativa: el texto extraído se indexa en motores de búsqueda o bases de datos para recuperar ejercicios y fórmulas por contenido.
- Asistencia a la accesibilidad: conversión de material impreso jemer a texto digital legible por lectores de pantalla o sintetizadores de voz.
- Generación de datasets de entrenamiento: la salida del modelo puede servir como etiquetado preliminar para ampliar corpus de OCR en jemer, con revisión humana posterior.
- Procesamiento por lotes en entornos con recursos limitados: con 31,4 M de parámetros y 120 MB de pesos, el modelo puede ejecutarse en CPU o en GPU de gama baja para digitalizar grandes volúmenes de recortes.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de validación del propio autor, no a benchmarks estándar externos como MMLU o HumanEval.

| Versión | Datos de entrenamiento | Entrada | Parámetros | CER | WER |
|---|---|---|---|---|---|
| v8.0 (`best_khmer_parseq_model_v8.pt`) | 39.766 líneas (33,8K train / 5,96K val) | 64 x 256 | 31,4 M | 5,24 % | 16,61 % |
| v7.0 (`best_khmer_parseq_model_v7.pt`) | 39.766 líneas | 64 x 256 | 31,4 M | 5,59 % | 16,99 % |
| v4.0 (`best_khmer_parseq_model_clean_data_V4.pt`) | 52.549 líneas | 64 x 256 | 24,3 M | 11,11 % | 24,94 % |
| v3.0 (`best_khmer_parseq_model_101K_cer21.35%.pt`) | 101.463 líneas | 48 x 192 | 6,1 M | 21,35 % | 37,67 % |
| v2.0 (`best_khmer_parseq_model_60K_50epoch_cer_23.31%.pt`) | 66.259 líneas | 48 x 192 | 6,1 M | 23,31 % | ~42,0 % |
| v1.0 (`best_khmer_parseq_model_30epoch.pt`) | ~41.900 líneas | 48 x 192 | 6,1 M | ~34,8 % | ~54,0 % |

Evaluación adicional de v8.0 sobre 100 lotes de validación: CER 5,24 % y WER 16,61 %. Evaluación sobre muestra de test: CER 4,83 %. Progresión de entrenamiento de v8.0: época 10 con Val CER 7,67 %, época 20 con 5,99 %, época 30 con 4,05 % y mejor checkpoint en la época 34 con Val Loss 0,5849.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 31,4 M de parámetros y pesos en FP32 de 120 MB, la inferencia cabe holgadamente en cualquier GPU consumer; en FP16 el peso ronda los 60 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo está pensado para ser "ultra-rápido" según el autor, por lo que también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: el autor documenta uso directo con PyTorch, torchvision, timm, Pillow y huggingface_hub, cargando `model.py` y los pesos `.pt` mediante `hf_hub_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo pertenece a la categoría de OCR de líneas especializado en jemer y LaTeX matemático, un nicho con pocas alternativas públicas documentadas. Como referencia interna, la comparativa entre versiones del propio TinyOCRkhmer (v1.0 a v8.0) muestra la evolución de CER del ~34,8 % al 5,24 % y de WER del ~54,0 % al 16,61 %.

| Modelo | Parámetros | Contexto | CER | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyOCRkhmer v8.0 | 31,4 M | 193 tokens | 5,24 % | 16,61 % | Apache 2.0 | Hugging Face |
| TinyOCRkhmer v7.0 | 31,4 M | 193 tokens | 5,59 % | 16,99 % | Apache 2.0 | Hugging Face |
| TinyOCRkhmer v4.0 | 24,3 M | 193 tokens | 11,11 % | 24,94 % | Apache 2.0 | Hugging Face |
| Otros modelos OCR jemer | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente para recortes de una sola línea; no realiza detección de líneas ni segmentación de página por sí solo, por lo que requiere un detector previo (el autor publica YOLO v3.1 para ello).
- El dominio de entrenamiento son libros de texto matemáticos camboyanos; el rendimiento fuera de ese dominio (documentos administrativos, manuscritos, otras fuentes tipográficas) no está documentado y probablemente sea inferior.
- La resolución de entrada es fija (64 x 256 píxeles), lo que limita el detalle disponible para líneas muy densas o con caracteres pequeños.
- El vocabulario de 478 tokens está cerrado; caracteres o comandos LaTeX fuera de ese conjunto no podrán generarse correctamente.
- El CER del 5,24 % y el WER del 16,61 % implican que, en producción, es necesario un paso de revisión humana o corrección posterior, especialmente en fórmulas matemáticas donde un error de un carácter altera el significado.
- No se documentan sesgos específicos, pero al entrenarse solo con material educativo camboyano puede presentar sesgo hacia ese estilo y registro.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documenta evaluación en dominios distintos al de entrenamiento.
- El repositorio tiene 0 likes y 216 descargas, lo que indica una validación comunitaria muy limitada; conviene evaluar el modelo con datos propios antes de adoptarlo en producción.
- No se documentan cuantizaciones ni formatos alternativos a `.pt`, lo que obliga a usar el código Python del autor para la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krotreaksmey/TinyOCRkhmer
- Dataset de entrenamiento: https://huggingface.co/datasets/krotreaksmey/khmer-math-textbook
- Detector de líneas YOLO v3.1: https://huggingface.co/krotreaksmey/Yolo_Detect_khmer_math
- Space interactivo: https://huggingface.co/spaces/krotreaksmey/khmer-math-detector
