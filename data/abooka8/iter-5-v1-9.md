# abooka8/ITER-5-v1.9

## Resumen

ITER-5 v1.9 es un prototipo de investigación publicado por el usuario abooka8 en Hugging Face, orientado a explorar una arquitectura de tipo *looped transformer* (transformador con profundidad iterativa). El proyecto describe una configuración completa de 4 999 690 134 parámetros repartidos en 8 capas de preprocesado, un núcleo compartido de 24 capas aplicado entre 1 y 4 veces, y 8 capas posteriores, con anchura 3072, 24 cabezas de consulta, 4 cabezas KV, SwiGLU, RoPE, ventana de 2048 y contexto de 131 072 tokens. Sin embargo, esa configuración existe únicamente como especificación de meta-tensores y nunca se ha entrenado.

El repositorio contiene en realidad el prototipo v1.9, con 241 379 parámetros entrenados: una pila híbrida que combina micro-módulos aprendidos (`Gated` de 111 025 parámetros, `Decimal` de 5 780, `Units` de 7 501) con analizadores sintácticos escritos en Python (gramática de `if`, paréntesis, bucles de potencias y memoria discursiva). El alcance es una suite sintética estrecha: aritmética modular, expresiones booleanas, programas `if` sobre dos registros y discurso en ruso con pronombres.

Su relevancia es limitada y de carácter metodológico: sirve como banco de pruebas reproducible para arquitecturas con profundidad iterativa y para verificar afirmaciones sobre tareas controladas, no como un modelo de lenguaje de propósito general. El propio autor advierte que no reclama liderazgo frente a modelos de hasta 5B y que la generación libre queda fuera del alcance de las pruebas. Cabe señalar que el repositorio indica 0 descargas, 0 likes y un tamaño de 0.0 GB pese a referenciar un archivo comprimido de 16 MB descomprimido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (núcleo compartido de 24 capas aplicado K = 1..4 veces) con pila híbrida de micro-módulos aprendidos y analizadores en Python |
| Parametros totales | 241 379 entrenados; especificación completa de 4 999 690 134 parámetros (solo meta-tensores, sin entrenar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 131 072 (ventana de atención de 2048 según la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso en la tarea de discurso con pronombres; sin declaración de cobertura multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivos PyTorch `.pt` (`runs/{recall,gated,digits,units}-{13,29,47}.pt`) dentro de `ITER-5-v1.9.zip` |

## Arquitectura y entrenamiento

La especificación completa del proyecto contempla un transformador de profundidad iterativa: 8 capas de preprocesado, un núcleo de 24 capas con parámetros compartidos que se aplica entre 1 y 4 veces según la entrada, y 8 capas posteriores, con anchura 3072, 24 cabezas de consulta y 4 cabezas KV (razón 6:1), activación SwiGLU, codificación posicional RoPE, ventana de 2048 y contexto de 131 072. Esta configuración, con 4 999 690 134 parámetros, no ha sido entrenada: solo existe como descripción de meta-tensores.

La versión v1.9 que se entrega en el repositorio es una pila híbrida de 241 379 parámetros: un módulo `Gated` de transición de 17 estados (111 025 parámetros), un módulo `Decimal` (5 780) y un módulo `Units` con comparador 2→48→3 y evento 64→96→10 (7 501), gobernados por analizadores en Python para gramática de `if`, paréntesis, bucles de potencias y memoria discursiva. El entrenamiento se limita a una suite sintética estrecha (operaciones +, −, × módulo 10, expresiones booleanas con paréntesis, programas `if` sobre dos registros y discurso en ruso con pronombres). No se documentan tokenizador, corpus de entrenamiento, número de tokens ni fases de RLHF o DPO.

## Capacidades

- Aritmética sintética: suma, resta, multiplicación y modulo 10 sobre expresiones controladas.
- Evaluación de expresiones booleanas con paréntesis, incluida negación y operadores en ruso (`И`, `ИЛИ`).
- Ejecución de programas `if` sobre dos registros enteros con bucles de exponenciación.
- Resolución de pronombres en discurso en ruso mediante memoria discursiva.
- Ejecución de una suite estructurada de 24 096 pruebas sobre la pila v1.8.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni generación libre de texto.

## Casos de uso

- Validación de arquitecturas con profundidad iterativa: el proyecto permite reproducir experimentos donde un mismo núcleo se aplica K veces y medir el efecto en tareas controladas, sin necesidad de entrenar un modelo de miles de millones de parámetros.
- Investigación sobre memoria y estado recurrente: los módulos `Gated` de 17 estados sirven para estudiar transiciones finitas sobre secuencias cortas, con un coste de inferencia trivial.
- Verificación reproducible de resultados: el script `verify19.py` incluido permite recomprobar las cifras declaradas (354/354 en 118 tareas × 3 semillas, 939/939 en pares contrafactuales y 24 096/24 096 en la suite estructurada) en cualquier máquina.
- Análisis de sesgo y cobertura en pruebas sintéticas: el informe `ITER-5-v1.9-review.md` documenta errores reproducidos, lo que resulta útil para diseñar evaluaciones más estrictas de tareas de lógica y pronombres.
- Enseñanza de interpretación de modelos híbridos: permite mostrar la diferencia entre análisis simbólico en Python y módulos neuronales diminutos dentro de una misma pila de texto.
- Evaluación de discurso ruso con pronombres: como banco de pruebas para comparar con modelos mayores en la tarea específica de resolución de pronombres en frases con múltiples candidatos.

## Benchmarks y rendimiento

| Prueba | v1.8 | v1.9 |
|---|---:|---:|
| Condiciones `if` | 16,7 % | 100 % (120/120) |
| Exponenciación | 18,3 % | 100 % (120/120) |
| Lógica anidada | 83,3 % | 100 % (24/24) |
| Pronombres | 6,7 % | 100 % (90/90) |
| Total (118 tareas × 3 semillas) | 68/354 | 354/354 |
| Pares contrafactuales (313 × 3) | no disponible | 939/939 |
| Suite estructurada (pila v1.8) | 24 096/24 096 | 24 096/24 096 |

Advertencia del propio autor: las tres semillas producen predicciones idénticas para `new`/`disabled`, de modo que 354 corresponde a 118 tareas × 3 y no a 354 tareas independientes; además, dos tercios de las cláusulas de pronombres comparten bolsas de características con el entrenamiento. No se indican MMLU, HumanEval, GSM8K ni otras métricas estándar.

## Requisitos de hardware

- VRAM estimada: el prototipo entrenado ocupa del orden de 241 379 parámetros (menos de 1 MB en punto flotante de 32 bits), por lo que cabe en CPU.
- GPU recomendadas: no disponibles; no se requieren GPU dedicadas para ejecutar el prototipo.
- Cabe en cualquier GPU de consumo y también en CPU con PyTorch 2.14 y Python 3.10 o superior.
- Opciones de despliegue: ejecución directa con `demo19.py` y `verify19.py` del archivo `ITER-5-v1.9.zip`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tamaño del modelo hace que la ejecución sea inmediata en CPU para las pruebas sintéticas.

## Comparativa con modelos similares

No disponible. No hay modelos comparables identificados en la información proporcionada; además, la configuración completa de 4 999 690 134 parámetros nunca se ha entrenado y no existen resultados que permitan una comparación justa con modelos de tamaño similar.

## Limitaciones y advertencias

- Generación libre, programas arbitrarios, matemáticas generales y pronombres ambiguos quedan explícitamente fuera del alcance de las pruebas.
- El autor no reclama evidencia de liderazgo frente a modelos de hasta 5B; los resultados se refieren a una suite sintética estrecha.
- Sesgos de diseño en las métricas: dos tercios de las cláusulas de pronombres comparten bolsas de características con el entrenamiento y las tres semillas coinciden en `new`/`disabled`, lo que reduce el número efectivo de pruebas independientes.
- Parte de la funcionalidad reside en analizadores escritos en Python (gramática de `if`, paréntesis, bucles de potencias, memoria discursiva) más que en parámetros aprendidos.
- La configuración de 4 999 690 134 parámetros existe solo como meta-tensores; no debe interpretarse como un modelo entrenado.
- Sin datos sobre cuantización, despliegue en servidores de inferencia ni cobertura multilingüe más allá de las tareas en ruso.
- Licencia Apache 2.0 permite uso comercial, pero el estado de prototipo y la ausencia de pruebas fuera de la suite sintética desaconsejan su uso en producción.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/abooka8/ITER-5-v1.9
- Archivos incluidos en el repositorio: `ITER-5-v1.9.zip`, `ITER-5-v1.9.md` (informe en ruso) e `ITER-5-v1.9-review.md` (revisión independiente con lista de errores, en ruso).
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios ni demostraciones.
