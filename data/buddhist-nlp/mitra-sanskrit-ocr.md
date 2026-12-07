# buddhist-nlp/mitra-sanskrit-ocr

## Resumen

mitra-sanskrit-ocr es un ajuste fino completo (full fine-tune) del modelo de OCR datalab-to/surya-ocr-2, desarrollado por el colectivo buddhist-nlp para el reconocimiento de texto sánscrito impreso. El modelo parte de una arquitectura de image-to-text con 686 millones de parámetros (etiquetada como qwen3_5 en los metadatos) y conserva intactos el prompt, el formato de salida y la interfaz del modelo base, por lo que funciona como sustituto directo (drop-in replacement) en cualquier pipeline que ya utilice Surya-OCR-2. Su objetivo es reducir los errores de transcripción sobre tipografía devanagari y sánscrito romanizado (IAST), un dominio poco cubierto por los OCR generalistas.

La motivación es práctica: las ediciones sánscritas impresas, muchas digitalizadas en archive.org, presentan ligaduras, convenciones editoriales y tipografía de imprenta antigua que los motores de OCR convencionales leen con una tasa de error notablemente superior. El ajuste se entrenó sobre unas 37.000 páginas reales etiquetadas mediante un proceso de votación a tres bandas entre el OCR base, un segundo OCR independiente y un e-text mecanizado por humanos, sin transcripción manual directa.

El modelo es relevante para proyectos de digitalización de corpus budistas e indológicos que necesitan transcripciones fieles al texto impreso, incluidos los errores tipográficos originales, y que requieren mantener el rendimiento del modelo base en inglés, japonés y tibetano. Se distribuye bajo la licencia modificada AI Pubs OpenRAIL-M heredada del modelo base, con restricciones de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer image-to-text (etiquetada qwen3_5 en metadatos; derivada de Surya-OCR-2) |
| Parámetros totales | 686.154.304 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (build oficial en buddhist-nlp/mitra-sanskrit-ocr-gguf); otras no disponibles |
| Idiomas soportados | sánscrito (devanagari e IAST); inglés, japonés y tibetano heredados del modelo base |
| Licencia | openrail (AI Pubs OpenRAIL-M modificada, con restricciones de uso del modelo base) |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Surya-OCR-2 base: un modelo multimodal de imagen a texto que genera HTML de página completa con bloques de maquetación. El ajuste fino afectó a todos los pesos excepto la cabeza MTP, que se copió sin cambios del modelo base. La salida conserva el formato HTML de Surya, lo que permite reutilizar los parsers y clientes existentes sin modificaciones.

El entrenamiento se realizó en dos etapas. La etapa amplia (broad stage) cubrió una época sobre unas 114.000 páginas con learning rate 1e-5 (2e-6 para la torre de visión) y batch efectivo de 16: aproximadamente 37.000 páginas de sánscrito impreso, unas 1.750 páginas romanizadas IAST etiquetadas del mismo modo, 5.000 páginas IAST compuestas, 10.000 páginas devanagari generadas desde e-texts, 10.000 copias degradadas artificialmente de las páginas de archivo, 40.000 páginas tibetanas con transcripciones BDRC y unas 10.000 páginas académicas japonesas etiquetadas por Surya base como replay para preservar el rendimiento CJK. La etapa de páginas reales (1.500 pasos, unas 24.000 páginas, learning rate 2e-6 y 4e-7 para la torre de visión) se restringió a páginas escaneadas reales —sánscrito, IAST, 3.000 tibetanas y 3.000 japonesas de replay— para corregir confusiones de letras introducidas por las páginas compuestas y degradadas.

El etiquetado se construyó sin transcripción manual: Surya-OCR-2 generó el esqueleto de etiquetas en su propio formato HTML, un e-text humano alineado a la página corrigió la lectura donde un segundo OCR independiente coincidía con el e-text (votación a tres bandas), y los tramos sin mayoría se enmascararon de la función de pérdida (aproximadamente el 4 % de las letras). Las convenciones editoriales del e-text (asimilación nasal, avagraha, convenciones de geminación) nunca se impusieron sobre la lectura de la impresión.

## Capacidades

- Reconocimiento óptico de texto sobre sánscrito impreso en escritura devanagari y en romanización IAST.
- Generación de HTML de página completa con bloques de maquetación, en el mismo formato que Surya-OCR-2.
- Transcripción literal de la impresión: conserva las erratas del original de forma intencionada.
- Lectura de inglés y japonés con el mismo rendimiento que el modelo base (replay durante el entrenamiento).
- Lectura de tibetano con calidad limitada, suficiente para preservar citas tibetanas en ediciones sánscritas.
- Sustitución directa en pipelines existentes de Surya-OCR-2 sin cambios de prompt ni de cliente.
- Soporte de despliegue vía vLLM y vía llama.cpp (incluido Apple Silicon) con el build GGUF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Digitalización de ediciones sánscritas en archive.org: el modelo está entrenado específicamente sobre 346 ediciones escaneadas de este repositorio y reduce el CER frente al modelo base, por lo que es adecuado para generar transcripciones de corpus completos a partir de los escaneos existentes.
- Creación de corpus para filología e indología: la transcripción literal (incluidas erratas) y el enmascaramiento de tramos ambiguos durante el entrenamiento permiten usar la salida como base citable que un filólogo revisa, en lugar de partir de cero.
- Migración de pipelines OCR existentes: al conservar prompt, formato de salida y cliente (`surya-ocr`), puede sustituir a Surya-OCR-2 cambiando únicamente el endpoint del servidor vLLM o las variables de entorno del build GGUF.
- Procesamiento de ediciones bilingües o mixtas: la combinación de devanagari, IAST, inglés y japonés en un mismo modelo permite procesar volúmenes académicos con texto sánscrito y aparato crítico en inglés sin cambiar de motor.
- Digitalización en estaciones de trabajo sin GPU NVIDIA: el build GGUF con llama.cpp permite ejecutar el modelo en Apple Silicon (M1 y posteriores) manteniendo la resolución de página completa mediante `--image-max-tokens 6144`.
- Preservación de citas tibetanas en ediciones sánscritas: el entrenamiento con 40.000 páginas tibetanas BDRC evita que las citas en escritura tibetana dentro de textos sánscritos se degraden a devanagari.
- Extracción de texto para motores de búsqueda académicos: la salida HTML con bloques de maquetación permite indexar por regiones de página y preservar la estructura del texto impreso.

## Benchmarks y rendimiento

Tasa de error de carácter (%) frente a transcripciones de referencia de las mismas páginas:

| Conjunto de prueba | Surya-OCR-2 base | mitra-sanskrit-ocr |
|---|---|---|
| 60 páginas de 3 ediciones no vistas en entrenamiento | 2,63 | 1,72 |
| 5 páginas compuestas con verdad exacta, de limpias a muy degradadas (letras sánscritas) | 11,82 | 9,10 |
| Páginas con predominio IAST (7 páginas, CER en escritura latina) | 6,10 | 5,74 |
| Páginas en inglés / japonés | sin cambios | sin cambios |

Frente a una referencia humana mecanizada de una edición de imprenta de 1971 (24 páginas, 7.824 fonemas; errores contados sobre el flujo de fonemas; las ediciones idénticas en todos los motores se atribuyen a la referencia y se descartan):

| Motor | Errores propios | Error ajustado (%) |
|---|---|---|
| mitra-sanskrit-ocr (este modelo) | 69 | 2,39 |
| Surya-OCR-2 (CLI surya) | 92 | 2,48 |
| Surya-OCR-2 (mismo pipeline vLLM que este modelo) | 81 | 2,54 |
| Google Cloud Vision (document text detection) | 115 | 3,22 |
| Chandra-OCR-2 | 168 | 3,91 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 686 millones de parámetros, los pesos en safetensors ocupan aproximadamente 1,4 GB en fp16 y el repositorio completo 2,7 GB, por lo que la VRAM necesaria depende sobre todo de la resolución de imagen y del backend.
- GPU recomendadas: no especificadas por el autor; el despliegue documentado es vLLM sobre GPU NVIDIA y llama.cpp en Apple Silicon (M1 o posterior).
- Cabe en GPU de consumo: sí, por tamaño de parámetros, aunque el autor no publica requisitos mínimos de VRAM ni una lista de GPU verificadas.
- Opciones de despliegue: vLLM (`vllm serve buddhist-nlp/mitra-sanskrit-ocr --served-model-name datalab-to/surya-ocr-2 --trust-remote-code`) con el cliente `surya-ocr`; llama.cpp con el repositorio GGUF y las variables `SURYA_GGUF_REPO`, `SURYA_GGUF_MODEL_FILE`, `SURYA_GGUF_MMPROJ_FILE` y `LLAMA_CPP_EXTRA_ARGS="--image-max-tokens 6144"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER en páginas sánscritas de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mitra-sanskrit-ocr | 686 M | no disponible | 1,72 % (60 páginas); 2,39 % ajustado (edición de 1971) | OpenRAIL-M modificada | Hugging Face, safetensors y GGUF |
| Surya-OCR-2 (base) | no disponible | no disponible | 2,63 % (60 páginas); 2,48 % ajustado | OpenRAIL-M modificada | Hugging Face |
| Chandra-OCR-2 | no disponible | no disponible | 3,91 % ajustado (edición de 1971) | no disponible | no disponible |
| Google Cloud Vision (document text detection) | no aplica (servicio propietario) | no aplica | 3,22 % ajustado (edición de 1971) | propietaria | API de pago |

## Limitaciones y advertencias

- Los escaneos muy degradados (tipo roto, resolución muy baja) siguen siendo difíciles: el modelo puede omitir líneas que no consigue leer.
- En algunas páginas dañadas el modelo puede repetir texto en lugar de detenerse; el autor recomienda fijar un límite de tokens (por ejemplo, `max_tokens` 4096).
- Transcribe la impresión de forma literal y conserva las erratas, lo cual es intencionado pero exige revisión editorial si se busca texto normalizado.
- El devanagari rotado (páginas giradas) no mejora respecto al modelo base.
- No es un modelo de OCR tibetano: los pecha tradicionales, la cursiva (ume) y los manuscritos se leen mal.
- Licencia OpenRAIL-M modificada con restricciones de uso (Attachment A); el uso comercial está restringido y las licencias más amplias del modelo base deben negociarse con Datalab.
- El ajuste fino no está avalado por Datalab, autor del modelo base.
- No se han publicado datos sobre sesgos, riesgo de alucinación en texto libre ni comportamiento fuera del dominio documental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr
- Build GGUF: https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr-gguf
- Modelo base Surya-OCR-2: https://huggingface.co/datalab-to/surya-ocr-2
- Datalab (autor del modelo base): https://huggingface.co/datalab-to
