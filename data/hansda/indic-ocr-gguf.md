# Hansda/indic-ocr-GGUF

## Resumen

IndicOCR GGUF es una conversión al formato GGUF del modelo IndicOCR, desarrollado originalmente por Bodhan AI en colaboración con AI4Bharat. Se trata de un sistema de OCR y parsing de documentos diseñado específicamente para las lenguas índicas, un ámbito tradicionalmente desatendido por los motores OCR comerciales. El pipeline completo detecta regiones del documento y su orden de lectura con IndicDocLayout, recorta cada bloque y lo transcribe con IndicBlockOCR, reconstruyendo finalmente el documento en Markdown.

La relevancia de esta versión GGUF radica en que permite ejecutar el reconocedor de forma local y eficiente mediante llama.cpp, sin necesidad de GPUs de gama alta. El modelo base cuenta con 766.562.112 parámetros (aproximadamente 0,77 mil millones), lo que lo sitúa en la categoría de modelos pequeños y desplegables en hardware de consumo. La conversión cuantizada reduce el peso del reconocedor y del proyector de visión hasta un 45 % respecto al BF16 original, con un incremento de error de tan solo 0,03 puntos porcentuales en la variante Q8_0.

El modelo cubre 23 lenguas, incluyendo hindi, bengalí, tamil, telugu, malayalam, urdu, sánscrito y varias lenguas minoritarias del subcontinente indio, además de inglés. Esta ficha describe la versión GGUF publicada por el usuario Hansda, que empaqueta el reconocedor, el proyector de visión y el detector de layout en archivos separados listos para su uso con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (reconocedor de texto con proyector de visión) más detector de layout independiente (IndicDocLayout) |
| Parametros totales | 766.562.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 (reconocedor); Q8_0 (proyector de visión); F32 y Q8_0 (detector de layout) |
| Idiomas soportados | 23 lenguas: assamés, bengalí, bodo, dogri, inglés, gujarati, hindi, kannada, cachemir, konkani, maithili, malayalam, manipuri, maratí, nepalí, odia, panyabí, sánscrito, santali, sindhi, tamil, telugu y urdu |
| Licencia | indic-open-model-license-v1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas diferenciadas. La primera es IndicDocLayout, un detector de layout que identifica las regiones del documento (bloques de texto, tablas, figuras) y determina su orden de lectura. La segunda es IndicBlockOCR, un modelo multimodal que recibe cada recorte de imagen junto con el proyector de visión y genera la transcripción textual del bloque. La reconstrucción final en Markdown se realiza con el código y los prompts originales del pipeline de Bodhan AI.

El reconocedor conserva el tokenizador Sarvam original, incluyendo el mecanismo de byte fallback y la plantilla de chat de origen, lo que garantiza la compatibilidad con el modelo base. La conversión a GGUF se validó comparando las tasas de error de carácter (CER) y de palabra (WER) de las variantes cuantizadas contra el BF16 original sobre el mismo conjunto de 1.173 recortes del Sarvam Indic OCR Bench (split representativo). No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos en 23 lenguas índicas e inglés.
- Detección de layout documental y determinación del orden de lectura de las regiones.
- Reconstrucción del documento completo en formato Markdown a partir de los bloques transcritos.
- Procesamiento de recortes individuales de texto con un proyector de visión dedicado.
- Soporte de conversación (tag `conversational` en el repositorio) mediante la plantilla de chat original.
- Ejecución local con llama.cpp, incluyendo soporte CUDA.
- Capacidad multilingüe con cobertura específica de lenguas minoritarias del subcontinente indio (bodo, dogri, konkani, maithili, manipuri, santali, cachemir).

## Casos de uso

- Digitalización de archivos administrativos en hindi, bengalí o tamil: el pipeline detecta las regiones del escaneo, las transcribe y genera un Markdown estructurado listo para indexar en un sistema de gestión documental.
- Extracción de texto de facturas y formularios multilingües: el detector de layout separa cabeceras, tablas y bloques de texto, y el reconocedor transcribe cada región con una CER inferior al 5 % en lenguas mayoritarias como hindi (3,16 % en Q4_K_M) o kannada (2,59 %).
- Procesamiento de documentos históricos o académicos en sánscrito o urdu: el modelo cubre lenguas con pocos recursos donde los motores OCR comerciales suelen fallar, aunque con tasas de error más elevadas (alrededor del 10 % en sánscrito y del 20 % en urdu en Q4_K_M).
- Digitalización de prensa regional en lenguas como malayalam, telugu o maratí: la variante Q8_0 reduce notablemente el error en telugu (3,68 % frente al 6,42 % de Q4_K_M) y malayalam (4,83 % frente al 7,02 %), lo que la hace preferible para textos densos.
- Automatización de la accesibilidad documental: conversión de documentos escaneados a Markdown para su lectura por lectores de pantalla o su traducción posterior, aprovechando la preservación del orden de lectura.
- Despliegue en entornos con hardware limitado: la variante Q4_K_M (545 MB para el reconocedor más 116 MB del proyector de visión) cabe en GPUs de consumo con 8 GB o menos y permite OCR local sin enviar documentos sensibles a servicios en la nube.
- Integración en pipelines de extracción de datos para investigación lingüística: la salida estructurada en Markdown y la cobertura de 23 lenguas facilitan la creación de corpus anotados.

## Benchmarks y rendimiento

Resultados sobre 1.173 recortes de texto del Sarvam Indic OCR Bench (split representativo), con decodificación greedy en una RTX 5060 Ti de 16 GB:

| Metrica | Q4_K_M | Q8_0 | Original BF16 |
|---|---:|---:|---:|
| CER (todos los recortes) | 10,26 % | 9,89 % | 9,86 % |
| CER (oficial) | 10,18 % | 9,89 % | 9,86 % |
| WER (oficial) | 17,85 % | 17,62 % | 17,60 % |
| Latencia mediana | 227 ms | 252 ms | 1,09 s |
| Latencia percentil 95 | 1,02 s | 1,17 s | 5,56 s |
| Pesos reconocedor + visión | 661 MB | 947 MB | 1,73 GB |
| Transcripciones faltantes | 1 | 0 | 0 |

CER por lengua (selección; cada lengua tiene 51 recortes):

| Lengua | Q4_K_M | Q8_0 | Original BF16 |
|---|---:|---:|---:|
| Hindi | 3,16 % | 3,12 % | 3,18 % |
| Bengalí | 4,63 % | 4,12 % | 4,63 % |
| Tamil | 6,01 % | 5,28 % | 5,22 % |
| Telugu | 6,42 % | 3,68 % | 2,73 % |
| Malayalam | 7,02 % | 4,83 % | 4,77 % |
| Urdu | 20,67 % | 20,68 % | 19,08 % |
| Cachemir | 25,44 % | 24,33 % | 25,07 % |
| Santali | 42,78 % | 41,31 % | 41,66 % |

## Requisitos de hardware

- VRAM estimada: entre 0,7 GB (Q2_K más proyector Q8_0) y 1,1 GB (Q8_0 más proyector) para el reconocedor; el detector de layout añade entre 111 MB (Q8_0) y 133 MB (F32).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el autor validó con una RTX 5060 Ti de 16 GB, pero el tamaño reducido permite GPUs mucho menores.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o equivalentes con 8 GB o menos.
- Opciones de despliegue: llama.cpp (llama-server con soporte CUDA, revisión 360e1349f0009c5ad99d21e3c4546b707addc68a probada por el autor), más PyTorch y Transformers 5.17.0 para el detector de layout y la orquestación en Python.
- Latencia: mediana de 227 ms por recorte con Q4_K_M y 252 ms con Q8_0 en la RTX 5060 Ti; el BF16 original tarda 1,09 s. El throughput depende del número de recortes por página y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| IndicOCR GGUF (este) | 766 M | 8192 | 23 lenguas índicas + inglés | indic-open-model-license-v1.0 | GGUF |
| IndicOCR (BF16 original) | 766 M | No disponible | 23 lenguas índicas + inglés | indic-open-model-license-v1.0 | Safetensors |
| Tesseract OCR | No aplica (motor clásico) | No aplica | Amplio, pero cobertura irregular en lenguas índicas | Apache 2.0 | No aplica |
| PaddleOCR | No disponible | No disponible | Multilingüe, cobertura variable | Apache 2.0 | No disponible |

La comparación directa con Tesseract o PaddleOCR no está respaldada por datos de benchmark en la información disponible; las diferencias de CER entre ellos y este modelo no se pueden establecer con rigor. Frente al BF16 original, la versión GGUF reduce el tamaño de los pesos un 45 % (Q8_0) con un coste de 0,03 puntos de CER, y mejora la latencia mediana en más de cuatro veces.

## Limitaciones y advertencias

- El benchmark evalúa únicamente el reconocedor sobre recortes preprocesados; no mide el rendimiento del detector de layout ni la reconstrucción del orden de lectura en páginas completas.
- Las lenguas con menos recursos presentan tasas de error elevadas: santali supera el 40 % de CER, cachemir el 25 % y urdu el 20 %, lo que limita su uso en producción para esas lenguas.
- La variante Q4_K_M registró una transcripción faltante en el conjunto de evaluación; Q8_0 no tuvo ninguna.
- El slice de santali contiene cinco grupos de imágenes idénticas con textos de referencia distintos, por lo que sus puntuaciones deben interpretarse con cautela.
- La licencia indic-open-model-license-v1.0 es una licencia propia; es necesario revisar sus términos antes de un uso comercial.
- El modelo está diseñado para OCR de documentos; no debe esperarse razonamiento general, generación creativa ni capacidades de agente.
- La conversión GGUF depende de una revisión concreta de llama.cpp y de Transformers 5.17.0; otras versiones pueden presentar incompatibilidades.
- No se dispone de información sobre sesgos específicos del modelo base ni sobre el volumen y composición de sus datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hansda/indic-ocr-GGUF
- Modelo base: https://huggingface.co/bodhan-ai/indic-ocr
- Revisión concreta del modelo base referenciada por el autor: https://huggingface.co/bodhan-ai/indic-ocr/tree/cd50d301d0e17e8ecb32fc49c8ccbd7914dcfc25
- Dataset de evaluación Sarvam Indic OCR Bench: https://huggingface.co/datasets/sarvamai/indic-ocr-bench/tree/84ce7ce
- llama.cpp (revisión probada): https://github.com/ggml-org/llama.cpp/tree/360e1349f0009c5ad99d21e3c4546b707addc68a
