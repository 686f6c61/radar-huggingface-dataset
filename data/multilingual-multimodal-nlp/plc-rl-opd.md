# Multilingual-Multimodal-NLP/PLC-RL-OPD

## Resumen

PLC-RL-OPD es un modelo de lenguaje causal derivado de Qwen2.5-7B-Instruct, desarrollado por el grupo Multilingual-Multimodal-NLP, especializado en la generacion de codigo IEC 61131-3 Structured Text para automatas programables (PLC). El modelo parte de un ajuste fino supervisado (SFT) de parametros completos y se somete despues a un entrenamiento combinado de aprendizaje por refuerzo con recompensa ejecutable (GRPO) y destilacion autodirigida en politica (OPD) con referencia privilegiada. El resultado es un checkpoint de aproximadamente 7.600 millones de parametros almacenado en pesos BF16 completos, sin adaptadores LoRA.

La relevancia del modelo radica en su enfoque de evaluacion: las respuestas se compilan y ejecutan mediante un arnes MatIEC -> C -> GCC, de modo que la recompensa del entrenamiento y las metricas de evaluacion dependen de la ejecucion real del codigo generado, no de un juez LLM ni de reparaciones posteriores. Esto lo orienta a un dominio industrial muy concreto (programacion de PLC) donde la correccion sintactica y semantica es critica.

El modelo se distribuye bajo licencia Apache 2.0 y forma parte de una familia de cuatro variantes (SFT, RL, OPD y RL+OPD) entrenadas sobre el mismo corpus, lo que permite comparar el efecto de cada estrategia de post-entrenamiento. Su ventana de contexto almacenada es de 32.768 tokens, aunque la evaluacion se realizo con una extension YaRN en tiempo de ejecucion hasta 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en configuracion almacenada; 131.072 tokens en evaluacion mediante override YaRN en runtime |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos BF16 completos; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen2, con 7.615.616.512 parametros, inicializado desde Qwen2.5-7B-Instruct. El entrenamiento consta de dos fases. La primera es un SFT de parametros completos con ms-swift 3.12.6, precision BF16, ZeRO-2, dos GPU H20, una epoca (144 pasos), AdamW con tasa de aprendizaje 1e-5 y decaimiento coseno, longitud empaquetada de 3.072 tokens, perdida solo sobre el turno del asistente y semilla 42. El corpus contiene 10.000 ejemplos procedentes de 2.034 unidades de programa, divididos en 9.003 ejemplos de optimizacion y 997 de validacion; el 94,35% de los ejemplos (9.435) son cinco formas de tarea derivadas de 1.887 programas sinteticos controlados.

La segunda fase parte del checkpoint SFT final y aplica 128 pasos de optimizador de parametros completos con ms-swift 4.6.0, BF16, ZeRO-2, cuatro GPU H20, tasa de aprendizaje 5e-7 y semilla 15042. Combina la ventaja GRPO nativa basada en el paso de escenarios con destilacion autodirigida de referencia privilegiada con coeficiente 0,1. Para la destilacion, la politica de 7B actual mantiene una vista de profesor desacoplada condicionada a una referencia validada; GLM aporta el texto de referencia, no los logits de tokens. El subconjunto de post-entrenamiento congelado contiene 256 filas de 142 tareas de entrenamiento unicas (128 de referencia gold y 128 guiadas por GLM); solo 18 referencias GLM distintas superaron la validacion nativa antes de congelarse. Los brazos comparados comparten prompts ordenados, cuatro completions por prompt, tamano de lote global de secuencia 16, temperatura de rollout 0,8, top-p 0,95, limite de 8.192 tokens de completion y coeficiente KL de politica de referencia 0,01. Esta rama combinada parte directamente del SFT y no es una continuacion secuencial del checkpoint solo-RL.

## Capacidades

- Generacion de codigo IEC 61131-3 Structured Text para bloques de funcion (FUNCTION_BLOCK) y tipos de datos definidos por el usuario (DUT).
- Razonamiento sobre logica de control industrial: asignaciones por ciclo de scan, declaracion de variables y estructuras de programa.
- Generacion de codigo orientada a compilacion y ejecucion real mediante el arnes MatIEC -> C -> GCC.
- Capacidades conversacionales heredadas de Qwen2.5-7B-Instruct (chat multi-turno mediante plantilla de chat).
- Capacidades multilingues heredadas del modelo base (no documentadas de forma especifica en la model card).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma especifica; el modelo esta orientado a una unica tarea de generacion de codigo.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de bloques de funcion PLC en produccion: el modelo produce Structured Text completo para FUNCTION_BLOCK con declaracion de entradas, salidas y variables, adecuado para integrarse en flujos de ingenieria de automatizacion donde el codigo debe compilar con MatIEC.
- Asistencia a ingenieros de control: dado un requisito textual (por ejemplo, asignar una salida en cada scan segun una entrada), el modelo genera el bloque correspondiente, reduciendo el tiempo de escritura manual de logica repetitiva.
- Generacion de codigo para tareas de dependencia y recuperacion: aunque con bajo rendimiento medido, el modelo puede abordar familias de tareas con dependencias entre bloques y recuperacion de estado, util en prototipado exploratorio.
- Aumento de datos para entrenamiento de modelos PLC: las variantes de la familia permiten generar pares requisito-codigo que alimenten corpus de SFT o evaluacion en dominios de automatizacion.
- Evaluacion comparativa de estrategias de post-entrenamiento: al compartir corpus y configuracion con PLC-SFT, PLC-RL y PLC-OPD, sirve como referencia para estudiar el efecto combinado de RL y destilacion en tareas de codigo verificable.
- Integracion en pipelines de CI para codigo PLC: el modelo puede generar candidatos de codigo que se compilen y ejecuten automaticamente con el arnes MatIEC/GCC antes de su revision, encajando en flujos de validacion automatizada.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Puntuacion media de escenario / 100 | Compila | Todos los escenarios pasan |
|---|---:|---:|---:|
| Composicion, 1.000 tareas | 86,24 | 918/1000 | 843/1000 |
| Dependencia/recuperacion, 150 tareas | 3,58 | 50/150 | 1/150 |

En el conjunto de 150 tareas de desafio, 20 respuestas alcanzaron el limite de tokens de salida y esos resultados se mantienen en las puntuaciones. La puntuacion promedia el porcentaje de escenarios superados por tarea; los fallos de compilacion o interfaz puntuan cero. El exito de tarea completa exige que pasen todos los escenarios. La evaluacion usa una respuesta por tarea, semilla 42, temperatura 0,7, top-p 0,8, top-k 20, penalizacion de repeticion 1,05, limite de salida de 8.192 tokens y contexto de 131.072 tokens mediante override YaRN en runtime. Los resultados corresponden a una unica semilla de entrenamiento y una unica semilla de decodificacion. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: el entrenamiento se realizo en GPU H20 (dos para SFT, cuatro para RL+OPD); para inferencia son adecuadas A100, H100, L40S o similares con 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo, RTX 3090 o RTX 4090) en BF16 con contextos contenidos; con cuantizacion a 8 o 4 bits cabria en GPU de 16 GB o menos, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM), text-generation-inference (tag text-generation-inference) y endpoints compatibles; vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| PLC-RL-OPD | 7,6B | 32.768 (131.072 con YaRN en evaluacion) | SFT + GRPO + OPD | Apache 2.0 | Hugging Face |
| PLC-SFT | 7,6B (derivado de Qwen2.5-7B-Instruct) | No disponible | SFT de parametros completos | Apache 2.0 | Hugging Face |
| PLC-RL | 7,6B (derivado de Qwen2.5-7B-Instruct) | No disponible | SFT + GRPO con recompensa ejecutable | Apache 2.0 | Hugging Face |
| PLC-OPD | 7,6B (derivado de Qwen2.5-7B-Instruct) | No disponible | SFT + OPD con referencia privilegiada | Apache 2.0 | Hugging Face |

Las cuatro variantes comparten modelo base, corpus y configuracion de evaluacion, por lo que la comparativa directa entre ellas es posible; no se dispone de resultados de benchmarks de las variantes companeras en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de dependencia y recuperacion: puntuacion media de 3,58/100 y solo 1 de 150 tareas con todos los escenarios superados, lo que desaconseja su uso sin supervision en logica con estado o dependencias complejas.
- El corpus de entrenamiento es mayoritariamente sintetico (94,35% de los ejemplos derivan de programas sinteticos controlados) y las filas no son aplicaciones industriales independientes, lo que limita la generalizacion a entornos reales.
- Solo 18 referencias GLM distintas superaron la validacion nativa antes de congelarse; las 128 filas guiadas se obtuvieron por repeticion, lo que reduce la diversidad del profesor.
- La configuracion almacenada mantiene 32.768 tokens de contexto sin override YaRN; la carga por defecto difiere de la configuracion usada en la evaluacion (131.072 tokens), por lo que los resultados pueden no reproducirse sin aplicar el override.
- El checkpoint es anterior a una aclaracion de redaccion sobre semantica de temporizadores usada en la evaluacion actual, lo que puede introducir discrepancias menores.
- Los resultados se basan en una unica semilla de entrenamiento y una unica semilla de decodificacion; no se documenta variabilidad entre semillas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque son esperables en un modelo de lenguaje de 7B.
- Idiomas soportados no documentados; el dominio principal es el codigo Structured Text, no el lenguaje natural multilingue.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia sobre la correccion del codigo generado en entornos de control reales; se recomienda validacion mediante compilacion y ejecucion antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL-OPD
- Dataset y evaluador PLC-Bench: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/PLC-Bench
- Modelo PLC-SFT: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-SFT
- Modelo PLC-RL: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL
- Modelo PLC-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-OPD
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
