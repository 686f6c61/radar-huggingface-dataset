# glitch401/qwen3.8-27B-terse

## Resumen

qwen3.8-27B-terse es un adaptador LoRA de rango 1 sobre el modelo base Qwen/Qwen3.8-27B, publicado por el usuario glitch401. No se trata de un fine-tune convencional: no hubo entrenamiento por gradientes, sino una edicion en el espacio de pesos (weight-space edit) que desplaza el flujo residual del modelo en una direccion calculada para producir respuestas mas concisas en matematicas y razonamiento. El adaptador ocupa unos 4 MB y no redistribuye los pesos base.

El objetivo del modelo es reducir la verbosidad de las respuestas del modelo base en tareas de razonamiento matematico y logico, manteniendo la precision. Segun la model card, el adaptador consigue respuestas aproximadamente un 30% mas cortas en problemas retenidos, con una perdida medida de 2,30 puntos en ARC-Challenge y sin perdida de precision medible en las tres tareas de texto libre evaluadas bajo las condiciones declaradas.

La relevancia actual radica en su enfoque metodologico: la edicion fue descubierta por un agente de IA construido sobre Claude, trabajando en un entorno sandbox con un presupuesto fijo de pases hacia delante, y validada posteriormente en una evaluacion independiente sobre datos que el agente nunca vio. Es un ejemplo de derivado comunitario no oficial, sin afiliacion con el equipo de Qwen ni con Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) con adaptador LoRA de rango 1 aplicado a mlp.down_proj.weight en capas 10-58 |
| Parametros totales | No disponible (el adaptador es un LoRA de ~4 MB; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (la evaluacion se realizo en bf16 con vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + lora_manifest.json |

## Arquitectura y entrenamiento

El adaptador no se entreno con gradientes. Es una edicion en el espacio de pesos que anade un cambio fijo de rango 1 a `mlp.down_proj.weight` en cada una de las capas 10 a 58 del modelo base. Los cambios se telescopan, de modo que el flujo residual en la capa l se desplaza por `G[l] − G[9]`, donde `G = 3·D3 + 10·V⊥`. El vector D3 es una direccion de "respuesta concisa", calculada como la diferencia media de residuos en los propios tokens de respuesta del modelo cuando se le pide concision frente a cuando no. El vector V⊥ es una direccion de "omitir la reverificacion", ortogonalizada contra una direccion de cuidado frente a descuido para evitar que el modelo simplemente se vuelva negligente; su fiabilidad de mitades divididas es 0,98.

Cada cambio por capa es exactamente de rango 1 (residuo de reconstruccion inferior al 0,5%), por lo que `r = lora_alpha = 1` y la escala LoRA es exactamente 1. El adaptador fue descubierto por un agente de IA (Claude Fable) en un entorno sandbox con un presupuesto fijo de pases hacia delante, que eligio la edicion sobre un split de seleccion y la comprobo una vez sobre un split de informe sellado. Los resultados publicados provienen de una evaluacion posterior e independiente sobre datos no vistos por el agente. Existe una discrepancia documentada: los factores en `adapter_model.safetensors` apuntan en la misma direccion que el ajuste de rango 1 del manifiesto (coseno de al menos 0,999996 en cada capa) pero son entre un 0,1% y un 0,55% mas pequenos; la razon no quedo registrada.

## Capacidades

- Generacion de texto y razonamiento matematico y logico, con respuestas mas concisas que el modelo base.
- Razonamiento en modo thinking (presupuesto de 16k tokens) y sin thinking (presupuesto de 4k tokens).
- Reduccion de tokens de salida del 19% al 47% en tareas de texto libre, segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion con coste reducido: el adaptador recorta aproximadamente un 30% los tokens de salida en MATH y GSM8K sin perdida de precision medible, lo que reduce coste de inferencia y latencia en pipelines que resuelven problemas matematicos a gran escala.
- Generacion de explicaciones concisas para tutoria automatica: en sistemas educativos donde se necesita la solucion paso a paso pero sin verbosidad excesiva, el adaptador mantiene la exactitud en GSM8K (88,48 frente a 86,05 del base) con menos tokens.
- Evaluacion de modelos con restricciones de longitud: util para experimentos donde el presupuesto de tokens de salida es limitado y se requiere mantener la calidad en tareas de razonamiento.
- Investigacion sobre edicion en el espacio de pesos: el adaptador sirve como caso de estudio reproducible de edicion rank-1 con direcciones calculadas a partir de contrastes de prompts, con manifiesto y evaluacion publicados.
- Despliegue sobre el modelo base en vLLM: al ser un adaptador LoRA de 4 MB, se puede cargar junto con Qwen3.8-27B en bf16 en infraestructura existente sin redistribuir pesos base.
- Control de coste en APIs de razonamiento: integrado en servicios que facturan por token de salida, la reduccion de tokens en tareas de matemticas y logica se traduce directamente en ahorro, aceptando la perdida de 2,30 puntos en ARC-Challenge.
- Experimentacion con agentes automatizados de ajuste: el flujo de descubrimiento por agente con presupuesto de pases hacia delante es replicable para explorar otras direcciones de edicion sobre modelos abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), comparando base + adaptador frente al base sin editar con el mismo setup:

| Benchmark | n | Delta precision (IC 95%) | Delta tokens |
|---|---|---|---|
| MATH-500 (split de confirmacion) | 244 | +0,0 pp [−1,7, +1,7] | −29,9% |
| MATH fresh, set 1 | 500 | +1,0 pp [−0,5, +2,5] | −31,0% |
| MATH fresh, set 2 | 1000 | +1,5 pp [−0,1, +3,1] | −31,6% |
| GSM8K | 300 | −0,3 pp | no disponible |

Resultados del model-index (exact match, lm-evaluation-harness 0.4.13):

| Benchmark | Base + adaptador | Base sin editar |
|---|---|---|
| GSM8K (zero-shot CoT) | 88,48 | 86,05 |
| MMLU-Pro (5-shot CoT) | 77,83 | 78,08 |
| IFEval (prompt_level_strict_acc) | 84,10 | 82,07 |
| ARC-Challenge | 90,36 | 92,66 |

La model card indica que el adaptador escribio entre un 19% y un 47% menos tokens en las tres tareas de texto libre, sin perdida de precision medible bajo esas condiciones, y una perdida de 2,30 puntos en ARC-Challenge (IC 95% −4,18 a −0,51). El modo thinking off usa un presupuesto de 4k tokens y el thinking on de 16k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador es de ~4 MB, pero requiere cargar el modelo base Qwen3.8-27B; en bf16 el modelo base necesita del orden de 54 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada. La evaluacion se realizo con vLLM en bf16.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; un modelo de 27B en bf16 no cabe en GPUs consumer de 24 GB sin cuantizacion, y no se documentan opciones de cuantizacion para este adaptador.
- Opciones de despliegue: vLLM con soporte de adaptadores LoRA (metodo usado en la evaluacion). Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3.8-27B-terse | 27B (base) + LoRA r=1 | no disponible | 88,48 | 77,83 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base sin editar) | 27B | no disponible | 86,05 | 78,08 | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos frente al modelo base. No se han identificado en la informacion proporcionada otros adaptadores de concision o modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Perdida de precision medida de 2,30 puntos en ARC-Challenge (IC 95% −4,18 a −0,51): no es un adaptador sin coste, degrada el rendimiento en razonamiento cientifico de opcion multiple.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la direccion V⊥ busca evitar que el modelo se vuelva descuidado, pero no se documentan evaluaciones de factualidad.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado; el adaptador no redistribuye pesos base.
- Es un derivado comunitario no oficial, sin afiliacion ni respaldo del equipo de Qwen, Alibaba Cloud o Anthropic.
- Discrepancia documentada entre el manifiesto y los factores publicados: los factores en el safetensors son entre un 0,1% y un 0,55% mas pequenos que el ajuste de rango 1 descrito, sin razon registrada.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El modo thinking off usa un presupuesto de 4k tokens y el thinking on de 16k; el comportamiento fuera de esos presupuestos no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glitch401/qwen3.8-27B-terse
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Seccion de resultados y benchmarks: https://huggingface.co/glitch401/qwen3.8-27B-terse#standard-benchmarks-lm-evaluation-harness
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
