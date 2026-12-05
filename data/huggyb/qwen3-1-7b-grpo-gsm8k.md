# Huggyb/qwen3-1.7b-grpo-gsm8k

## Resumen

qwen3-1.7b-grpo-gsm8k es un ajuste fino del modelo Qwen/Qwen3-1.7B realizado por el usuario Huggyb mediante aprendizaje por refuerzo con Group Relative Policy Optimization (GRPO) sobre el conjunto de datos GSM8K de problemas aritmeticos de primaria. El objetivo no es crear un modelo generalista, sino demostrar que una cantidad muy pequena de entrenamiento por refuerzo (100 pasos, 400 preguntas, aproximadamente el 5% de una epoca) puede mejorar de forma sustancial el razonamiento matematico de un modelo pequeno cuando se le impone un formato de respuesta estricto.

El modelo mantiene la arquitectura transformer densa de Qwen3-1.7B, con 1.720.574.976 parametros totales y licencia Apache 2.0. La innovacion principal reside en el entrenamiento: GRPO aprende exclusivamente a partir de una funcion de recompensa que premia el formato correcto (etiquetas think y answer) y la coincidencia del numero final con la respuesta verdadera, sin trazas de razonamiento etiquetadas. El resultado es un salto de 56,7% a 79,9% de exactitud en GSM8K con un presupuesto fijo de 1024 tokens.

Es relevante ahora porque ejemplifica una via de bajo coste (unas 4 horas y 20 minutos en una sola A100 de 40 GB) para especializar modelos pequenos en tareas de razonamiento con formato controlado, un patron cada vez mas habitual en pipelines de agentes que necesitan salidas parseables y verificables. No obstante, su alcance es deliberadamente limitado: solo ingles, solo GSM8K y sin evaluacion fuera de ese conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajustado con GRPO |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en bf16 en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1,72 mil millones de parametros con modo de pensamiento (thinking mode) activado por defecto en su plantilla de chat. Sobre esa base se aplica un ajuste fino completo (full fine-tuning) con GRPO mediante `GRPOTrainer` de TRL 1.18.2, Transformers 5.24.0 y PyTorch 2.14.1. El entrenamiento consta de 100 pasos, con 4 preguntas por paso y 8 generaciones por pregunta, longitud maxima de completion de 1024 tokens, learning rate de 1e-6 con decaimiento lineal, temperatura 1.0 y precision bf16 con gradient checkpointing. Todo el proceso se ejecuto en una unica A100-SXM4 de 40 GB en aproximadamente 4 horas y 20 minutos, de las cuales cerca del 70% correspondio a evaluacion durante el entrenamiento.

La innovacion tecnica clave es la funcion de recompensa, compuesta por dos terminos: +0,5 si la salida respeta exactamente el formato con etiquetas think y answer (y -0,5 en caso contrario), y +1,0 si el numero dentro de answer coincide con la verdad de referencia (y -1,0 en caso contrario). No se usan trazas de razonamiento etiquetadas ni supervision directa sobre el proceso de pensamiento. El autor documenta que el entrenamiento se estanco hacia el paso 50: en el paso 100 las 8 generaciones de cada grupo recibian la misma recompensa, por lo que la senal de aprendizaje se agoto y GSM8K resulto demasiado facil con esa configuracion. Tambien se observo que el presupuesto de tokens es determinante: sin entrenamiento, el modelo base obtiene 30,6% con 512 tokens y 56,7% con 1024, porque el modo de pensamiento de Qwen3 suele agotar los 512 tokens antes de responder.

## Capacidades

- Generacion de texto y razonamiento aritmetico paso a paso sobre problemas verbales de primaria en ingles.
- Salida estructurada y parseable: razonamiento dentro de etiquetas think y respuesta final dentro de etiquetas answer, con el numero desnudo (sin unidades, simbolos ni comas).
- Mejora sustancial de la tasa de formato correcto: del 36,4% en el modelo base al 84,5% en este ajuste, con el mismo presupuesto de 1024 tokens.
- Razonamiento de un solo turno orientado a resolucion de problemas; el entrenamiento se realizo con un system prompt fijo que debe reproducirse.
- Soporte multilingue: no, unicamente ingles segun la model card y los tags.
- Tool calling / function calling: no documentado ni entrenado para ello.
- Capacidades de agente o razonamiento multi-paso mas alla de la cadena interna de pensamiento: no documentadas.
- Capacidades especiales adicionales (vision, audio): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de RL para matematicas: sirve como referencia reproducible para medir cuanto mejora un modelo de 1,7B con GRPO y una funcion de recompensa basada en formato y exactitud, con hiperparametros y hardware documentados.
- Generacion de cadenas de razonamiento verificables: el formato con etiquetas think y answer permite extraer programaticamente la respuesta final y auditar el razonamiento intermedio en pipelines de validacion automatica.
- Prototipado de tutores de matematicas de primaria: dado su dominio acotado (aritmetica verbal en ingles), puede emplearse en demos de resolucion paso a paso donde el coste de inferencia importa mas que la cobertura general.
- Benchmark interno de modelos pequenos: con 1,7B de parametros y pesos safetensors, es sencillo de desplegar en entornos de comparacion junto a otros ajustes de Qwen3 para medir exactitud en GSM8K bajo un presupuesto fijo de tokens.
- Generacion de datos sinteticos de razonamiento: las salidas bien formateadas pueden filtrarse por formato y por coincidencia con la respuesta para construir conjuntos de entrenamiento o de evaluacion en dominios aritmeticos.
- Pruebas de robustez frente a truncamiento: el hecho de que cerca del 15% de las completaciones se corten a 1024 tokens lo convierte en un caso util para estudiar el efecto del presupuesto de tokens y del modo de pensamiento en la fiabilidad de la respuesta.
- Entornos con recursos limitados: al caber en una sola GPU de 40 GB para entrenamiento y ser pequeno para inferencia, es adecuado para laboratorios con hardware modesto que quieran reproducir experimentos de RL.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Presupuesto de tokens | Tasa de formato correcto | Exactitud GSM8K (test, greedy) |
|---|---|---|---|
| Qwen3-1.7B (base) | 1024 | 36,4% | 56,7% |
| qwen3-1.7b-grpo-gsm8k | 1024 | 84,5% | 79,9% |
| Qwen3-1.7B (base) | 512 | no disponible | 30,6% |

Evaluacion sobre el conjunto de test completo de GSM8K (1.319 problemas) con decodificacion greedy y el system prompt indicado en la model card. La mejora atribuida al entrenamiento GRPO es de +23,2 puntos de exactitud con el presupuesto fijado en 1024 tokens. No se han publicado resultados en otros benchmarks (MMLU, HumanEval, MATH u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16 para los pesos (1,72B parametros), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits alrededor de 2 GB y en 4 bits alrededor de 1,2 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 en consumer (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en bf16 y en practicamente cualquier GPU moderna con cuantizacion.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (el tag indica compatibilidad con endpoints), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Entrenamiento: el autor lo ejecuto en 1x A100-SXM4 40GB durante unas 4 horas y 20 minutos con full fine-tuning y gradient checkpointing.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-grpo-gsm8k | 1,72B | no disponible | 79,9% (1024 tokens) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | no disponible | 56,7% (1024 tokens) | Apache 2.0 | Hugging Face |
| Alternativas de razonamiento matematico de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos concretos es contra el modelo base, documentada por el propio autor. No se dispone de resultados de otros ajustes de Qwen3-1.7B orientados a GSM8K en la informacion proporcionada, por lo que no es posible establecer una comparativa con terceros sin inventar cifras.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre GSM8K (problemas aritmeticos verbales en ingles); no hay evaluacion en otros benchmarks ni en matematicas mas dificiles.
- Cerca del 15% de las completaciones del conjunto de test se truncan a 1024 tokens; un `max_new_tokens` mayor podria mitigarlo, pero no se ha validado.
- Los resultados dependen del system prompt exacto y de la plantilla de chat por defecto de Qwen3 con el modo de pensamiento activado; cambiar cualquiera de los dos puede degradar el formato y la exactitud.
- Los numeros provienen de una unica ejecucion de entrenamiento, por lo que existe varianza entre ejecuciones no cuantificada.
- Riesgo de alucinacion en problemas fuera de distribucion: al ser un ajuste estrecho sobre un dominio acotado, puede producir razonamientos plausibles con respuestas incorrectas en enunciados mas complejos.
- Sesgos conocidos: no documentados por el autor; al heredar el modelo base, es previsible que arrastre los sesgos de Qwen3-1.7B, pero no se han medido.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base Qwen3-1.7B y de los datos GSM8K para el caso de uso concreto.
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados declarados.
- No soporta otros idiomas distintos del ingles ni dispone de capacidades de tool calling o de agente documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Huggyb/qwen3-1.7b-grpo-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Codigo, analisis completo del entrenamiento y hallazgos de TensorBoard: https://github.com/SaurabhKumbhar24/Math-Reasoning-RL
