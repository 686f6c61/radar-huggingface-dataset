# beileng/rewrite3-27b-nvfp4

## Resumen

rewrite3-27B es un modelo de lenguaje especializado en la reescritura de novelas web en chino mandarín. Lo desarrolla el usuario independiente beileng (publicado también bajo la cuenta aikexue170) y se construye mediante ajuste fino sobre Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parámetros. Su propósito concreto es tomar borradores degradados por generación automática (texto con "sabor AIGC", relleno y fórmulas repetitivas) y reescribirlos en prosa fluida, con estilo de autor y sin copiar literalmente el original.

La innovación central no es la arquitectura, sino el pipeline de datos: el autor emplea un clasificador propio de 0,8B (jevnovel3) que asigna a cada frase una probabilidad de "mala calidad", y combina varios modelos grandes para generar cadenas de razonamiento de reescritura. El modelo incorpora además decodificación especulativa MTP (multi-token prediction) afinada, lo que eleva el throughput en inferencia.

Este repositorio concreto es la versión cuantizada NVFP4 (W4A4) en formato compressed-tensors, de 19,7 GB de pesos (39,4 GB de repo), pensada para vLLM sobre GPUs Blackwell (sm_120). Es relevante para quien necesite desplegar reescritura de ficción china con requisitos estrictos de no plagio y control de estilo, en un contexto donde casi todos los modelos disponibles están orientados a propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`), con cabezas MTP para decodificación especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 (W4A4) en este repo; el autor publica además BF16, FP8 W8A8, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS (GGUF) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (NVFP4); GGUF en las variantes llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de aproximadamente 27.300 millones de parámetros, y se ajusta de forma supervisada para la tarea de reescritura. La model card menciona capas GDN (atención lineal de la familia Qwen) cuyo empaquetado de escala global fusionada tuvo un bug en la versión v2 de esta cuantización, corregido en la v3. Sobre el backbone se añaden cabezas MTP afinadas que permiten decodificación especulativa con el método `qwen3_5_mtp` en vLLM (3 tokens especulativos en el ejemplo del autor) y con `--spec-type draft-mtp` en llama.cpp.

El entrenamiento se apoya en un dataset construido en varias fases. Se parte de 20.000 pares del proyecto anterior (rewrite2) de entrada degradada a salida humana. Sobre esa base se introduce jevnovel3 0.8B como discriminador de frases: puntúa cada oración con una probabilidad de "mala calidad". Después se amplía el texto humano con Claude Opus 5.5, se corrigen pasajes marcados con Spark X 2.6 y Kimi K3, y se valida de nuevo con jevnovel3 hasta igualar o superar la puntuación del original humano. Finalmente, Gemini 4 Argon genera las cadenas de razonamiento de reescritura a partir de una taxonomía de fórmulas repetitivas, la puntuación JEV y el texto ampliado, produciendo pares con etiquetas think. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación y reescritura de texto narrativo en chino, con foco en ficción web (xianxia, romance, urbana, etc.).
- Razonamiento intermedio explícito mediante etiquetas think, orientado a planificar la reescritura antes de emitir el texto final.
- Control de similitud con el original: el autor impone como restricción dura no copiar más de 15 caracteres consecutivos.
- Ajuste de longitud: admite instrucciones explícitas de extensión, aunque por defecto puede alargar el texto ("加料").
- Decodificación especulativa MTP integrada, que acelera la generación en vLLM y llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.
- Multilingüe limitado: la model card declara únicamente chino.

## Casos de uso

- Limpieza de borradores generados por IA en plataformas de novela web: el modelo recibe un capítulo con "sabor AIGC" y devuelve una versión con estilo más humano, controlando la copia literal por debajo de 15 caracteres consecutivos, lo que encaja con políticas editoriales antiplagio.
- Reescritura con preservación de trama: útil para editoriales que quieren reformular capítulos sin alterar hechos, ya que el pipeline de datos enseña al modelo a añadir descripción sin introducir información no inferible del texto.
- Adaptación de estilo por autor: al admitir instrucciones de longitud y tono en el prompt, se puede usar para alinear un manuscrito con la voz de un autor concreto antes de publicación.
- Preedición en pipelines de traducción o localización: reescribir el original chino para eliminar repeticiones y frases formulaicas antes de pasar a traducción automática, reduciendo artefactos.
- Generación de variantes para pruebas A/B de contenido serializado: producir varias reescrituras del mismo capítulo y medirlas con el propio jevnovel3 para elegir la de menor probabilidad de "mala calidad".
- Filtrado y aumento de datasets: usar el modelo para reescribir corpus degradados y construir datasets de entrenamiento de escritura creativa con puntuaciones JEV asociadas.
- Despliegue en local con llama.cpp: la variante IQ4_XS (14,4 GB) permite reescritura en GPUs de 16 GB con contexto de 8k, útil para talleres o equipos pequeños sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card incluye una evaluación propia con seis prompts, puntuada por jevnovel3 0.8B (probabilidad de frase "mala", menor es mejor) y métricas de copia. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Formato | JEV medio (menor mejor) | Desvío del original (mayor mejor) | Copia máxima (caracteres) | Copia total | Longitud media | Tiempo medio |
|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 43 s |

Nota del autor: la fila NVFP4 corresponde a la versión v2 (antes de corregir el bug de empaquetado); la v3 solo corrige el bug, sin cambiar tamaño ni esquema de cuantización. El autor concluye que FP8 > IQ4_XS > NVFP4 en calidad, y que IQ4_XS es casi el doble de rápido.

## Requisitos de hardware

- NVFP4 (este repo): 19,7 GB de pesos; requiere GPU Blackwell (sm_120) y vLLM ≥ 0.28 para aprovechar los tensor cores FP4.
- FP8 W8A8: 35,9 GB de pesos, orientado a GPUs de 48 GB (A6000, L40S, A100 80GB, H100).
- BF16: 54,7 GB de pesos, requiere al menos 80 GB de VRAM para inferencia cómoda.
- GGUF IQ4_XS: 14,4 GB, cabe en GPUs consumer de 16 GB (RTX 4080, 4090, 5070 Ti) con contexto de 8k.
- GGUF Q4_K_M: 17,0 GB, no cabe en 16 GB según el autor; recomienda IQ4_XS.
- GGUF Q3_K_M (13,7 GB) e IQ3_XS (12,2 GB): para GPUs de 12-16 GB con margen.
- Despliegue: vLLM con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":3}'` para NVFP4; llama.cpp con `--spec-type draft-mtp` para GGUF. No se mencionan Ollama ni TGI.
- Throughput: el autor reporta 41 s para IQ4_XS y 43 s para NVFP4 en la misma máquina con KV cache en bf16, sobre seis prompts con razonamiento y texto incluidos. No se publican tokens por segundo.

## Comparativa con modelos similares

No hay comparativas publicadas con modelos de propósito general en la información disponible. La comparación más cercana es interna, entre las propias cuantizaciones del modelo:

| Versión | Pesos | Calidad JEV | Velocidad | Hardware |
|---|---|---|---|---|
| rewrite3-27B FP8 | 35,9 GB | 0,0966 | 71 s | 48 GB+ |
| rewrite3-27B IQ4_XS | 14,4 GB | 0,0982 | 41 s | 16 GB |
| rewrite3-27B NVFP4 | 19,7 GB | 0,1016 (v2) | 43 s | Blackwell |

Frente a un modelo general como Qwen3.8-27B sin ajuste, la diferencia esperable está en la adherencia a la restricción de no copiar y en la eliminación de fórmulas repetitivas, pero no se aportan métricas de esa comparación.

## Limitaciones y advertencias

- El modelo solo declara chino; su uso en castellano u otros idiomas no está validado.
- Está especializado en reescritura de ficción web; su rendimiento en otros dominios (técnico, jurídico, código) es previsiblemente pobre.
- Riesgo de alucinación: al "añadir material" puede introducir detalles no presentes en el original; el autor reconoce que a veces alarga el texto y recomienda fijar la longitud en el prompt.
- La evaluación se basa en un clasificador propio (jevnovel3) entrenado por el mismo autor; no es una métrica independiente ni comparable con benchmarks estándar.
- El repositorio NVFP4 tiene 159 descargas y 0 likes, con actualización reciente (21-11-2026); es un artefacto joven y con un bug corregido hace pocos días.
- Requiere hardware Blackwell para la variante NVFP4; en GPUs anteriores hay que usar FP8 o GGUF.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene sus propias condiciones que conviene revisar.
- El autor publica bajo dos cuentas (beileng y aikexue170); verificar que el repo que se descarga coincide con la versión esperada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Repo del autor en Hugging Face (variantes): https://huggingface.co/aikexue170/rewrite3-27b-bf16, https://huggingface.co/aikexue170/rewrite3-27b-fp8, https://huggingface.co/aikexue170/rewrite3-27b-iq4xs, https://huggingface.co/aikexue170/rewrite3-27b-q4km, https://huggingface.co/aikexue170/rewrite3-27b-q3km, https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
