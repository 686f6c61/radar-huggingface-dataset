# Multilingual-Multimodal-NLP/PLC-RL

## Resumen

PLC-RL es un modelo de lenguaje especializado en la generación de código IEC 61131-3 Structured Text (el lenguaje estandarizado para programación de autómatas programables, PLC). Lo desarrolla el grupo Multilingual-Multimodal-NLP y se construye a partir de Qwen2.5-7B-Instruct mediante un ajuste fino de parámetros completos (SFT) seguido de aprendizaje por refuerzo con recompensa ejecutable (GRPO). El resultado es un modelo causal de aproximadamente 7.615 millones de parámetros almacenado en pesos BF16 completos, sin adaptadores LoRA.

El problema que aborda es concreto: la generación automática de lógica de control industrial que no solo compile, sino que se ejecute correctamente bajo un intérprete real. Para ello el entrenamiento y la evaluación se apoyan en un arnés `MatIEC -> C -> GCC` que ejecuta el código generado y mide la fracción de escenarios que pasan a nivel de scan, con un periodo de 10 ms. Esto convierte la recompensa del RL en una señal verificable y no en una estimación de un juez LLM.

Su relevancia radica en la combinación de dos factores: por un lado, un dominio muy técnico y poco cubierto por los modelos generalistas; por otro, una metodología de RL con recompensa ejecutable que se aparta del juicio subjetivo. Aun así, el propio autor advierte de que la mayoría del corpus son tareas sintéticas controladas y que el rendimiento cae drásticamente en tareas de dependencia y recuperación de fallos, lo que acota mucho su alcance real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2), ajuste fino de parámetros completos |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuración almacenada; 131.072 tokens mediante override YaRN en tiempo de ejecución durante la evaluación |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, pesos completos) |

## Arquitectura y entrenamiento

La base es un transformer causal Qwen2 de aproximadamente 7,6 mil millones de parámetros, heredado de Qwen2.5-7B-Instruct. Sobre él se aplica un SFT de parámetros completos con ms-swift 3.12.6, en BF16, ZeRO-2, sobre dos GPU H20, durante una época (144 pasos), con AdamW a 1e-5 y decaimiento coseno, longitud empaquetada de 3.072 tokens, pérdida solo en el turno del asistente y semilla 42. El checkpoint de partida de este branch es precisamente el SFT final.

Sobre ese punto de partida se aplican 128 pasos de optimizador de parámetros completos con ms-swift 4.6.0, BF16, ZeRO-2, cuatro GPU H20, tasa de aprendizaje 5e-7 y semilla 15042. El RL emplea un objetivo GRPO con cuatro completaciones por prompt, batch global de secuencia 16, temperatura de rollout 0,8, top-p 0,95, límite de 8.192 tokens por completación y coeficiente KL de 0,01 respecto a la política de referencia. La recompensa es la fracción de escenarios que pasan a nivel de scan nativo, sin pérdida de profesor con referencia privilegiada. El subconjunto congelado de post-entrenamiento contiene 256 filas de 142 tareas únicas de entrenamiento (128 de referencia dorada y 128 guiadas por GLM).

El corpus de entrenamiento consta de 10.000 ejemplos provenientes de 2.034 unidades de programa, divididos en 9.003 ejemplos de optimización y 997 de validación. De ellos, 9.435 (el 94,35%) son cinco formas de tarea derivadas de 1.887 programas sintéticos controlados; el autor subraya explícitamente que las filas no son aplicaciones industriales independientes. La innovación metodológica principal es el uso de una recompensa ejecutable real (compilación con MatIEC, traducción a C y ejecución con GCC) en lugar de un juez LLM.

## Capacidades

- Generación de código IEC 61131-3 Structured Text, en particular bloques de función (`FUNCTION_BLOCK`) con declaración de variables y lógica de scan.
- Cumplimiento de interfaces de entrada/salida especificadas en el prompt (tipos BOOL y otros declarados).
- Razonamiento de control secuencial y composición de primitivas familiares en tareas sintéticas.
- Formato conversacional con plantilla de chat de Qwen2 (roles system/user/assistant).
- Generación con decodificación muestreada configurable (temperatura, top-p, top-k, penalización de repetición).
- Soporte de contexto extendido mediante YaRN hasta 131.072 tokens en tiempo de inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación asistida de bloques de función para PLC: a partir de una especificación de entradas y salidas en el prompt, el modelo produce el `FUNCTION_BLOCK` completo con declaraciones y lógica de scan, útil como borrador que un ingeniero de control revisa antes de integrar.
- Prototipado rápido de lógica de control en entornos de simulación: dado que el código generado se puede ejecutar con MatIEC/GCC, encaja en un pipeline que compile y valide automáticamente el borrador antes de pasarlo a un PLC físico.
- Generación de variantes de lógica sobre primitivas conocidas: el modelo está entrenado en composición de primitivas familiares, por lo que sirve para producir múltiples formas de una misma tarea de control a partir de piezas ya validadas.
- Docencia y formación en IEC 61131-3: permite generar ejemplos de Structured Text con interfaz declarada, útiles como material de práctica con verificación de compilación.
- Automatización de pruebas de compilación: integrado en un arnés que compile con MatIEC y ejecute con GCC, puede alimentar suites de regresión que detecten regresiones sintácticas o de interfaz en generadores de código.
- Investigación en RL con recompensa ejecutable: el checkpoint y su arnés asociado sirven como punto de partida reproducible para estudiar GRPO con señales verificables en dominios de código, comparándolo con los modelos hermanos PLC-SFT, PLC-OPD y PLC-RL-OPD.
- No se recomienda su uso en tareas de dependencia y recuperación de fallos en producción, dado el bajo rendimiento medido en ese conjunto (ver benchmarks).

## Benchmarks y rendimiento

| Conjunto de evaluación | Puntuación media de escenario / 100 | Compila | Todos los escenarios pasan |
|---|---:|---:|---:|
| Composición, 1.000 tareas | 90,99 | 953/1000 | 890/1000 |
| Dependencia/recuperación, 150 tareas | 2,83 | 48/150 | 0/150 |

La puntuación promedia el porcentaje de escenarios que pasan por tarea; los fallos de compilación o de interfaz puntúan cero. El éxito de tarea completa exige que pasen todos los escenarios. En el conjunto de 150 tareas de desafío, 27 respuestas alcanzaron el límite de tokens de salida y esos resultados se mantienen en las puntuaciones. La evaluación usa una respuesta por tarea, semilla 42, temperatura 0,7, top-p 0,8, top-k 20, penalización de repetición 1,05, límite de salida de 8.192 tokens y contexto de 131.072 tokens mediante YaRN en tiempo de ejecución. Los resultados corresponden a una única semilla de entrenamiento y una única semilla de decodificación. No se aportan comparaciones numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 15,2 GB solo para pesos, más memoria para caché KV y activaciones; con contexto largo (131.072 tokens) el consumo de caché KV crece de forma notable.
- GPU recomendadas: el entrenamiento se realizó en GPU H20 (dos para SFT, cuatro para RL). Para inferencia en BF16 son adecuadas A100 80 GB, H100 80 GB o H20; en consumer GPU conviene cuantizar.
- Consumer GPU: en BF16 no cabe con holgura en tarjetas de 24 GB (RTX 4090); con cuantización a 8 bits o 4 bits podría ajustarse en 24 GB o 16 GB, aunque no se documentan variantes cuantizadas oficiales.
- Opciones de despliegue: transformers (código de ejemplo incluido en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente vLLM u Ollama mediante conversión, aunque no se confirman en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLC-RL | ~7,6B | 32.768 (131.072 con YaRN) | SFT + GRPO con recompensa ejecutable | apache-2.0 | Hugging Face |
| PLC-SFT | ~7,6B | no disponible | SFT de parámetros completos (línea base) | apache-2.0 | Hugging Face |
| PLC-OPD | ~7,6B | no disponible | SFT + OPD con referencia privilegiada | apache-2.0 | Hugging Face |
| PLC-RL-OPD | ~7,6B | no disponible | SFT + RL y OPD combinados | apache-2.0 | Hugging Face |

Los tres modelos hermanos comparten base y licencia, por lo que la comparación relevante es metodológica (SFT puro frente a RL con recompensa ejecutable frente a OPD). No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- El rendimiento en tareas de dependencia y recuperación de fallos es muy bajo (2,83/100, 0/150 tareas con todos los escenarios correctos), lo que desaconseja su uso en lógica de control con requisitos de tolerancia a fallos.
- El 94,35% del corpus son tareas sintéticas derivadas de 1.887 programas controlados; el autor advierte que las filas no representan aplicaciones industriales independientes, lo que limita la generalización a entornos reales.
- La evaluación se realizó con una sola semilla de entrenamiento y una sola de decodificación, sin intervalos de confianza.
- La configuración almacenada mantiene 32.768 tokens de contexto y no incluye el override YaRN; cargar el modelo por defecto difiere de la configuración usada en la evaluación.
- El checkpoint es anterior a una aclaración de redacción sobre semántica de temporizadores usada en la evaluación actual, lo que puede introducir discrepancias.
- Riesgo de alucinación en la lógica generada: aunque el modelo compile, el código puede no satisfacer la especificación funcional; se recomienda validación con el arnés de ejecución.
- No se documentan sesgos conocidos ni cobertura multilingüe; los idiomas soportados figuran como no disponibles.
- Licencia apache-2.0: permite uso comercial, pero no se ofrece garantía alguna sobre la corrección del código generado en aplicaciones de seguridad industrial.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL
- Dataset y evaluador PLC-Bench: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/PLC-Bench
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo hermano PLC-SFT: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-SFT
- Modelo hermano PLC-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-OPD
- Modelo hermano PLC-RL-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL-OPD
