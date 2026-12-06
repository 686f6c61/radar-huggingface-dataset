# codestrate/Qwen3.5-4B-Quick-Thinking

## Resumen

Qwen3.5-4B-Quick-Thinking es un ajuste fino del modelo Qwen3.5-4B de Alibaba (publicado por Unsloth) realizado por el desarrollador independiente codestrate. El objetivo declarado es la destilación de trazas de razonamiento de Claude Opus en un modelo pequeno multimodal, combinando un calentamiento supervisado (SFT) sobre trazas completas con un posterior entrenamiento con GRPO y tres funciones de recompensa (formato, similitud estilistica y correccion de la respuesta final). Es la tercera iteracion de una serie de destilaciones de razonamiento del mismo autor, tras dos intentos sobre Llama 3.2.

El modelo conserva la arquitectura original `Qwen3_5ForConditionalGeneration` (transformer multimodal con torre de vision intacta) y 4.539 millones de parametros. La diferencia practica frente a la base no es una mayor capacidad por pregunta, sino una eficiencia de razonamiento notablemente superior: segun la model card, el modelo piensa aproximadamente cuatro veces menos tokens y termina el bloque de razonamiento con mucha mas frecuencia dentro de un presupuesto de generacion acotado.

Es relevante ahora porque demuestra un patron reproducible para convertir modelos pequenos con modo de razonamiento integrado en asistentes que responden rapido y de forma fiable en GPUs de gama baja (el entrenamiento se hizo en una sola Tesla T4 durante 10,6 horas), sin necesidad de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (torre de vision intacta) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, un transformer multimodal con entrada image-text-to-text y modo de razonamiento integrado en el preentrenamiento y en la plantilla de chat. El ajuste se aplico como LoRA (r=32, alpha=64) fusionado en los pesos base en bf16; la arquitectura no cambia y la torre de vision queda sin tocar. El entrenamiento uso Unsloth junto con TRL (SFTTrainer y despues GRPOTrainer) sobre una Tesla T4 de Kaggle durante 10,6 horas, con longitud maxima de secuencia de 4096 tokens.

El dataset de partida es `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k` (8.706 filas), normalizado a turnos unicos `[system?] user -> assistant (think + respuesta)`, lo que dejo 5.252 filas; tras barajar con semilla 3407 se conservaron 4.000 dentro de 4.096 tokens (dos filas se descartaron por exceso de longitud, nunca se truncaron). Se dividieron en 2.800 filas para SFT y 1.200 prompts para GRPO. La innovacion metodologica clave es doble: primero un SFT corto sobre trazas completas de Claude Opus (con mascara de perdida solo en la respuesta, verificada con tests unitarios) y despues GRPO con tres recompensas (formato `reasoning` + cierre + respuesta, similitud con el estilo de razonamiento de referencia y correccion de la respuesta). El resultado declarado es un modelo que razona mucho mas breve y termina de forma fiable, manteniendo el token de fin de turno `<|im_end|>` bien aprendido.

## Capacidades

- Generacion de texto conversacional de un solo turno en ingles, con modo de razonamiento obligatorio (etiquetas think).
- Razonamiento matematico de tipo GSM8K con extraccion de respuesta final.
- Generacion de codigo (HumanEval) con pass@1 medido.
- Razonamiento de sentido comun y tareas ARC-Challenge.
- Seguimiento de instrucciones estrictas (IFEval a nivel de prompt).
- Razonamiento encadenado zero-shot (BBH CoT).
- Capacidad multimodal heredada de la base (pipeline image-text-to-text), aunque no se documenta entrenamiento especifico sobre vision.
- No hay evidencia en la model card de soporte de tool calling, function calling, uso de agentes multi-paso, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Asistente de resolucion de problemas matematicos paso a paso: el modelo produce una traza breve (mediana de 246 tokens en GSM8K) y una respuesta final extraible tras el cierre del bloque de razonamiento, lo que simplifica el parseo en produccion.
- Generacion de codigo asistida en entornos con presupuesto de tokens ajustado: con una mediana de 419 tokens de razonamiento en HumanEval y 95% de finalizacion dentro del limite, encaja en pipelines donde la latencia importa.
- Clasificacion y respuesta a preguntas de opcion multiple con razonamiento (ARC-Challenge): util para sistemas de evaluacion automatica o tutoria que necesitan justificar la respuesta sin explotar el coste por consulta.
- Seguimiento de instrucciones en flujos de formularios o asistentes de atencion al cliente en ingles: la mejora en IFEval (64,3 frente a 22,3 de la base) indica mayor obediencia a restricciones de formato, util para generar salidas estructuradas.
- Evaluacion comparativa de metodos de destilacion de razonamiento: sirve como referencia reproducible (SFT + GRPO sobre trazas de un modelo mayor) para investigadores que estudian eficiencia de cadenas de pensamiento.
- Prototipado en hardware de gama baja: al entrenarse en una T4 y caber en GPUs consumer, permite desplegar un asistente razonador local para demos, entornos offline o experimentacion academica.
- Filtrado y resumen de conversaciones con necesidad de justificacion breve: la reduccion de tokens de pensamiento (de ~1.000 a ~250 en GSM8K) abarata el coste por inferencia en servicios de alto volumen.

## Benchmarks y rendimiento

Resultados declarados por el autor con lm-evaluation-harness 0.4.13, thinking activado, decodificacion greedy y maximo de 3.072 tokens nuevos; las respuestas sin cierre de razonamiento se puntuan como incorrectas.

| Tarea | n | Base Qwen3.5-4B | Este modelo |
|---|---|---|---|
| GSM8K (zero-shot) | 250 | 73,6 | 95,2 |
| HumanEval pass@1 | 164 | 67,1 | 85,4 |
| ARC-Challenge (generativo) | 250 | 90,0 | 95,2 |
| ARC-Challenge (loglikelihood) | 1172 | 49,7 | 52,1 |
| IFEval (strict, prompt-level) | 300 | 22,3 | 64,3 |
| BBH CoT zero-shot | 324 | 63,0 | 80,3 |

Finalizacion del razonamiento y longitud mediana de pensamiento:

| Tarea | Base finaliza | Este modelo finaliza | Tokens de pensamiento (base -> este) |
|---|---|---|---|
| GSM8K | 76% | 100% | 1006 -> 246 |
| HumanEval | 73% | 95% | 576 -> 419 |
| ARC | 91% | 100% | 610 -> 271 |
| IFEval | 24% | 96% | 1729 -> 243 |
| BBH | 67% | 99% | 1253 -> 295 |

Precision en preguntas que ambos modelos completaron:

| Tarea | n | Base | Este modelo |
|---|---|---|---|
| GSM8K | 190 | 96,8 | 96,8 |
| ARC | 228 | 98,7 | 98,2 |
| HumanEval | 116 | 93,1 | 91,4 |
| BBH | 216 | 94,4 | 91,7 |
| IFEval | 71 | 94,4 | 80,3 |

El propio autor advierte que las ganancias principales provienen de la eficiencia de razonamiento (terminar mas a menudo dentro del limite), no de mayor capacidad por pregunta; en el subconjunto comun el modelo base es igual o ligeramente superior, especialmente en IFEval.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB para secuencias de 2-4k tokens.
- En fp16 (necesario en GPUs sin bf16 nativo, como la T4) el consumo es similar al de bf16.
- GPUs recomendadas: A100, H100 o L40S para produccion; RTX 4090 y RTX 3090 para desarrollo; Tesla T4 valida para inferencia en fp16 segun el autor.
- Cabe en GPU consumer de gama alta (RTX 4090, 3090, 4080 con cuantizacion) y previsiblemente en GPUs de 16 GB con cuantizacion de 8 bits o menor.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`) es la via documentada; vLLM, TGI, llama.cpp u Ollama no se mencionan en la model card y requeririan conversion o validacion adicional.
- Latencia y throughput: no disponibles. La reduccion de tokens de pensamiento (mediana de 243-419 frente a 576-1729 de la base) sugiere una mejora proporcional en tiempo de generacion, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | IFEval | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Quick-Thinking | 4.539 M | 4096 | 95,2 | 85,4 | 64,3 | Apache 2.0 |
| Qwen3.5-4B (base) | 4.539 M | 4096 | 73,6 | 67,1 | 22,3 | Apache 2.0 |
| Llama3.2-1B-Claude-Opus-Reasoning-Distill (mismo autor) | ~1.200 M | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |
| Llama3.2-3B-Claude-Reasoning-Distill (mismo autor) | ~3.200 M | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

Las dos destilaciones previas del autor se citan como antecedentes metodologicos, pero no se publican sus resultados numericos en esta model card. No se dispone de datos de otros modelos comparables de 4B con razonamiento destilado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo entrenado y evaluado en ingles; no se garantiza comportamiento correcto en castellano u otros idiomas.
- El modo de razonamiento es obligatorio: el modelo fue entrenado exclusivamente con el formato de etiquetas think seguidas de respuesta, por lo que desactivarlo degrada la calidad.
- Las ganancias de benchmark se deben sobre todo a la finalizacion del razonamiento dentro del limite de tokens; en preguntas que la base tambien completa, este modelo es igual o peor (IFEval 80,3 frente a 94,4).
- Riesgo de alucinacion inherente a un modelo de 4B destilado de trazas de un modelo mayor; no se han publicado evaluaciones de veracidad ni de seguridad.
- Sesgos no evaluados: no hay analisis de sesgo demografico, politico o cultural en la model card.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sin soporte documentado de tool calling, agentes o function calling, lo que limita su uso en pipelines automatizados complejos.
- El identificador del ejemplo de codigo de la model card (`codestrate/Qwen3.5-4B-Claude-Reasoning-GRPO-v4`) no coincide con el ID del repositorio (`codestrate/Qwen3.5-4B-Quick-Thinking`); conviene verificar cual cargar.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene cero descargas y cero likes en el momento de la ficha, sin validacion externa.
- La torre de vision no fue entrenada en este ajuste; las capacidades multimodales son las heredadas de la base y no estan evaluadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/codestrate/Qwen3.5-4B-Quick-Thinking
- Modelo base en Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B
- Modelo base original en Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Destilacion previa Llama 3.2 1B: https://huggingface.co/codestrate/Llama3.2-1B-Claude-Opus-Reasoning-Distill
- Destilacion previa Llama 3.2 3B: https://huggingface.co/codestrate/Llama3.2-3B-Claude-Reasoning-Distill
