# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw es una cuantización EXL3 de 2,12 bits por peso del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, realizada por Honkware con la herramienta BlockQuant. El nombre indica una arquitectura MoE con 95.000 millones de parámetros totales y 7.000 millones activos, aunque el autor advierte de que el recuento de parámetros no está verificado. El modelo base está etiquetado como "uncensored" y "abliterated", y soporta entrada de imagen y texto (pipeline image-text-to-text).

La relevancia de esta publicación reside en el formato: EXL3 a 2,12 bpw comprime el modelo hasta 30,2 GB en disco y unos 26,5 GiB de VRAM, lo que permite ejecutar un modelo de escala 95B en GPUs de consumo de gama alta (24 GB o más con offload parcial) o en una única GPU profesional de 40 GB. El coste es una degradación medible: la perplejidad pasa de 5,81 en el modelo sin cuantizar a 6,65 (+14,5 %), con una KL media de 0,1339.

Se trata de un artefacto de inferencia (la model card indica `inference: false` para el formato y requiere el cargador ExLlamaV3). La licencia declarada es la Mistral 5 Ecosystem Open Weight License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A7B; arquitectura interna no detallada en la información disponible) |
| Parametros totales | 95B (recuento sin verificar según Hugging Face) |
| Parametros activos | 7B (según nomenclatura A7B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (2,12 bpw en este repo; hermanos a 2,60, 3,12, 3,60 y 4,12 bpw) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors con EXL3 (librería exllamav3) |
| Bits por peso | 2,12 |
| Codebook | mul1 |
| Head bits | 3 |
| Vision tower | 6 bits |
| MTP drafter | 4 bits |
| Out-scales | auto |
| Filas/columnas de calibración | 250 / 2048 |
| Versión ExLlamaV3 | 1.7.4 |
| Tamaño del repo | 30,2 GB |
| VRAM estimada | 26,5 GiB |

## Arquitectura y entrenamiento

El modelo base es un modelo de mezcla de expertos (MoE) de 95B parámetros totales con 7B activos por token, según la convención de nombres. La información disponible no detalla el número de expertos, la dimensión oculta, el número de capas ni la longitud de contexto. El repositorio incluye un "vision tower" cuantizado a 6 bits y un "MTP drafter" a 4 bits, lo que indica que el modelo base incorpora codificador visual y decodificación especulativa multi-token (MTP) para acelerar la generación.

El proceso de cuantización se realizó con BlockQuant sobre ExLlamaV3 1.7.4, usando codebook mul1, head bits 3, out-scales automáticos y calibración con 250 filas de 2048 columnas. La evaluación de calidad se hizo sobre wiki2 con 10 secuencias de 2048 tokens frente a la referencia sin cuantizar (PPL 5,81). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO. El etiquetado "abliterated" sugiere una modificación posterior para eliminar mecanismos de rechazo, pero los detalles no están en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline `conversational`).
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante el vision tower cuantizado a 6 bits.
- Decodificación especulativa mediante MTP drafter cuantizado a 4 bits, orientada a reducir latencia.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible (idiomas no declarados).
- Comportamiento "uncensored" / "abliterated": el modelo base está modificado para reducir rechazos, según las etiquetas del repositorio.
- Modo thinking con etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional multimodal local: el modelo acepta imagen y texto, por lo que puede usarse en aplicaciones de escritorio o servidores privados para describir imágenes, responder preguntas sobre capturas o documentos escaneados sin enviar datos a la nube.
- Despliegue en una única GPU de 40 GB (A100 40GB, A6000): con 26,5 GiB de VRAM el modelo cabe con margen para caché KV y contexto, lo que permite servir un modelo de escala 95B en infraestructura de un solo nodo.
- Servidor compatible con OpenAI mediante TabbyAPI: la model card indica que TabbyAPI actúa como servidor HTTP compatible con OpenAI, de modo que el modelo puede sustituir a una API externa en clientes existentes sin cambios de código.
- Investigación sobre cuantización extrema: el repositorio publica métricas KL y perplejidad para cinco niveles de bpw (2,12 a 4,12), lo que lo convierte en un banco de pruebas para estudiar la relación entre bits por peso y degradación en modelos MoE de gran escala.
- Evaluación de modelos "abliterated" en entornos controlados: útil para investigadores que estudian el efecto de la eliminación de rechazos en modelos MoE y su impacto en calidad y seguridad.
- Integración en pipelines de Python con la API directa de ExLlamaV3: para aplicaciones que necesitan control fino sobre la generación (temperatura, top-p, streaming) sin levantar un servidor HTTP.
- Chat local con interfaz web: text-generation-webui con el cargador ExLlamaV3 permite usar el modelo en un entorno de escritorio para pruebas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente al modelo sin cuantizar:

| BPW | Tamaño | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---|---|---|---|---|---|---|
| 2,12 (este repo) | 30,2 GB | 26,5 GiB | 0,0585 | 0,1339 | 0,4735 | 6,65 | +14,5 % |
| 2,60 | 35,9 GB | 31,8 GiB | 0,0253 | 0,0617 | 0,2214 | 6,16 | +6,08 % |
| 3,12 | 42,8 GB | 38,3 GiB | 0,0134 | 0,0309 | 0,1081 | 5,97 | +2,85 % |
| 3,60 | 48,5 GB | 43,6 GiB | 0,0080 | 0,0181 | 0,0631 | 5,89 | +1,41 % |
| 4,12 | 54,6 GB | 49,2 GiB | 0,0047 | 0,0104 | 0,0347 | 5,86 | +0,88 % |

Evaluado en wiki2, 10×2048, frente a la referencia sin cuantizar (PPL 5,81).

## Requisitos de hardware

- VRAM estimada: 26,5 GiB para los pesos en EXL3 a 2,12 bpw; hay que sumar la caché KV y los buffers de contexto, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: A100 40GB, A6000 48GB o H100 para ejecución completa en una sola tarjeta con margen.
- GPUs de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) sin offload a CPU o memoria del sistema; con offload parcial puede funcionar, pero con penalización de latencia.
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (cargador ExLlamaV3).
- vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato EXL3 según la información disponible.
- Latencia y throughput: no disponibles. El repositorio incluye un MTP drafter a 4 bits que, según la estructura del formato, está destinado a decodificación especulativa, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw | 95B totales / 7B activos (sin verificar) | no disponible | EXL3, 2,12 bpw, 30,2 GB | mistral-5-ecosystem-open-weight-license | Hugging Face (159 descargas) |
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw | 95B / 7B | no disponible | EXL3, 2,60 bpw, 35,9 GB | misma | Hugging Face (repo hermano) |
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw | 95B / 7B | no disponible | EXL3, 4,12 bpw, 54,6 GB | misma | Hugging Face (repo hermano) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (base) | 95B / 7B | no disponible | pesos sin cuantizar | misma | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada. La comparación más directa es con los repositorios hermanos del mismo autor a distintos bpw, que permiten intercambiar calidad por VRAM: 2,12 bpw exige 26,5 GiB con +14,5 % de perplejidad, mientras que 4,12 bpw exige 49,2 GiB con +0,88 %.

## Limitaciones y advertencias

- Degradación de calidad: a 2,12 bpw la perplejidad aumenta un 14,5 % y la KL media es 0,1339, con un p95 de 0,4735; para tareas sensibles a la precisión conviene usar 3,12 bpw o superior.
- Recuento de parámetros sin verificar: Hugging Face advierte explícitamente de que no se infiera tamaño de pesos ni VRAM a partir del recuento; los 95B/7B provienen de la nomenclatura y no de una verificación.
- Modelo "uncensored" y "abliterated": el modelo base está modificado para reducir rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o dañino; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos abliterated suelen mostrar una calibración alterada, pero no hay datos que lo confirmen.
- Licencia: Mistral 5 Ecosystem Open Weight License; es necesario revisar los términos del modelo base antes de uso comercial, ya que la cuantización no añade restricciones pero tampoco las elimina.
- Idiomas y contexto no declarados: no se puede garantizar el rendimiento en castellano ni en contextos largos sin pruebas propias.
- Compatibilidad restringida: solo funciona con ExLlamaV3 y cargadores que lo soporten (TabbyAPI, text-generation-webui); no es utilizable con vLLM, llama.cpp, Ollama ni TGI.
- Repositorio con pocas descargas (159) y sin likes: no hay evidencia comunitaria de validación ni de estabilidad en producción.
- El campo `inference: false` en la model card indica que el formato no es compatible con la inferencia estándar de Hugging Face Transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Colección de cuantizaciones EXL3 del autor: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- Repo hermano 2,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw
- Repo hermano 3,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw
- Repo hermano 3,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw
- Repo hermano 4,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- BlockQuant (herramienta de cuantización): https://github.com/Honkware/blockquant
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
