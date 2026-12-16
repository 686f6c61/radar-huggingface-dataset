# Multilingual-Multimodal-NLP/PLC-SFT

## Resumen

PLC-SFT es un modelo de lenguaje especializado en generación de código IEC 61131-3 Structured Text (ST), el estándar de programación de autómatas programables (PLC) en entornos industriales. Lo desarrolla el grupo Multilingual-Multimodal-NLP y parte de Qwen2.5-7B-Instruct, sobre el que se ha aplicado un ajuste fino supervisado (SFT) de parámetros completos, sin adaptadores LoRA ni fusiones posteriores.

El modelo resuelve un problema muy concreto: los LLM generalistas producen código PLC que a menudo no compila o no cumple la semántica de ejecución del estándar. PLC-SFT se ha entrenado con 10.000 ejemplos del dataset PLC-Bench y se evalúa con un arnés ejecutable real (`MatIEC -> C -> GCC`) que compila y simula el código generado a un periodo de escaneo de 10 ms, en lugar de usar un juez LLM.

Es relevante porque forma parte de una familia de cuatro checkpoints (SFT, RL con GRPO, OPD y RL+OPD) que comparten el mismo punto de partida, lo que permite comparar de forma controlada el efecto de distintas estrategias de post-entrenamiento sobre una tarea industrial verificable. El checkpoint almacena pesos BF16 completos de aproximadamente 7,6B parámetros y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2), derivado de Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion almacenada; 131.072 tokens en evaluacion mediante override de YaRN en tiempo de ejecucion |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el entrenamiento se centra en Structured Text IEC 61131-3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, pesos completos; repo de 15,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal Qwen2 de aproximadamente 7,6B parámetros, heredado de Qwen2.5-7B-Instruct. El ajuste es de parámetros completos (full-parameter SFT), sin LoRA ni merge de adaptadores, y se realizó con ms-swift 3.12.6 en BF16 con ZeRO-2 sobre dos GPU H20. El entrenamiento consistió en una época y 144 pasos, optimizador AdamW con tasa de aprendizaje 1e-5 y decaimiento coseno, longitud empaquetada de 3.072 tokens, pérdida solo sobre los tokens del asistente y semilla 42.

El corpus de entrenamiento contiene 10.000 ejemplos procedentes de 2.034 unidades de programa, divididos por pares de primitivas fuente o sintéticas en 9.003 ejemplos de optimización y 997 de validación. De ellos, 9.435 (el 94,35%) son cinco formas de tarea derivadas de 1.887 programas sintéticos controlados; la propia model card advierte que las filas no son aplicaciones industriales independientes. El checkpoint corresponde al paso 144 final de SFT y no ha recibido actualizaciones posteriores de RL ni de OPD. Un detalle relevante: el checkpoint es anterior a una aclaración de redacción sobre semántica de temporizadores que usa la evaluación actual.

## Capacidades

- Generación de código IEC 61131-3 Structured Text, en particular bloques de función (`FUNCTION_BLOCK`) y tipos de datos definidos por el usuario (`DUT`).
- Cumplimiento de reglas estructurales del estándar: declaración de variables, interfaces de entrada/salida y asignaciones por ciclo de escaneo.
- Generación de código orientado a compilación con MatIEC y posterior compilación a C con GCC.
- Razonamiento de tareas composicionales: combinación de primitivas conocidas para construir programas nuevos.
- Capacidad conversacional heredada del modelo base (formato chat con plantilla de mensajes, rol de sistema y usuario).
- Soporte de tool calling / function calling: no documentado en la model card (heredado potencialmente del base, pero no verificado).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Generación asistida de bloques de función PLC: el modelo produce `FUNCTION_BLOCK` completos con declaración de variables e interfaz, listos para pasar por MatIEC y compilar. Es adecuado porque se ha entrenado específicamente con ese formato y se evalúa con compilación real.
- Migración y reescritura de lógica heredada a Structured Text: dado un requisito funcional expresado en lenguaje natural, el modelo genera el bloque equivalente en ST, útil en proyectos de modernización de líneas de producción.
- Generación de plantillas para tipos de datos de usuario (DUT): creación de estructuras de configuración y estados para máquinas, con declaraciones tipadas conformes al estándar.
- Prototipado rápido de lógica de control en simuladores: los bloques generados se pueden ejecutar en el arnés MatIEC/GCC a 10 ms de escaneo para validar comportamiento antes de desplegar en hardware.
- Docencia y formación en IEC 61131-3: el modelo sirve como generador de ejemplos y ejercicios de código ST con estructura canónica, útil en cursos de automatización.
- Evaluación comparativa de estrategias de post-entrenamiento: al compartir punto de partida con PLC-RL, PLC-OPD y PLC-RL-OPD, este checkpoint actúa como línea base de SFT en experimentos reproducibles con semilla fija.
- Generación de código para tareas composicionales: el modelo combina primitivas familiares para resolver tareas nuevas; en el conjunto de composición de 1.000 tareas obtiene una puntuación media de 66,80/100.

## Benchmarks y rendimiento

Evaluación ejecutable registrada en la model card (una respuesta por tarea, semilla 42, temperatura 0,7, top-p 0,8, top-k 20, penalización de repetición 1,05, límite de salida de 8.192 tokens, contexto de 131.072 tokens con override YaRN):

| Conjunto de evaluacion | Puntuacion media / 100 | Compila | Todos los escenarios pasan |
|---|---:|---:|---:|
| Composicion, 1.000 tareas | 66,80 | 756/1000 | 630/1000 |
| Dependencia/recuperacion, 150 tareas | 2,66 | 43/150 | 0/150 |

Notas de la evaluación: la puntuación promedia el porcentaje de escenarios superados por tarea; los fallos de compilación o de interfaz puntúan cero. El éxito de tarea completa exige que pasen todos los escenarios. En el conjunto desafiante de 150 tareas, 29 respuestas alcanzaron el límite de tokens de salida y esos resultados se mantienen en la puntuación. No se ha usado juez LLM, reparación de código ni remuestreo por corrección. El conjunto de composición incluye 13 tareas básicas retenidas y 987 tareas sintéticas con pares retenidos de primitivas familiares. El conjunto desafiante tiene 15 familias de dependencia/recuperación con diez variantes relacionadas cada una, con referencias y trazas congeladas tras el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos, más KV cache; con contexto de 32.768 tokens la memoria adicional es significativa.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: H20 (usadas en el entrenamiento), A100 40/80 GB, H100; para inferencia en BF16 con contexto largo se recomienda al menos 24 GB.
- Cabe en GPU de consumo: sí en cuantización de 4 u 8 bits en tarjetas con 12-24 GB (RTX 3090, RTX 4090, RTX 4080); en BF16 completo requiere 24 GB o más.
- Opciones de despliegue: transformers (documentado con ejemplo de código), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp/Ollama no están documentados por el autor, aunque el formato safetensors es compatible con las principales pilas de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PLC-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLC-SFT (este) | ~7,6B | 32.768 (131.072 con YaRN) | 66,80 / 2,66 | Apache 2.0 | Hugging Face |
| PLC-RL | ~7,6B | no disponible | no disponible en esta ficha | Apache 2.0 (presumible, misma familia) | Hugging Face |
| PLC-OPD | ~7,6B | no disponible | no disponible en esta ficha | Apache 2.0 (presumible, misma familia) | Hugging Face |
| PLC-RL-OPD | ~7,6B | no disponible | no disponible en esta ficha | Apache 2.0 (presumible, misma familia) | Hugging Face |
| Qwen2.5-7B-Instruct (base) | ~7,6B | 32.768 nativo | no disponible | Apache 2.0 | Hugging Face |

Los tres modelos hermanos (PLC-RL, PLC-OPD y PLC-RL-OPD) parten de este mismo checkpoint de SFT, por lo que la comparación directa aísla el efecto de GRPO con recompensa ejecutable y de OPD con referencia privilegiada. No se dispone en la información proporcionada de resultados numéricos de esos modelos ni del base en el arnés PLC-Bench.

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de dependencia y recuperación: 2,66/100 y 0/150 tareas con todos los escenarios superados. No es fiable para lógica con dependencias entre bloques o recuperación de estados.
- Sesgo de dominio: el 94,35% de los ejemplos de entrenamiento provienen de programas sintéticos controlados, no de aplicaciones industriales reales; la generalización a código de producción es incierta.
- Riesgo de alucinación en interfaces y nombres de variables: los fallos de compilación o de interfaz puntúan cero, y en el conjunto de composición 244 de 1.000 tareas no compilan.
- Diferencia entre configuración almacenada y evaluación: el config guarda 32.768 tokens de contexto sin YaRN; la evaluación usó 131.072 tokens con un override en tiempo de ejecución. Cargar por defecto no reproduce el contexto de evaluación.
- El checkpoint es anterior a una aclaración de semántica de temporizadores usada en la evaluación actual, lo que puede introducir discrepancias en tareas con temporizadores.
- Resultados basados en una única semilla de entrenamiento y una única semilla de decodificación; no hay intervalos de confianza publicados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de las obligaciones de atribución y de la licencia del modelo base Qwen2.5-7B-Instruct.
- No se documentan idiomas soportados ni capacidades de tool calling o agentes; no asumir su disponibilidad en producción sin verificación.
- El número de descargas (74) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-SFT
- Repositorio GitHub (código y evaluador): https://github.com/zwpride/PLC-Bench
- Directorio Industrial-Coder / PLC-Coder: https://github.com/CSJianYang/Industrial-Coder/tree/main/PLC-Coder
- Colección PLC-Bench en Hugging Face: https://huggingface.co/collections/Multilingual-Multimodal-NLP/plc-bench-6b1e82e9279c29b5f1b10a88
- Dataset y evaluador PLC-Bench: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/PLC-Bench
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo hermano PLC-RL: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL
- Modelo hermano PLC-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-OPD
- Modelo hermano PLC-RL-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL-OPD
