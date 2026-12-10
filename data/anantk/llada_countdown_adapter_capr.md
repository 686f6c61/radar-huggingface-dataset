# anantk/llada_countdown_adapter_capr

## Resumen

CAPR Countdown es un adaptador LoRA de tipo PEFT publicado por el usuario anantk, especializado en la tarea de razonamiento Countdown (encontrar una expresion aritmetica que alcance un objetivo a partir de unos numeros dados). Se construye sobre el modelo base GSAI-ML/LLaDA-8B-Instruct, un modelo de difusion de mascaras para generacion de texto desarrollado por GSAI-ML, y aplica el metodo Cached-Amortized Path Refinement (CAPR) descrito en el articulo "Read the Trace, Steer the Path: Trajectory-Aware Reinforcement Learning for Diffusion Language Models".

No es un modelo autonomo: requiere cargar por separado los pesos del modelo base LLaDA-8B-Instruct y aplicar despues el adaptador. Su relevancia es fundamentalmente de investigacion, ya que demuestra como el aprendizaje por refuerzo con senal de trayectoria puede especializar un modelo de difusion de lenguaje en una tarea de razonamiento con restricciones aritmeticas estrictas. El adaptador tiene rango 128, alpha 64, precision BF16 y un tamano de repositorio de 0,3 GB.

La publicacion es de diciembre de 2026, con licencia MIT para el adaptador, y esta pensada como checkpoint de inferencia, no como paquete completo de reanudacion de entrenamiento. El modelo solo declara soporte para ingles y su uso previsto es la evaluacion academica de tecnicas de RL sobre modelos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo de difusion de mascaras LLaDA-8B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (tensores en BF16; el adaptador no documenta cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (adaptador); pesos base bajo sus terminos upstream (MIT para LLaDA denso) |
| Formato de pesos | safetensors (PEFT LoRA); estado auxiliar en JSON (`capr_state.json`) y PyTorch (`td_value_head.pt`) |
| Rango / alpha LoRA | 128 / 64 |
| Precision de tensores | BF16 |
| Tamano del repositorio | 0,3 GB |
| Tarea | Countdown (razonamiento aritmetico con objetivo) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaDA-8B-Instruct, un transformer de difusion de mascaras (masked diffusion) que genera texto mediante un proceso iterativo de desruido en lugar de decodificacion autorregresiva token a token. Sobre esa base se entrena un modulo LoRA de rango 128 y alpha 64 en BF16, especializado exclusivamente en la tarea Countdown.

El entrenamiento sigue el metodo CAPR (Cached-Amortized Path Refinement), un esquema de aprendizaje por refuerzo con senal de trayectoria para modelos de difusion de lenguaje. El repositorio incluye `capr_state.json` y `td_value_head.pt` como estado auxiliar para flujos de investigacion compatibles; el critico (value head) no se usa en la evaluacion estandar de un solo camino. El protocolo de evaluacion del articulo emplea decodificacion de difusion de un solo camino, temperatura 0, longitud de bloque 32 y un numero de pasos de desruido igual a la mitad de la longitud de generacion. Se excluyen deliberadamente del release las particiones del optimizador, el estado de scheduler/RNG, los argumentos de entrenamiento serializados y el snapshot grande de anclaje de competencia, por lo que no es un bundle exacto de reanudacion.

## Capacidades

- Razonamiento aritmetico restringido: resuelve tareas Countdown, es decir, construir una expresion con unos numeros dados para alcanzar un objetivo.
- Generacion mediante decodificacion de difusion de mascaras (no autorregresiva clasica); requiere el protocolo de decodificacion especifico del modelo base.
- Especializacion mono-tarea: no es un checkpoint multitarea de proposito general.
- Idioma: unicamente ingles declarado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingues: no disponibles (solo en).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en RL para modelos de difusion: reproducir o extender los resultados del articulo CAPR sobre LLaDA-8B-Instruct usando este checkpoint como referencia de la tarea Countdown.
- Evaluacion comparativa de metodos de refinamiento de trayectoria: servir de baseline especializado para medir pass@1 en decodificacion de un solo camino con temperatura 0.
- Estudio de decodificacion de difusion: analizar como afecta la longitud de generacion (256 frente a 512 tokens) y el schedule de desruido al rendimiento en tareas aritmeticas.
- Docencia y experimentacion academica: ilustrar el flujo completo de cargar un adaptador PEFT sobre un modelo de difusion con `trust_remote_code=True` en un entorno Linux/CUDA fijado.
- Analisis de robustez de parsers y prompts: el rendimiento depende del prompt, el parser, el split del dataset y el presupuesto de tokens, por lo que sirve para estudiar esa sensibilidad de forma controlada.
- Punto de partida para fine-tuning posterior: el estado auxiliar CAPR incluido permite arrancar en caliente flujos de investigacion compatibles, aunque no como reanudacion exacta del entrenamiento.

## Benchmarks y rendimiento

Resultados reportados en el articulo para este checkpoint, con decodificacion de difusion de un solo camino, temperatura 0, longitud de bloque 32 y pasos de desruido iguales a la mitad de la longitud de generacion:

| Protocolo | 256 tokens generados | 512 tokens generados |
|---|---:|---:|
| Zero-shot deterministico pass@1 (%) | 72,7 | 69,9 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el modelo base de 8B en BF16 se requiere del orden de 16 GB solo para pesos, mas memoria para activaciones y el proceso de desruido iterativo.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo base, GPU con 24 GB o mas (RTX 4090, A100, H100) son las candidatas razonables.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con el modelo base en BF16, aunque no esta confirmado por el autor; no disponible para GPUs de menor VRAM.
- Opciones de despliegue: carga via `peft` + `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el protocolo de decodificacion de difusion no es compatible con `model.generate()` autorregresivo estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAPR Countdown (este) | LoRA sobre 8B | no disponible | Countdown especializado | MIT (adaptador) | Hugging Face |
| LLaDA-8B-Instruct (base) | 8B | no disponible | Generacion general por difusion | MIT | Hugging Face |
| LLaDA-MoE | no disponible | no disponible | Generacion general por difusion | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion: puede producir razonamiento incorrecto y no debe usarse como autoridad no supervisada en entornos de alto riesgo.
- Especializacion mono-tarea: no es un checkpoint multitarea CAPR ni un modelo de proposito general; fuera de Countdown su utilidad es limitada.
- Dependencia del protocolo: los resultados dependen del prompt, el parser, el split del dataset, el schedule de decodificacion y el presupuesto de tokens.
- No es autonomo: requiere cargar el modelo base LLaDA-8B-Instruct por separado; el adaptador no redistribuye los pesos base.
- `trust_remote_code=True` ejecuta codigo del repositorio del modelo base; conviene revisarlo y fijar una revision concreta para despliegue.
- El archivo auxiliar `td_value_head.pt` solo debe cargarse desde fuentes de confianza con un loader weights-only adecuado.
- No es un bundle exacto de reanudacion de entrenamiento: faltan optimizador, scheduler/RNG, argumentos y snapshot de anclaje; un arranque en caliente del estado auxiliar no equivale a reanudacion exacta.
- Idioma limitado al ingles; sin soporte multilingue declarado.
- Sin datos publicos de sesgos, alucinacion fuera de tarea ni rendimiento en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/anantk/llada_countdown_adapter_capr
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Codigo y evaluacion: https://github.com/infusion-zero-edit/CAPR
- Coleccion de checkpoints CAPR: https://huggingface.co/collections/anantk/capr-checkpoints-6a1da89dcff89db09a7400ab
