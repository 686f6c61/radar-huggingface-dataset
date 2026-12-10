# anantk/llada_math_adapter_capr

## Resumen

LLaDA math adapter CAPR es un adaptador LoRA de PEFT sobre el modelo de difusion LLaDA-8B-Instruct, desarrollado por el usuario anantk (infusion-zero-edit) y publicado bajo licencia MIT. No es un modelo independiente: requiere cargar por separado los pesos base de GSAI-ML/LLaDA-8B-Instruct. El adaptador esta especializado en una unica tarea, el conjunto de evaluacion MATH-500, y se libera como checkpoint asociado a los resultados del articulo *Read the Trace, Steer the Path: Trajectory-Aware Reinforcement Learning for Diffusion Language Models*.

El metodo que da nombre al adaptador es CAPR (Cached-Amortized Path Refinement), una tecnica de aprendizaje por refuerzo consciente de la trayectoria aplicada a modelos de lenguaje de difusion. La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion orientado a reproducir los resultados del paper, no de un modelo de proposito general. El repositorio ocupa 0,3 GB e incluye el adaptador LoRA en safetensors, los activos del tokenizer y estado auxiliar de CAPR (capr_state.json y td_value_head.pt).

La arquitectura subyacente es LLaDA, un transformer de difusion de 8.000 millones de parametros con decodificacion no autorregresiva por bloques. El adaptador esta entrenado en BF16 con rango guardado de 128 y alpha de 64, y declara unicamente el idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusion LLaDA-8B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador publicado en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT para el adaptador; pesos base bajo sus terminos upstream (MIT para LLaDA dense, Apache-2.0 para LLaDA-MoE) |
| Formato de pesos | safetensors (PEFT LoRA); estado auxiliar en JSON y PyTorch (.pt) |
| Rango / alpha LoRA | 128 / 64 |
| Precision del tensor | BF16 |
| Tamano del repositorio | 0,3 GB |
| Modelo base | GSAI-ML/LLaDA-8B-Instruct |
| Tarea de especializacion | MATH-500 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaDA-8B-Instruct, un modelo de lenguaje de difusion que genera texto mediante un proceso de desruido por bloques en lugar de decodificacion autorregresiva token a token. El entrenamiento del adaptador sigue el metodo CAPR, descrito en el articulo como aprendizaje por refuerzo consciente de la trayectoria (trajectory-aware RL) con refinamiento de camino amortizado en cache. El repositorio incluye el estado auxiliar de CAPR (capr_state.json y td_value_head.pt) para flujos de investigacion compatibles; la evaluacion estandar de un solo camino emplea la politica LoRA, no el critico.

El protocolo de evaluacion reportado en el paper usa decodificacion de difusion de un solo camino, temperatura 0, longitud de bloque 32 y un numero de pasos de desruido igual a la mitad de la longitud de generacion. El evaluador opcional de multiples rollouts o busqueda de CAPR emplea un protocolo de inferencia distinto. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de RLHF o DPO. El repositorio excluye deliberadamente particiones del optimizador, estado de scheduler y RNG, argumentos de entrenamiento serializados, logs y el snapshot grande de anclaje de competencia; se trata de una release de inferencia, no de un bundle exacto de reanudacion de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento matematico especializado en problemas del conjunto MATH-500.
- Razonamiento multi-paso mediante decodificacion por difusion con desruido por bloques.
- Soporte de evaluacion con multiples rollouts y busqueda a traves del evaluador opcional de CAPR (protocolo de inferencia separado).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible; el modelo base es de difusion, no de razonamiento autoregresivo con etiquetas think.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el adaptador sobre LLaDA-8B-Instruct con el entorno Linux/CUDA fijado y el evaluador del repositorio de codigo para verificar los valores de pass@1 reportados en el paper (37,9 % a 256 tokens y 39,8 % a 512 tokens).
- Estudio de RL para modelos de difusion: emplear capr_state.json y td_value_head.pt en flujos de investigacion compatibles con CAPR para analizar el efecto del refinamiento de trayectoria sobre la politica LoRA.
- Evaluacion comparativa de decodificacion por difusion: usar el adaptador como referencia especializada en MATH-500 frente a decodificacion autorregresiva convencional, respetando el protocolo de bloque 32 y temperatura 0.
- Investigacion sobre especializacion por tarea: analizar como un adaptador LoRA de rango 128 sobre un modelo de difusion de 8B mejora el rendimiento en un dominio acotado sin reentrenar los pesos base.
- Experimentacion con busqueda multi-rollout: aplicar el evaluador opcional de CAPR para explorar si la busqueda sobre trayectorias de desruido mejora el pass@1 respecto a la decodificacion de un solo camino.
- Base para adaptadores derivados: partir de este checkpoint como inicializacion para nuevas tareas matematicas, teniendo en cuenta que no es un checkpoint CAPR multitarea de proposito general.

## Benchmarks y rendimiento

Resultados reportados en el paper para este checkpoint, con decodificacion de difusion de un solo camino, temperatura 0, longitud de bloque 32 y pasos de desruido iguales a la mitad de la longitud de generacion:

| Protocolo | 256 tokens generados | 512 tokens generados |
|---|---:|---:|
| Pass@1 determinista zero-shot (%) | 37,9 | 39,8 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base LLaDA-8B-Instruct en BF16 requiere del orden de 16 GB solo para pesos, mas memoria para activaciones y cache de desruido.
- GPU recomendadas: no especificadas en la informacion disponible; el repositorio de codigo exige un entorno Linux/CUDA fijado.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 8B en BF16 no cabe en GPU de consumo de gama media sin cuantizacion, y el adaptador se publica en BF16.
- Opciones de despliegue: carga mediante transformers y peft con trust_remote_code=True; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la model card advierte que model.generate() autorregresivo no es el protocolo de decodificacion por difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA math adapter CAPR (este) | Adaptador LoRA sobre 8B | no disponible | MATH-500 | MIT (adaptador) | Hugging Face |
| GSAI-ML/LLaDA-8B-Instruct | 8B | no disponible | Proposito general (instruct) | MIT | Hugging Face |
| Otros checkpoints CAPR de la coleccion | Adaptadores sobre 8B | no disponible | Distintas tareas | MIT | Hugging Face (coleccion capr-checkpoints) |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo independiente: requiere cargar los pesos base de GSAI-ML/LLaDA-8B-Instruct por separado.
- Especializado exclusivamente en MATH-500; no es un checkpoint CAPR multitarea de proposito general.
- Solo soporta ingles segun la model card.
- Los modelos de investigacion pueden producir razonamiento incorrecto y no deben usarse como autoridad no verificada en entornos de alto riesgo.
- Los resultados dependen del prompt, el parser, la particion del dataset, el calendario de decodificacion y el presupuesto de tokens.
- trust_remote_code=True ejecuta la implementacion del repositorio del modelo base; conviene revisar el codigo y fijar una revision auditada para despliegue.
- El archivo auxiliar td_value_head.pt debe cargarse solo desde fuentes de confianza y con un loader weights-only adecuado.
- La release no incluye estado completo de entrenamiento (optimizador, scheduler, RNG, logs, snapshot de anclaje); no debe tratarse como reanudacion exacta.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos mas alla de la advertencia general de la model card.
- Licencia MIT para el adaptador; los pesos base conservan sus terminos upstream (MIT para LLaDA dense, Apache-2.0 para LLaDA-MoE).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/anantk/llada_math_adapter_capr
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Codigo y evaluacion: https://github.com/infusion-zero-edit/CAPR
- Coleccion de checkpoints CAPR: https://huggingface.co/collections/anantk/capr-checkpoints-6a1da89dcff89db09a7400ab
