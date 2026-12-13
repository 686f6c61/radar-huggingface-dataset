# Multilingual-Multimodal-NLP/PLC-OPD

## Resumen

PLC-OPD es un modelo de lenguaje especializado en la generación de código IEC 61131-3 Structured Text (el lenguaje estandarizado para programación de autómatas programables, PLC). Lo desarrolla el grupo Multilingual-Multimodal-NLP y parte de Qwen2.5-7B-Instruct, sobre el que se aplica un ajuste fino supervisado (SFT) completo seguido de una fase de destilación on-policy auto-dirigida (OPD) con referencia privilegiada. El resultado es un checkpoint de aproximadamente 7.600 millones de parámetros almacenado en pesos BF16 completos, sin adaptadores LoRA.

El modelo aborda un nicho técnico concreto: traducir especificaciones funcionales en código de control industrial compilable y ejecutable. Su relevancia radica en que se publica junto a un banco de evaluación ejecutable (PLC-Bench) con compilación real vía MatIEC y GCC, lo que permite medir no solo la plausibilidad sintáctica del código generado, sino su comportamiento en escenarios de control simulados.

La ficha se basa en la model card del autor; algunos datos de contexto y de entrenamiento presentan matices importantes (el contexto almacenado en la configuración es de 32.768 tokens, aunque la evaluación se realizó con 131.072 tokens mediante un override de YaRN en tiempo de ejecución).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2), ajuste fino completo |
| Parametros totales | 7.615.616.512 (aprox. 7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion almacenada; 131.072 tokens en evaluacion mediante override de YaRN en tiempo de ejecucion |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, pesos completos) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen2, derivado de Qwen2.5-7B-Instruct mediante ajuste fino de todos los parámetros (sin LoRA ni fusión de adaptadores). El entrenamiento se realizó con ms-swift 3.12.6 en BF16, ZeRO-2, sobre dos GPU H20, una época y 144 pasos, con AdamW a tasa de aprendizaje 1e-5 y decaimiento coseno, longitud empaquetada de 3.072 tokens, pérdida solo sobre el turno del asistente y semilla 42. El corpus contiene 10.000 ejemplos procedentes de 2.034 unidades de programa, divididos en 9.003 ejemplos de optimización y 997 de validación; el 94,35% de los ejemplos (9.435) son cinco formas de tarea derivadas de 1.887 programas sintéticos controlados, por lo que las filas no representan aplicaciones industriales independientes.

Sobre el checkpoint final de SFT se aplica la fase OPD: 128 pasos de optimización de parámetros completos con ms-swift 4.6.0, BF16, ZeRO-2, cuatro GPU H20, tasa de aprendizaje 5e-7 y semilla 15042. En OPD el modelo de 7B se usa dos veces: una vista de estudiante que ve la tarea y una vista de profesor separada (detached) que además ve una referencia de entrenamiento validada. La diferencia de log-probabilidades por token proporciona la señal de destilación con coeficiente 0,1. Es relevante que GLM aporta texto de referencia, no logits: no hay función de recompensa online ni ventaja de simulador en esta rama. El subconjunto de posentrenamiento congelado contiene 256 filas de 142 tareas únicas (128 de referencia gold y 128 guiadas por GLM; solo 18 referencias GLM pasaron la validación nativa). Las tareas de evaluación quedaron excluidas.

## Capacidades

- Generación de código IEC 61131-3 Structured Text, incluyendo bloques de función (FUNCTION_BLOCK), tipos de datos definidos por el usuario (DUT) y declaración de variables.
- Razonamiento sobre especificaciones de control industrial: entradas, salidas, lógica por ciclo de scan y semántica de temporizadores.
- Generación de código orientada a compilación real con la cadena MatIEC -> C -> GCC.
- Capacidades conversacionales heredadas de Qwen2.5-7B-Instruct (formato de chat con system, user y assistant).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este modelo.
- Capacidades multilingües: no documentadas; el foco es el lenguaje Structured Text, no idiomas naturales.
- Modo de razonamiento (etiquetas think): no documentado.
- Visión y audio: no soportados.

## Casos de uso

- Generación de bloques de control para PLC: el modelo traduce una especificación de entradas, salidas y lógica de scan a un FUNCTION_BLOCK completo y compilable, adecuado para prototipado rápido de lógica de automatización.
- Asistencia a ingenieros de automatización: dado un requisito funcional en lenguaje natural, produce código Structured Text que el ingeniero revisa y valida antes de desplegar en el autómata, reduciendo el tiempo de escritura manual.
- Generación de código para tareas composicionales: la evaluación muestra un rendimiento medio de 84,14/100 en 1.000 tareas composicionales con 908 compilaciones correctas, lo que respalda su uso en la generación de lógica que combina primitivas conocidas.
- Integración en pipelines de validación continua: al generar código Structured Text que puede compilarse con MatIEC y ejecutarse con GCC, encaja en flujos de CI que comprueben la compilación y el comportamiento en escenarios simulados antes de la revisión humana.
- Formación y documentación técnica: sirve como generador de ejemplos didácticos de Structured Text y de patrones de bloques de función para materiales de formación en automatización.
- Investigación en generación de código de dominio específico: al publicarse junto a PLC-Bench y a tres modelos hermanos (PLC-SFT, PLC-RL, PLC-RL-OPD), permite comparar estrategias de posentrenamiento (SFT, GRPO con recompensa ejecutable, OPD y combinaciones) sobre una base común.
- Exploración de lógica de dependencia y recuperación: aunque su rendimiento en el conjunto de desafío es muy bajo (1,35/100), puede usarse para estudiar los límites de los modelos de 7B en tareas de dependencia y recuperación de fallos, no para producción en ese escenario.

## Benchmarks y rendimiento

Evaluación ejecutable registrada por el autor (una respuesta por tarea, semilla 42, temperatura 0,7, top-p 0,8, top-k 20, penalización de repetición 1,05, límite de salida de 8.192 tokens, contexto de 131.072 tokens mediante YaRN en tiempo de ejecución):

| Conjunto de evaluacion | Puntuacion media de escenario / 100 | Compila | Todos los escenarios pasan |
|---|---:|---:|---:|
| Composición, 1.000 tareas | 84,14 | 908/1000 | 809/1000 |
| Dependencia/recuperación, 150 tareas | 1,35 | 54/150 | 0/150 |

En el desafío de 150 tareas, 31 respuestas alcanzaron el límite de tokens de salida y se mantuvieron en la puntuación. La puntuación promedia el porcentaje de escenarios superados por tarea; los fallos de compilación o de interfaz puntúan cero. El éxito de tarea completa exige que pasen todos los escenarios. La ejecución MatIEC/GCC reproduce entradas fijas con un periodo de scan de 10 ms. No se emplea juez LLM, reparación de código ni remuestreo por corrección. El conjunto de composición contiene 13 tareas básicas retenidas y 987 tareas sintéticas con pares de primitivas familiares no vistas en entrenamiento; el desafío contiene 15 familias de dependencia/recuperación con diez variantes cada una, con referencias congeladas tras el entrenamiento.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 15-16 GB solo para pesos, más memoria para el contexto y el estado de activaciones; con contexto largo (32.768 o 131.072 tokens) el consumo de KV cache crece de forma significativa.
- Cuantización: no se documentan cuantizaciones oficiales; al ser un modelo de 7B, cabría esperar opciones GGUF/AWQ de la comunidad, pero no están publicadas en la información disponible.
- GPU recomendadas: el autor entrenó en H20 (96 GB); para inferencia en BF16 se recomienda al menos 24 GB de VRAM (RTX 4090, A10G, L4 con cuantización, A100/H100 para contexto largo y mayor throughput).
- Cabe en GPU de consumo: sí en BF16 en tarjetas de 24 GB (RTX 4090) para contextos moderados; para 32.768 tokens o más conviene cuantizar o usar GPU de mayor memoria.
- Opciones de despliegue: transformers (código de ejemplo incluido en la model card), text-generation-inference (etiqueta endpoints_compatible) y vLLM; llama.cpp/Ollama no están documentados oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de posentrenamiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| PLC-OPD (este modelo) | 7,6B | 32.768 (131.072 con YaRN en evaluación) | SFT + OPD con referencia privilegiada | Apache 2.0 | Hugging Face |
| PLC-SFT | 7,6B (base Qwen2.5-7B-Instruct) | 32.768 | SFT completo (línea base) | Apache 2.0 | Hugging Face |
| PLC-RL | 7,6B (base Qwen2.5-7B-Instruct) | 32.768 | SFT + GRPO con recompensa ejecutable | Apache 2.0 | Hugging Face |
| PLC-RL-OPD | 7,6B (base Qwen2.5-7B-Instruct) | 32.768 | SFT + RL y OPD combinados | Apache 2.0 | Hugging Face |

Los cuatro modelos comparten base, tamaño y licencia, y se diferencian únicamente en la estrategia de posentrenamiento, lo que los convierte en una comparativa controlada para estudiar el efecto de cada técnica sobre la generación de Structured Text. No se dispone de resultados de benchmarks de los modelos hermanos en la información proporcionada, por lo que no es posible comparar su rendimiento numérico.

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de dependencia y recuperación: 1,35/100 de media y 0/150 tareas con todos los escenarios superados; no es adecuado para lógica de recuperación de fallos o dependencias complejas.
- 31 de las 150 respuestas del desafío alcanzaron el límite de tokens de salida, lo que indica riesgo de generaciones truncadas en tareas complejas.
- El contexto almacenado en la configuración es de 32.768 tokens y no incluye override de YaRN; la carga por defecto difiere de la configuración usada en la evaluación (131.072 tokens con YaRN), por lo que los resultados publicados no se reproducen con la carga estándar.
- El corpus de entrenamiento es mayoritariamente sintético (94,35% de ejemplos derivados de 1.887 programas controlados) y las filas no son aplicaciones industriales independientes; el rendimiento en código de producción real puede diferir.
- El checkpoint es anterior a una aclaración de redacción sobre semántica de temporizadores usada en la evaluación actual, lo que puede introducir discrepancias en tareas con temporizadores.
- Solo se usaron una semilla de entrenamiento y una de decodificación; la variabilidad de resultados no está caracterizada.
- Riesgo de alucinación en la lógica de control: el código puede compilar pero no implementar la semántica deseada; la evaluación ejecutable mitiga parcialmente este riesgo, pero no lo elimina.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados no especificados; el foco es Structured Text, no el multilingüismo en lenguajes naturales.
- Licencia Apache 2.0, que permite uso comercial; aun así, el código generado para PLC debe validarse por ingeniería antes de su despliegue en entornos industriales.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-OPD
- Dataset y evaluador PLC-Bench: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/PLC-Bench
- Modelo hermano PLC-SFT: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-SFT
- Modelo hermano PLC-RL: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL
- Modelo hermano PLC-RL-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL-OPD
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
