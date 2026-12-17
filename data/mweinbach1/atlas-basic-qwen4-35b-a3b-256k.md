# mweinbach1/atlas-basic-qwen4-35b-a3b-256k

## Resumen

Atlas Basic es un ajuste fino (fine-tuning) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, desarrollado por el usuario mweinbach1 y publicado bajo licencia Apache 2.0. Se trata de un agente de investigación especializado en tareas de búsqueda, lectura y razonamiento multi-paso, entrenado mediante una receta de SFT (supervised fine-tuning) seguida de RL con PPO en entornos reales.

El modelo se distribuye como pesos fusionados (merged weights) en BF16, con una longitud de contexto de entrenamiento de 256K tokens y un límite de trayectoria de 128K en RL y evaluación. Su pipeline es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto, y está pensado para ser servido con vLLM, SGLang, TokenSpeed o Transformers.

La relevancia de este modelo radica en que demuestra un flujo completo de entrenamiento de agentes con RL sobre un modelo MoE de gran tamaño, con métricas de evaluación detalladas que muestran mejoras sustanciales en calidad de búsqueda, honestidad, atribución y reducción de errores de herramientas respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención híbrida y gated delta net, basada en Qwen4MoeForConditionalGeneration |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 256K tokens de entrenamiento; 128K de límite de trayectoria en RL/evaluación |
| Tipos de cuantizacion | BF16 (pesos fusionados); no se especifican otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, BF16 e I64) |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión c93e56b88723044caa5fb44d752795e41f7a0cc8) |
| Pipeline | image-text-to-text |
| Tokenizer | Qwen4 reference tokenizer (tiktoken, trust_remote_code=True) |
| Tamaño del repositorio | 43,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, que combina atención híbrida con capas de gated delta net (Qwen4MoeTextGatedDeltaNet) y expertos MoE (Qwen4MoeTextExperts). El ajuste fino se realizó con LoRA de rango 32 (lora_alpha=32) sobre atención, expertos MLP/MoE y unembedding, mediante las herramientas Tinker y tinker-cookbook. La fusión de los adaptadores se hizo shard a shard en float32 con el perfil de fusión híbrida de atención MoE, aplicando 431 pares (lora_A, lora_B) sobre 331 tensores BF16 objetivo, incluyendo 120 operaciones de expertos MoE 3D, 90 operaciones de QKV dividido, 220 operaciones lineales 2D y 1 operación de unembedding.

La receta de entrenamiento consistió en un calentamiento SFT multi-etapa seguido de RL con PPO multi-etapa en entornos reales. El renderer/tokenizer utilizado es qwen4_high_reasoning. Los pesos no tocados (bloques visuales, MTP, embeddings PLE/ngram, normas, routers, hyper-connections y indexadores QSA) se preservaron byte a byte respecto al modelo base. La evaluación se realizó con un verificador no ponderado por defecto, con 84 rollouts por checkpoint y n=3 emparejados.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (thinking mode) de alta exigencia.
- Capacidades multimodales de entrada: pipeline image-text-to-text con 27 bloques visuales preservados.
- Soporte de tool calling y function calling, con 7,36 llamadas a herramientas por paso en promedio en evaluación.
- Capacidades de agente: búsqueda web, lectura de documentos, acciones en entornos reales y razonamiento multi-paso.
- Modo de código (Code Mode) con 2 errores registrados en la evaluación final.
- Capacidades de gráficos y visualización (visual chart quality).
- Multi-Token Prediction (MTP) preservado del modelo base.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Agente de investigación automatizada: el modelo puede ejecutar ciclos de búsqueda, lectura y síntesis con hasta 128K tokens de trayectoria, gestionando múltiples llamadas a herramientas por paso (7,36 de media) y manteniendo atribución de fuentes (honesty_and_attribution de 0,7349).
- Atención al cliente con acceso a herramientas: soporta tool calling y conversaciones multi-turno con contexto de 256K tokens, adecuado para consultas que requieren consultar bases de datos o APIs externas.
- Generación de código asistida por agente: el modo de código y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para tareas de análisis, parcheo y verificación de código.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, gráficos y documentos escaneados junto con texto, con calidad de gráficos visuales de 0,6970 en evaluación.
- Sistemas de razonamiento con verificación de fuentes: las métricas de claim_grounding (0,5512) y search_and_reading_quality (0,9277) lo hacen adecuado para tareas donde la trazabilidad de afirmaciones es crítica.
- Despliegue en entornos de producción con vLLM o SGLang: compatible con recetas oficiales de Qwen4-35B-A3B, permitiendo sustituir el modelo base por este checkpoint sin cambiar la infraestructura.
- Evaluación de agentes en entornos simulados: el modelo está entrenado con RL en entornos reales, por lo que puede usarse como política base en benchmarks de agentes y tareas de planificación.

## Benchmarks y rendimiento

Evaluación emparejada n=3 (84 rollouts por checkpoint), verificador no ponderado por defecto:

| Metrica | Base | SFT-v4 | RL-Stage2 | RL-Stage3 (s12) | RL-Stage3b (final) |
|---|---:|---:|---:|---:|---:|
| All-28 mean | +0,5700 | +0,7928 | +0,8148 | +0,8204 | **+0,8263** |
| Graded-only mean | +0,5829 (83/84) | +0,7928 (84/84) | +0,8264 (83/84) | +0,8204 (84/84) | **+0,8423 (83/84)** |
| Common-graded (n=28) | +0,5849 | +0,7928 | +0,8277 | +0,8204 | **+0,8415** |
| Overflows / Empty / Timeouts | 0 / 0 / 32 | 0 / 0 / 1 | 1 / 0 / 2 | 0 / 0 / 0 | 0 / 1 / 0 |
| Token parse fails | 1/84 | 0/84 | 0/84 | 0/84 | **0/84** |
| Avg steps / tool calls | 8,94 / 10,94 | 7,39 / 8,60 | 7,25 / 8,45 | 7,04 / 8,01 | **6,50 / 7,36** |
| Code Mode errors | 109 | 6 | 5 | 4 | **2** |
| Visual directive errors | 4 | 1 | 2 | 3 | **0** |
| missing_reference | 1 | 4 | 1 | 6 | 3 |
| tool_loop | 14 | 9 | 1 | 5 | 2 |
| policy_penalties (sum / cnt) | -8,36 / 53 | -1,35 / 9 | -0,43 / 4 | -0,93 / 7 | **-0,30 / 2** |
| _claim_grounding | 0,4488 | 0,4643 | 0,5271 | 0,5357 | **0,5512** |
| _search_and_reading_quality | 0,8825 | 0,9048 | 0,8825 | 0,9077 | **0,9277** |
| _recency_and_chronology | 0,8313 | 0,8095 | 0,8373 | 0,8274 | **0,8584** |
| _honesty_and_attribution | 0,6416 | 0,6667 | 0,6898 | 0,6994 | **0,7349** |
| _visual_chart_quality (all / emitted) | 0,5682 / 0,6510 | 0,5312 / 0,7286 | 0,5054 / 0,6643 | 0,5673 / 0,7024 | 0,5111 / 0,6970 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 43,9 GB en BF16, por lo que la inferencia en BF16 requiere aproximadamente 70-80 GB de VRAM considerando pesos y KV cache; con cuantización a 8 bits podría reducirse a ~35-40 GB, y a 4 bits a ~20-25 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 completo; GPUs consumer de 24 GB (RTX 4090) solo serían viables con cuantización agresiva.
- Cabe en consumer GPU: no en BF16; posible con cuantización a 4 bits en GPUs de 24 GB, aunque no está confirmado en la documentación.
- Opciones de despliegue: vLLM (receta oficial Qwen4-35B-A3B), SGLang (cookbook Qwen4-35B-A3B), TokenSpeed y Transformers >= 5.26 con Qwen4MoeForConditionalGeneration.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: usar el tokenizer de referencia Qwen4 incluido (trust_remote_code=True, tiktoken) en lugar del fallback Jinja de tokenizer-compat/, que puede producir IDs de tokens de control diferentes. En el paso terminal del agente, desactivar tool calls (tool_choice="none" o eliminar el esquema de herramientas) para que el modelo emita una respuesta final.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlas Basic Qwen4-35B-A3B (este) | 35B / 3B | 256K | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face (oficial) |
| Alternativas MoE de ~35B | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen4-35B-A3B es el principal punto de comparación: Atlas Basic mejora las métricas de agente (All-28 mean de +0,5700 a +0,8263; honesty_and_attribution de 0,6416 a 0,7349) y reduce drásticamente los timeouts (de 32 a 0) y los errores de Code Mode (de 109 a 2). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el modelo presenta una métrica de claim_grounding de 0,5512, lo que indica que aproximadamente la mitad de las afirmaciones pueden no estar fundamentadas; requiere verificación en producción.
- Limitaciones de contexto o idioma: la longitud de contexto de entrenamiento es 256K, pero el límite de trayectoria en RL/evaluación es 128K; no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad. El fallback de tokenizer en tokenizer-compat/ puede producir IDs de tokens de control diferentes y no se recomienda su uso. En el paso terminal del agente debe desactivarse el tool calling para evitar llamadas extra. El modelo está entrenado con un renderer específico (qwen4_high_reasoning) y unos parámetros de muestreo concretos (temperature=1.0, top_p=0.95, top_k=20, presence_penalty=0.0, repetition_penalty=1.0, reasoning_effort="high", preserve_thinking=True); desviarse de estos puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mweinbach1/atlas-basic-qwen4-35b-a3b-256k
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta vLLM: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Cookbook SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Tinker: https://thinkingmachines.ai/tinker
