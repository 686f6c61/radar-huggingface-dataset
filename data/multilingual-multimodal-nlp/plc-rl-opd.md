# Multilingual-Multimodal-NLP/PLC-RL-OPD

## Resumen

PLC-RL-OPD es un modelo de lenguaje de aproximadamente 7.600 millones de parametros especializado en la generacion de codigo IEC 61131-3 Structured Text para programacion de automatas programables (PLC). Lo desarrolla el equipo Multilingual-Multimodal-NLP y parte de Qwen/Qwen2.5-7B-Instruct, sobre el que aplica un ajuste completo de parametros en dos fases: primero SFT supervisado y despues un entrenamiento combinado de refuerzo con recompensa ejecutable (GRPO) y destilacion on-policy con referencia privilegiada (OPD).

Su relevancia radica en que la evaluacion no se basa en juicios de un LLM, sino en compilacion y ejecucion real del codigo generado mediante la cadena MatIEC -> C -> GCC, con repeticion de entradas fijas a un periodo de escaneo de 10 ms. El checkpoint se publica con pesos BF16 completos, sin adaptadores LoRA, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en configuracion almacenada; 131.072 tokens en evaluacion mediante override de YaRN en tiempo de ejecucion |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, pesos completos) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen2, con 7,6 B de parametros, ajustado a parametros completos (sin LoRA ni fusion de adaptadores). El corpus de entrenamiento contiene 10.000 ejemplos procedentes de 2.034 unidades de programa, divididos en 9.003 ejemplos de optimizacion y 997 de validacion; 9.435 ejemplos (94,35 %) son cinco formas de tarea derivadas de 1.887 programas sinteticos controlados.

La fase SFT se ejecuto con ms-swift 3.12.6, precision BF16, ZeRO-2, dos GPU H20, una epoca (144 pasos), AdamW con learning rate 1e-5 y decaimiento coseno, longitud empaquetada de 3.072, perdida solo en turnos del asistente y semilla 42. La segunda fase parte del checkpoint SFT final y aplica 128 pasos completos de optimizacion con ms-swift 4.6.0, BF16, ZeRO-2, cuatro GPU H20, learning rate 5e-7 y semilla 15042. Los brazos comparados comparten prompts ordenados, cuatro completions por prompt, batch global de secuencia 16, temperatura de rollout 0,8, top-p 0,95, limite de 8.192 tokens de completion y coeficiente KL de 0,01 frente a la politica de referencia.

La rama combina la ventaja GRPO basada en el paso de escenarios nativos con autodestilacion con referencia privilegiada a coeficiente 0,1. En la destilacion, la politica de 7 B mantiene una vista de profesor desacoplada condicionada por una referencia validada; GLM aporta el texto de referencia, no sus logits de token. El subconjunto congelado de post-entrenamiento tiene 256 filas de 142 tareas unicas (128 con referencia gold y 128 guiadas por GLM). Esta rama parte directamente del SFT y no es una continuacion secuencial del checkpoint solo-RL.

## Capacidades

- Generacion de texto y codigo en IEC 61131-3 Structured Text (bloques `FUNCTION_BLOCK`, `DUT`, logica de escaneo).
- Razonamiento de dependencias y recuperacion de escenarios dentro de tareas de control industrial.
- Generacion conversacional con formato de chat (etiquetas de rol assistant/user/system).
- Ajuste fino completo sobre Qwen2.5-7B-Instruct, heredando sus capacidades base de generacion y seguimiento de instrucciones.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Generacion de bloques `FUNCTION_BLOCK` para logica de control: el modelo produce Structured Text compilable con MatIEC y ejecutable sobre GCC, validado con escenarios de entrada fijos a 10 ms de escaneo.
- Migracion o refactorizacion de logica PLC: dada una especificacion de entradas y salidas (por ejemplo `Enable : BOOL`, `OutQ : BOOL`), el modelo emite el bloque completo listo para integrarse en un proyecto IEC 61131-3.
- Evaluacion automatizada de codigo industrial: el harness `MatIEC -> C -> GCC` permite puntuar compilacion y paso de escenarios sin juez LLM, adecuado para pipelines de CI sobre repositorios de automatizacion.
- Asistencia en entornos de formacion: el modelo puede explicar y generar variantes de bloques basicos para practicas de programacion PLC.
- Generacion de tareas sinteticas de control: a partir de primitivas familiares, el modelo puede componer logica de mayor complejidad para ampliar conjuntos de evaluacion.
- Integracion como endpoint de text-generation: el checkpoint es compatible con text-generation-inference y endpoints, por lo que puede servirse como servicio HTTP para herramientas internas de generacion de codigo.
- Analisis de dependencias y recuperacion de fallos: aunque con rendimiento bajo en el conjunto de desafio (3,58/100), puede usarse como punto de partida para diagnostico asistido en tareas de dependencia.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Puntuacion media de escenario / 100 | Compila | Todos los escenarios pasan |
|---|---:|---:|---:|
| Composicion, 1.000 tareas | 86,24 | 918/1000 | 843/1000 |
| Dependencia/recuperacion, 150 tareas | 3,58 | 50/150 | 1/150 |

La evaluacion usa una respuesta por tarea, semilla 42, temperatura 0,7, top-p 0,8, top-k 20, penalizacion de repeticion 1,05, limite de 8.192 tokens de salida y contexto de 131.072 tokens mediante override de YaRN en tiempo de ejecucion. En el desafio de 150 tareas, 20 respuestas alcanzaron el limite de tokens y se mantienen en la puntuacion. La puntuacion promedia porcentajes de paso por escenario; los fallos de compilacion o interfaz puntuan cero. El conjunto de composicion incluye 13 tareas basicas retenidas y 987 sinteticas con pares retenidos de primitivas familiares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: H20 (usadas en entrenamiento), A100 40/80 GB, H100; en consumer, RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado o en cuantizacion de 8 bits.
- Opciones de despliegue: transformers con `device_map="auto"`, text-generation-inference (compatible segun tags), endpoints compatibles; no se documentan recetas GGUF, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| PLC-RL-OPD | 7,6 B | 32.768 (131.072 con YaRN en evaluacion) | Composicion 86,24/100; desafio 3,58/100 | Apache 2.0 | Hugging Face |
| PLC-SFT | 7,6 B (base) | 32.768 | No disponible en esta ficha | Apache 2.0 | Hugging Face (companion) |
| PLC-RL | 7,6 B (base) | 32.768 | No disponible en esta ficha | Apache 2.0 | Hugging Face (companion) |
| PLC-OPD | 7,6 B (base) | 32.768 | No disponible en esta ficha | Apache 2.0 | Hugging Face (companion) |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos companion publicados por el mismo autor y al modelo base; no se dispone de resultados de benchmarks de los companions en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en tareas de dependencia y recuperacion es muy bajo (3,58/100, con solo 1 de 150 tareas completamente resueltas), por lo que no es adecuado para logica con dependencias complejas sin supervision humana.
- El checkpoint precede a una aclaracion de redaccion sobre semantica de temporizadores usada en la evaluacion actual; puede haber discrepancias entre el entrenamiento y la evaluacion.
- La configuracion almacenada mantiene 32.768 tokens de contexto y sin override de YaRN; la carga por defecto difiere de la configuracion usada en la evaluacion (131.072 tokens).
- Los resultados se obtuvieron con una unica semilla de entrenamiento y una unica semilla de decodificacion, lo que limita la robustez estadistica de las cifras.
- El corpus de entrenamiento esta dominado por programas sinteticos (94,35 %), por lo que la generalizacion a aplicaciones industriales reales no esta garantizada.
- No se documentan idiomas soportados ni sesgos conocidos; el modelo se centra en Structured Text y no en lenguaje natural multilingue.
- Riesgo de alucinacion en logica de control: el modelo puede generar bloques que compilan pero no cumplen la semantica esperada, como refleja la diferencia entre tasa de compilacion (918/1000) y paso completo de escenarios (843/1000).
- Licencia Apache 2.0 sin restricciones comerciales documentadas, pero el uso en entornos de control industrial real exige validacion adicional por parte de ingenieria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL-OPD
- Repositorio GitHub (codigo y evaluador): https://github.com/zwpride/PLC-Bench
- Directorio Industrial-Coder (PLC-Coder): https://github.com/CSJianYang/Industrial-Coder/tree/main/PLC-Coder
- Coleccion Hugging Face PLC-Bench: https://huggingface.co/collections/Multilingual-Multimodal-NLP/plc-bench-6b1e82e9279c29b5f1b10a88
- Dataset y evaluador: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/PLC-Bench
- Modelo companion PLC-SFT: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-SFT
- Modelo companion PLC-RL: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL
- Modelo companion PLC-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-OPD
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
