# Multilingual-Multimodal-NLP/PLC-RL

## Resumen

PLC-RL es un ajuste fino de parámetros completos del modelo Qwen2.5-7B-Instruct, desarrollado por el grupo Multilingual-Multimodal-NLP, especializado en la generación de código IEC 61131-3 Structured Text para controladores lógicos programables (PLC). El modelo combina un ajuste supervisado (SFT) sobre un corpus de 10.000 ejemplos con un posterior entrenamiento por refuerzo (GRPO) cuyo reward se basa en la ejecución real del código generado mediante un harness MatIEC → C → GCC.

El modelo tiene aproximadamente 7.615 millones de parámetros en pesos BF16 completos (sin adaptadores LoRA) y se distribuye como un checkpoint de 15,2 GB en formato safetensors. Su relevancia radica en que aplica verificación ejecutable al entrenamiento de código industrial: el reward no depende de un juez LLM, sino de la fracción de escenarios que pasan al compilar y ejecutar el Structured Text generado en un scan de 10 ms.

La ficha se basa en la información pública disponible en Hugging Face y en la model card del autor; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en configuración almacenada; 131.072 tokens en evaluación mediante override de YaRN en tiempo de ejecución |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (la model card no declara idiomas; hereda los del modelo base Qwen2.5) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, pesos completos) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen2, con 7.615 millones de parámetros, inicializado desde Qwen2.5-7B-Instruct. No emplea mezcla de expertos ni adaptadores: el checkpoint contiene los pesos completos tras el ajuste fino.

El entrenamiento se divide en dos fases. La primera es un SFT de parámetros completos con ms-swift 3.12.6, BF16, ZeRO-2, dos GPU H20, una época (144 pasos), AdamW con learning rate 1e-5 y decaimiento coseno, longitud empaquetada de 3.072 tokens, pérdida solo en el turno del asistente y semilla 42. El corpus contiene 10.000 ejemplos procedentes de 2.034 unidades de programa, divididos en 9.003 ejemplos de optimización y 997 de validación; 9.435 ejemplos (94,35%) son cinco formas de tarea derivadas de 1.887 programas sintéticos controlados.

La segunda fase aplica 128 pasos de optimización completos con GRPO usando ms-swift 4.6.0, BF16, ZeRO-2, cuatro GPU H20, learning rate 5e-7 y semilla 15042. El reward es la fracción de escenarios que pasan a nivel de scan (ejecución nativa con MatIEC → C → GCC), con cuatro completions por prompt, temperatura de rollout 0,8, top-p 0,95, límite de 8.192 tokens de generación y coeficiente KL de 0,01 respecto a la política de referencia. El subconjunto congelado de post-entrenamiento contiene 256 filas de 142 tareas únicas (128 con referencia gold y 128 guiadas por GLM; solo 18 referencias GLM distintas pasaron validación nativa). No hay pérdida de profesor privilegiado en esta rama.

## Capacidades

- Generación de código IEC 61131-3 Structured Text: bloques de función (`FUNCTION_BLOCK`), declaración de variables, lógica de scan y tipos DUT.
- Razonamiento sobre especificaciones de entrada/salida y requisitos de comportamiento por scan.
- Cumplimiento de restricciones estrictas de formato (por ejemplo, "escribe solo Structured Text para FUNCTION_BLOCK DUT").
- Capacidad conversacional multi-turno heredada del modelo base Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no documentado específicamente en la model card para este checkpoint).
- Capacidad de contexto extendido hasta 131.072 tokens mediante override de YaRN en tiempo de ejecución (la configuración almacenada mantiene 32.768).
- Capacidades multilingües heredadas del modelo base (no verificadas ni documentadas en la model card).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Generación de bloques de función para PLC: el modelo produce `FUNCTION_BLOCK` completos con declaración de variables y lógica de scan a partir de una especificación textual. Es adecuado porque fue entrenado con reward ejecutable sobre MatIEC/GCC, lo que favorece código que compila.
- Migración y refactorización de lógica de control: dado un bloque existente o una descripción funcional, el modelo puede reescribirlo en Structured Text estándar con nomenclatura consistente, aprovechando su ventana de 32.768 tokens (ampliable a 131.072 con YaRN) para manejar programas largos.
- Asistencia en entornos de desarrollo industrial: integrado como autocompletado o generador de esqueletos en IDE de PLC, usando la plantilla de chat de Qwen2.5 con mensajes de sistema que restrinjan la salida a Structured Text.
- Generación de variantes de tareas de control: el modelo puede producir variantes de un bloque base cambiando condiciones de entrada/salida, útil para generar baterías de pruebas o material docente.
- Evaluación automatizada de código PLC: combinado con el harness MatIEC → C → GCC del dataset PLC-Bench, puede usarse como generador dentro de pipelines de evaluación continua de modelos de código industrial.
- Prototipado de lógica de dependencia y recuperación: aunque su rendimiento en el conjunto de desafío es bajo (2,83/100), puede servir como punto de partida para generar borradores que un ingeniero revise en tareas con dependencias entre bloques.
- Fine-tuning posterior: al ser un checkpoint de parámetros completos con licencia Apache-2.0, puede usarse como base para ajustes específicos de una planta o familia de PLC con datos propios.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son de evaluación ejecutable nativa (MatIEC → C → GCC, scan de 10 ms, una respuesta por tarea, semilla 42, temperatura 0,7, top-p 0,8, top-k 20, repetition penalty 1,05, límite de 8.192 tokens de salida y contexto de 131.072 tokens con YaRN):

| Conjunto de evaluación | Puntuación media de escenario / 100 | Compila | Todos los escenarios pasan |
|---|---:|---:|---:|
| Composición, 1.000 tareas | 90,99 | 953/1000 | 890/1000 |
| Dependencia/recuperación, 150 tareas | 2,83 | 48/150 | 0/150 |

En el conjunto de desafío de 150 tareas, 27 respuestas alcanzaron el límite de tokens de salida y esos resultados se mantienen en la puntuación. La puntuación media promedia el porcentaje de escenarios que pasan por tarea; los fallos de compilación o de interfaz puntúan cero. El conjunto de composición incluye 13 tareas básicas retenidas y 987 tareas sintéticas con pares de primitivas retenidas. El conjunto de desafío tiene 15 familias de dependencia/recuperación con diez variantes relacionadas cada una; sus referencias y trazas se congelaron tras el entrenamiento y nunca se usaron para actualizar pesos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado y bastante más para contexto de 131.072 tokens.
- GPU recomendadas: H20 (usadas en el entrenamiento), A100 40/80 GB, H100, L40S; para contexto extendido con YaRN, GPU con 80 GB o más.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto corto, o en GPUs de 16-24 GB si se cuantiza a 8 bits o 4 bits (no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se documentan instrucciones específicas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en PLC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLC-RL (este modelo) | ~7,6B | 32.768 (131.072 con YaRN) | 90,99/100 en composición; 2,83/100 en desafío | Apache-2.0 | Hugging Face |
| PLC-SFT | ~7,6B | No disponible | No disponible en esta ficha (es el baseline SFT) | Apache-2.0 | Hugging Face |
| PLC-OPD | ~7,6B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| PLC-RL-OPD | ~7,6B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | ~7,6B | 32.768 (128K con YaRN) | No disponible para Structured Text | Apache-2.0 | Hugging Face |

Los tres modelos companion (PLC-SFT, PLC-OPD y PLC-RL-OPD) comparten base, tamaño y licencia, y difieren en la estrategia de post-entrenamiento (SFT puro, OPD con referencia privilegiada y combinación RL+OPD respectivamente). No se han publicado en la información disponible resultados comparativos numéricos entre ellos.

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de dependencia y recuperación: 2,83/100 de puntuación media y 0/150 tareas con todos los escenarios aprobados. No es fiable para lógica que requiera coordinación entre bloques o recuperación ante fallos.
- El 5,65% del corpus de entrenamiento (565 ejemplos) no proviene de programas sintéticos controlados, y las filas no son aplicaciones industriales independientes; el riesgo de sobreajuste a patrones sintéticos es relevante.
- La evaluación usa un override de YaRN a 131.072 tokens que no está en la configuración almacenada (32.768). Cargar el modelo por defecto produce un comportamiento distinto al de la evaluación publicada.
- El checkpoint es anterior a una aclaración de redacción sobre semántica de temporizadores usada en la evaluación actual; puede haber discrepancias en ese aspecto.
- Los resultados se obtienen con una sola semilla de entrenamiento y una sola semilla de decodificación; no hay estimación de varianza.
- Riesgo de alucinación en APIs de PLC, nombres de variables y semántica de scan no presentes en el prompt; el modelo no tiene verificación en tiempo de inferencia.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Qwen2.5-7B-Instruct.
- Idiomas soportados no declarados; el entrenamiento se centra en Structured Text (inglés técnico) y no hay garantía de calidad en otros idiomas.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el usuario debe verificar el cumplimiento en su jurisdicción y en el contexto de seguridad industrial.
- En producción industrial, el código generado debe revisarse y validarse por ingenieros antes de desplegarse en un PLC real; el modelo no sustituye la verificación funcional ni las certificaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL
- Repositorio GitHub (código y evaluador): https://github.com/zwpride/PLC-Bench
- Directorio Industrial-Coder (PLC-Coder): https://github.com/CSJianYang/Industrial-Coder/tree/main/PLC-Coder
- Colección PLC-Bench en Hugging Face: https://huggingface.co/collections/Multilingual-Multimodal-NLP/plc-bench-6b1e82e9279c29b5f1b10a88
- Dataset y evaluador PLC-Bench: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/PLC-Bench
- Modelo companion PLC-SFT: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-SFT
- Modelo companion PLC-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-OPD
- Modelo companion PLC-RL-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL-OPD
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
