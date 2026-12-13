# Multilingual-Multimodal-NLP/PLC-SFT

## Resumen

PLC-SFT es un ajuste fino supervisado (SFT) de Qwen2.5-7B-Instruct orientado a la generacion de texto estructurado IEC 61131-3 (Structured Text, ST), el lenguaje de programacion definido por el estandar para automatas programables (PLC). Lo desarrolla el grupo Multilingual-Multimodal-NLP y se distribuye como pesos completos en BF16, sin adaptadores LoRA ni fusiones de adaptadores. El checkpoint tiene 7.615.616.512 parametros y parte de la arquitectura transformer decoder-only de Qwen2.

El modelo resuelve un problema muy concreto: generar codigo ST compilable y funcionalmente correcto para bloques de funcion (FUNCTION_BLOCK), a partir de especificaciones en lenguaje natural. Se entrena sobre el dataset PLC-Bench, que incluye 10.000 ejemplos de SFT, 1.000 tareas composicionales y 150 tareas de dependencia/recuperacion con 520 mutantes logicos, ademas de un arnes de evaluacion MatIEC -> C -> GCC.

Es relevante porque aborda un dominio industrial poco cubierto por los modelos generalistas: la generacion de codigo PLC verificable mediante compilacion y ejecucion real, no solo mediante juicio humano o similitud textual. Forma parte de una familia de cuatro modelos (SFT, RL, OPD y RL-OPD) que comparten el mismo checkpoint de partida, lo que permite comparar estrategias de post-entrenamiento sobre una base identica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion almacenada; 131.072 tokens con override YaRN en tiempo de ejecucion (usado en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, pesos completos) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen2, con 7.615.616.512 parametros en BF16. No emplea mezcla de expertos ni atencion lineal: es la arquitectura densa estandar de Qwen2.5-7B-Instruct, sobre la que se aplica un ajuste fino de parametros completos (full-parameter fine-tuning), sin LoRA ni fusion posterior de adaptadores.

El entrenamiento usa ms-swift 3.12.6 con BF16, ZeRO-2, dos GPU H20, una epoca (144 pasos), AdamW con tasa de aprendizaje 1e-5 y decaimiento coseno, longitud empaquetada de 3.072 tokens, perdida solo sobre el turno del asistente y semilla 42. El corpus consta de 10.000 ejemplos procedentes de 2.034 unidades de programa, divididos en 9.003 ejemplos de optimizacion y 997 de validacion. De ellos, 9.435 (94,35%) son cinco formas de tarea derivadas de 1.887 programas sinteticos controlados, por lo que las filas no son aplicaciones industriales independientes. El checkpoint publicado es el paso 144 final y no ha recibido actualizaciones posteriores de RL ni de OPD; los otros tres modelos de la familia parten de este mismo punto. El checkpoint es anterior a una aclaracion de redaccion sobre semantica de temporizadores usada en la evaluacion actual.

## Capacidades

- Generacion de codigo IEC 61131-3 Structured Text, en particular bloques de funcion (FUNCTION_BLOCK) con declaracion de variables, entradas y salidas.
- Generacion de codigo destinado a compilacion real mediante MatIEC y ejecucion con GCC, no solo a coincidencia textual.
- Razonamiento composicional sobre especificaciones en lenguaje natural que describen comportamiento por ciclo de scan.
- Conversacion multi-turno mediante plantilla de chat (chat template de Qwen2), heredada del modelo base.
- Capacidad de generacion de codigo general y texto, heredada de Qwen2.5-7B-Instruct, aunque el ajuste se centra en ST.
- Soporte de tool calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado en la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de bloques de funcion PLC a partir de especificaciones: el modelo recibe una descripcion de entradas, salidas y comportamiento por scan y devuelve codigo ST con declaraciones completas, listo para pasar por MatIEC y GCC. Es su caso de uso principal y el unico evaluado de forma ejecutable.
- Prototipado rapido de logica de control: un ingeniero describe el comportamiento deseado de un bloque (por ejemplo, un enclavamiento con temporizador) y obtiene una primera version compilable que puede revisar y ajustar en el entorno de desarrollo del PLC.
- Generacion de variantes de codigo para pruebas: a partir de un bloque de referencia, producir versiones con entradas o condiciones distintas para alimentar bancos de pruebas automatizados.
- Asistencia en migracion entre entornos de automatizacion: traducir especificaciones textuales de logica de control a ST estandar IEC 61131-3 como punto de partida para la adaptacion al fabricante concreto.
- Investigacion sobre generacion de codigo verificable: servir como linea base SFT frente a los modelos RL, OPD y RL-OPD de la misma familia, con el arnes de PLC-Bench como evaluador comun.
- Docencia y formacion en IEC 61131-3: generar ejemplos de bloques de funcion con distintos niveles de complejidad para ilustrar patrones de programacion de PLC.
- Generacion de codigo auxiliar en pipelines de validacion: producir candidatos de codigo ST que un sistema posterior compile y ejecute contra trazas fijas para filtrar respuestas incorrectas.

## Benchmarks y rendimiento

Resultados de evaluacion ejecutable registrados por el autor:

| Conjunto de evaluacion | Puntuacion media de escenario / 100 | Compila | Todos los escenarios pasan |
|---|---:|---:|---:|
| Composicion, 1.000 tareas | 66,80 | 756/1000 | 630/1000 |
| Dependencia/recuperacion, 150 tareas | 2,66 | 43/150 | 0/150 |

En el conjunto de 150 tareas de desafio, 29 respuestas alcanzaron el limite de tokens de salida y esos resultados se mantienen en las puntuaciones. La puntuacion promedia el porcentaje de escenarios superados por tarea; los fallos de compilacion o de interfaz puntuan cero. El exito de tarea completa exige que pasen todos los escenarios. La evaluacion usa una respuesta por tarea, semilla 42, temperatura 0,7, top-p 0,8, top-k 20, penalizacion por repeticion 1,05, limite de salida de 8.192 tokens y contexto de 131.072 tokens mediante override YaRN en tiempo de ejecucion. El conjunto de composicion incluye 13 tareas basicas retenidas y 987 tareas sinteticas con pares de primitivas familiares no vistas en entrenamiento; el de desafio tiene 15 familias de dependencia/recuperacion con diez variantes cada una, con referencias y trazas congeladas tras el entrenamiento. La puntuacion estricta `FUNCTION_BLOCK DUT` y el enlace al unico nombre de bloque generado dan resultados identicos para este checkpoint.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras metricas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica se recomienda al menos 24 GB para contextos moderados.
- VRAM estimada con cuantizacion de 8 bits: en torno a 8 GB para pesos; con 4 bits, en torno a 4-5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el autor entreno con dos H20; para inferencia encajan A100, H100, L40S y H20. En consumer, una RTX 4090 (24 GB) permite BF16 con contexto limitado o cuantizacion para contextos mayores.
- Cabe en GPU consumer: si, en tarjetas de 24 GB en BF16 con contexto reducido, o en tarjetas de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (etiqueta endpoints_compatible) y, previsiblemente, vLLM y llama.cpp mediante conversion a GGUF, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles.
- Nota importante: la configuracion almacenada mantiene contexto de 32.768 tokens y sin override YaRN; la carga por defecto difiere de la configuracion de evaluacion, que aplica YaRN factor 4,0 sobre 32.768 para alcanzar 131.072 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLC-SFT | 7,6 B | 32.768 (131.072 con YaRN) | SFT de parametros completos sobre Qwen2.5-7B-Instruct para ST IEC 61131-3 | Apache 2.0 | Hugging Face |
| PLC-RL | no disponible | no disponible | SFT + GRPO con recompensa ejecutable | no disponible | Hugging Face |
| PLC-OPD | no disponible | no disponible | SFT + OPD con referencia privilegiada | no disponible | Hugging Face |
| PLC-RL-OPD | no disponible | no disponible | SFT + RL y OPD combinados | no disponible | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 (128K con YaRN) | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |

Los tres modelos companeros de la familia parten del mismo checkpoint SFT, por lo que la comparativa directa de rendimiento entre ellos requeriria los resultados publicados en sus respectivas model cards, que no se incluyen en la informacion disponible. Frente a Qwen2.5-7B-Instruct, PLC-SFT sacrifica cobertura generalista a cambio de especializacion en ST verificable.

## Limitaciones y advertencias

- Rendimiento casi nulo en tareas de dependencia/recuperacion: 2,66 sobre 100, 43 de 150 compilaciones y 0 de 150 tareas con todos los escenarios superados. El propio autor senala que estas puntuaciones cercanas al suelo evidencian una capacidad limitada.
- El corpus de entrenamiento es mayoritariamente sintetico: el 94,35% de los ejemplos derivan de 1.887 programas sinteticos controlados y las filas no son aplicaciones industriales independientes, lo que limita la generalizacion a entornos reales.
- El checkpoint precede a una aclaracion de semantica de temporizadores usada en la evaluacion actual, por lo que puede haber una discrepancia menor entre el comportamiento entrenado y el evaluado.
- La configuracion almacenada usa contexto de 32.768 tokens sin YaRN; la carga por defecto no reproduce la configuracion de evaluacion (131.072 tokens con YaRN).
- Los resultados se basan en una sola semilla de entrenamiento y una sola semilla de decodificacion, sin intervalos de confianza.
- Riesgo de alucinacion en especificaciones ambiguas o incompletas: el modelo puede generar codigo que compile pero no cumpla el comportamiento descrito, como muestra la diferencia entre 756 compilaciones y 630 tareas totalmente correctas en el conjunto de composicion.
- Idiomas soportados no documentados; el ajuste se centra en la generacion de codigo ST y no se garantiza calidad en conversacion general.
- Sesgos conocidos: no documentados en la model card.
- Uso previsto limitado a investigacion sobre generacion y adaptacion de PLC/ST; no se documenta validacion para uso industrial en produccion.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantias y de validacion industrial hace recomendable una revision humana y pruebas ejecutables antes de desplegar codigo generado en un PLC real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-SFT
- Dataset y evaluador PLC-Bench: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/PLC-Bench
- Modelo PLC-RL: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL
- Modelo PLC-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-OPD
- Modelo PLC-RL-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL-OPD
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
