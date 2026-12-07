# codestrate/Qwen3.5-4B-Opus-Distill-QuickThink

## Resumen

Qwen3.5-4B-Opus-Distill-QuickThink es un ajuste fino del modelo base unsloth/Qwen3.5-4B, desarrollado por el usuario codestrate, que destila el estilo de razonamiento de Claude Opus en un modelo compacto de 4.500 millones de parametros. El objetivo no es aumentar la capacidad bruta del modelo base, sino reducir drasticamente la longitud de la cadena de razonamiento (thinking) manteniendo una precision comparable, lo que se traduce en un uso mucho mas eficiente del presupuesto de tokens.

El modelo se entreno en dos fases: un ajuste supervisado (SFT) como calentamiento y una etapa principal de GRPO (Group Relative Policy Optimization) con tres recompensas basadas en formato, similitud estilistica con el razonamiento de Claude y correccion de la respuesta final. El resultado es un modelo que, segun el autor, piensa aproximadamente cuatro veces menos que el base y termina sus respuestas de forma fiable dentro de un presupuesto de 3.072 tokens.

Es relevante para desarrolladores que despliegan modelos de razonamiento en entornos con latencia o coste por token restringidos: la ficha del autor es inusualmente honesta y documenta que las ganancias en benchmarks se deben sobre todo a la tasa de finalizacion del razonamiento, no a una mejora de capacidad. El modelo conserva la torre de vision del base (pipeline image-text-to-text) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, sin modificar respecto al base) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento); ventana nativa del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor menciona carga en fp16 para GPUs sin bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos bf16 fusionados, LoRA r=32 alpha=64 fusionada en el base; adaptador en `adapter/`) |

## Arquitectura y entrenamiento

El modelo mantiene intacta la arquitectura del base Qwen3.5-4B (Qwen3_5ForConditionalGeneration), incluyendo su torre de vision, que el autor no toco. Se trata de un transformer multimodal con capacidad image-text-to-text. El ajuste se aplico mediante LoRA (r=32, alpha=64) fusionada posteriormente en los pesos base en bf16, empleando Unsloth y TRL (SFTTrainer y GRPOTrainer).

El entrenamiento se realizo sobre el dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, con contexto de 4.096 tokens y ejemplos completos (sin truncar): cada muestra o cabe entera terminando en el token de fin de turno, o se descarta. La perdida se calcula solo sobre la respuesta, con mascara de etiquetas verificada por tests unitarios. La fase principal es GRPO con tres recompensas: correccion del formato de razonamiento y respuesta, proximidad al estilo de razonamiento de Claude y acierto de la respuesta final. El entrenamiento completo duro unas 10,6 horas en una sola GPU T4 de Kaggle. Una innovacion destacable es que el base ya incorpora etiquetas think en su preentrenamiento y plantilla de chat, por lo que el ajuste moldea el razonamiento existente en lugar de imponer un formato externo.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (etiquetas think integradas en la plantilla de chat).
- Razonamiento matematico (GSM8K) y resolucion de problemas de varios pasos.
- Generacion de codigo (HumanEval) con capacidad de razonamiento previo.
- Seguimiento de instrucciones (IFEval) y razonamiento de sentido comun (ARC-Challenge, BBH CoT).
- Capacidad multimodal image-text-to-text heredada del base, aunque el autor no la entreno ni la evaluo.
- Razonamiento eficiente: tiende a finalizar el thinking en un cuarto de los tokens del base.
- Soporte de tool calling / function calling: no disponible (no documentado en la informacion proporcionada).
- Capacidades de agente y multi-step reasoning: no documentado especificamente.
- Multilingue: limitado a ingles.

## Casos de uso

- Razonamiento matematico en produccion con presupuesto de tokens ajustado: el modelo resuelve problemas tipo GSM8K con una mediana de 246 tokens de thinking frente a 1006 del base, lo que reduce coste y latencia en pipelines de calculo automatizado.
- Generacion de codigo asistida: con un pass@1 de 85,4 en HumanEval y finalizacion del razonamiento en el 95% de los casos, es adecuado para autocompletado o generacion de funciones en herramientas de desarrollo.
- Clasificacion y respuesta a preguntas con razonamiento (ARC-Challenge): util en sistemas de QA que requieren justificar la respuesta, con un 100% de finalizacion dentro del presupuesto.
- Seguimiento estricto de instrucciones en agentes conversacionales: el salto en IFEval (de 22,3 a 64,3) y la alta tasa de finalizacion (96%) lo hacen apto para tareas donde el formato de salida debe respetarse.
- Despliegue en hardware de gama baja: con 4.500 millones de parametros y entrenamiento validado en una T4, encaja en entornos con una sola GPU consumer para prototipado e inferencia ligera.
- Evaluacion e investigacion sobre eficiencia de razonamiento: sirve como referencia para estudiar la relacion entre longitud de thinking y precision, dado que el autor documenta que la capacidad no mejora, solo la eficiencia.
- Procesamiento multimodal basico: al conservar la torre de vision del base, puede usarse para tareas image-text-to-text, aunque sin garantias de calidad por falta de entrenamiento especifico.

## Benchmarks y rendimiento

Resultados del autor con lm-evaluation-harness 0.4.13, thinking activado, decodificacion greedy, maximo 3.072 tokens nuevos. Una respuesta sin cierre de thinking cuenta como incorrecta.

| Tarea | n | Base Qwen3.5-4B | Este modelo |
|---|---|---|---|
| GSM8K (zero-shot) | 250 | 73,6 | 95,2 |
| HumanEval pass@1 | 164 | 67,1 | 85,4 |
| ARC-Challenge (generativo, con thinking) | 250 | 90,0 | 95,2 |
| ARC-Challenge (loglikelihood, sin thinking) | 1172 | 49,7 | 52,1 |
| IFEval (prompt-level strict) | 300 | 22,3 | 64,3 |
| BBH CoT zero-shot | 324 | 63,0 | 80,3 |

Tasa de finalizacion del razonamiento y mediana de tokens de thinking:

| Tarea | Base finaliza | Este modelo finaliza | Mediana thinking (base → este) |
|---|---|---|---|
| GSM8K | 76% | 100% | 1006 → 246 |
| HumanEval | 73% | 95% | 576 → 419 |
| ARC | 91% | 100% | 610 → 271 |
| IFEval | 24% | 96% | 1729 → 243 |
| BBH | 67% | 99% | 1253 → 295 |

Comparacion restringida a preguntas que ambos modelos finalizaron:

| Tarea | n | Base | Este modelo |
|---|---|---|---|
| GSM8K | 190 | 96,8 | 96,8 |
| ARC | 228 | 98,7 | 98,2 |
| HumanEval | 116 | 93,1 | 91,4 |
| BBH | 216 | 94,4 | 91,7 |
| IFEval | 71 | 94,4 | 80,3 |

El propio autor advierte que las ganancias se explican por la eficiencia (finalizacion dentro del presupuesto), no por mayor capacidad; en instrucciones el base es incluso mejor cuando termina.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9 GB solo para pesos (4.539 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; el repo ocupa 9,3 GB.
- VRAM en fp16: similar a bf16 (~9 GB de pesos); el autor confirma que los logits permanecen finitos en fp16.
- GPU recomendadas: T4 (validada por el autor para entrenamiento e inferencia), RTX 3090/4090, A100, H100.
- Cabe en GPU consumer: si, en tarjetas con 12-16 GB o mas en bf16/fp16; cuantizaciones de 8 o 4 bits reduciran el requisito, aunque no se publican pesos GGUF en el repo.
- Opciones de despliegue: transformers (AutoModelForImageTextToText) segun la model card; vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles de forma medida; la reduccion de tokens de thinking (mediana de 246 frente a 1006 en GSM8K) sugiere menor latencia efectiva por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Opus-Distill-QuickThink | 4.539 M | 4.096 (entrenamiento) | 95,2 | 85,4 | Apache 2.0 | Razonamiento eficiente, finaliza en el 100% (GSM8K) |
| Qwen3.5-4B (base) | 4.539 M | no disponible | 73,6 | 67,1 | Apache 2.0 | Mayor capacidad por token finalizado, thinking mas largo |
| Llama3.2-3B-Claude-Reasoning-Distill (mismo autor) | ~3.000 M | no disponible | no disponible | no disponible | no disponible | Intento previo de destilacion; el autor reporta problemas de truncado y EOS |
| Llama3.2-1B-Claude-Opus-Reasoning-Distill (mismo autor) | ~1.000 M | no disponible | no disponible | no disponible | no disponible | Version de 1B del mismo linaje |

No se dispone de datos de benchmarks de los modelos Llama del mismo autor en la informacion proporcionada.

## Limitaciones y advertencias

- No es mas capaz que el base: cuando ambos terminan el razonamiento, la precision es practicamente identica e incluso inferior en IFEval (80,3 frente a 94,4). La mejora es de eficiencia, no de capacidad.
- La comparacion restringida a preguntas finalizadas favorece ligeramente al base, ya que este solo completa las mas faciles; una comparacion justa requeriria un limite de 8k tokens para el base.
- Solo ingles: el modelo no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinacion: no evaluado ni documentado por el autor.
- Sesgos conocidos: no documentados; hereda los del base y del dataset de destilacion.
- Capacidad multimodal no entrenada: aunque el pipeline es image-text-to-text, el autor no toco la torre de vision ni la evaluo, por lo que su calidad no esta garantizada.
- Tool calling y uso como agente no documentados.
- Requiere thinking activado (enable_thinking=True) para el comportamiento esperado; el formato de entrenamiento es razonamiento seguido de respuesta.
- En GPUs sin bf16 (por ejemplo T4) debe cargarse en fp16.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de la licencia del base y del dataset, ambos Apache 2.0 segun el autor.
- Modelo con muy poca traccion (16 descargas, 0 likes) y sin validacion externa; los benchmarks son autoinformados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codestrate/Qwen3.5-4B-Opus-Distill-QuickThink
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de destilacion: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Intento previo Llama 3.2 1B: https://huggingface.co/codestrate/Llama3.2-1B-Claude-Opus-Reasoning-Distill
- Intento previo Llama 3.2 3B: https://huggingface.co/codestrate/Llama3.2-3B-Claude-Reasoning-Distill
