# harness-hub/Qwen4-35B-A3B-hermes-adapted

## Resumen

Qwen4-35B-A3B-hermes-adapted es un adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador. El adaptador convierte al modelo base en el motor de razonamiento del agente Hermes Agent (NousResearch) en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`) con un unico conjunto de pesos.

El adaptador se ha entrenado con aprendizaje por refuerzo en TRL, concretamente con GRPO y async-GRPO, incorporando una penalizacion de longitud escalada segun el nivel de esfuerzo. El objetivo practico es reducir el consumo de tokens y de llamadas a herramientas en tareas agenticas sin degradar la precision. Segun la model card, en SWE-bench Pro (hard 51) el adaptador usa entre un 24% y un 29% menos de tokens de salida por intento resuelto que el modelo base, con una precision dentro de los 3 puntos porcentuales.

Es relevante ahora porque los agentes de codigo basados en modelos MoE consumen ventanas de contexto muy grandes (256k tokens en la evaluacion) y un coste dominante en tokens de salida y llamadas a herramientas. Un adaptador que reduce ese coste sin cambios en la arquitectura ni en el pipeline de despliegue es directamente aplicable en produccion con vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, modelo base MoE |
| Parametros totales | 35B en el modelo base (el adaptador LoRA no declara su numero de parametros entrenables) |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | 262.144 tokens (256k) en la configuracion de evaluacion |
| Tipos de cuantizacion | Q8_0 GGUF disponible en el repo separado; el adaptador se sirve en BF16 o fusionado en float32 y convertido a BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q8_0 fusionado en repo aparte |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts: 35.000 millones de parametros totales con 3.000 millones activos por token, lo que permite un rendimiento de inferencia propio de un modelo de 3B con la capacidad de representacion de un 35B. El adaptador es un LoRA de rango maximo 32 (se sirve con `--max-lora-rank 32` en vLLM) que se fusiona con los pesos base mediante W + (alpha / r) · B·A en float32 y se vuelve a convertir a BF16, el mismo proceso usado para la release GGUF.

El entrenamiento se realizo con aprendizaje por refuerzo en TRL usando GRPO y async-GRPO, con un unico adaptador para los tres niveles de esfuerzo de razonamiento. La innovacion tecnica principal es la penalizacion de longitud escalada por nivel de esfuerzo: el modelo aprende a ser mas conciso en `low`, mas exhaustivo en `xhigh`, y a reducir tanto tokens de salida como llamadas a herramientas en todos los niveles. La evaluacion se hizo con Hermes Agent 0.22.6, temperatura 1.0, hasta 64k tokens de salida por llamada y sandboxes con acceso a internet, comparando base y adaptador con las mismas condiciones y 3 ejecuciones emparejadas por tarea.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con tres niveles de esfuerzo (`low`, `high`, `xhigh`) seleccionables por peticion mediante `chat_template_kwargs.reasoning_effort`.
- Capacidad image-text-to-text segun el pipeline declarado, heredada del modelo base multimodal.
- Tool calling y function calling, con parser `qwen3_xml` y parser de razonamiento `qwen3` en vLLM.
- Uso como agente multi-paso: la evaluacion se realizo integramente bajo Hermes Agent con acceso a herramientas y sandbox.
- Reduccion de tokens de salida y de llamadas a herramientas por intento resuelto, con precision cercana al modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de resolucion de incidencias en repositorios: el adaptador esta entrenado para SWE-bench Pro y Terminal-Bench, de modo que puede integrarse en un agente que lee el repositorio, ejecuta comandos y propone parches, con un 24-29% menos de tokens de salida por tarea resuelta.
- Automatizacion de tareas de terminal y DevOps: con Terminal-Bench 2.1 como referencia, el adaptador reduce entre un 12% y un 38% los tokens de salida y entre un 3% y un 13% las llamadas a herramientas, lo que abarata pipelines de ejecucion de comandos en sandbox.
- Servicio de agentes con vLLM y LoRA dinamico: al ser un adaptador PEFT se puede cargar junto al modelo base con `--enable-lora` y servir varias variantes sin duplicar los 35B de pesos en memoria.
- Despliegue en local con llama.cpp: la release GGUF Q8_0 fusionada permite ejecutar el modelo en estaciones de trabajo con GPU consumer de gran VRAM, sin infraestructura de servidor.
- Evaluacion comparativa de politicas de razonamiento: al compartir un unico adaptador para `low`, `high` y `xhigh`, es util para medir el compromiso entre precision y coste en tokens cambiando solo un parametro de la peticion.
- Integracion en asistentes de codigo con contexto largo: la ventana de 256k tokens permite mantener el historial completo de un proyecto o de una sesion de depuracion dentro del contexto del agente.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo Hermes Agent 0.22.6, temperatura 1.0, contexto de 256k tokens y hasta 64k tokens de salida por llamada. avg@3 es la tasa media de resolucion sobre 3 ejecuciones; los intervalos son bootstrap sobre tareas.

| Benchmark | Esfuerzo | avg@3 base → adaptador | Diferencia [IC 95%] | Tokens de salida por intento resuelto | Llamadas a herramienta por intento resuelto | Tareas (evaluadas / resueltas por ambos) |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 78,7% → 77,8% | −1,0 [−6,3; +4,0] | 38,9k → 28,8k (0,74x) | 31 → 29 (0,94x) | 87 / 78 |
| Terminal-Bench 2.1 | high | 78,2% → 73,2% | −5,0 [−10,3; 0,0] | 37,6k → 23,4k (0,62x) | 29 → 25 (0,87x) | 87 / 75 |
| Terminal-Bench 2.1 | xhigh | 78,9% → 77,4% | −1,5 [−7,3; +3,8] | 35,3k → 30,9k (0,88x) | 28 → 27 (0,97x) | 87 / 75 |
| SWE-bench Pro (hard 51) | low | 75,8% → 78,4% | +2,6 [−4,6; +9,2] | 55,7k → 41,2k (0,74x) | 74 → 64 (0,87x) | 51 / 43 |
| SWE-bench Pro (hard 51) | high | 77,8% → 80,4% | +2,6 [−3,9; +9,8] | 59,9k → 42,8k (0,71x) | 75 → 67 (0,89x) | 51 / 45 |
| SWE-bench Pro (hard 51) | xhigh | 82,4% → 81,7% | −0,7 [−6,5; +5,2] | 63,3k → 47,8k (0,76x) | 75 → 67 (0,90x) | 51 / 46 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador LoRA en BF16: no disponible de forma explicita; el adaptador se sirve junto al modelo base, cuyo peso en BF16 ronda los 70 GB para 35B parametros.
- GGUF Q8_0 fusionado: aproximadamente 35-37 GB de VRAM o memoria unificada, segun el tamano de 35B parametros en 8 bits.
- GPU recomendadas: H100 o A100 de 80 GB para el modelo base en BF16 con contexto de 256k; para el GGUF Q8_0, GPU consumer de 48 GB como RTX 6000 Ada o configuraciones multi-GPU.
- No cabe en GPU consumer de 24 GB (RTX 4090) en BF16; con cuantizaciones mas agresivas no documentadas en la informacion disponible, no se puede confirmar.
- Opciones de despliegue: vLLM 0.35.0rc1.dev384 con `--enable-lora --max-lora-rank 32 --lora-modules`, `--tokenizer-mode hf`, `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`, `--max-model-len 262144`; llama.cpp con el GGUF Q8_0 del repo `harness-hub/Qwen4-35B-A3B-hermes-adapted-GGUF`.
- Latencia y throughput: no disponibles; la model card advierte que un turno en `xhigh` puede tardar minutos y que los timeouts por defecto de Hermes cortan la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 256k en la evaluacion | SWE-bench Pro hard 51: 75,8% / 77,8% / 82,4% en low/high/xhigh; Terminal-Bench 2.1: 78,7% / 78,2% / 78,9% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-hermes-adapted | 35B totales / 3B activos + LoRA | 256k en la evaluacion | SWE-bench Pro hard 51: 78,4% / 80,4% / 81,7%; Terminal-Bench 2.1: 77,8% / 73,2% / 77,4% | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Adaptador pi (mencionado en el blog) | no disponible | no disponible | no disponible | no disponible | Blog de Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- En Terminal-Bench 2.1 el adaptador pierde precision en los tres niveles: −1,0, −5,0 y −1,5 puntos en `low`, `high` y `xhigh`. La caida en `high` es la mayor y su intervalo de confianza del 95% solo alcanza el cero en el extremo superior, por lo que la degradacion es plausible.
- Las diferencias en SWE-bench Pro (+2,6, +2,6 y −0,7 puntos) tienen intervalos de confianza amplios que incluyen el cero; no se puede afirmar mejora estadisticamente significativa.
- El adaptador solo se ha evaluado con Hermes Agent 0.22.6 y vLLM 0.35.0rc1.dev384; no hay datos de comportamiento con otros agentes o servidores.
- `--tokenizer-mode hf` es obligatorio en vLLM: sin el, vLLM usa su propio renderer de Qwen4, con el que el adaptador no fue evaluado.
- Los timeouts de streaming por defecto de Hermes pueden cortar turnos en `xhigh`; hay que elevarlos explicitamente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el modelo base es un LLM y el adaptador no lo mitiga de forma especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; el adaptador y el modelo base comparten licencia.
- El repo del adaptador ocupa 0,0 GB segun Hugging Face, coherente con un LoRA pequeno, pero no se declara el numero de parametros entrenables ni el rango efectivo usado en entrenamiento (solo el rango maximo de servicio, 32).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-GGUF
- Blog post: https://huggingface.co/blog/qwen4-harness-adapters
- Hermes Agent: https://github.com/NousResearch/hermes-agent
