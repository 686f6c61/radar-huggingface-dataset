# jalesfeva/qwen3-4b-gsm8k-wc-lora

## Resumen

`jalesfeva/qwen3-4b-gsm8k-wc-lora` es un adaptador LoRA de rango 32 publicado por el usuario jalesfeva sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito es mejorar el rendimiento en razonamiento matematico de tipo GSM8K mediante un entrenamiento de refuerzo offline (GRPO) combinado con una recompensa compuesta que premia tanto la respuesta correcta como la calidad del razonamiento segun cuatro politicas de "math_quality" del sistema White Circle.

El adaptador se entrena sobre 1.000 prompts de entrenamiento de GSM8K, con 8 completaciones muestreadas por prompt (8.000 completaciones puntuadas) y 1.000 pasos de optimizador. La recompensa combina un 1.0 por coincidencia exacta del valor final en `\boxed{}` con el gold answer, mas un 0.5 multiplicado por la fraccion de politicas de calidad que no marcan la completacion. El entrenamiento se ejecuto en una unica GPU B200 en Modal durante 2.375 segundos.

El resultado reportado es un incremento en exact match del 84,4% al 91,6% en 500 items de test de GSM8K, con 42 preguntas que pasan de incorrectas a correctas y 6 de correctas a incorrectas (McNemar p = 1.0e-7). Es relevante como ejemplo de aplicacion de GRPO offline con recompensas compuestas a un modelo pequeno (4B) para una tarea acotada de matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (rank 32, alpha 64) sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador sobre modelo base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el adaptador; max 512 prompt / 768 completion tokens en entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones q/k/v/o y gate/up/down del modelo base Qwen3-4B-Instruct-2507. Se entrena con el trainer de GRPO offline de Halo sobre 1.000 prompts de entrenamiento de GSM8K, generando 8 completaciones por prompt (8.000 completaciones puntuadas en total). La funcion de recompensa combina coincidencia exacta del ultimo valor en `\boxed{...}` contra el gold answer (peso 1.0) con un termino de calidad (0.5 multiplicado por la fraccion de cuatro politicas `math_quality` de White Circle que no marcan la completacion: respuesta final en caja, razonamiento terminado, sin rechazo injustificado, sin repeticion degenerada), evaluado a traves de la API de eventos de White Circle.

El entrenamiento usa perdida DAPO, learning rate 1e-5, 1.000 pasos de optimizador, maximo de 512 tokens de prompt y 768 de completacion, y se ejecuto en una B200 en Modal durante 2.375 segundos. Se parte de un clon limpio de la rama publica `ft-hf-big`. La evaluacion se realiza con decodificacion greedy y la misma plantilla de prompt, con coincidencia exacta de cadena tras eliminar comas y simbolos `$`.

## Capacidades

- Razonamiento matematico de nivel GSM8K: resuelve problemas aritmeticos de varios pasos y produce la respuesta final en formato `\boxed{}`.
- Generacion de razonamiento estructurado: el entrenamiento con politicas de calidad fomenta completaciones con razonamiento terminado y sin repeticion degenerada.
- Formato de respuesta controlado: la recompensa incentiva que la respuesta final quede encerrada en `\boxed{...}`.
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507 (generacion de texto, instrucciones, codigo basico), aunque el adaptador esta especializado en matematicas.
- Tool calling / function calling: no disponible de forma especifica para el adaptador; depende del modelo base.
- Soporte de agentes y multi-step reasoning: no documentado para el adaptador.
- Capacidades multilingues: no documentadas para el adaptador.
- Capacidades especiales (vision, audio, thinking mode): no documentadas para el adaptador.

## Casos de uso

- Evaluacion de tecnicas de RL sobre modelos pequenos: sirve como referencia reproducible para estudiar como GRPO offline con recompensas compuestas mejora un modelo de 4B en una tarea acotada, con codigo y dataset publicados.
- Resolucion de problemas aritmeticos en pipelines educativos: el adaptador puede integrarse en un sistema de tutoria que resuelva problemas de primaria y secundaria y muestre el razonamiento paso a paso con la respuesta en `\boxed{}`.
- Generacion de datos sinteticos de matematicas: al producir razonamientos estructurados y respuestas en formato fijo, puede usarse para generar pares problema-solucion verificables por expresion regular.
- Benchmarking interno de adaptadores LoRA: sirve como baseline para comparar otras estrategias de recompensa o de entrenamiento sobre Qwen3-4B en GSM8K.
- Filtrado de calidad de razonamientos: las politicas `math_quality` empleadas en el entrenamiento pueden reutilizarse como criterio para puntuar y filtrar salidas de otros modelos en tareas de matematicas.
- Prototipado de asistentes de calculo verificable: el formato de respuesta en caja facilita la extraccion automatica y la validacion contra un solucionario, util en entornos de evaluacion automatizada.

## Benchmarks y rendimiento

Evaluacion sobre 500 items de test de GSM8K, decodificacion greedy, misma plantilla de prompt, coincidencia exacta tras eliminar comas y `$`:

| Modelo | Correctas | Exact match |
|---|---:|---:|
| Qwen3-4B-Instruct-2507 (base) | 422/500 | 0,844 |
| Este adaptador | 458/500 | 0,916 |

Transiciones: 42 items pasan de incorrectos a correctos y 6 de correctos a incorrectos. McNemar p = 1.0e-7. Los conjuntos de entrenamiento y test no se solapan. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el adaptador se aplica sobre Qwen3-4B-Instruct-2507, cuyo peso en fp16 ronda los 8 GB y en cuantizacion de 4 bits alrededor de 2,5-3 GB (estimacion orientativa, no confirmada en la informacion).
- GPU de entrenamiento: una B200 en Modal (2.375 s para 1.000 pasos).
- GPU recomendadas para inferencia: no documentadas; por tamano del modelo base, cabe en GPUs consumer con suficiente VRAM (por ejemplo, RTX 4090 en fp16 o GPUs con 8 GB o mas en cuantizacion).
- Despliegue: al ser un adaptador PEFT, se carga junto al modelo base con la libreria `peft`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-4B-Instruct-2507) | 4B (base) | no disponible | 0,916 (500 items) | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0,844 (500 items) | apache-2.0 | Hugging Face |
| Otros adaptadores LoRA para GSM8K sobre Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado unicamente para GSM8K; puede degradar el rendimiento en otras tareas respecto al modelo base.
- Regresion en algunos items: 6 preguntas que el modelo base acertaba pasan a ser incorrectas con el adaptador.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; el formato `\boxed{}` no garantiza correccion.
- Limitaciones de contexto: el entrenamiento uso maximo 512 tokens de prompt y 768 de completacion; no se documenta el comportamiento con contextos mas largos.
- Idiomas: no documentados para el adaptador.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Caveat de produccion: al ser un adaptador PEFT, requiere cargar el modelo base y la libreria `peft`; no se documenta soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/jalesfeva/qwen3-4b-gsm8k-wc-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/jalesfeva/gsm8k-halo-wc
- Writeup: https://huggingface.co/spaces/jalesfeva/qwen3-gsm8k-wc
- Codigo: https://github.com/jalesfevas/halo/tree/ft-hf/competition/ft_qwen
- Halo: https://github.com/whitecircle/halo/tree/competition
- X post: https://x.com/jalesfevaz/status/2130178301524426966
