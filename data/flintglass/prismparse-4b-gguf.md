# flintglass/PrismParse-4B-GGUF

## Resumen

PrismParse-4B es un modelo de lenguaje y visión (VLM) de 4.205.751.296 parámetros especializado en OCR de documentos, extracción estructurada de recibos y facturas, tablas de PDF científico y matemáticas en LaTeX. Lo desarrolla Flintglass Labs y se distribuye bajo licencia Apache 2.0. Esta ficha corresponde a la versión GGUF del modelo, publicada por el mismo autor para su uso con llama.cpp y Ollama, e incluye el proyector visual `mmproj` en F16 necesario para el procesamiento de imágenes.

La relevancia del modelo radica en su relación entre tamaño y rendimiento: con 4B parámetros, el autor declara que supera al modelo `Qwen/Qwen3.5-9B` (el doble de grande) en tablas de PDF científico, con un 83,95 % de Cell F1 y un 93,00 % de HTML 1-NED, y en OCR de matemáticas impresas y manuscritas en LaTeX, con un 95,80 % de 1-NED y un 59,33 % de coincidencia exacta. Además, produce JSON válido en el 100 % de los casos según la model card para recibos y facturas.

La versión GGUF ofrece cuantizaciones de 4, 6 y 8 bits, lo que permite ejecutar el modelo en GPU de consumo con tan solo 4-6 GB de VRAM en Q4_K_M, o directamente en CPU y Apple Silicon. El pipeline declarado es image-text-to-text y los idiomas soportados son inglés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (VLM) con proyector visual; familia Qwen3.5 según los tags del repositorio |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa `--ctx-size 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector visual mmproj en F16 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |
| Tamano del repo | 11,4 GB |
| Pipeline | image-text-to-text |
| Fecha de publicacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo es un VLM de 4B parámetros construido sobre la familia Qwen3.5, según los tags del repositorio (`qwen3_5`). Combina un codificador visual con un proyector multimodal (`mmproj`) que se distribuye por separado en formato F16 (642 MB) y que es obligatorio para el procesamiento de imágenes en llama.cpp. El modelo base `flintglass/PrismParse-4B` se publica con pesos en safetensors; esta ficha cubre únicamente las cuantizaciones GGUF derivadas de él.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card se centra en la especialización de la tarea: parsing de documentos, extracción de tablas, OCR de recibos y facturas y OCR matemático en LaTeX. La innovación destacable es la especialización vertical: un modelo de 4B parámetros que, según el autor, iguala o supera a modelos del doble de tamaño en tareas concretas de OCR estructurado, con salida JSON válida de forma consistente.

## Capacidades

- OCR de documentos: extracción de texto de imágenes de documentos escaneados o fotografías.
- Parsing de recibos y facturas: extracción de campos estructurados (menú, subtotal, total, etc.) como objeto JSON válido.
- Extracción de tablas de PDF científico: conversión de tablas a HTML y a celdas estructuradas, con métricas Cell F1 y HTML 1-NED.
- OCR matemático: reconocimiento de fórmulas impresas y manuscritas y conversión a LaTeX.
- Generación de JSON estructurado: la model card declara un 100 % de validez JSON en recibos y facturas.
- Procesamiento multimodal imagen-texto: entrada de imagen más prompt de texto, salida de texto.
- Soporte multilingüe declarado, con inglés como idioma principal.
- Integración con llama.cpp: compatible con `llama-server` (API OpenAI-compatible) y `llama-mtmd-cli`.
- Soporte de plantilla de chat con `--jinja` en llama-server.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de facturas y recibos en contabilidad: el modelo recibe la imagen del documento y devuelve un JSON con los campos estructurados (subtotal, total, líneas de menú), lo que permite alimentar directamente un ERP o un pipeline de contabilidad sin post-procesado manual, gracias a la validez JSON declarada del 100 %.
- Extracción de tablas de artículos científicos: conversión de tablas de PDF a HTML o a estructuras de celdas para su indexación en bases de conocimiento o su incorporación a revisiones sistemáticas, aprovechando el 83,95 % de Cell F1 declarado.
- OCR de fórmulas matemáticas: transcripción de ecuaciones manuscritas o impresas a LaTeX para su uso en editores científicos, plataformas educativas o sistemas de corrección automática, con el 95,80 % de 1-NED declarado.
- Procesamiento por lotes en CPU o Apple Silicon: la cuantización Q4_K_M (2,6 GB) permite ejecutar el modelo en portátiles sin GPU dedicada mediante llama.cpp u Ollama, lo que habilita la digitalización masiva de archivos en entornos sin infraestructura de GPU.
- API local compatible con OpenAI: el despliegue con `llama-server --jinja` expone un endpoint multimodal compatible con el formato de OpenAI, lo que facilita sustituir servicios de OCR en la nube por inferencia local en aplicaciones existentes.
- Extracción de datos de tickets para análisis de gastos: integración en aplicaciones móviles o de finanzas personales que fotografían un ticket y necesitan los importes y conceptos desglosados, con latencia baja al ejecutarse en 4-6 GB de VRAM.
- Preprocesado de documentos para RAG: uso del modelo como etapa de parsing que convierte PDF escaneados y tablas en texto estructurado antes de la indexación vectorial, reduciendo la pérdida de información tabular frente a extractores de texto planos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor, que declara los siguientes resultados frente a `Qwen/Qwen3.5-9B`:

| Benchmark | Metrica | PrismParse-4B | Qwen3.5-9B |
|---|---|---|---|
| Tablas de PDF cientifico | Cell F1 | 83,95 % | inferior segun el autor (sin cifra) |
| Tablas de PDF cientifico | HTML 1-NED | 93,00 % | inferior segun el autor (sin cifra) |
| OCR matematico impreso y manuscrito | 1-NED | 95,80 % | no disponible |
| OCR matematico impreso y manuscrito | Exact Match | 59,33 % | no disponible |
| Recibos y facturas | JSON valido | 100 % | no disponible |

La model card menciona una tabla completa de evaluación con 5 benchmarks y 6 prompts de tarea en el repositorio del modelo base, pero no se incluyen en la información disponible los resultados de los benchmarks restantes ni las cifras concretas del modelo de comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: 4-6 GB con Q4_K_M (2,6 GB de pesos más el proyector mmproj F16 de 642 MB y el contexto); aproximadamente 4,2 GB de pesos con Q8_0 y 3,3 GB con Q6_K.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, con margen creciente según la cuantización.
- Cabe en GPU de consumo: sí, en Q4_K_M con 4-6 GB de VRAM; también en CPU y Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), Ollama (según los tags del repositorio). No se documentan vLLM ni TGI para este formato GGUF.
- Contexto de ejemplo: la model card usa `--ctx-size 8192` en el arranque de `llama-server`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| PrismParse-4B (esta ficha) | 4,2B | no disponible | 83,95 % Cell F1 en tablas; 95,80 % 1-NED en matematicas; 100 % JSON valido | Apache 2.0 | GGUF, safetensors |
| Qwen/Qwen3.5-9B | 9B (aprox., segun nombre) | no disponible | inferior al 4B en tablas y matematicas segun el autor (sin cifras) | no disponible en la informacion | no disponible en la informacion |
| Otros VLM de OCR de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo citado por el autor. No se dispone de datos verificables de otros VLM de OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente de la model card del autor; no se han verificado de forma independiente y las cifras del modelo de comparación no se detallan.
- El modelo está especializado en OCR y parsing de documentos; no se documentan capacidades generales de razonamiento, código o agentes, por lo que no es adecuado como modelo de propósito general.
- El idioma principal declarado es el inglés; el soporte multilingüe no especifica qué idiomas ni con qué calidad, lo que supone un riesgo en documentos en castellano u otras lenguas.
- Riesgo de alucinación en campos no visibles o ilegibles de un documento: la salida JSON válida no garantiza que los valores extraídos sean correctos.
- La ventana de contexto no está documentada; el ejemplo de la model card usa 8192 tokens, lo que puede ser insuficiente para documentos muy extensos o tablas grandes.
- El proyector visual `mmproj-F16.gguf` es obligatorio y debe descargarse por separado; sin él el modelo no procesa imágenes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de la extracción en entornos de producción regulados.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismParse-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismParse-4B
