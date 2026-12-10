# anantk/llada_gsm8k_adapter_capr

## Resumen

`anantk/llada_gsm8k_adapter_capr` es un adaptador LoRA de tipo PEFT publicado por el usuario anantk, asociado al metodo CAPR (Cached-Amortized Path Refinement) descrito en el articulo "Read the Trace, Steer the Path: Trajectory-Aware Reinforcement Learning for Diffusion Language Models". No es un modelo autonomo: se aplica sobre el modelo base GSAI-ML/LLaDA-8B-Instruct, un modelo de difusion de 8.000 millones de parametros orientado a generacion de texto mediante decodificacion no autorregresiva.

El adaptador esta especializado en una unica tarea: resolver problemas aritmeticos de GSM8K en ingles. El repositorio incluye los pesos LoRA en safetensors, los assets del tokenizador y un estado auxiliar de CAPR (`capr_state.json` y `td_value_head.pt`) para flujos de investigacion compatibles. Su relevancia es acotada: sirve como checkpoint reproducible de los resultados del articulo sobre LLaDA-8B-Instruct, no como modelo de proposito general.

La publicacion es reciente (diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, y un tamano de repositorio de 0,3 GB. La licencia del adaptador es MIT; los pesos base no se redistribuyen y conservan sus terminos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusion LLaDA-8B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (adaptador); pesos base con sus terminos upstream (MIT para LLaDA denso) |
| Formato de pesos | safetensors (PEFT LoRA), mas `capr_state.json` y `td_value_head.pt` |
| Rango / alpha LoRA | 128 / 64 |
| Dtype de tensores | BF16 |
| Modelo base | GSAI-ML/LLaDA-8B-Instruct |
| Tarea | GSM8K |

## Arquitectura y entrenamiento

El adaptador se monta sobre LLaDA-8B-Instruct, un modelo de difusion para texto que genera mediante denoising por bloques en lugar de decodificacion autorregresiva token a token. El adaptador en si es un LoRA de rango 128 y alpha 64, almacenado en BF16, que modifica la politica del modelo base para la tarea GSM8K.

El metodo CAPR (Cached-Amortized Path Refinement) se presenta en el articulo como un esquema de aprendizaje por refuerzo consciente de la trayectoria para modelos de difusion. El repositorio incluye un estado auxiliar (`capr_state.json`) y una cabeza de valor (`td_value_head.pt`) utilizados en flujos de investigacion CAPR; la evaluacion estandar de un solo camino emplea unicamente la politica LoRA, no el critico. El autor indica explicitamente que no se incluyen particiones de optimizador, estado de scheduler/RNG, argumentos de entrenamiento serializados ni el snapshot grande de anclaje de competencia, por lo que se trata de una release de inferencia y no de un bundle exacto de reanudacion de entrenamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset mas alla de GSM8K.

## Capacidades

- Resolucion de problemas aritmeticos de GSM8K en ingles mediante decodificacion por difusion.
- Generacion de cadenas de razonamiento paso a paso (el articulo trata el refinamiento de trayectorias de razonamiento).
- Decodificacion por difusion con longitud de bloque 32 y pasos de denoising iguales a la mitad de la longitud de generacion, segun el protocolo del articulo.
- Evaluacion multi-rollout y de busqueda mediante el evaluador opcional de CAPR (protocolo de inferencia distinto al de un solo camino).
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el adaptador sobre LLaDA-8B-Instruct con el entorno Linux/CUDA fijado y el evaluador del repositorio de codigo para verificar el pass@1 reportado en el articulo (82,4 % en GSM8K).
- Estudio de decodificacion por difusion: comparar el comportamiento de la politica LoRA frente a la linea base LLaDA-8B-Instruct en tareas de razonamiento aritmetico, manteniendo el mismo protocolo de decodificacion (temperatura 0, bloque 32).
- Investigacion en RL para modelos de difusion: reutilizar `capr_state.json` y `td_value_head.pt` en flujos CAPR compatibles para experimentos de refinamiento de trayectorias.
- Evaluacion de robustez de parsers: el autor advierte que los resultados dependen del prompt, el parser, el split del dataset, el calendario de decodificacion y el presupuesto de tokens; el adaptador sirve para medir esa sensibilidad en GSM8K.
- Docencia y formacion: ejemplo practico de adaptacion PEFT sobre un modelo de difusion no autorregresivo, con un caso de uso acotado y metricas claras.
- Pruebas de integracion de PEFT: validar pipelines que cargan adaptadores LoRA con `trust_remote_code=True` sobre modelos con implementacion remota, revisando y fijando la revision del codigo base.

## Benchmarks y rendimiento

Resultados reportados en el articulo para este checkpoint (protocolo de un solo camino, temperatura 0, longitud de bloque 32, pasos de denoising iguales a la mitad de la longitud de generacion):

| Protocolo | 256 tokens generados | 512 tokens generados |
|---|---:|---:|
| Pass@1 determinista zero-shot (%) | 82,4 | 82,4 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (MMLU, HumanEval, etc.).

## Requisitos de hardware

- El adaptador pesa 0,3 GB, pero requiere cargar el modelo base LLaDA-8B-Instruct (8.000 millones de parametros) en BF16, lo que implica del orden de 16 GB solo para pesos, mas overhead de activaciones y estado de difusion.
- VRAM estimada para inferencia en BF16: no disponible con precision; por el tamano del base, se necesita una GPU con al menos 24 GB para un ajuste ajustado y 40-80 GB para margenes comodos.
- GPU recomendadas: A100 (40/80 GB) o H100 para el protocolo completo; RTX 4090 (24 GB) podria ser insuficiente en BF16 sin cuantizacion, no confirmado en la informacion disponible.
- Despliegue: el autor indica un entorno Linux/CUDA fijado y el evaluador del repositorio de codigo; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador, y se advierte que `model.generate()` autorregresivo estandar no es el protocolo de decodificacion por difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (CAPR sobre LLaDA-8B-Instruct) | 8.000 M (base) | no disponible | GSM8K | MIT (adaptador) | Hugging Face, 0 descargas |
| GSAI-ML/LLaDA-8B-Instruct (base) | 8.000 M | no disponible | Generacion general | MIT (LLaDA denso) | Hugging Face |
| Alternativas de razonamiento aritmetico de 7-8B | no disponible | no disponible | GSM8K | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos comparables para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar GSAI-ML/LLaDA-8B-Instruct por separado.
- Especializado exclusivamente en GSM8K; no es un checkpoint CAPR multitarea de proposito general.
- Solo ingles.
- El autor advierte que estos modelos de investigacion pueden producir razonamiento incorrecto y no deben usarse como autoridad no supervisada en entornos de alto riesgo.
- Los resultados dependen del prompt, el parser, el split del dataset, el calendario de decodificacion y el presupuesto de tokens; no son directamente comparables entre protocolos.
- `trust_remote_code=True` ejecuta la implementacion del repositorio base: hay que revisar el codigo y fijar una revision auditada para produccion.
- Cargar `td_value_head.pt` solo desde fuentes de confianza y con un loader weights-only adecuado.
- No es un bundle exacto de reanudacion de entrenamiento: no incluye optimizador, scheduler/RNG, argumentos serializados ni el snapshot de anclaje de competencia.
- Riesgo de sesgos y alucinacion no cuantificado en la informacion disponible.
- Uso comercial permitido por la licencia MIT del adaptador, sujeto a los terminos upstream de los pesos base.

## Enlaces

- Hugging Face: https://huggingface.co/anantk/llada_gsm8k_adapter_capr
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Codigo y evaluacion: https://github.com/infusion-zero-edit/CAPR
- Coleccion de checkpoints CAPR: https://huggingface.co/collections/anantk/capr-checkpoints-6a1da89dcff89db09a7400ab
