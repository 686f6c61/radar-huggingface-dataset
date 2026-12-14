# dfurman/Qwen4-35B-A3B-FP8-ORPO-10K

## Resumen

Qwen4-35B-A3B-FP8-ORPO-10K es un adaptador LoRA de rango 16 publicado por el desarrollador independiente dfurman sobre el modelo base Qwen4-35B-A3B-FP8 de Alibaba Qwen. El adaptador se ha afinado mediante ORPO (Odds Ratio Preference Optimization) para mejorar el seguimiento de instrucciones y las conversaciones multiturno de caracter general. El modelo base es una arquitectura Mixture of Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, cuantizada en FP8, lo que reduce los requisitos de memoria a aproximadamente 60 GB para los pesos.

El adaptador entrena 11.304.960 parametros LoRA sobre 40 capas de atencion, manteniendo congelados los expertos en FP8. El entrenamiento utilizo 10.000 pares de preferencia (8.000 de ORPO-DPO-Mix y 2.000 de Anthropic HH-RLHF) con un limite de 4.096 tokens por secuencia, y se ejecuto en una GPU B300 de RunPod en aproximadamente 6.611 segundos, con un coste estimado de 17,06 USD.

Es relevante porque demuestra un flujo de trabajo de bajo coste para el ajuste fino de preferencias sobre modelos MoE cuantizados en FP8, un formato cada vez mas comun en despliegues de produccion. Sin embargo, los resultados publicados muestran que la perdida ORPO baja de 2,597 a 1,284 pero la precision de preferencia se mantiene estancada en el 66% y el margen de recompensa empeora ligeramente, lo que sugiere que el ajuste no ha traducido la reduccion de perdida en una mejora clara de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, modelo base Qwen4-35B-A3B-FP8 |
| Parametros totales | 35 mil millones (modelo base) |
| Parametros activos | 3 mil millones (modelo base) |
| Parametros del adaptador | 11.304.960 (LoRA rango 16 sobre 40 capas de atencion) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | FP8 en los expertos del modelo base; adaptador en safetensors (BF16 en computo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |
| Libreria | peft |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Datasets de entrenamiento | mlabonne/orpo-dpo-mix-40k, Anthropic/hh-rlhf |
| Fecha de publicacion | 2026-12-14 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B-FP8, un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. El modelo base esta cuantizado en FP8, lo que permite cargarlo en una sola GPU de 80 GB con aproximadamente 60 GB de pesos. El adaptador LoRA de rango 16 (alpha 32, dropout 0,05) se inserta en 40 capas de atencion, actualizando 11.304.960 parametros mientras los expertos FP8 permanecen congelados. El computo se realiza en BF16 con atencion eager y multiplicacion de expertos agrupada (grouped_mm).

El entrenamiento uso ORPO con beta=0,1 y peso igual por par, sobre 10.000 pares de preferencia: 8.000 de ORPO-DPO-Mix y 2.000 de Anthropic HH-RLHF helpful-base. Se realizo una epoca con 2.500 actualizaciones, 100 de calentamiento, tasa de aprendizaje maxima de 2e-6 con decaimiento lineal, optimizador AdamW de PyTorch, semilla 42 y dos pares por pasada hacia delante con dos pasadas por actualizacion. El muestreador favorecio conversaciones largas y selecciono cada prompt una sola vez; 1.368 de los 10.000 prompts superaban los 1.024 tokens antes de la respuesta. El entrenamiento consumio 12.235.786 tokens en 6.611,16 segundos, con un throughput de 1.910 tokens/s tras la primera actualizacion y un pico de memoria GPU de 121,62 GiB asignados (130,65 GiB reservados).

## Capacidades

- Generacion de texto y conversacion multiturno con seguimiento de instrucciones, objetivo declarado del ajuste.
- Razonamiento y respuesta a prompts de caracter general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de codigo y matematicas del modelo base (no verificada especificamente en el adaptador).
- Soporte de plantilla de chat con roles system, user y assistant mediante apply_chat_template.
- Compatibilidad con la libreria peft para carga y conmutacion de adaptadores (active_adapters).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Ajuste de estilo conversacional: el adaptador se entrena sobre pares de preferencia de HH-RLHF, por lo que puede emplearse para alinear respuestas de asistente en prototipos de chatbots donde se priorice un tono helpful y seguro, cargandolo sobre el base con PeftModel.
- Experimentacion academica con ORPO: sirve como referencia reproducible (semilla 42, hiperparametros documentados, W&B publico) para estudiar como varia la perdida ORPO frente a la precision de preferencia en modelos MoE cuantizados.
- Despliegue de bajo coste en una sola GPU: al mantener los expertos en FP8 y solo 11,3 millones de parametros entrenables, el conjunto base mas adaptador cabe en una GPU de 80 GB, adecuado para entornos de investigacion con presupuesto limitado.
- Evaluacion comparativa de adaptadores: la API de peft permite conmutar entre el adaptador ORPO y otros adaptadores sobre el mismo base, util para pruebas A/B de alineacion en pipelines de evaluacion.
- Generacion de respuestas multiturno en dominios acotados: con el limite de 4.096 tokens de entrenamiento, es apto para conversaciones de extension moderada en tareas de soporte o asistencia interna.
- Base para ajustes posteriores: al ser un adaptador ligero y con licencia Apache 2.0, puede servir como punto de partida para fine-tuning adicional en dominios especificos sin redistribuir los pesos completos del modelo base.
- Reproducibilidad de experimentos de alineacion: los scripts de descarga fijados por revision y las dependencias versionadas permiten replicar el entrenamiento y la evaluacion en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 prompts reservados (80 de ORPO-DPO-Mix y 20 de Anthropic), comparando adaptador frente a base en cada prompt, con intervalos del 95% por bootstrap pareado de 10.000 muestras:

| Metrica | Base | Adaptador | Cambio ± EE [IC 95%] |
|---|---:|---:|---:|
| Perdida ORPO | 2,5972 | 1,2841 | -1,3132 ± 0,0884 [-1,4937, -1,1455] |
| NLL de la respuesta elegida | 2,5344 | 1,2194 | -1,3149 ± 0,0878 [-1,4948, -1,1480] |
| Precision de preferencia | 0,6600 | 0,6600 | 0,0000 ± 0,0346 [-0,0700, 0,0700] |
| Margen de recompensa | 0,0218 | 0,0139 | -0,0079 ± 0,0037 [-0,0155, -0,0010] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB para los pesos del modelo base en FP8, mas el adaptador (unos 22 MB en safetensors) y overhead de activaciones; el autor reporta un pico de 121,62 GiB asignados durante el entrenamiento, no durante inferencia.
- GPU recomendadas: una GPU NVIDIA con soporte FP8, como B300 (usada en el entrenamiento) o H100; el autor indica "one FP8-capable NVIDIA GPU".
- GPU de consumo: no cabe en GPUs de consumo habituales (RTX 4090 con 24 GB) por el tamano del base en FP8; se requeriria cuantizacion adicional no documentada.
- Opciones de despliegue: transformers 5.27.1 con peft 0.22.0 y accelerate 1.16.0 segun las instrucciones del autor; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Throughput: 1.910 tokens/s medido durante el entrenamiento tras la primera actualizacion; no se reporta throughput de inferencia.
- Dependencias fijadas: torch 2.15.0, transformers 5.27.1, peft 0.22.0, accelerate 1.16.0, tiktoken 0.14.0, xgrammar 0.2.9, huggingface-hub 2.7.0.
- Coste de referencia: 9,29 USD/hora en RunPod; sesion completa de 7.350 s por 18,97 USD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-ORPO-10K (este) | 35B totales / 3B activos + LoRA 11,3M | 4.096 en entrenamiento | Apache 2.0 | Adaptador ORPO sobre base FP8; precision de preferencia 66% |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo base sin ajuste de preferencias |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Version no cuantizada del base, referenciada para tokenizer |

No se dispone de datos de benchmarks estandar ni de otros adaptadores comparables en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- La precision de preferencia no mejora (66% en base y adaptador) y el margen de recompensa empeora ligeramente (-0,0079, con IC 95% que excluye el cero), por lo que la mejora de alineacion es cuestionable pese a la caida de perdida.
- La evaluacion se limita a 100 prompts con un tope de 1.024 tokens, lo que deja sin probar conversaciones largas; el entrenamiento uso secuencias de hasta 4.096 tokens.
- El autor advierte que la comparacion con el benchmark H100 vs. B300 no aisla el efecto de conversaciones mas largas, ya que cambiaron tanto el tamano de muestra como el limite de longitud.
- Riesgo de alucinacion inherente al modelo base; el adaptador no incorpora mecanismos de verificacion factual.
- Sesgos conocidos: no documentados en la informacion proporcionada; los datasets de preferencia (HH-RLHF, ORPO-DPO-Mix) pueden introducir sesgos propios de sus fuentes.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue uniforme.
- Requiere codigo de tokenizer con trust_remote_code=True y revisiones fijadas, lo que anade complejidad de despliegue y superficie de atencion en produccion.
- Dependencia de una GPU con soporte FP8; no hay guias de cuantizacion alternativa (GGUF, AWQ, GPTQ) para hardware de consumo.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B-FP8 por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfurman/Qwen4-35B-A3B-FP8-ORPO-10K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Tokenizer del base (revision fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Benchmark H100 vs. B300: https://github.com/daniel-furman/sft-demos/tree/3c78004027d95d4d3213f506143ded10348bccd7/_perf/qwen-orpo-benchmark
- Historial de entrenamiento en W&B: https://forge.coreweave.com/wandb/dryanfurman/qwen-orpo-benchmark/runs/mixed-b3-3e388e82-featured
- Dataset ORPO-DPO-Mix: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
- Dataset Anthropic HH-RLHF: https://huggingface.co/datasets/Anthropic/hh-rlhf
