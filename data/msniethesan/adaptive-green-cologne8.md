# MSNiethesan/adaptive-green-cologne8

## Resumen

Adaptive-green-cologne8 es un adaptador LoRA publicado por el usuario MSNiethesan sobre el modelo base togethercomputer/Qwen3.5-2B, entrenado para una tarea muy concreta: decidir si se prolonga la fase verde (END) o se mantiene (HOLD) en un controlador de semáforos adaptativo. No es un modelo de propósito general, sino un adaptador de dominio entrenado con 3.572 ejemplos equilibrados entre ambas acciones, combinando observaciones de SUMO, ejemplos sintéticos en torno a los umbrales de decisión del profesor y casos END replicados.

El adaptador puntúa las dos acciones a partir de la espera máxima de la cola competidora, la ocupación de los carriles aguas abajo, los vehículos aproximándose y la brecha de presión de fase. RESCO se encarga de la selección de fase y de las transiciones legales de la señal. El repositorio ocupa 0,1 GB y se distribuye en formato PEFT/safetensors.

Su relevancia es acotada pero interesante como ejemplo de adaptación PEFT de un modelo de 2B a una tarea de control de tráfico con umbral calibrado por probabilidad logarítmica, y como caso práctico de integración entre un LLM pequeño y un simulador de tráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen3.5-2B) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el base es de 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el benchmark usa el base en Q8_0 con adaptador FP32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PEFT / safetensors |
| Modelo base | togethercomputer/Qwen3.5-2B |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Epocas de entrenamiento | 3 |
| Ejemplos de entrenamiento | 3.572 (1.284 SUMO, 1.080 sinteticos, casos END replicados) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante PEFT (LoRA) sobre el modelo base togethercomputer/Qwen3.5-2B durante tres épocas. El conjunto de entrenamiento tiene 3.572 ejemplos equilibrados entre la acción A (HOLD) y la acción B (END), y combina 1.284 observaciones reales de SUMO, 1.080 ejemplos sintéticos generados alrededor de los umbrales de decisión del profesor y casos END replicados. El manifiesto del dataset identifica las semillas de entrenamiento y validación.

La tarea consiste en puntuar dos acciones a partir de la espera máxima de la cola competidora, la ocupación de carriles aguas abajo, los vehículos que se aproximan y la brecha de presión de fase. Las etiquetas imitan una regla de espera en cola y ocupación. La decisión final se toma con la diferencia entre el logaritmo de la probabilidad de B y el de A como puntuación END, usando un umbral calibrado de -2,8110541719943285 ajustado sobre la semilla 15006. RESCO gestiona la selección de fase y las transiciones legales de la señal.

## Capacidades

- Clasificación binaria de acciones de control semafórico (HOLD frente a END) mediante puntuación de probabilidades logarítmicas.
- Evaluación de estado de tráfico a partir de variables SUMO: espera máxima de cola, ocupación aguas abajo, vehículos aproximándose y brecha de presión de fase.
- Calibración de umbral de decisión ajustable para equilibrar detección de casos END frente a falsos positivos.
- Integración con RESCO para la gestión de fases y transiciones legales.
- No se documentan capacidades de generación de texto general, tool calling, agentes, visión, audio ni multilingüismo más allá de lo que herede del modelo base.

## Casos de uso

- Control adaptativo de semáforos en simulación SUMO: el adaptador puntúa HOLD y END en cada llamada y el umbral calibrado decide la acción; encaja en pipelines de evaluación de políticas de tráfico con demanda fija de benchmark.
- Investigación en políticas de semáforos basadas en LLM: permite comparar una política imitada de una regla de espera y ocupación frente a baselines como arrival-time pressure o unlimited hold en escenarios idénticos.
- Calibración de umbrales de decisión: el flujo de log-probabilidad de B menos A permite ajustar el umbral sobre semillas de validación para maximizar detección de END sin degradar HOLD.
- Integración con RESCO: el adaptador actúa como módulo de decisión mientras RESCO aplica las transiciones legales, útil para prototipos de control de intersecciones.
- Evaluación comparativa de adaptadores PEFT: sirve como caso de referencia para medir cómo un LoRA de dominio sobre un base de 2B se comporta en tareas de clasificación estructurada.
- Análisis de robustez de políticas imitadas: los ejemplos sintéticos alrededor de umbrales permiten estudiar la sensibilidad del adaptador a cambios en las variables de entrada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Deteccion de END con umbral calibrado (110 casos, semilla 15006) | 5 de 6 casos END detectados |
| HOLD correctos con umbral calibrado (110 casos) | 98 de 104 |
| Deteccion de END con umbral por defecto (0) | 0 casos END detectados |
| Runs emparejados de una hora (semillas 16001-16003) | END elegido 212 veces en 302 llamadas |
| Retardo medio por viaje completado (adaptador) | 25,31 s |
| Viajes completados (adaptador) | 921,7 |
| Backlog final (adaptador) | 1.124,3 |
| Retardo medio (arrival-time pressure) | 30,44 s |
| Viajes completados (arrival-time pressure) | 920,3 |
| Backlog final (arrival-time pressure) | 1.125,7 |
| Retardo medio (unlimited hold) | 33,30 s |
| Viajes completados (unlimited hold) | 978 |
| Backlog final (unlimited hold) | 1.068 |
| Win rate de plataforma | 51,52% (medida separada del rendimiento de trafico) |

El backlog final incluye vehículos aún en la red y salidas pendientes. Las simulaciones Cologne8 usan demanda fija de benchmark y no establecen idoneidad en el mundo real.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,1 GB y el base es de 2B, por lo que la inferencia cabe en GPU consumer.
- GPU recomendadas: no disponibles; el benchmark se ejecuta con el base en Q8_0 y adaptador FP32, lo que sugiere viabilidad en GPUs de gama media.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más al usar cuantización Q8_0 del base de 2B.
- Opciones de despliegue: no se documentan; el uso con PEFT y safetensors es el formato publicado, y el benchmark emplea Q8_0 del base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaptive-green-cologne8 (este) | Adaptador LoRA sobre base de 2B | No disponible | 25,31 s de retardo medio, 921,7 viajes, backlog 1.124,3 | No disponible | Hugging Face (0 descargas, 0 likes) |
| Política arrival-time pressure | No aplica (regla) | No aplica | 30,44 s, 920,3 viajes, backlog 1.125,7 | No disponible | Baseline en el benchmark |
| Política unlimited hold | No aplica (regla) | No aplica | 33,30 s, 978 viajes, backlog 1.068 | No disponible | Baseline en el benchmark |
| Qwen3.5-2B (base) | 2B | No disponible | No disponible para esta tarea | No disponible | Hugging Face / Together |

No se dispone de comparativas con otros adaptadores LoRA de control de tráfico en la información proporcionada.

## Limitaciones y advertencias

- Las simulaciones Cologne8 usan demanda fija de benchmark y no establecen idoneidad en el mundo real.
- La equivalencia entre el base declarado (togethercomputer/Qwen3.5-2B) y la revisión pública usada en el benchmark (Qwen/Qwen3.5-2B, revisión 15852e8c16360a2fea060d615a32b45270f8a8fc) no está verificada.
- El umbral por defecto (0) no detecta ningún caso END; es imprescindible usar el umbral calibrado de -2,8110541719943285 o recalibrarlo.
- El win rate de plataforma del 51,52% es una medida separada del rendimiento de tráfico y no debe interpretarse como calidad de control.
- La licencia del adaptador no está disponible; el escenario Cologne de SUMO tiene licencia CC BY-NC-SA 3.0, lo que restringe el uso comercial del escenario.
- El modelo está entrenado para una tarea binaria muy concreta y no debe usarse como modelo de propósito general.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del adaptador.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/MSNiethesan/adaptive-green-cologne8
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-2B
- Revisión pública del base usada en benchmark: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- RESCO: https://github.com/Pi-Star-Lab/RESCO
- Licencia del escenario Cologne: https://creativecommons.org/licenses/by-nc-sa/3.0/
