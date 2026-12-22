# IteraCompute/IteraCoder-2B-v2

## Resumen

IteraCoder-2B-v2 es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-2B, desarrollado por IteraCompute y publicado bajo licencia Apache 2.0. El modelo está orientado a tareas de programación, uso de herramientas (tool-use) y razonamiento agéntico, con soporte de entrada imagen-texto y un modo de razonamiento adaptativo ("adaptive thinking") que reduce drásticamente la longitud de las cadenas de pensamiento.

Con 2.274.069.824 parámetros y un repositorio de 4.6 GB en formato safetensors BF16, el modelo se distribuye también en variantes FP8 (2.96 GiB) y GGUF cuantizado (1.23 GiB en Q4_K_M), lo que permite desplegarlo en GPUs de gama de entrada o incluso en portátiles. Su relevancia actual reside en que demuestra que un modelo de 2B puede alcanzar un 47,22 % de Pass@1 en un benchmark determinista de 36 tareas, mejorando en 8,33 puntos porcentuales a su modelo base, con una latencia media de 10,86 s frente a los 25,56 s del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), fine-tune de Qwen/Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo, FP8 (E4M3, bloques 128x128), GGUF Q4_K_M / Q6_K / Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), FP8, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal con capacidad de procesamiento imagen-texto (pipeline `image-text-to-text`) y soporte de decodificación especulativa mediante MTP (multi-token prediction), con 15 tensores MTP y 297 tensores de visión que se preservan bit-exactos en BF16 y FP8 tras el merge. El post-entrenamiento se realizó en tres etapas sobre BF16 nativo: SFT con rsLoRA+ (variante de LoRA con escalado de rango), una etapa monolítica de ORPO con una precisión de preferencias del 100,0 %, y una etapa final de GRPO-RLVR en línea. El dataset utilizado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO.

La innovación técnica principal es la eliminación de bucles descontrolados de razonamiento (etiquetas think): la tasa de cierre limpio de dichas etiquetas pasa del 52,78 % en el modelo base al 94,44 % en IteraCoder-2B-v2, reduciendo la media de tokens de pensamiento de 508,9 a 142,7 (−71,96 %). Los logs de entrenamiento y el manifiesto de merge están publicados en los ficheros `training-run.json`, `merge_manifest.json` y `eval_comparison.json` del repositorio.

## Capacidades

- Generación de texto y razonamiento con modo adaptativo de pensamiento (etiquetas think) y cierre controlado.
- Generación de código Python y tareas de tipo SWE (12 tareas ejecutables en el benchmark interno).
- Razonamiento algorítmico y matemático (12 tareas de Algo/Math en el benchmark interno).
- Uso estructurado de herramientas (tool calling / function calling), con 91,67 % de acierto en las 12 tareas de tool-use del benchmark interno.
- Capacidades agénticas y de razonamiento multi-paso, orientadas a flujos de agente.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Multilingüe limitado a inglés y chino.
- Compatible con vLLM y SGLang para despliegue de alto rendimiento.

## Casos de uso

- Asistente de programación en local: el modelo puede ejecutarse en GGUF Q4_K_M (1,23 GiB) en un portátil de 8 GB o una GPU de 2-4 GB, ofreciendo generación de código y razonamiento con una latencia reducida gracias a la menor longitud de las cadenas de pensamiento.
- Agente de herramientas en producción: con un 91,67 % de acierto en tool-use estructurado, es adecuado para integrarse en pipelines que requieran llamadas a funciones y APIs de forma fiable.
- Atención al cliente con entrada multimodal: al aceptar imagen y texto, puede gestionar consultas que incluyan capturas de pantalla o documentos escaneados junto con texto en inglés o chino.
- Generación de código en CI/CD: su soporte de vLLM y SGLang permite desplegarlo como servicio de inferencia para revisiones automáticas de código o generación de tests.
- Razonamiento matemático y algorítmico asistido: la mejora de 25 puntos porcentuales en Algo/Math respecto al base lo hace útil para resolver problemas de sistemas y matemáticas de complejidad moderada.
- Despliegue en edge o dispositivos con recursos limitados: la variante GGUF Q4_K_M de 1,23 GiB permite ejecutar un agente de código en Mac o portátiles con 8 GB de RAM.
- Investigación y fine-tuning adicional: la versión BF16 nativa de 4,24 GiB en un solo shard facilita el ajuste fino personalizado y la experimentación en una GPU de 8 GB (RTX 4060 o T4).

## Benchmarks y rendimiento

Resultados del benchmark determinista interno `IteraCoder-36-Deterministic-Eval-v1` (BF16 nativo, `do_sample=False`, `max_new_tokens=768`):

| Metrica | Base Qwen3.5-2B | IteraCoder-2B-v2 | Delta |
|---|---|---|---|
| Overall Pass@1 (36 tareas) | 38,89 % | 47,22 % | +8,33 pp |
| Python / SWE ejecutable (12 tareas) | 25,00 % | 25,00 % | +0,00 pp |
| Algo / Math (12 tareas) | 0,00 % | 25,00 % | +25,00 pp |
| Tool-Use estructurado (12 tareas) | 91,67 % | 91,67 % | +0,00 pp |
| Fast-Tier Accuracy (14 tareas) | 57,14 % | 78,57 % | +21,43 pp |
| Deep-Tier Accuracy (22 tareas) | 27,27 % | 27,27 % | +0,00 pp |
| Tasa de cierre limpio de etiquetas think | 52,78 % | 94,44 % | +41,66 pp |
| Media de tokens think (Fast-Tier) | 387,5 | 80,1 | −79,32 % |
| Media de tokens think (Deep-Tier) | 586,2 | 182,5 | −68,87 % |
| Media de tokens think (36 tareas) | 508,9 | 142,7 | −71,96 % |
| Latencia media (BF16 mergeado) | 25,56 s | 10,86 s | 2,35× más rápido |

No se han publicado resultados de benchmarks estándar externos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,24 GiB en BF16 nativo; 2,96 GiB en FP8; 1,23 GiB en GGUF Q4_K_M; 1,50 GiB en Q6_K; 1,93 GiB en Q8_0.
- GPU recomendadas: 1× GPU de 8 GB (RTX 4060, T4) para BF16; GPU de 4-6 GB para FP8; GPU de 2-4 GB o portátil de 8 GB / Mac para GGUF.
- Cabe en GPU de consumo: sí, en RTX 4060 y GPUs de 8 GB o superiores en BF16; en GPUs de 4 GB o portátiles con GGUF.
- Opciones de despliegue: vLLM, SGLang y Transformers para BF16/FP8; Ollama, LM Studio y llama.cpp para GGUF.
- Latencia y throughput: latencia media de 10,86 s en BF16 mergeado (frente a 25,56 s del base) según el benchmark interno; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v2 | 2,27B | no disponible | 47,22 % Pass@1 (benchmark interno) | Apache 2.0 | HF (BF16, FP8, GGUF) |
| Qwen3.5-2B (base) | 2B | no disponible | 38,89 % Pass@1 (benchmark interno) | no disponible | HF |
| IteraCoder-2B-Adaptive (v1) | 2B | no disponible | 38,89 % Pass@1 (benchmark interno) | no disponible | HF |

No se dispone de datos de benchmarks externos ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- La longitud de contexto no está especificada en la información disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo de 2B, es esperable una fiabilidad inferior a modelos de mayor tamaño en tareas abiertas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- El benchmark publicado es interno y determinista (36 tareas), no un estándar externo, por lo que los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.
- El modelo tiene muy pocas descargas (1) y ningún like en el momento de la consulta, lo que indica una validación comunitaria mínima.
- La variante BF16 requiere al menos 8 GB de VRAM para inferencia cómoda; en GPUs menores es necesario recurrir a FP8 o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-2B-v2-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-2B-v2-GGUF
- Dataset: IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Web del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
