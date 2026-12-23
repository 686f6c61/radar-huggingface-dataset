# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicada por Honkware. Se trata de una variante "uncensored" y "abliterated" del modelo base, con capacidad multimodal de tipo image-text-to-text y una arquitectura Mixture of Experts (MoE) con 95B parámetros totales y 7B activos, según indica el nombre del repositorio. La cuantización reduce el peso a 2,60 bits por peso, ocupando 35,9 GB en disco y aproximadamente 31,8 GiB de VRAM para inferencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño con capacidades de visión en hardware de consumo de gama alta o en GPUs profesionales de un solo nodo, gracias a la compresión agresiva a 2,60 bpw. El modelo está pensado para despliegue local mediante ExLlamaV3, TabbyAPI o text-generation-webui, ofreciendo una API compatible con OpenAI.

La información disponible procede únicamente de la model card del repositorio de cuantización; los detalles sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base no están publicados en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según nomenclatura del modelo; detalles internos no disponibles |
| Parámetros totales | 95B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 7B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 2,60 bpw (también disponibles 2,12, 3,12, 3,60 y 4,12 bpw en repositorios hermanos) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base) |
| Formato de pesos | safetensors con formato EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante abliterated y uncensored de un modelo MoE de 95B parámetros totales con 7B activos. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La etiqueta "abliterated" sugiere que se ha aplicado una técnica de modificación de pesos para eliminar los mecanismos de rechazo, aunque no se documenta el procedimiento.

La cuantización EXL3 se ha realizado con la herramienta BlockQuant de Honkware sobre ExLlamaV3 1.7.4. La receta emplea un codebook `mul1`, 4 bits para las cabezas de atención, 6 bits para la torre de visión y 4 bits para el drafter MTP (multi-token prediction), con 250 filas y 2048 columnas de calibración. El resultado son 2,60 bits por peso con una pérdida de perplejidad de +6,08% respecto al modelo sin cuantizar (PPL 6,16 frente a 5,81 de referencia, evaluado en wiki2 con 10x2048). La KL media es 0,0617 y la KL p95 es 0,2214.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión cuantizada a 6 bits.
- Razonamiento y generación de código: capacidades inferidas por el tipo de modelo, no documentadas explícitamente en la model card.
- Comportamiento "uncensored" y "abliterated": el modelo ha sido modificado para reducir rechazos, lo que afecta a su comportamiento en consultas sensibles.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se especifican idiomas soportados.
- Decodificación especulativa mediante drafter MTP cuantizado a 4 bits, integrado en la receta de cuantización.

## Casos de uso

- Inferencia local de un MoE de 95B en una GPU de 48 GB: el modelo cabe en 31,8 GiB de VRAM, por lo que puede ejecutarse en una RTX A6000, L40S o A6000 con margen para el contexto y el KV cache, usando TabbyAPI como servidor compatible con OpenAI.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite enviar imágenes junto con prompts de texto para tareas de captioning, VQA o extracción de información visual, aprovechando la torre de visión cuantizada a 6 bits.
- Despliegue en estaciones de trabajo con dos GPUs de consumo: la cuantización a 2,60 bpw permite repartir el modelo entre dos RTX 4090 (24 GB cada una) mediante tensor parallelism de ExLlamaV3, algo inviable con el modelo sin cuantizar.
- Generación de texto sin restricciones de contenido: para casos de investigación sobre comportamiento de modelos abliterated, análisis de sesgos o estudios de seguridad, el modelo ofrece respuestas sin los filtros habituales.
- Servidor de chat local con interfaz web: text-generation-webui con el loader ExLlamaV3 permite usar el modelo como chatbot local con soporte de imágenes.
- Integración en pipelines de Python: la API directa de ExLlamaV3 permite embeber el modelo en scripts de procesamiento por lotes, por ejemplo para clasificación o resumen de documentos con contexto visual.
- Evaluación comparativa de cuantizaciones: los repositorios hermanos a 2,12, 3,12, 3,60 y 4,12 bpw permiten medir el impacto de la compresión en tareas concretas antes de elegir un punto de operación.

## Benchmarks y rendimiento

La model card solo publica métricas de cuantización (KL y perplejidad) frente al modelo sin cuantizar, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| BPW | Tamaño | VRAM | KL mediana | KL media | KL p95 | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,12 | 30,2 GB | 26,5 GiB | 0,0585 | 0,1339 | 0,4735 | 6,65 | +14,5% |
| 2,60 (este repo) | 35,9 GB | 31,8 GiB | 0,0253 | 0,0617 | 0,2214 | 6,16 | +6,08% |
| 3,12 | 42,8 GB | 38,3 GiB | 0,0134 | 0,0309 | 0,1081 | 5,97 | +2,85% |
| 3,60 | 48,5 GB | 43,6 GiB | 0,0080 | 0,0181 | 0,0631 | 5,89 | +1,41% |
| 4,12 | 54,6 GB | 49,2 GiB | 0,0047 | 0,0104 | 0,0347 | 5,86 | +0,88% |

Evaluado en wiki2, 10x2048, frente a una referencia sin cuantizar con PPL 5,81.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 31,8 GiB según la model card (pesos del modelo); hay que añadir el KV cache y los buffers de contexto, que dependen de la longitud de contexto y del batch.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), A100 40/80 GB, H100; también posible en dos RTX 4090 (24 GB) con tensor parallelism.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB) ni en una RTX 3090 (24 GB); sí en configuraciones de dos GPUs de 24 GB o en GPUs de 32 GB o más (RTX 5090 de 32 GB es ajustado).
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API directa de ExLlamaV3 en Python. No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 es específico de ExLlamaV3.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El drafter MTP cuantizado a 4 bits está integrado para decodificación especulativa, lo que debería mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored sería el punto de comparación natural (mismos parámetros y capacidades, sin cuantizar, con mayor requisito de VRAM), y los repositorios hermanos de Honkware a otros bpw permiten comparar el compromiso tamaño/calidad dentro de la misma familia:

| Modelo | Parámetros | Contexto | Licencia | Formato | VRAM |
|---|---|---|---|---|---|
| Este repo (2,60 bpw) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | EXL3 | 31,8 GiB |
| Honkware 3,60 bpw | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight-license | EXL3 | 43,6 GiB |
| Honkware 4,12 bpw | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight-license | EXL3 | 49,2 GiB |
| Modelo base sin cuantizar | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | no disponible |

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica los filtros de seguridad habituales, por lo que puede generar contenido sensible, ofensivo o peligroso. No es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- La cuantización a 2,60 bpw introduce una degradación medible: +6,08% de perplejidad y KL media de 0,0617 frente al modelo sin cuantizar. Para tareas sensibles a la precisión conviene evaluar los repositorios de 3,12 bpw o superiores.
- Los parámetros (95B totales, 7B activos) provienen del nombre del modelo y el recuento está sin verificar; no se debe inferir el tamaño real de los pesos ni la VRAM a partir de esas cifras.
- La longitud de contexto no está documentada, lo que impide planificar el KV cache y el dimensionamiento de memoria para contextos largos.
- Los idiomas soportados no están documentados; no hay garantía de rendimiento multilingüe.
- La licencia es mistral-5-ecosystem-open-weight-license, heredada del modelo base; es necesario revisar los términos del repositorio upstream para uso comercial.
- La cuantización EXL3 solo es compatible con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no funciona con llama.cpp, Ollama, vLLM ni TGI.
- El repositorio tiene 136 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- El campo `inference: false` en la model card indica que la inferencia no está habilitada en el Hub; debe ejecutarse localmente.

## Enlaces

- Repositorio de cuantización: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Colección de cuantizaciones EXL3 de Honkware: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- Repositorio hermano 2,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
- Repositorio hermano 3,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw
- Repositorio hermano 3,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw
- Repositorio hermano 4,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantización): https://github.com/Honkware/blockquant
