# crushsoccer/rlrazor-qwen2.5-0.5b-gsm8k-iterative-rft

## Resumen

rlrazor-qwen2.5-0.5b-gsm8k-iterative-rft es un checkpoint de Qwen2.5-0.5B-Instruct afinado mediante fine-tuning iterativo con rejection sampling (RFT) sobre el conjunto de datos GSM8K. Lo desarrolla Andrew Qiu (usuario crushsoccer en Hugging Face) como reproduccion a pequena escala del articulo *RL's Razor: Why Online Reinforcement Learning Forgets Less* (Shenfeld, Pari y Agrawal, 2025; arXiv 2509.04259). El objetivo del trabajo no es crear un modelo de produccion, sino medir el olvido catastrofico que produce el entrenamiento sobre una tarea concreta (matematicas de primaria) y comparar metodos de ajuste.

El modelo parte de una arquitectura transformer decoder-only Qwen2 con 494.032.768 parametros totales y una ventana de contexto de hasta 32.768 tokens (heredada del modelo base Qwen2.5). Se ha entrenado con un fine-tune completo (no LoRA) en bfloat16, en cuatro rondas de RFT, y se distribuye bajo licencia Apache-2.0. Solo esta disponible en ingles y su unico dominio de especializacion es la resolucion de problemas aritmeticos de GSM8K.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para estudiar como el ajuste supervisado iterativo sobre respuestas propias afecta al rendimiento en tareas previas (HellaSwag, TruthfulQA, MMLU, IFEval, Winogrande y HumanEval). No es un modelo pensado para uso general ni para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | bfloat16 en origen; compatible con cuantizacion GGUF/AWQ/GPTQ via herramientas externas (no publicadas en el repo) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atencion de causalidad estandar y RoPE, sin mecanismos MoE ni atencion lineal. El checkpoint es un fine-tune completo de todos los parametros en bfloat16, no un adaptador LoRA.

El entrenamiento consiste en cuatro rondas de rejection-sampling fine-tuning (RFT) sobre GSM8K (7.473 prompts de entrenamiento, respuesta final entre etiquetas de caja `\boxed{}`). En cada ronda se muestrean 4 respuestas por prompt desde el modelo actual (temperatura 1, 512 tokens nuevos), se conserva una respuesta correcta por prompt y se entrena una epoca sobre ellas con entropia cruzada sobre los tokens de respuesta, AdamW, learning rate constante de 3e-6 con 50 pasos de warmup reiniciados en cada ronda, batch 32, max grad norm 1 y sin weight decay. El checkpoint publicado corresponde a la ronda 4 de la semilla 0. El articulo original usaba learning rates mas altos, pero divergian con GRPO a 0.5B, por lo que se redujeron. No se aplico RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con la plantilla de chat de Qwen.
- Razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K, con formato de respuesta final en `\boxed{}`.
- Razonamiento paso a paso cuando se le indica mediante el system prompt de entrenamiento.
- No se ha entrenado ni evaluado para tool calling, function calling ni uso como agente.
- No dispone de modo thinking explicito, vision, audio ni otras modalidades.
- Capacidades multilingues limitadas al ingles declarado; el modelo base soporta mas idiomas, pero este checkpoint no se ha evaluado en ellos.

## Casos de uso

- Reproduccion de experimentos de olvido catastrofico: sirve como checkpoint de referencia para comparar RFT iterativo frente a GRPO u otros metodos de RL sobre el mismo modelo base y conjunto de datos.
- Estudio de tecnicas de rejection sampling: permite analizar como evoluciona la precision en GSM8K ronda a ronda y como afecta a benchmarks previos.
- Docencia e investigacion en ajuste fino: modelo pequeno (0,5B) que cabe en una sola GPU consumer y permite reproducir el pipeline completo en horas.
- Evaluacion de pipelines de lm-evaluation-harness sobre vLLM: el autor documenta la evaluacion en seis benchmarks con submuestreo controlado, lo que facilita replicar la metodologia.
- Pruebas de formato de respuesta estructurada: el modelo esta entrenado para emitir la respuesta final en `\boxed{}`, util para validar parsers y extractores de respuestas matematicas.
- Baseline para comparativas de metodos de ajuste: cualquier nuevo metodo de RL o SFT puede medirse contra este checkpoint en GSM8K y en los seis benchmarks de olvido.
- Prototipado rapido de asistentes matematicos en entornos con recursos limitados: con cuantizacion a 4 bits ocupa menos de 1 GB de VRAM y puede ejecutarse en CPU o GPUs integradas.

## Benchmarks y rendimiento

Resultados publicados por el autor para este checkpoint (semilla 0, tras la ronda 4). La precision en GSM8K se mide sobre el conjunto de test de 1.319 prompts. Los cambios se expresan en puntos porcentuales respecto al modelo base (negativo = olvido).

| Metrica | Valor |
|---|---|
| Precision GSM8K | 49,7 % |
| Cambio medio en los 6 benchmarks (olvido) | -0,2 pp |
| Cambio en IFEval | -3,0 pp |

El modelo base obtiene 48,1 % en GSM8K y 26,4 % en IFEval. El autor indica que las medias de 3 semillas para esta configuracion son GSM8K 51,4 ± 2,2 %, cambio medio 0,32 ± 0,53 pp e IFEval -2,6 ± 0,3 pp, y que los errores estandar por item estan entre 1,9 y 3,7 pp por benchmark, por lo que cambios de pocos puntos en un solo benchmark estan dentro del ruido para una unica semilla. No se publican resultados desglosados de HellaSwag, TruthfulQA, MMLU, Winogrande ni HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 1 GB para los pesos (494 M parametros) mas overhead de activaciones y KV cache; en la practica, menos de 2 GB para contextos cortos.
- VRAM estimada en cuantizacion 8 bits: alrededor de 0,5-0,6 GB; en 4 bits, alrededor de 0,3-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 (RTX 3050, RTX 4060, T4, L4). Para mayor throughput, A10G, L40S o A100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (referencia del autor), vLLM (usado para la evaluacion), llama.cpp y Ollama tras conversion a GGUF, y TGI por compatibilidad con text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlrazor-qwen2.5-0.5b-gsm8k-iterative-rft | 494 M | 32.768 | 49,7 % (1 semilla) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 | 48,1 % | Apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5 B | 4.096 (tipico en la familia Math) | No disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparacion mas directa es con el modelo base, del que solo se separa 1,6 pp en GSM8K con una unica semilla. Frente a modelos especializados en matematicas de mayor tamano, la diferencia de parametros es de 3x o mas, por lo que la comparacion no es homogenea. No se dispone de datos de benchmarks para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: un solo modelo de 0,5B, una sola tarea (GSM8K), learning rates bajos y una unica semilla. No esta ajustado para uso general.
- Los resultados de una sola semilla tienen errores estandar de 1,9 a 3,7 pp por benchmark; no deben interpretarse como mejoras o degradaciones significativas.
- Riesgo de alucinacion en problemas fuera del dominio GSM8K, especialmente en matematicas mas avanzadas o en razonamiento no aritmetico.
- Solo declarado para ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- El formato de respuesta esta fuertemente condicionado al system prompt de entrenamiento (`Please reason step by step, and put your final answer within \boxed{}.`); sin el, el comportamiento puede degradarse.
- No soporta tool calling, agentes ni multimodalidad.
- Licencia Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- El modelo base Qwen2.5-0.5B-Instruct puede presentar sesgos heredados de sus datos de entrenamiento; este checkpoint no los mitiga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crushsoccer/rlrazor-qwen2.5-0.5b-gsm8k-iterative-rft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Articulo RL's Razor: https://arxiv.org/abs/2509.04259
- Conjunto de datos GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio de lm-evaluation-harness (usado para la evaluacion): https://github.com/EleutherAI/lm-evaluation-harness
- vLLM (motor de inferencia usado en la evaluacion): https://github.com/vllm-project/vllm
