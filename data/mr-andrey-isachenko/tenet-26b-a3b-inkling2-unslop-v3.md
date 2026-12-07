# mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3 es un ajuste fino (fine-tune) del modelo `thinkingmachines/Inkling-2-Mini`, desarrollado por un laboratorio de investigacion independiente de una sola persona (mr-andrey-isachenko) bajo la marca Tenet. El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 26.388.646.440 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), y se distribuye como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

El objetivo del modelo es doble: por un lado, aplicar lo que el autor denomina "surgical de-refusal" mediante el motor Lancet (una tecnica de cirugia de subespacios con preservacion de norma y doble proyeccion, distinta del abliteration ingenuo), y por otro, eliminar el "slop" (verbosidad, relleno y respuestas genericas) mediante un proceso de GRPO con compuertas ("gated unslop GRPO"). El resultado es un modelo orientado a uso agentico, tool-use y generacion de codigo, con modos de razonamiento conciso.

Es relevante ahora porque combina un tamano MoE eficiente en computo (26B totales, 3B activos) con un contexto de despliegue practico, exportacion directa a FP8 para vLLM y OpenRouter, y una escalera completa de cuantizaciones GGUF y MLX-4bit mantenidas por el propio autor. La licencia Apache 2.0 y la ausencia de `trust_remote_code` lo hacen directamente integrable en pipelines de produccion sin codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.388.646.440 (~26,4B) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 16384`) |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MLX-4bit (Strata-MLX mixta) |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `thinkingmachines/Inkling-2-Mini`: 26,4B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Incluye una torre de vision (el pipeline es `image-text-to-text`), routers MoE y capas de atencion estandar; el autor menciona "frozen routers & vision tower" en la receta MLX, lo que confirma la presencia de ambos componentes.

El entrenamiento se articula en tres fases segun la model card: (1) cirugia Lancet, que realiza "bi-projected norm-preserving subspace surgery" sobre la direccion de rechazo, preservando la ortogonalidad del subespacio en lugar de aplicar abliteration uniforme; (2) finalizacion con GRPO con compuertas para el "unslop"; y (3) exportacion a FP8 E4M3. Los datasets citados son `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`, lo que sugiere un enfasis en contraste de preferencias, evaluacion de estilo y razonamiento SQL/incidentes. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "terse-think" (etiquetas think para razonamiento conciso).
- Capacidades de vision: pipeline image-text-to-text, con torre de vision congelada en las recetas de cuantizacion.
- Tool calling y function calling, orientado a uso agentico.
- Razonamiento multi-paso para agentes.
- Generacion de codigo y razonamiento SQL (dataset Tenet-Incident-SQL-RLVR).
- Matematicas a nivel GSM8K y MATH-500 (ver benchmarks).
- Multilingue limitado a en, zh, ru.
- Salida estructurada tipo JSON preservada tras el ajuste (mencion explicita del autor).
- Compatible con vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con instrucciones estrictas (IFEval ~62% prompt-level strict) y salida JSON preservada para integracion con backends de ticketing.
- Agentes de codigo en produccion: soporte de tool calling y function calling permite integrarlo en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas de build.
- Razonamiento SQL e investigacion de incidentes: el dataset Tenet-Incident-SQL-RLVR apunta a consultas SQL correctivas y analisis de post-mortems, util para asistentes de operaciones (SRE).
- Despliegue en proveedores de inferencia: el checkpoint FP8 E4M3 sin `trust_remote_code` se carga directamente en vLLM y OpenRouter, adecuado para servir APIs de bajo coste con 3B activos.
- Ejecucion local en Apple Silicon: los pesos MLX-4bit con routers congelados permiten correr el modelo en memoria unificada de Mac y en LM Studio para prototipado offline.
- Asistente multimodal ligero: el pipeline image-text-to-text permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en entornos con presupuesto de VRAM ajustado.
- Generacion de documentacion tecnica concisa: el ajuste "unslop" reduce verbosidad, util para resumenes y changelogs donde se penaliza el relleno.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,3260 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. El autor indica que la evaluacion se realizo sobre 3.566 prompts con vLLM OpenEvals.

## Requisitos de hardware

- VRAM estimada en FP8: ~26-27 GB para pesos, mas overhead de KV cache; requiere GPU de 40 GB o superior para contexto largo.
- VRAM estimada en Q4_K_M: ~15-16 GB, apto para RTX 4090 (24 GB) con contexto moderado.
- VRAM estimada en IQ4_XS: ~13-14 GB, permite contexto mas amplio en GPUs de 24 GB.
- VRAM estimada en Q8_0: ~28 GB, requiere A100 40GB, L40S o H100.
- GPU recomendadas: A100 40/80GB, H100, L40S para FP8; RTX 4090/3090 para cuantizaciones Q4/Q5.
- Consumer GPU: si, en RTX 4090, 3090 y 4080 con cuantizaciones Q4; en Apple Silicon via MLX-4bit con memoria unificada de 32 GB o mas.
- Despliegue: vLLM (FP8 nativo), llama.cpp, Ollama, LM Studio, MLX, OpenRouter.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26,4B | ~3B | no disponible | Apache 2.0 | HF, GGUF, MLX, OpenRouter |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | ~3B | no disponible | no disponible | HF |
| Modelos MoE densos de ~30B (referencia generica) | ~30B | ~30B | variable | variable | variable |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- El ajuste de "de-refusal" (Lancet) puede reducir los mecanismos de seguridad del modelo base; evaluar el comportamiento en dominios sensibles antes de produccion.
- MATH-500 con 32,6% de acierto indica razonamiento matematico avanzado limitado; no apto para tareas de competicion o matematicas complejas.
- Cobertura idiomatica restringida a en, zh, ru; el castellano no esta declarado oficialmente.
- El autor advierte que cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet y los routers MoE; usar solo los GGUF oficiales.
- La longitud de contexto no esta documentada; el ejemplo de llama.cpp usa 16.384 tokens, lo que sugiere un limite practico inferior al de modelos de contexto largo.
- Proyecto mantenido por una sola persona: riesgo de continuidad y soporte limitado.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de conocimiento factual (MMLU-Pro 61,9%).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- MLX-4bit oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Space de auditoria FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- DOI: https://doi.org/10.5281/zenodo.24705758
