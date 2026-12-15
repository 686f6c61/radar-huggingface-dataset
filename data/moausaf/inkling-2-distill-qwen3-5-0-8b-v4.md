# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v4 es un ajuste fino experimental del modelo base Qwen/Qwen3.5-0.8B, desarrollado por MoAusaf, orientado a tool calling, function calling y busqueda multi-salto (multi-hop search). El modelo se entrena en dos etapas: SFT con LoRA enmascarada y RL con GRPO on-policy, y los pesos se fusionan mediante WiSE-FT en proporcion 50/50 (0.5 * W_base + 0.5 * W_ft). La arquitectura subyacente es la de Qwen3.5, un transformer hibrido que incorpora proyecciones de compuerta Gated DeltaNet recurrentes, con aproximadamente 0.8B de parametros.

Su relevancia radica en que demuestra que un modelo de menos de mil millones de parametros, cuantizado a Q4_K_M en 522 MB de GGUF, puede igualar o superar en tareas de function calling a modelos base de 2B. El modelo se distribuye bajo licencia Apache-2.0 y esta pensado para despliegue en edge AI, con soporte nativo de etiquetas tools y modo de razonamiento think. La model card declara resultados en seis benchmarks (Bamboogle, Google FRAMES, BFCL v3, IFEval y GSM8K) sobre un harness iso-condiciones con N=1,514 items por ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con Gated DeltaNet recurrente |
| Parametros totales | aproximadamente 0.8B (heredados del base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (522 MB); safetensors en el repo (1.8 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer hibrido que combina atencion clasica con capas recurrentes Gated DeltaNet. Durante el ajuste fino se congelan las proyecciones de compuerta de Gated DeltaNet, de modo que solo se adaptan los modulos LoRA. El entrenamiento consta de dos fases: una SFT enmascarada por delta de segmento con r=16, 1.2 epocas y lr=4e-5, seguida de GRPO on-policy con r=8, 24 actualizaciones activas y lr=6e-6. Los pesos finales se fusionan con WiSE-FT a alpha=0.5 para conservar la capacidad de seguimiento de instrucciones del base junto con las ganancias en herramientas; el repositorio incluye tambien el artefacto LoRA completo (alpha=1.0).

Los datos de entrenamiento combinan 850 trayectorias SFT y 266 escenarios GRPO con etiquetas tools nativas. Las fuentes incluyen MuSiQue (CC-BY-4.0) para trayectorias multi-salto con web_search y calc, APIGen (CC-BY-4.0) y OASST2 (Apache-2.0) para function calling contrastivo y abstencion ante irrelevancia, Tulu-3 (ODC-BY) para replay de formato verificado, GSM8K train-split (MIT) para aritmetica, y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y logs de evaluacion se publica como Inkling-2-Edge-Orchestrator-MultiTurn-v2 con 0 solapamientos 13-gram y 8-gram en evaluacion held-out.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento think opcional.
- Function calling y tool calling con etiquetas tools nativas, incluyendo abstencion ante llamadas irrelevantes.
- Razonamiento multi-salto con herramientas atomicas web_search y calc.
- Aritmetica asistida por herramienta calc, evaluada en GSM8K.
- Seguimiento estricto de instrucciones de formato (evaluado en IFEval).
- Capacidad de orquestacion multi-turno en escenarios de agente.
- No se declara soporte de vision pese a la etiqueta image-text-to-text en los metadatos; la model card solo describe text-generation.
- No se declara soporte multilingue mas alla del ingles.

## Casos de uso

- Agente de busqueda multi-salto en edge: el modelo puede encadenar llamadas a web_search y calc para responder preguntas que requieren sintetizar informacion de varias fuentes, con 19.20% SubEM en Bamboogle, adecuado para asistentes locales con presupuesto de computo reducido.
- Function calling en produccion con modelos pequenos: con 56.98% AST accuracy en BFCL v3 Live Simple y 63.33% de abstencion en BFCL Irrelevance, puede integrarse en pipelines donde el coste por inferencia debe ser minimo y las llamadas a herramientas son simples.
- Asistente de calculo y resolucion aritmetica: el modo con herramienta calc alcanza 47.50% exact match en GSM8K, util para calculadoras conversacionales o agentes financieros basicos en dispositivos.
- Despliegue en dispositivos edge con 522 MB: al caber en GGUF Q4_K_M en menos de 1 GB, es apto para Raspberry Pi, moviles o GPUs integradas donde no cabe un modelo de 2B o superior.
- Orquestador de herramientas con control de alucinacion: la capacidad de abstencion (63.33% en BFCL Irrelevance) permite rechazar llamadas a funciones inexistentes o fuera de dominio, reduciendo errores en integraciones con APIs.
- Prototipado rapido de agentes multi-turno: el dataset de trayectorias publicado y el harness C11 con llama-server facilitan reproducir y extender experimentos de orquestacion en entornos de investigacion.
- Clasificacion y enrutado de intenciones con formato estricto: el 40.48% en IFEval prompt-level strict lo hace util para tareas donde la salida debe seguir un esquema fijo, aunque con margen de mejora.

## Benchmarks y rendimiento

Resultados declarados por el autor en GGUF Q4_K_M con temperature=0.0 bajo harness C11 BearSSL mgpu-daemon + llama-server con etiquetas tools nativas. N=1,514 items por ejecucion.

| Benchmark | 0.8B Base No-Think | 0.8B-v3 | 0.8B-v4 (think) |
|---|---|---|---|
| Bamboogle SubEM (N=125) | 12.80% | 10.40% | 19.20% |
| Bamboogle Token F1 (N=125) | 5.31% | 8.60% | 12.50% |
| Google FRAMES SubEM (N=150) | 9.33% | 6.00% | 9.33% |
| BFCL v3 Live Simple AST (N=258) | 32.56% | 50.00% | 56.98% |
| BFCL v3 Irrelevance Abstention (N=240) | 94.17% | 63.75% | 63.33% |
| IFEval Prompt Strict (N=541) | 53.05% | 16.82% | 40.48% |
| GSM8K Exact Match (N=200) | 36.50% | 23.50% | 47.50% |
| Media no ponderada 6 benchmarks | 39.73% | 28.41% | 39.47% |
| Tiempo de pared GPU suite (1,514 items) | 119.8s | 650.0s | 782.8s |

El modelo 0.8B-v4 supera al base No-Think en 4 de 6 benchmarks: BFCL Live Simple +24.42 puntos, GSM8K +11.00 puntos, Bamboogle +6.40 puntos y FRAMES iguala en 9.33%. La media macro sube +11.06 puntos respecto a v3. Como contrapartida, el tiempo de pared GPU pasa de 119.8s a 782.8s, un coste de 6.5x por el modo think. La model card tambien reporta resultados para la variante 2B-v4 (1.26 GB) con media macro de 50.38% en modo No-Think.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5-0.8 GB en Q4_K_M (522 MB de pesos mas overhead de contexto y KV cache); en safetensors fp16 el repo ocupa 1.8 GB, por lo que se requiere alrededor de 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien cabe en GPUs integradas y aceleradores edge.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: llama.cpp y llama-server (usados en el harness del autor), Ollama mediante GGUF, vLLM y TGI con safetensors, transformers en Python; el autor publica un runtime C11 propio en el repositorio exp-edge-gpu-compute.
- Latencia y throughput: el harness del autor procesa 1,514 items en 782.8s con modo think (aproximadamente 0.52s por item) y el base No-Think en 119.8s (aproximadamente 0.08s por item); no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL Live Simple | GSM8K | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v4 | ~0.8B | no disponible | 56.98% | 47.50% | Apache-2.0 |
| Inkling-2-Distill-Qwen3.5-2B-v4 | ~2B | no disponible | 67.44% | 66.00% | Apache-2.0 |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | no disponible | 32.56% | 36.50% | Apache-2.0 |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | 57.36% | 66.00% | Apache-2.0 |

La comparativa se limita a variantes de la misma familia Qwen3.5 y a la version 2B del propio Inkling-2, porque la informacion proporcionada no incluye resultados de modelos de terceros. Frente al base 0.8B, la v4 gana 24.42 puntos en BFCL Live Simple y 11.00 en GSM8K, igualando al base 2B en function calling con un cuarto de los parametros. Frente a la variante 2B-v4, la 0.8B-v4 pierde 10.46 puntos en BFCL Live Simple y 18.50 en GSM8K, pero reduce el tamano de 1.26 GB a 522 MB en Q4_K_M.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al derivar de Qwen3.5-0.8B hereda los posibles sesgos del base.
- Riesgo de alucinacion en tareas de conocimiento abierto: 9.33% en Google FRAMES y 19.20% en Bamboogle SubEM indican que el modelo falla en la mayoria de preguntas multi-salto.
- La abstencion en BFCL Irrelevance cae de 94.17% (base) a 63.33% (v4), lo que implica un aumento de llamadas erroneas a herramientas inexistentes o fuera de dominio.
- El modo think multiplica por 6.5 el tiempo de pared GPU (782.8s frente a 119.8s en 1,514 items), lo que puede ser prohibitivo en produccion de baja latencia.
- IFEval prompt-level strict baja de 53.05% en el base a 40.48% en v4: el ajuste especializa el modelo a herramientas a costa de seguimiento general de instrucciones.
- Longitud de contexto no documentada en la informacion proporcionada; no debe asumirse una ventana concreta.
- Los benchmarks son declarados por el autor (verified=false) y evaluados con un harness propio; no hay verificacion independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se presenta como experimental y sin garantias de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4
- Pesos GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
