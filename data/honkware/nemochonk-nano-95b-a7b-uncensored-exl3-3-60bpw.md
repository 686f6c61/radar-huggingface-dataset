# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, realizada por Honkware con su herramienta BlockQuant. El modelo base es un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones de parámetros activos por token, según la nomenclatura A7B del identificador, y con capacidad de entrada imagen-texto (pipeline image-text-to-text).

El repositorio publica una versión cuantizada a 3,60 bits por peso con un tamaño de 48,5 GB y un requisito estimado de 43,6 GiB de VRAM. La model card documenta métricas de degradación frente al modelo sin cuantizar (perplejidad 5,89 frente a 5,81 de referencia, un incremento del 1,41 %) y ofrece una colección de cuantizaciones hermanas a 2,12, 2,60, 3,12 y 4,12 bpw para ajustar el equilibrio entre tamaño y fidelidad.

Es relevante porque permite ejecutar un modelo MoE de gran tamaño con capacidades de visión en GPUs de gama alta de consumo o de un solo nodo, usando un formato de cuantización moderno con soporte de decodificación especulativa mediante un drafter MTP cuantizado a 6 bits. El modelo base está marcado como "uncensored" y "abliterated", lo que implica que se ha aplicado una modificación para reducir los rechazos de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con torre de visión; arquitectura exacta no disponible |
| Parametros totales | 95B (según el identificador del modelo; recuento sin verificar) |
| Parametros activos | 7B (según el identificador A7B; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,60 bits por peso (codebook mul1, head bits 5, torre de visión 6 bits, drafter MTP 6 bits); cuantizaciones hermanas a 2,12, 2,60, 3,12 y 4,12 bpw |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base, que indica "other") |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 95B de parámetros totales y 7B activos, con capacidad multimodal de imagen a texto. La model card de esta cuantización no documenta la arquitectura interna detallada (número de expertos, dimensiones de capas, mecanismo de atención) ni los datos de entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF o DPO. Tampoco se detalla el proceso de "abliteration" aplicado para eliminar los rechazos de contenido, más allá de la etiqueta "uncensored" y "abliterated".

La innovación técnica documentada en este repositorio es el proceso de cuantización: BlockQuant con EXL3, calibración sobre 250 filas de 2048 columnas, out-scales automáticos y cuantización diferenciada por componente (5 bits en heads, 6 bits en la torre de visión y 6 bits en el drafter MTP). El drafter MTP sugiere soporte de decodificación especulativa en ExLlamaV3, aunque la model card no lo describe en detalle.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline conversational).
- Entrada multimodal imagen-texto: el modelo acepta imágenes junto con texto, con la torre de visión cuantizada a 6 bits.
- Razonamiento y generación de código: capacidades esperables en un MoE de 95B, aunque no se documentan benchmarks que las cuantifiquen.
- Contenido sin filtros de rechazo: el modelo base está etiquetado como "uncensored" y "abliterated", por lo que no aplica los rechazos típicos de modelos alineados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; no se listan idiomas soportados.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Decodificación especulativa mediante drafter MTP cuantizado a 6 bits (según la receta de cuantización).

## Casos de uso

- Inferencia local de un MoE de 95B en una sola GPU de 48 GB: el formato EXL3 a 3,60 bpw ocupa 43,6 GiB de VRAM, lo que permite cargar el modelo en una RTX 6000 Ada, A6000 o similar para uso personal o de investigación sin infraestructura de servidor.
- Servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, útil para integrar el modelo en aplicaciones existentes sin cambiar el código cliente.
- Análisis de imágenes con descripción y preguntas: el pipeline image-text-to-text permite subir una imagen y hacer preguntas sobre ella en una interfaz de chat local (text-generation-webui con loader ExLlamaV3).
- Investigación sobre modelos sin censura: el etiquetado "uncensored" y "abliterated" lo hace adecuado para estudios sobre alineación, seguridad y comportamiento de modelos sin filtros, siempre con las precauciones legales y éticas correspondientes.
- Evaluación de cuantizaciones: la colección de cinco niveles de bpw con métricas KL y perplejidad publicadas permite estudiar el compromiso entre tamaño y calidad en un MoE grande, comparando 2,12 bpw (30,2 GB) frente a 4,12 bpw (54,6 GB).
- Prototipado de pipelines multimodales en Python: la API directa de ExLlamaV3 permite embeber el modelo en scripts propios para experimentos de visión-lenguaje sin depender de un servidor.
- Despliegue en entornos con VRAM limitada: la versión de 2,12 bpw (26,5 GiB) permite ejecutar el modelo en GPUs de 32 GB como la RTX 5090 o A5000, a costa de un aumento de perplejidad del 14,5 %.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente al modelo sin cuantizar, evaluadas en `wiki2, 10x2048`:

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,12 | 30,2 GB | 26,5 GiB | 0,0585 | 0,1339 | 0,4735 | 6,65 | +14,5 % |
| 2,60 | 35,9 GB | 31,8 GiB | 0,0253 | 0,0617 | 0,2214 | 6,16 | +6,08 % |
| 3,12 | 42,8 GB | 38,3 GiB | 0,0134 | 0,0309 | 0,1081 | 5,97 | +2,85 % |
| 3,60 (este repo) | 48,5 GB | 43,6 GiB | 0,0080 | 0,0181 | 0,0631 | 5,89 | +1,41 % |
| 4,12 | 54,6 GB | 49,2 GiB | 0,0047 | 0,0104 | 0,0347 | 5,86 | +0,88 % |

Referencia sin cuantizar: PPL 5,81.

## Requisitos de hardware

- VRAM estimada para esta cuantización: 43,6 GiB (48,5 GB en disco). Las cuantizaciones hermanas requieren 26,5 GiB (2,12 bpw), 31,8 GiB (2,60 bpw), 38,3 GiB (3,12 bpw) y 49,2 GiB (4,12 bpw).
- GPU recomendadas para 3,60 bpw: A6000 (48 GB), RTX 6000 Ada (48 GB), L40S (48 GB), A100 80 GB, H100. Con 43,6 GiB de VRAM más margen para contexto y caché KV, una GPU de 48 GB es el mínimo práctico.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) a 3,60 bpw; sí la versión de 2,12 bpw (26,5 GiB) queda muy justa para 24 GB y no cabe con contexto amplio. GPUs de consumo de 32 GB (RTX 5090) pueden alojar las versiones de 2,12 y 2,60 bpw.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3, y la API Python directa de ExLlamaV3. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 es específico de ExLlamaV3.
- Latencia y throughput: no disponibles en la información proporcionada. La presencia de un drafter MTP a 6 bits sugiere que ExLlamaV3 puede aplicar decodificación especulativa para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar el rendimiento con modelos de la misma categoría. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato EXL3, 48,5 GB |
| NemoChonk-Nano-95B-A7B-Uncensored (base) | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, pesos sin cuantizar |
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, 30,2 GB |
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, 54,6 GB |

No se identifican en la información proporcionada modelos comparables de otros autores con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El proceso de "abliteration" del modelo base puede alterar el comportamiento del modelo de formas no documentadas, incluyendo la calidad de las respuestas y la coherencia.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de fidelidad factual publicados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: la licencia es mistral-5-ecosystem-open-weight-license, heredada del modelo base. La model card indica que el uso y la licencia siguen el modelo base y que la cuantización no añade restricciones adicionales. Es necesario revisar el archivo LICENSE.md del repositorio base para conocer los términos exactos de uso comercial.
- El modelo está etiquetado como "uncensored" y "abliterated": puede generar contenido que otros modelos rechazarían. El despliegue en producción requiere políticas de moderación propias y evaluación de riesgos legales y éticos.
- Formato EXL3: solo es compatible con ExLlamaV3 y sus cargadores (TabbyAPI, text-generation-webui con loader ExLlamaV3). No es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI.
- El recuento de parámetros del identificador (95B totales, 7B activos) está sin verificar según la propia información del repositorio; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización a 3,60 bpw introduce una degradación medible: perplejidad +1,41 % y KL media de 0,0181 frente al modelo sin cuantizar. Para tareas sensibles a la precisión, considerar 4,12 bpw.
- Estado del repositorio: 143 descargas, 0 likes, creado y actualizado en diciembre de 2026; se trata de una cuantización reciente con poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Colección de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- Cuantización 2,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
- Cuantización 2,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw
- Cuantización 3,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw
- Cuantización 4,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantización): https://github.com/Honkware/blockquant
