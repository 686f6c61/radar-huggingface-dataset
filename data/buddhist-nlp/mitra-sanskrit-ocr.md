# buddhist-nlp/mitra-sanskrit-ocr

## Resumen

mitra-sanskrit-ocr es un ajuste fino completo del modelo de OCR Surya-OCR-2 de Datalab, desarrollado por buddhist-nlp para el reconocimiento de texto sánscrito impreso. El modelo parte de una arquitectura multimodal de tipo vision-language (etiquetada como qwen3_5 en los metadatos) con 686.154.304 parámetros totales y está especializado en la transcripción de páginas completas en escritura devanagari y en sánscrito romanizado (IAST), manteniendo el formato de salida HTML con bloques de maquetación del modelo base.

El problema que resuelve es la baja precisión del OCR genérico sobre tipografía tradicional sánscrita, especialmente en ediciones antiguas impresas con tipos de plomo. El ajuste se entrenó sobre aproximadamente 37.000 páginas reales de ediciones sánscritas, complementadas con datos sintéticos y de replay en otras escrituras, y consigue reducir la tasa de error de caracteres del 2,63 % al 1,72 % en ediciones no vistas.

Es relevante ahora porque es un reemplazo directo del modelo base (mismo prompt, misma arquitectura, mismo formato de salida) y porque demuestra una mejora medible frente a alternativas comerciales como Google Cloud Vision en una tarea de nicho con pocos recursos anotados de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal (tag `qwen3_5`), derivada de Surya-OCR-2; incluye vision tower y cabeza MTP |
| Parametros totales | 686.154.304 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se sirve con vLLM) |
| Idiomas soportados | sánscrito (sa), devanagari, IAST romanizado; inglés y japonés heredados del modelo base |
| Licencia | openrail (AI Pubs OpenRAIL-M modificada, con restricciones de uso del Anexo A) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Surya-OCR-2, un modelo multimodal de imagen a texto que procesa páginas completas y genera HTML estructurado con bloques de maquetación. Se ajustaron todos los pesos excepto la cabeza MTP, que se copió sin cambios del modelo base. El prompt y el formato de salida son idénticos a los de Surya-OCR-2, lo que lo convierte en un sustituto directo.

El entrenamiento se realizó en dos etapas. La etapa amplia consistió en una época sobre unas 114.000 páginas con learning rate 1e-5 (2e-6 en el vision tower) y batch efectivo de 16, combinando páginas sánscritas reales, páginas IAST romanizadas, páginas devanagari compuestas tipográficamente, copias degradadas artificialmente, 40.000 páginas tibetanas con transcripciones de BDRC y unas 10.000 páginas académicas japonesas para preservar el rendimiento CJK. La etapa de páginas reales añadió 1.500 pasos sobre unas 24.000 páginas escaneadas reales con learning rate 2e-6 (4e-7 en el vision tower), con el objetivo de corregir confusiones de letras introducidas por los datos sintéticos. Las etiquetas se generaron sin transcripción manual directa: se combinó la lectura del modelo base, un segundo OCR independiente y un e-text mecanizado por humanos mediante voto a tres bandas, enmascarando en la pérdida los tramos sin mayoría (aproximadamente el 4 % de las letras).

## Capacidades

- Reconocimiento óptico de caracteres sobre páginas completas de sánscrito impreso en devanagari e IAST.
- Generación de HTML estructurado con bloques de maquetación, igual que el modelo base.
- Transcripción literal del impreso, conservando erratas de imprenta de forma intencionada.
- Lectura de inglés y japonés con el mismo rendimiento que el modelo base (datos de replay).
- Mantenimiento de citas en escritura tibetana dentro de ediciones sánscritas (no es un OCR tibetano dedicado).
- Sustituto directo de Surya-OCR-2 en pipelines existentes, sin cambios de prompt ni de formato.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo de imagen a texto.

## Casos de uso

- Digitalización de ediciones sánscritas antiguas: el modelo transcribe páginas completas de tipografía de plomo con una tasa de error de caracteres del 1,72 % en ediciones no vistas, adecuado para proyectos de preservación que necesitan texto plano fiable antes de la revisión humana.
- Creación de corpus para filología: al generar HTML con bloques de maquetación, permite separar cuerpo de texto, notas y encabezados, lo que facilita la estructuración de ediciones críticas en bases de datos textuales.
- Sustitución directa en pipelines Surya existentes: al mantener prompt y formato de salida, se puede apuntar el cliente `surya-ocr` al servidor vLLM con este modelo sin reescribir la lógica de integración.
- Procesamiento de textos mixtos sánscrito-inglés: útil en publicaciones académicas que intercalan comentario en inglés con pasajes en devanagari, ya que conserva el rendimiento del modelo base en inglés.
- Extracción de citas tibetanas en ediciones sánscritas: el entrenamiento con páginas tibetanas permite mantener las citas en escritura tibetana en lugar de forzar una transliteración errónea.
- Comparación y control de calidad de OCR: sirve como motor de referencia en flujos de voto a tres bandas junto a otros OCR y e-texts, escenario para el que se diseñó su propio esquema de etiquetado.
- Digitalización de revistas y publicaciones académicas japonesas: el replay con páginas japonesas mantiene la calidad CJK si el mismo despliegue debe atender fondos mixtos.

## Benchmarks y rendimiento

Tasa de error de caracteres (%) frente a transcripciones de referencia, según la model card:

| Conjunto de prueba | Surya-OCR-2 base | mitra-sanskrit-ocr |
|---|---|---|
| 60 páginas de 3 ediciones no vistas | 2,63 | 1,72 |
| 5 páginas compuestas con verdad exacta (limpia a muy degradada) | 11,82 | 9,10 |
| Páginas con mucho IAST (7 páginas, CER en latín) | 6,10 | 5,74 |
| Páginas en inglés / japonés | sin cambios | sin cambios |

Comparación frente a referencia humana mecanografiada de una edición de 1971 (24 páginas, 7.824 fonemas; errores propios y porcentaje ajustado):

| Motor | Errores propios | Error ajustado (%) |
|---|---|---|
| mitra-sanskrit-ocr | 69 | 2,39 |
| Surya-OCR-2 (CLI surya) | 92 | 2,48 |
| Surya-OCR-2 (mismo pipeline vLLM) | 81 | 2,54 |
| Google Cloud Vision (document text detection) | 115 | 3,22 |
| Chandra-OCR-2 | 168 | 3,91 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 686 millones de parámetros, los pesos en safetensors ocupan aproximadamente 1,4 GB en fp16 y el repositorio completo 2,7 GB, por lo que la VRAM necesaria depende en gran medida del vision tower y del backend.
- GPU recomendadas: no especificadas por el autor; el despliegue documentado es mediante vLLM, que requiere GPU compatible con CUDA.
- GPU de consumo: por el tamaño de parámetros es probable que quepa en tarjetas de consumo con suficiente VRAM, pero el autor no publica requisitos ni pruebas en ese sentido.
- Opciones de despliegue: vLLM es el backend documentado (`vllm serve buddhist-nlp/mitra-sanskrit-ocr --served-model-name datalab-to/surya-ocr-2 --trust-remote-code`), con el cliente `surya-ocr` apuntando a `SURYA_INFERENCE_URL`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en sánscrito (ediciones no vistas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mitra-sanskrit-ocr | 686 M | no disponible | 1,72 % | OpenRAIL-M modificada | Hugging Face |
| Surya-OCR-2 (base) | no disponible | no disponible | 2,63 % | OpenRAIL-M modificada | Hugging Face |
| Chandra-OCR-2 | no disponible | no disponible | 3,91 % (error ajustado en edición de 1971) | no disponible | no disponible |
| Google Cloud Vision | propietario | no disponible | 3,22 % (error ajustado en edición de 1971) | propietaria | API comercial |

## Limitaciones y advertencias

- Los escaneos muy degradados (tipo roto, resolución muy baja) siguen siendo difíciles y el modelo puede omitir líneas que no consigue leer.
- En algunas páginas dañadas el modelo puede repetir texto en lugar de detenerse; se recomienda fijar un límite de tokens (por ejemplo, `max_tokens` 4096).
- Transcribe el impreso de forma literal, incluidas las erratas, lo cual es intencionado pero exige revisión editorial posterior.
- El devanagari rotado (en horizontal) no mejora respecto al modelo base.
- No es un modelo de OCR tibetano: los pecha tradicionales, la cursiva (ume) y los manuscritos se leen mal.
- Licencia OpenRAIL-M modificada con restricciones de uso del Anexo A; el uso comercial está restringido y las licencias más amplias del modelo base deben negociarse con Datalab.
- Es un derivado de Surya-OCR-2 y no está respaldado por Datalab.
- Riesgo de alucinación y de sesgos no documentado por el autor; no se publican evaluaciones más allá de las transcripciones de referencia citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr
- Modelo base Surya-OCR-2: https://huggingface.co/datalab-to/surya-ocr-2
- Licencia del modelo (LICENSE en el repositorio): https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr/blob/main/LICENSE
