# DaeZZangE/Qwen2.5-7B-IF-RLVR

## Resumen

Qwen2.5-7B-IF-RLVR es un checkpoint de investigacion afinado a parametros completos en BF16 sobre Qwen2.5-7B Base, publicado por el usuario DaeZZangE en Hugging Face. El objetivo es el seguimiento estricto de instrucciones (instruction following) mediante aprendizaje por refuerzo con recompensas verificables (RLVR, Reinforcement Learning with Verifiable Rewards) usando GRPO como algoritmo de optimizacion. El modelo actua como "profesor" de seguimiento de instrucciones en un experimento de destilacion o estudio comparativo, no como un modelo de proposito general.

El checkpoint corresponde al paso de optimizador 300 de un entrenamiento que uso 6.000 prompts distintos extraidos de un subconjunto piloto de 10.000 prompts del dataset nvidia/Nemotron-RL-instruction_following, con 32 rollouts por prompt y 20 prompts por paso. El formato de salida esperado es una respuesta que termina con un bloque de respuesta etiquetado (etiquetas answer), verificable de forma automatica.

Su relevancia es metodologica: documenta un pipeline reproducible de RLVR sobre un modelo de 7.600 millones de parametros con evaluacion en IFEval (78,19% de precision estricta) e IFBench (50,00%), con un diseno experimental que separa la recompensa de formato de la de precision. La licencia Apache 2.0 y la disponibilidad en safetensors BF16 facilitan su inspeccion y reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-7B Base |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el checkpoint se publica en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (el prompt guardado procede del repositorio RLCR, licencia MIT) |
| Formato de pesos | safetensors (cuatro shards, con indice) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-7B Base: un transformer decoder-only con atencion causal, inicializado desde la revision `d149729398750b98c0af14eb82c78cfe92750796` de Qwen/Qwen2.5-7B. El ajuste es de parametros completos (full-parameter) en precision BF16 y no emplea LoRA ni adaptadores. El modelo utiliza el prompt "GEN" del repositorio RLCR, que solicita una respuesta que termine en un bloque de respuesta (etiquetas answer); una respuesta de confianza separada no forma parte de esta salida primaria.

El entrenamiento emplea el entrenador GRPO de referencia adaptado para verificacion de instrucciones. Datos y hiperparametros: 6.000 prompts distintos de un subconjunto piloto de 10.000 prompts muestreado con semilla; 32 rollouts por prompt; 20 prompts por paso; semilla 43; tasa de aprendizaje 1e-6 con 25 pasos de calentamiento; gradient checkpointing; un unico paso efectivo de promediado de gradientes; DeepSpeed ZeRO-2 hasta el paso 100 y ZeRO-1 a partir de entonces. La recompensa de precision y la de formato tienen peso 0,5 cada una, con pesos auxiliares de 1e-6. El presupuesto de entrenamiento se eligio a partir de la precision en la validacion retenida de Nemotron a intervalos de 50 pasos hasta el paso 300, sin usar benchmarks externos para seleccionar checkpoints. El repositorio incluye `input.json` con la plantilla de mensajes, el prefijo de generacion y los ajustes del tokenizador necesarios para reproducir la inferencia sin codigo remoto.

## Capacidades

- Generacion de texto en formato conversacional con plantilla de chat de Qwen.
- Seguimiento estricto de instrucciones con restricciones explicitas (formato, palabras clave, longitud, estructura).
- Generacion de respuestas estructuradas con bloque final de respuesta delimitado por etiquetas answer.
- Razonamiento multi-paso orientado a la verificacion de restricciones, entrenado con recompensas verificables.
- Evaluacion bajo decodificacion voraz (greedy decoding) hasta 2.048 tokens nuevos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible; no se documenta entrenamiento para ello.
- Capacidades de vision, audio u otras modalidades: no disponibles (modelo solo de texto).

## Casos de uso

- Evaluacion comparativa de metodos de RLVR: actuar como checkpoint de referencia ("profesor") frente a un modelo base afinado con un metodo distinto, usando la misma revision de partida y la misma validacion retenida de Nemotron. Es adecuado porque el entrenamiento y el presupuesto de pasos estan documentados y son reproducibles.
- Investigacion sobre recompensas verificables en formato de respuesta: analizar como el bloque de respuesta etiquetado mejora la verificabilidad automatica de cumplimiento de restricciones. Encaja por el diseno explicito de recompensa de formato con peso 0,5.
- Validacion de pipelines de extraccion y verificacion de respuestas: usar el modelo como generador de respuestas estructuradas para probar parsers que extraen el contenido del bloque de respuesta y comprueban restricciones. El script de inferencia documentado ya implementa esa extraccion con expresiones regulares.
- Deteccion de fallos de verificacion en evaluadores automaticos: servir como caso de estudio para observar respuestas que cumplen las restricciones pero son irrelevantes o incompletas (87 de las 423 respuestas correctas de IFEval tuvieron cinco tokens o menos), mostrando los limites de las recompensas basadas solo en restricciones.
- Base para destilacion en modelos pequenos: utilizar este checkpoint como fuente de datos o como profesor de seguimiento de instrucciones en un proceso de destilacion, siempre que se filtre la calidad de las respuestas antes de usarlas.
- Reproduccion de experimentos academicos: el repositorio incluye configuracion, ajustes de generacion, tokenizador y `input.json`, lo que permite reproducir exactamente el protocolo de evaluacion con greedy decoding y hasta 2.048 tokens nuevos.
- Fine-tuning posterior para tareas concretas de instrucciones: punto de partida con licencia Apache 2.0 sobre una base Qwen2.5-7B conocida, util como inicializacion cuando el objetivo principal es el cumplimiento de restricciones de formato.

## Benchmarks y rendimiento

| Dataset | Prompts | Precision estricta |
|---|---:|---:|
| IFEval | 541 | 78,19% |
| IFBench | 300 | 50,00% |
| Validacion retenida de Nemotron | 1.000 | 65,60% |

Resultados de una unica ejecucion tras la exportacion, con decodificacion voraz y hasta 2.048 tokens nuevos. Las restricciones se comprueban unicamente dentro de la respuesta extraida; los fallos de formato o de extraccion cuentan como incorrectos y todas las restricciones deben cumplirse.

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos similares, ni datos de MMLU, HumanEval, GSM8K u otras tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo de pesos (7.615.616.512 parametros a 2 bytes), mas memoria de activaciones y KV cache; en la practica, alrededor de 16-18 GB con contextos moderados.
- GPU recomendadas en BF16: A100 de 40/80 GB, H100 de 80 GB. En GPUs de consumo, RTX 4090 (24 GB) cabe en BF16 para contextos moderados; RTX 3090 (24 GB) tambien.
- GPUs de consumo con menos VRAM: requieren cuantizacion a 8 bits o 4 bits, no disponible en la informacion proporcionada (el checkpoint solo se publica en BF16).
- Opciones de despliegue: Transformers (probado por el autor, con `device_map="auto"` y `torch.bfloat16`), ademas de la compatibilidad declarada con text-generation-inference y endpoints. El pipeline es text-generation y no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen2.5-7B-IF-RLVR (este) | 7,6 B | no disponible | IFEval 78,19%; IFBench 50,00%; Nemotron held-out 65,60% | Apache 2.0 | Checkpoint RLVR en paso 300, formato de respuesta etiquetado |
| Qwen/Qwen2.5-7B Base | 7,6 B | no disponible | no disponible | Apache 2.0 | Modelo de partida sin ajuste de instrucciones |
| Qwen2.5-7B-Instruct | 7,6 B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Alternativa ajustada de proposito general; no comparable directamente en protocolo RLVR |
| Solo modelos de 7 B con RLVR documentado | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas comparables en la informacion proporcionada |

No disponible mas alla de lo indicado: los datos de Qwen2.5-7B-Instruct y de posibles alternativas RLVR no se han obtenido en esta busqueda.

## Limitaciones y advertencias

- El verificador mide restricciones explicitas; puede recompensar contenido incompleto o irrelevante. 87 de las 423 respuestas correctas de IFEval tuvieron cinco tokens o menos.
- Hay que inspeccionar por separado la calidad de las respuestas antes de usar el modelo como profesor; el cumplimiento de formato no garantiza utilidad.
- Una confianza reportada puede estar mal calibrada; la confianza no forma parte de la respuesta primaria y corresponde a un experimento separado.
- El checkpoint no ha sido evaluado para despliegue de proposito general: no hay mediciones de razonamiento, matematicas, codigo o seguridad.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del formato de instrucciones.
- El modelo tiene un formato de salida rigido (bloque de respuesta con etiquetas answer) que requiere la plantilla exacta de `input.json`; usarlo con otra plantilla puede degradar resultados.
- Restricciones de licencia: pesos bajo Apache 2.0 y texto del prompt bajo licencia MIT (repositorio RLCR), con archivos `LICENSE` y `LICENSE-RLCR` en el repositorio; el uso comercial no esta prohibido por la licencia declarada, pero la falta de evaluacion general desaconseja su uso en produccion sin validacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- El checkpoint es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; estado de mantenimiento no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DaeZZangE/Qwen2.5-7B-IF-RLVR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio RLCR (prompt GEN, licencia MIT): https://github.com/damanimehul/RLCR/tree/be2624b1753d738b9552df4dd6d50ac33b3668ee
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following
- Dataset de evaluacion IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset de evaluacion IFBench: https://huggingface.co/datasets/allenai/IFBench_test
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
