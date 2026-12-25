# Gronoby/qwen3.5-0.8b-gsm8k-grpo

## Resumen

Gronoby/qwen3.5-0.8b-gsm8k-grpo es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Gronoby como solucion independiente para un trabajo de la asignatura LLM del MIPT (HW4). El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) mediante `GRPOTrainer` de TRL, aplicando recompensas verificables (RLVR) centradas en respuestas numericas correctas y en el formato de marcador `####`, un esquema habitual para tareas de razonamiento matematico de tipo GSM8K.

El objetivo del adaptador es mejorar la precision en aritmetica de varios pasos del modelo base de 0,8B mediante ajuste por refuerzo, sin aumentar el numero de parametros. Segun la model card, la precision en el conjunto de desarrollo pasa de 0,3967 a 0,4733 (+7,67 puntos porcentuales, McNemar p=0,0128), manteniendo una tasa de formato `####` del 98,0 % en dev y 95,68 % en test. Es una publicacion muy reciente (creada el 24 de diciembre de 2026), con 0 descargas y 0 likes, orientada a experimentacion academica y validacion de pipelines de RLVR a pequena escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-0.8B (rango 16, alpha 32, dropout 0,05, `all-linear`) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0,8B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la generacion se limita a 256 tokens nuevos en la evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; el repo figura con 0,0 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (alpha 32, dropout 0,05) aplicado a todas las capas lineales (`all-linear`) del modelo base Qwen/Qwen3.5-0.8B. El modelo base es un transformer de 0,8B parametros con soporte de capas Gated DeltaNet; durante el entrenamiento se uso la implementacion de referencia de Gated DeltaNet en fp32 en una GPU T4, con los kernels FLA del hub deshabilitados para evitar problemas de compatibilidad.

El entrenamiento se realizo con TRL `GRPOTrainer` sobre 96 tareas de `train.jsonl` (semilla 20261124), con 4 generaciones por prompt y 48 pasos de optimizador x 8 completions (2 tareas x 4), totalizando 384 completions, presupuesto igualado con la coleccion DPO pareja. Las recompensas fueron `reward_correct` (1 si la respuesta numerica tras `####` es correcta) y `reward_format` (0,15 si hay marcador `####` numerico). El learning rate es 1e-5 con schedule coseno, temperatura 0,9, top_p 0,95, KL beta=0,0 en la ejecucion principal y `max_completion_length=256`. La curva de recompensa tiene 48 puntos, con correccion media que pasa de 0,188 (primeros 10) a 0,400 (ultimos 10) y formato medio de 0,964. El modelo base usa etiquetas think para el razonamiento, pero el adaptador se evaluo con decodificacion greedy y hasta 256 tokens nuevos.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, con salida numerica marcada tras `####`.
- Resolucion de problemas aritmeticos de estilo GSM8K orientados a respuesta final verificable.
- Cumplimiento de formato estricto de respuesta (marcador `####` numerico) entrenado explicitamente.
- Ajuste por refuerzo con recompensas verificables (RLVR), adecuado para experimentos de alineamiento.
- Soporte de inferencia via PEFT sobre el modelo base original.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.
- Capacidades multilingues: no disponibles en la documentacion del adaptador.

## Casos de uso

- Evaluacion academica de RLVR: reproducir el experimento sobre 96 tareas de `train.jsonl` con semilla 20261124 y comparar la curva de recompensa frente a la pareja DPO, util como practica en asignaturas de LLM como MIPT HW4.
- Benchmarking de tecnicas de alineamiento: comparar GRPO con DPO sobre el mismo presupuesto de completions (384) usando el modelo base Qwen3.5-0.8B y las mismas metricas de correccion y formato.
- Generacion de respuestas GS8K en pipelines de investigacion: usar `predict.py --adapter <repo> --input data/test_inputs.jsonl --output test_answers_grpo.jsonl` para producir respuestas de test con formato consistente y share de respuesta del 95,68 %.
- Prototipado de asistentes matematicos de bajo coste: el modelo base de 0,8B cabe en hardware modesto y el adaptador solo anade decenas de megas, lo que permite experimentar en portatiles o GPUs T4.
- Investigacion de formatos de salida: el 98 % de formato `####` en dev lo hace util para estudiar como los modelos pequenos mantienen convenciones de respuesta tras RL.
- Base para destilacion o fine-tuning posterior: el adaptador sirve como punto de partida documentado con hiperparametros (r=16, alpha=32, lr=1e-5, KL 0,0) para replicar y extender el experimento con mas datos.
- Evaluacion de robustez de modelos pequenos: los resultados dev 0,4733 y test answer share 0,9568 permiten estudiar generalizacion y fallos de formato en un modelo de 0,8B.

## Benchmarks y rendimiento

Los datos disponibles en la model card son los siguientes (evaluacion greedy, max 256 tokens nuevos, prompt/generacion identicos que base y DPO):

| Metrica | Base Qwen3.5-0.8B | Adaptador GRPO | Delta |
|---|---|---|---|
| Precision en dev | 0,3967 | 0,4733 | +0,0767 pp (McNemar p=0,0128) |
| Share de respuesta (dev) | No disponible | 0,980 | No disponible |
| Share de respuesta (test) | No disponible | 0,9568 | No disponible |
| Recompensa de formato media | No disponible | 0,964 | No disponible |
| Correccion media (primeras 10 recompensas) | No disponible | 0,188 | No disponible |
| Correccion media (ultimas 10 recompensas) | No disponible | 0,400 | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K completo ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Al tratarse de un modelo base de 0,8B con adaptador LoRA, deberia caber con holgura en GPUs consumer con 4-8 GB en fp16/bf16, pero el dato no esta confirmado por el autor.
- GPU recomendadas: el autor reporta entrenamiento en T4; para inferencia se espera compatibilidad con cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4070, RTX 4090) y con GPUs de datacenter (A100, H100), aunque no se han publicado mediciones.
- Cabe en consumer GPU: si, segun el tamano del modelo base, aunque no hay verificacion oficial en la model card.
- Opciones de despliegue: PEFT sobre el modelo base; se menciona `predict.py` como script de inferencia, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gronoby/qwen3.5-0.8b-gsm8k-grpo (adaptador) | 0,8B + LoRA r=16 | No disponible | 0,4733 | No disponible | PEFT safetensors |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | 0,3967 | No disponible | Modelo completo |
| Pareja DPO del mismo experimento | 0,8B + LoRA | No disponible | No disponible | No disponible | No disponible en esta ficha |
| Alternativas GSM8K-0,5B-1B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables con resultados publicados en la informacion proporcionada mas alla del base y la pareja DPO mencionada en la model card.

## Limitaciones y advertencias

- El adaptador se ha entrenado con solo 96 tareas y 384 completions, por lo que el margen de generalizacion es limitado y la mejora en dev (+7,67 pp) puede no trasladarse a todos los conjuntos.
- La precision dev del 0,4733 implica que mas de la mitad de las respuestas siguen siendo incorrectas en tareas matematicas.
- El repositorio aparece con 0,0 GB registrados, lo que sugiere que los pesos del adaptador pueden no estar subidos aun; conviene verificarlo antes de usarlo.
- La licencia no esta disponible, por lo que no puede asumirse uso comercial sin comprobar la licencia del modelo base y del adaptador.
- No se documentan idiomas soportados; el entrenamiento esta centrado en problemas numericos en ingles.
- El autor reporta `KL beta=0.0`, lo que reduce el anclaje al modelo base y puede favorecer deriva fuera del dominio de entrenamiento.
- El 4,32 % de las respuestas de test no siguen el formato `####`, lo que puede romper parsers estrictos en produccion.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de tareas GSM8K.
- Es una publicacion amateur con 0 descargas y 0 likes; no debe tratarse como modelo de produccion sin validacion propia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Gronoby/qwen3.5-0.8b-gsm8k-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio no listado en la informacion proporcionada; la model card menciona `predict.py` y `data/test_inputs.jsonl` como scripts y datos locales, sin URL publica.
