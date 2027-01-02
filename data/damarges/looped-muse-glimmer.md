# damarges/Looped-Muse-Glimmer

## Resumen

Looped Muse Glimmer es un parche experimental de inferencia para el motor Citri 0.5.8 que modifica el comportamiento de Muse Glimmer 1.5 30B, un modelo de lenguaje de 30.000 millones de parámetros distribuido en formato GGUF. El parche no entrena pesos nuevos ni requiere adaptadores: en su lugar, ejecuta una segunda pasada por la red feed-forward del bloque 48 en cada token, reutilizando los pesos existentes y mezclando el resultado extra con un factor de 0,25 sobre el estado residual. El objetivo es mejorar la precisión en la generación de código sin penalizar de forma significativa la velocidad de generación.

El autor, damarges, lo presenta como una prueba de concepto de "repetición de capas" (layer repetition) orientada a AMD RDNA3 y al ecosistema Citri. La selección del bloque 48 se hizo midiendo la reducción de NLL sobre 322 posiciones de calibración en dos cuantizaciones distintas (Meta INT4-Q4_K e ISTA GSQ-RCO-IQ3_S), y después se validó con un piloto de nueve problemas de Python. Los resultados iniciales (5/9 frente a 3/9 del modelo base) no se reprodujeron con otra semilla, por lo que el autor lo describe explícitamente como un punto de partida práctico, no como una mejora demostrada.

Es relevante ahora porque explora una vía poco común para aumentar la capacidad de razonamiento en modelos abiertos sin reentrenar: añadir cómputo en tiempo de inferencia sobre capas concretas, con un coste de latencia bajo y compatible con el GGUF ya descargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Muse Glimmer 1.5 30B, 52 bloques FFN); parche de repetición del FFN del bloque 48 en inferencia |
| Parametros totales | 30.000 millones (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de evaluación de 512 tokens) |
| Tipos de cuantizacion | GGUF: Q4_K_XL (Unsloth), Meta INT4-Q4_K, ISTA GSQ-RCO-IQ3_S; comparación con BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (el parche es código y datos de evaluación; no incluye pesos) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B, un transformer de 30.000 millones de parámetros con 52 bloques feed-forward. Looped Muse Glimmer no entrena nada: es un parche de runtime para el motor Citri 0.5.8 que, tras la pasada normal por el bloque 48, vuelve a ejecutar las proyecciones gate, up y down del FFN sobre el estado residual normalizado, y suma el resultado extra escalado por 0,25 mediante una copia separada del vector de normalización post-FFN. La atención se ejecuta una sola vez. Los pesos originales permanecen intactos en disco y el bucle se desactiva con `REPEAT=0`.

La elección del bloque 48 se basó en un cribado de los 52 FFN, evaluando cada uno a fuerza 0,25 sobre dos GGUF previos y midiendo la reducción de NLL en 322 posiciones de calibración y 319 de validación. El bloque 48 dio la mayor reducción consistente en ambos modelos (0,00437 y 0,00289 en calibración; 0,00794 y 0,00743 en validación), aunque sin cambiar el número de predicciones top-1 correctas. En el piloto de código con Unsloth Q4_K_XL se compararon también el bloque 42, combinaciones de ambos y dos repeticiones; una segunda pasada adicional redujo la velocidad un 5,8 % y empeoró los resultados. No se especifican datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), solo que es un finetune de Muse Glimmer 1.5 30B.

## Capacidades

- Generación de texto en inglés y generación de código en Python, TypeScript, Rust y Dart (según las ventanas de evaluación del autor).
- Razonamiento de código multi-turno en tareas de tipo agente: el piloto DeepSWE emplea hasta 256 turnos por tarea.
- Refinamiento iterativo dentro de una misma pasada: la repetición del FFN del bloque 48 añade un paso extra de cómputo por token antes de predecir el siguiente.
- Compatibilidad con el motor Citri 0.5.8 y con llama.cpp (la build de CPU implementa la misma pasada extra).
- Soporte de cuantizaciones GGUF de distintos orígenes (Unsloth, Meta, ISTA).
- No se documentan capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- **Generación de código en producción con GGUF existente**: el parche se aplica sobre el GGUF de Muse Glimmer que ya se tenga descargado, sin convertir pesos ni reentrenar, y se puede desactivar con `REPEAT=0` si no aporta en un dominio concreto.
- **Evaluación de técnicas de repetición de capas**: investigadores que quieran reproducir el cribado de los 52 FFN con sus propios datos de calibración pueden reutilizar el parche y los CSV del repositorio como plantilla experimental.
- **Despliegue en GPUs AMD RDNA3**: el autor etiqueta el proyecto con `amd` y `rdna3`, de modo que sirve como referencia para ejecutar modelos de 30B cuantizados en ese hardware con el motor Citri.
- **Tareas de reparación de código con agentes**: el piloto DeepSWE muestra el modelo resolviendo tareas de tipo "interprocedural taint checks" en hasta 256 turnos; es adecuado para pipelines de evaluación de agentes de código.
- **Comparación de fidelidad frente a BF16**: el script de evaluación compara logits frente al GGUF BF16 de Unsloth en ventanas de 512 tokens, útil para medir el impacto de una modificación de runtime sobre la distribución de predicciones.
- **Punto de partida para experimentos de inferencia adaptativa**: la idea de repetir un bloque concreto a fuerza 0,25 se puede trasladar a otros modelos GGUF para probar si el coste extra de cómputo mejora la tasa de acierto en pruebas reales.

## Benchmarks y rendimiento

Piloto de código (9 problemas de Python seleccionados, seed 42, Unsloth Q4_K_XL):

| Passes FFN extra | Resueltos por el checker original | Respuestas que agotan el límite de tokens | Generación (tokens/s) |
|---|---:|---:|---:|
| Ninguno | 3/9 | 1 | 161,9 |
| 42 × 1 | 3/9 | 1 | 164,6 |
| **48 × 1** | **5/9** | **0** | **162,5** |
| 48 × 2 | 2/9 | 2 | 153,0 |
| 42 y 48 × 1 cada uno | 3/9 | 2 | 155,4 |
| 42 y 48 × 2 cada uno | 3/9 | 2 | 138,3 |

El autor indica que, tras auditar el checker original, la línea base y 48 × 1 pasan a 7/9 y 9/9 respectivamente, pero que las dos tareas extra resueltas no se reprodujeron con la seed 43. Las otras cuatro configuraciones no tienen auditoría equivalente.

DeepSWE (pares verificados, 7/7 tareas):

| Configuración | Tareas resueltas |
|---|---:|
| Bloque 48 × 1 | 7/7 |
| Bucle desactivado | 6/7 |

La única diferencia de veredicto fue la tarea "Bandit · Interprocedural taint checks": ambas ejecuciones llegaron a 256 turnos y conservaron las 293 comprobaciones existentes, pero solo la ejecución con bucle pasó las 66 comprobaciones de la funcionalidad solicitada. La ejecución con bucle tardó más.

Cribado de calibración (bloque 48):

| Modelo | Reducción de NLL en calibración | Reducción de NLL en validación | Cambio en predicciones top-1 correctas |
|---|---:|---:|---:|
| Meta INT4-Q4_K | 0,00437 | 0,00794 | 0 de 319 |
| ISTA GSQ-RCO-IQ3_S | 0,00289 | 0,00743 | 0 de 319 |

Fidelidad frente a BF16: 2.560 predicciones por configuración sobre ventanas idénticas de 512 tokens de Python, TypeScript, Rust, Dart y prosa en inglés, comparando los 202.048 logits por posición. Los valores concretos de perplejidad, KL y acuerdo top-1 están en `fidelity.csv` y no se reproducen en la información disponible.

## Requisitos de hardware

- El modelo base tiene 30.000 millones de parámetros; en GGUF Q4_K_XL el tamaño típico ronda los 17-19 GB, aunque la información proporcionada no da cifras exactas de VRAM.
- El autor ha probado el parche en GPUs AMD RDNA3 con el motor Citri 0.5.8 y en build de CPU de llama.cpp; no se indican modelos concretos de GPU.
- No se documenta si cabe en GPUs de consumo; el uso de cuantizaciones Q4 sugiere que es viable en tarjetas con 24 GB de VRAM, pero no está confirmado en la información disponible.
- Opciones de despliegue: motor Citri 0.5.8 (requerido para el parche) y llama.cpp (build de CPU con la pasada extra implementada).
- Rendimiento medido: 161,9 tokens/s sin bucle y 162,5 tokens/s con 48 × 1 en el piloto (prácticamente sin penalización); dos pasadas caen a 153,0 tokens/s.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Looped Muse Glimmer (parche sobre Muse Glimmer 1.5 30B) | 30.000 M | no disponible | MIT | Parche y datos en HF; pesos base en unsloth/Muse-Glimmer-1.5-30B-GGUF |
| Muse Glimmer 1.5 30B (base, sin bucle) | 30.000 M | no disponible | no disponible en la información | GGUF en Unsloth |
| Otras variantes cuantizadas de Muse Glimmer 1.5 30B | 30.000 M | no disponible | no disponible | Meta INT4-Q4_K, ISTA GSQ-RCO-IQ3_S |

No se dispone de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que la mejora de 5/9 frente a 3/9 no se reprodujo con la seed 43; el parche debe tratarse como un punto de partida experimental, no como una optimización demostrada.
- El cribado de bloques se hizo sobre dos GGUF (Meta INT4-Q4_K e ISTA GSQ-RCO-IQ3_S) y no establece cuál es el mejor bloque para Unsloth Q4_K_XL.
- El piloto tiene un tamaño muestral muy pequeño (9 problemas de Python, 7 tareas en DeepSWE); no hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K).
- El parche solo funciona con el motor Citri 0.5.8; en llama.cpp solo se ha implementado en la build de CPU.
- El modelo base está etiquetado únicamente en inglés; no hay evidencia de rendimiento multilingüe.
- No se documentan sesgos, riesgo de alucinación ni restricciones de uso comercial más allá de la licencia MIT declarada.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0,0 GB: contiene código y datos, no pesos, por lo que requiere descargar el GGUF base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/damarges/Looped-Muse-Glimmer
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Launcher: ./run.sh (en el repositorio)
- Cliente de prueba: ./ask.py (en el repositorio)
- Parche: ./citri-0.5.8.patch (en el repositorio)
- Datos del piloto: ./benchmarks.csv (en el repositorio)
- Cribado de los 52 bloques: ./layers.csv (en el repositorio)
- Datos de fidelidad BF16: ./fidelity.csv (en el repositorio)
- Resultados DeepSWE: ./deepswe-selected.csv (en el repositorio)
