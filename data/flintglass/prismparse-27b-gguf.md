# flintglass/PrismParse-27B-GGUF

## Resumen

PrismParse-27B es un modelo de lenguaje y visión (VLM) especializado en el parseo de documentos, tablas, recibos, facturas y OCR matemático, desarrollado por Flintglass Labs sobre la base de Qwen3.5-27B. Este repositorio contiene las cuantizaciones GGUF verificadas para llama.cpp y Ollama, junto con el proyector visual mmproj en F16 necesario para el procesamiento de imágenes. Con 26.895.998.464 parámetros (~26,9 mil millones), el modelo se posiciona como una alternativa Apache-2.0 para pipelines de extracción de información estructurada a partir de documentos escaneados.

La relevancia del modelo radica en su especialización: según la model card, alcanza un 91,39 % de media en cinco benchmarks sobre 2.244 imágenes, lo que supone una mejora de 34,72 puntos respecto al modelo base Qwen3.5-27B. Está pensado para desarrolladores que necesitan convertir documentos heterogéneos (facturas, tablas, fórmulas LaTeX) en texto estructurado sin depender de APIs propietarias.

Las cuantizaciones publicadas cubren desde Q4_K_M (~16,5 GB) hasta Q6_K (~22,5 GB), lo que permite desplegar el modelo en GPUs de 24 GB o en equipos con memoria unificada de 24-64 GB. La licencia Apache-2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5; proyector visual mmproj F16 |
| Parámetros totales | 26.895.998.464 (~26,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantización | Q4_K_M (~16,5 GB), Q5_K_M (~19,5 GB), Q6_K (~22,5 GB); proyector visual F16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); pesos base en BF16 fusionados |

## Arquitectura y entrenamiento

PrismParse-27B es un modelo de imagen-a-texto construido sobre Qwen3.5-27B, al que se añade un proyector visual (mmproj) en precisión F16 que conecta el codificador de imágenes con el decodificador de lenguaje. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; únicamente indica que el modelo está especializado en documentos, tablas, recibos, facturas y OCR matemático, y que las cuantizaciones se generaron a partir de los pesos BF16 fusionados con la herramienta upstream de llama.cpp.

La innovación principal es la especialización vertical: el modelo parte de un backbone generalista de 27B y se ajusta para tareas de parseo documental, lo que se traduce, según el autor, en una mejora de 34,72 puntos sobre el modelo base en la media de cinco benchmarks. No se mencionan técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto e imagen-a-texto: el modelo acepta imágenes de documentos y produce texto estructurado.
- OCR de documentos: extracción de texto de facturas, recibos y documentos escaneados.
- Parseo de tablas: conversión de tablas en imágenes a formatos estructurados.
- OCR matemático: reconocimiento de fórmulas y expresiones matemáticas, con salida en LaTeX según las etiquetas del repositorio.
- Procesamiento multimodal: integración de visión y lenguaje mediante el proyector mmproj F16.
- Despliegue compatible con llama.cpp (`llama-mtmd-cli`, `llama-server`) y Ollama.
- Soporte de conversación multi-turno (etiqueta `conversational`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen del documento y devuelve los campos estructurados (importes, fechas, emisor), lo que permite automatizar la contabilidad de entrada sin intervención manual.
- Extracción de tablas de informes PDF escaneados: útil para convertir tablas de resultados financieros o científicos en CSV o JSON, aprovechando su especialización en parseo de tablas.
- OCR matemático en entornos académicos: transcripción de fórmulas manuscritas o impresas a LaTeX, integrable en flujos de edición científica.
- Procesamiento por lotes en servidor: con `llama-server` y una cuantización Q4_K_M (~16,5 GB) puede desplegarse en una GPU de 24 GB para procesar colas de documentos de forma continua.
- Despliegue local en estación de trabajo: con Q6_K (~22,5 GB) y una GPU de 32-48 GB o memoria unificada de 32-64 GB, permite procesar documentos confidenciales sin enviarlos a servicios externos.
- Integración en aplicaciones de escritorio o entornos Ollama: al publicarse en GGUF, puede incorporarse a herramientas de línea de comandos o interfaces locales para digitalización puntual de documentos.
- Archivado y búsqueda documental: la conversión de documentos escaneados a texto estructurado facilita la indexación y búsqueda posterior en repositorios internos.

## Benchmarks y rendimiento

La model card indica una media del 91,39 % en cinco benchmarks sobre 2.244 imágenes, con una mejora de +34,72 puntos respecto al modelo base Qwen3.5-27B. No se desglosan los resultados por benchmark en la información disponible.

| Métrica | PrismParse-27B | Qwen3.5-27B (base) | Diferencia |
|---|---|---|---|
| Media de 5 benchmarks (2.244 imágenes) | 91,39 % | 56,67 % (implícito) | +34,72 pts |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~16,5 GB; Q5_K_M ~19,5 GB; Q6_K ~22,5 GB, más el proyector visual mmproj F16.
- GPU recomendadas: 24 GB (RTX 4090, A10G, L4) para Q4_K_M; 32-48 GB (A100 40 GB, RTX A6000, L40S) para Q6_K.
- Cabe en GPU de consumo: sí, con Q4_K_M en una RTX 4090 de 24 GB; en equipos con memoria unificada de 24-32 GB (por ejemplo, Apple Silicon) también es viable.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`) y Ollama; el ejemplo de la model card usa `llama-server` con `-c 16384 -ngl 99`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| PrismParse-27B-GGUF | ~26,9 mil millones | no disponible | OCR documental, tablas, LaTeX | Apache-2.0 | GGUF |
| Qwen3.5-27B (base) | ~27 mil millones | no disponible | VLM generalista | no disponible en la información | BF16 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se documentan sesgos específicos en la model card; al derivar de Qwen3.5-27B, puede heredar sesgos del modelo base.
- Alucinación: no se han publicado evaluaciones de tasa de alucinación; en tareas de OCR y extracción de campos conviene validar la salida contra el documento original.
- Contexto: la longitud máxima de contexto no se especifica; el ejemplo de despliegue usa 16.384 tokens, por lo que documentos muy extensos podrían requerir segmentación.
- Licencia: Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3.5-27B si aplica.
- Producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las cuantizaciones se publicaron el mismo día; se recomienda validar el comportamiento en el caso de uso concreto antes de desplegarlo.
- Requiere el proyector `mmproj-F16` junto con cualquier cuantización de texto para el procesamiento de imágenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismParse-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismParse-27B
- Modelo de referencia Qwen3.5-27B: no disponible en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
