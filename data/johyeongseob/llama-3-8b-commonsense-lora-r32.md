# johyeongseob/Llama-3-8B-commonsense-lora-r32

## Resumen
Llama-3-8B-commonsense-lora-r32 es un adaptador LoRA (r=32) publicado por el usuario johyeongseob sobre el modelo base meta-llama/Meta-Llama-3-8B (no la variante Instruct). El adaptador se ha entrenado especificamente para razonamiento de sentido comun en formato de pregunta de opcion multiple, utilizando el conjunto de 8 tareas de commonsense_170k.json (BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA) empleado en los papers de DoRA y LLM-Adapters.

El proyecto es un estudio comparativo de tecnicas de ajuste eficiente de parametros (LoRA, QLoRA y DoRA), con codigo disponible en un repositorio de GitHub. Reproduce el resultado del paper de DoRA para LLaMA3-8B con LoRA, alcanzando un 81.2 % de precision media en los conjuntos de test completos (22.419 ejemplos), frente al 80.8 % reportado en el paper y el 38.7 % del modelo base sin ajustar bajo el mismo prompt.

Es relevante como referencia reproducible de fine-tuning PEFT sobre Llama 3, con detalles completos de hiperparametros, hardware (1x NVIDIA L40S 48 GB, 16.5 h) y evaluacion. No obstante, su utilidad practica queda acotada al formato de respuesta multiple-choice fijo, sin mejoras en chat abierto ni en generacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3 (base) |
| Parametros totales | 56.6 M entrenables en el adaptador (0.70 % del base, ~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de longitud maxima durante entrenamiento; contexto nativo del base Llama-3-8B: no indicado en la model card |
| Tipos de cuantizacion | no disponible (entrenado con base en bf16 y adaptador en fp32) |
| Idiomas soportados | en |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (adapter_model.safetensors, 227 MB en fp32); libreria peft |

## Arquitectura y entrenamiento
El adaptador aplica LoRA sobre las proyecciones q, k, v, up y down del transformer Llama-3-8B base congelado en bf16. Hiperparametros: r=32, alpha=64, dropout=0.05, 56.6 M parametros entrenables (0.70 %). Optimizacion con AdamW, lr 3e-4, weight decay 0, warmup de 100 pasos seguido de decaimiento lineal, grad clip 1.0, 3 epocas, batch 16 y max length 256 tokens, con la perdida calculada sobre prompt y respuesta (31,932 pasos). Se empleo gradient checkpointing y el adaptador se guardo en fp32 tras el ultimo paso, sin seleccion de checkpoint.

Los datos provienen de commonsense_170k.json (LLM-Adapters): 170,300 ejemplos de entrenamiento y 120 reservados para evaluar la perdida (shuffle, seed 42). La perdida de evaluacion bajo de 2.99 a 1.05. El entrenamiento se realizo en una NVIDIA L40S de 48 GB durante 16.5 h con un pico de memoria de 22.6 GB, usando transformers 5.27.1, peft 0.22.0 y torch 2.11.0. Respecto al codigo original de DoRA, las diferencias son: bf16 en lugar de fp16, ultimo adaptador en lugar del mejor checkpoint por eval-loss, y decodificacion greedy en lugar de beam search con 4 haces.

## Capacidades
- Razonamiento de sentido comun en formato de pregunta de opcion multiple con respuesta fija (por ejemplo "the correct answer is true").
- Clasificacion y seleccion de respuestas en 8 tareas: BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA.
- Generacion de texto condicionada al prompt de instruccion especifico del adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- No mejora el chat general ni las respuestas abiertas segun la propia model card.

## Casos de uso
- Evaluacion academica de tecnicas PEFT: usar el adaptador como referencia reproducible para comparar LoRA, QLoRA y DoRA bajo las mismas condiciones de entrenamiento y evaluacion.
- Investigacion en razonamiento de sentido comun: medir el impacto de un ajuste LoRA r=32 sobre Llama-3-8B en los 8 benchmarks del conjunto commonsense_170k.
- Clasificacion de preguntas binarias (BoolQ): integrar el adaptador en un pipeline que formule preguntas si/no y extraiga la respuesta "true"/"false" del texto generado.
- Seleccion de respuestas en tareas de QA de opcion multiple: aplicar el prompt fijo del adaptador para elegir entre opciones en tareas como ARC o PIQA en entornos de evaluacion controlados.
- Reproduccion de resultados de papers: validar el 81.2 % medio reportado frente al 80.8 % del paper de DoRA con decodificacion greedy y bf16.
- Base para experimentos de ajuste adicional: partir de este adaptador como punto de comparacion al entrenar variantes con otros rangos, datasets o metodos (QLoRA, DoRA) en el mismo repositorio.
- Docencia y formacion en fine-tuning: ilustrar el flujo completo de PEFT con peft y transformers, incluido el calculo de perdida sobre prompt y respuesta.

## Benchmarks y rendimiento

Precision (%), conjuntos de test completos, 22,419 ejemplos, decodificacion greedy (batch 16, hasta 32 tokens nuevos):

| Modelo | BoolQ | PIQA | SIQA | HellaSwag | WinoGrande | ARC-e | ARC-c | OBQA | Avg |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3-8B sin fine-tuning* | 52.9 | 51.1 | 36.1 | 26.1 | 15.9 | 53.8 | 43.0 | 31.0 | 38.7 |
| LoRA r=32 (DoRA paper, Table 1) | 70.8 | 85.2 | 79.9 | 91.7 | 84.3 | 84.2 | 71.2 | 79.0 | 80.8 |
| Este adaptador | 71.3 | 85.6 | 79.9 | 91.8 | 83.1 | 83.9 | 71.4 | 82.6 | 81.2 |

*El modelo base no ha aprendido el formato de respuesta con este prompt; la cifra no es un zero-shot estandar (log-likelihood).

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador ocupa 227 MB en fp32; el modelo base Llama-3-8B en bf16 requiere aproximadamente 16 GB de VRAM (no indicado en la model card, estimacion por tamano del base).
- GPU recomendadas: NVIDIA L40S 48 GB fue la utilizada para entrenamiento (pico de 22.6 GB); para inferencia son suficientes GPUs con 16 GB o mas en bf16 (A100, H100, L40S, RTX 4090).
- Cabe en consumer GPU: si, en GPUs con 16 GB o mas en bf16 (por ejemplo RTX 4090); en cuantizacion de 4 bits cabria en GPUs de 8-12 GB, aunque la model card no reporta resultados con cuantizacion.
- Opciones de despliegue: transformers + peft (metodo documentado), vLLM, TGI, llama.cpp u Ollama no estan documentados en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Avg 8 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA r=32 sobre Llama-3-8B) | 56.6 M entrenables sobre base ~8B | 256 tokens de entrenamiento | 81.2 % | llama3 | Hugging Face (requiere acceso al base gated) |
| LoRA r=32 del paper DoRA (LLaMA3-8B) | no disponible | no disponible | 80.8 % | no disponible | resultados en paper, no adaptador publicado |
| Llama-3-8B base sin fine-tuning | ~8B | no indicado | 38.7 % (mismo prompt y decodificacion) | llama3 | Hugging Face (gated) |
| QLoRA / DoRA (mismo estudio) | no disponible | no disponible | no disponible en la informacion proporcionada | llama3 | repositorio GitHub del autor |

## Limitaciones y advertencias
- El adaptador responde unicamente en el formato fijo de pregunta de opcion multiple ("the correct answer is ..."); no mejora el chat general ni las respuestas abiertas.
- Solo se ha evaluado en los 8 benchmarks indicados; no hay datos de generalizacion a otras tareas.
- Solo soporta ingles.
- Sesgos conocidos: no disponibles en la model card; hereda los del modelo base Llama-3-8B.
- Riesgo de alucinacion: no documentado especificamente; al estar orientado a opcion multiple, la generacion libre puede producir respuestas fuera de formato.
- Restricciones de licencia: uso sujeto a la Meta Llama 3 Community License; los datos de entrenamiento combinan benchmarks publicos, cada uno con su propia licencia.
- Requiere acceso al modelo base meta-llama/Meta-Llama-3-8B (gated) para usar el adaptador.
- El checkpoint guardado es el del ultimo paso, sin seleccion por eval-loss, lo que puede no ser optimo frente al mejor checkpoint.
- La evaluacion usa decodificacion greedy en lugar de beam search, por lo que las cifras no son estrictamente comparables con el paper en todos los detalles.

## Enlaces
- Hugging Face: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-lora-r32
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Codigo del proyecto: https://github.com/johyeongseob/llama3-lora-family
- Dataset LLM-Adapters: https://github.com/AGI-Edgerunners/LLM-Adapters
- Paper LoRA: arXiv:2106.09685
- Paper DoRA: arXiv:2402.09353
- Paper LLM-Adapters: arXiv:2304.01933
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license
