# IteraCompute/IteraCoder-2B-v4

## Resumen

IteraCoder-2B-v4 es un ajuste fino de Qwen/Qwen3.5-2B publicado por IteraCompute, orientado a generación de código, razonamiento y uso de herramientas. Se construye en dos etapas: primero un ajuste sobre IteraCoder-2B-v3 mediante SFT y ORPO, y después una ronda de refuerzo con KL-GRPO-RLVR sobre un dataset verifiable de tipo SWE, denominado `hard_swe_distill_rlvr`. El resultado es un modelo multimodal (pipeline image-text-to-text) de 2.274.069.824 parámetros con el codificador visual y la cabeza de decodificación especulativa (MTP) preservados bit a bit respecto a la versión v3.

Su relevancia práctica radica en que mejora de forma medible a la base en tareas de programación y de function calling manteniendo un tamaño lo bastante pequeño para ejecutarse en GPU de consumo. En EvalPlus HumanEval+ pasa del 42,70 % al 56,70 % (+14,00 pp) con la misma política de decodificación codiciosa, y en BFCL v3 sube del 83,39 % al 84,60 %. Además reduce de forma notable la longitud de las etiquetas think generadas (de 2128,5 a 1164,3 tokens en HumanEval+, un -45,3 %) y aumenta la tasa de cierre correcto de dichas etiquetas del 57,9 % al 82,3 %.

La licencia Apache-2.0 y el linaje desde Qwen3.5-2B lo hacen utilizable en entornos comerciales, con la salvedad de que se publica como lanzamiento *official-gated* y de que los datos de benchmarks se limitan a dos suites (HumanEval+ y BFCL v3 en sus divisiones single-turn).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (image-text-to-text), con codificador visual y cabeza MTP de decodificación especulativa |
| Parametros totales | 2.274.069.824 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona `vllm_half` en la evaluación; el ecosistema del autor publica cuantizadores NVFP4/MXFP4/FP8, sin especificar para esta versión) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 4,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-2B, un transformer multimodal que procesa texto e imagen y que incluye una cabeza MTP (`mtp.*`) para decodificación especulativa. El linaje completo es Qwen/Qwen3.5-2B → IteraCompute/IteraCoder-2B-v3 → IteraCompute/IteraCoder-2B-v4, con relación `finetune`. En la v4 se copian de forma bit-exacta todos los tensores del codificador visual (`model.visual.*`) y de la cabeza MTP (`mtp.*`) procedentes de la v3, de modo que el ajuste se concentra en el módulo de lenguaje y las capacidades de código y tool-use.

La receta de entrenamiento es una pipeline de tres estadios anunciada por el autor: SFT, ORPO y KL-GRPO-RLVR con recompensas verificables (RLVR). La ronda de refuerzo de la v4 corresponde a la ronda 1 sobre el dataset `ds_v5_2b_36`, con separación entre evaluación y entrenamiento (`eval-disjoint verifiable KL-GRPO-RLVR`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de prefiltrado.

## Capacidades

- Generación de código y razonamiento programático, con mejoras verificadas en EvalPlus HumanEval (59,10 % en HumanEval Base y 56,70 % en HumanEval+).
- Function calling / tool calling: evaluado en BFCL v3 con un 84,60 % de AST de precisión global, incluyendo llamadas simples, múltiples, paralelas e irrelevantes.
- Modo de razonamiento controlado por etiquetas think, con longitud de pensamiento reducida respecto a la base (-45,3 % de media en HumanEval+) y mayor tasa de cierre correcto (82,3 % frente a 57,9 %).
- Capacidades multimodales de entrada, conservadas bit a bit del codificador visual de la v2/v3: el pipeline declarado es image-text-to-text.
- Decodificación especulativa mediante cabeza MTP (`mtp.*`).
- Soporte conversacional multi-turno en el formato estándar de transformers y compatibilidad con endpoints.
- Capacidades multilingües limitadas a inglés (`en`) y chino (`zh`).

## Casos de uso

- Generación de código en pipelines de CI/CD: el modelo puede integrarse vía vLLM y servirse con una API compatible con OpenAI para autocompletar o generar parches en revisiones de código, gracias a su soporte de tool calling y a su ventana de inferencia en `transformers`.
- Asistencia de programación en entorno local: con 2,27 B de parámetros puede ejecutarse cuantizado en GPUs de consumo, lo que permite un copiloto de código sin tráfico a servicios externos, útil para equipos con requisitos de confidencialidad.
- Agentes de uso de herramientas con contexto acotado: la mejora en BFCL v3 (especialmente en la división de irrelevancia, +7,5 pp hasta 86,2 %) lo hace adecuado para agentes que deben decidir cuándo NO invocar una herramienta, reduciendo llamadas espurias.
- Razonamiento en varios pasos con presupuesto de tokens ajustado: la reducción del 45,3 % en tokens de pensamiento y el mayor cierre de las etiquetas think permiten acotar la latencia y el coste en tareas de razonamiento programático.
- Evaluación y extracción de información de documentos con imágenes: al conservar intacto el codificador visual, puede reutilizarse en tareas image-text-to-text como transcripción asistida o respuesta a preguntas sobre capturas de interfaz.
- Prototipado y benchmark interno de ajustes: el modelo sirve como referencia base de comparación para equipos que realizan sus propios ajustes, porque el autor publica el script de evaluación reproducible (`eval_official_benchmarks.py` y `evalplus.evaluate`).
- Educación y soporte técnico en inglés y chino: generación de explicaciones de código y resolución de preguntas concretas con modo de razonamiento activado por defecto.

## Benchmarks y rendimiento

Evaluaciones bajo decodificación codiciosa determinista (`do_sample=False`, `max_new_tokens=4096`, `enable_thinking=True`, `vllm_half` en Tesla T4).

| Benchmark | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v4 | Delta | Etiquetas think (media) | Cierre de think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 42,70 % | 56,70 % | +14,00 pp | 2128,5 → 1164,3 tokens (-45,3 %) | 57,9 % → 82,3 % |
| EvalPlus HumanEval (Base 164) | 164 | 43,90 % | 59,10 % | +15,20 pp | no disponible | no disponible |
| BFCL v3 (Tool-Use AST) | 1240 | 83,39 % | 84,60 % | +1,21 pp | 167,0 → 93,1 tokens (-44,3 %) | 99,7 % → 99,8 % |

Desglose por división de BFCL v3:

| División | Base | v4 | Delta |
|---|---|---|---|
| simple | 86,8 % | 86,2 % | -0,5 pp |
| multiple | 90,5 % | 90,5 % | +0,0 pp |
| parallel | 80,5 % | 81,0 % | +0,5 pp |
| parallel_multiple | 78,0 % | 77,0 % | -1,0 pp |
| irrelevance | 78,8 % | 86,2 % | +7,5 pp |

No se han publicado resultados de las divisiones multi-turno de BFCL ni de LiveCodeBench en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión 16 bits el peso ocupa aproximadamente 4,5 GB (2,27 B × 2 bytes), por lo que se necesitan del orden de 5-6 GB de VRAM incluyendo caché KV y activaciones para secuencias cortas; con cuantización de 8 bits bajaría a unos 2,5 GB y con 4 bits a unos 1,5 GB, aunque el autor no publica las cuantizaciones GGUF de esta versión.
- GPUs recomendadas para evaluación y servicio: la evaluación oficial se realizó en Tesla T4, que es el mínimo de referencia. Cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100, H100) es adecuada.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en 16 bits, y en GPUs de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), vLLM (usada en la evaluación, incluye soporte de la cabeza MTP), y cualquier runtime compatible con pesos safetensors; no se ha confirmado soporte específico de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. Los benchmarks están medidos con `max_new_tokens=4096` sobre Tesla T4 en modo `vllm_half`, sin datos de tokens por segundo publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ | BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCoder-2B-v4 | 2,27 B | no disponible | 56,70 % | 84,60 % | Apache-2.0 | HF (lanzamiento official-gated) |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | 42,70 % | 83,39 % | Apache-2.0 | HF |
| IteraCoder-2B-v3 (versión previa) | ~2 B | no disponible | no disponible | no disponible | no disponible | HF |
| IteraCoder-27B-v4 (misma familia) | 27 B | no disponible | no disponible | no disponible | no disponible | HF |

La comparación con otros modelos abiertos de tamaño similar queda supeditada a la falta de datos de benchmark en la información disponible; los dos términos con cifras directas son el modelo base y la versión v4.

## Limitaciones y advertencias

- Solo se reportan métricas de dos suites públicas (EvalPlus HumanEval y BFCL v3 single-turn). Las divisiones multi-turno y LiveCodeBench están pendientes de ejecución, por lo que el rendimiento en agentes multi-paso y en problemas de programación competitiva es desconocido.
- El modo de razonamiento viene activado por defecto (`enable_thinking=True`); la base cerraba solo el 57,9 % de las etiquetas think en HumanEval+, indicando que puede haber salidas truncadas si el presupuesto de tokens no es suficiente.
- El modelo solo declara soporte para inglés y chino; no hay datos de rendimiento en castellano.
- El modelo es un fine-tune sobre Qwen3.5-2B, por lo que hereda los sesgos y patrones de alucinación de la base. No se han publicado evaluaciones de seguridad ni de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero la publication se describe como release oficial restringida (*official-gated*), lo que conviene verificar en la página del modelo antes de su adopción.
- No se ha especificado la longitud de contexto soportada, lo que limita el dimensionamiento de sistemas que dependan de ventanas largas.
- Los cuantizadores del ecosistema (NVFP4, MXFP4, FP8) no se declaran como disponibles para esta versión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Versión previa: https://huggingface.co/IteraCompute/IteraCoder-2B-v3
- Familia IteraCoder-27B-v4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Plataforma de la empresa: https://iteracompute.com/ y catálogo en https://iteracompute.com/models/
- Documentación de API: https://iteracompute.com/docs.html
- Repositorio de la pipeline y del evaluador: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Cuantizador: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Skills y MCP: https://github.com/IteraCompute/agent-skills-mcp
