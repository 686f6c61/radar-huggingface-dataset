# drwahl/nat_vla_so101_block_stack_sim

## Resumen

`nat_vla_so101_block_stack_sim` es un ajuste fino mediante LoRA del modelo visión-lenguaje-acción (VLA) `ahad-j/nat-vla-450m`, que a su vez deriva de LFM2-VL-450M. Lo publica el usuario drwahl y está orientado a una única tarea robótica: apilar un bloque de 30 mm sobre otro con un brazo SO-101 en simulación. El repositorio contiene únicamente el adaptador LoRA (r=32, alpha 64) junto con los procesadores que transportan la normalización, no los pesos completos del modelo base.

El modelo no está pensado como un VLA de propósito general, sino como un artefacto de experimentación reproducible: entrena sobre el dataset `drwahl/so101_block_stack_sim` con el protocolo definido en el repositorio `vla-test`, siguiendo la misma configuración que el modelo de referencia `drwahl/pi05_so101_block_stack_sim`. Su interés actual es metodológico, ya que documenta cómo se adapta un VLM de 450M de parámetros a control robótico mediante tokenización de acciones y un LoRA sobre el backbone LFM2.

Los resultados publicados son deliberadamente modestos: en la evaluación sobre 150 layouts retenidos, ejecutando el chunk completo de 32 pasos, apila 3,0 de 150 bloques y levanta 27,0 en cada una de tres semillas adicionales. La decodificación es greedy, por lo que todas las semillas puntúan igual. Es, por tanto, un checkpoint de investigación con rendimiento limitado y no una política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (backbone LFM2 de LFM2-VL-450M) con acciones tokenizadas; adaptador LoRA sobre el backbone, `lm_head` denso como cabeza de acción y visión congelada |
| Parametros totales | 450M en el modelo base; el adaptador LoRA es un subconjunto (r=32, alpha 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other` / `lfm1.0`) |
| Formato de pesos | safetensors (adaptador LoRA en `adapter/` con procesadores) |

## Arquitectura y entrenamiento

El modelo parte de `ahad-j/nat-vla-450m`, un VLA construido sobre el backbone LFM2 de LFM2-VL-450M. La innovación clave del diseño es que las acciones se representan como tokens añadidos al vocabulario del VLM, de modo que el `lm_head` actúa como cabeza de acción. En este ajuste fino el `lm_head` se mantiene denso y se desata de los embeddings de entrada, que permanecen preentrenados; la torre de visión está congelada. El adaptador LoRA se aplica sobre el backbone LFM2.

El entrenamiento se realizó sobre `drwahl/so101_block_stack_sim` con la configuración `train/nat_vla_so101.yaml` del repositorio `vla-test`: 20.000 pasos con batch de 4, siguiendo el protocolo del modelo `pi05_so101_block_stack_sim`. Se conservan la normalización, el optimizador y la longitud de chunk del checkpoint base, pero se acorta el decaimiento coseno de 50.000 a 20.000 pasos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación: apilado de un bloque de 30 mm sobre otro con un brazo SO-101 en simulación.
- Generación de acciones como tokens en chunks de 32 pasos, decodificadas de forma greedy.
- Percepción visual integrada mediante la torre de visión del VLM base (congelada durante el ajuste).
- Condicionamiento por instrucción en lenguaje natural heredado del VLM base, aunque no se documenta su alcance efectivo en esta tarea.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Reproducción de experimentos VLA en simulación: sirve como checkpoint de referencia para comparar recetas de ajuste fino (LoRA sobre LFM2, acciones tokenizadas) frente al protocolo `pi05_so101_block_stack_sim`, cargándolo con LeRobot sobre los pesos base.
- Estudio de tokenización de acciones: permite analizar cómo un VLM de 450M representa acciones discretas en el vocabulario y cómo afecta desatar el `lm_head` de los embeddings de entrada.
- Evaluación de pipelines de simulación: el script `sim/scripts/eval.py` con `--no-rtc --no-smooth` permite medir el rendimiento sobre los 150 layouts retenidos con las mismas puertas de evaluación que filtraron el oráculo.
- Docencia e investigación en robótica: ejemplo completo y de bajo coste (repo de 0,2 GB, adaptador sobre 450M) para ilustrar el flujo LeRobot → dataset → entrenamiento → evaluación.
- Baseline negativo o de ablación: sus cifras (3,0 de 150 apilados) sirven como referencia baja para contrastar mejoras en la misma tarea y protocolo.
- Prototipado de integración con SO-101: útil para validar la cadena de carga del adaptador y los procesadores de normalización antes de escalar a modelos mayores o datos reales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Apilados correctos (chunk completo de 32 pasos, 150 layouts retenidos) | 3,0 de 150 |
| Levantamientos (lift) por semilla, en tres semillas adicionales | 27,0 |
| Consistencia entre semillas | idéntica (decodificación greedy) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone de 450M en precisión de 16 bits, el modelo base ocupa del orden de 1 GB, más el adaptador y los procesadores.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería poder alojar el modelo base.
- ¿Cabe en GPU de consumo? No confirmado, pero el tamaño del backbone (450M) y del repositorio (0,2 GB) sugieren que sí en GPUs de consumo modernas.
- Opciones de despliegue: LeRobot (carga el adaptador sobre los pesos base mediante `hf download` y el script `sim/scripts/eval.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `drwahl/nat_vla_so101_block_stack_sim` | 450M base + LoRA | no disponible | 3,0/150 apilados (chunk completo) | LFM Open License v1.0 | Hugging Face (adaptador) |
| `drwahl/pi05_so101_block_stack_sim` | no disponible | no disponible | protocolo de referencia del mismo dataset | no disponible | Hugging Face |
| `ahad-j/nat-vla-450m` | 450M | no disponible | modelo base sin ajuste a esta tarea | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Rendimiento muy bajo en la tarea objetivo: solo 3,0 de 150 apilados correctos, lo que lo hace inadecuado para uso práctico más allá de la investigación.
- Entrenado exclusivamente en simulación; no se documenta transferencia a un SO-101 real.
- Decodificación greedy: todas las semillas producen el mismo resultado, sin diversidad estocástica.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar los pesos base `ahad-j/nat-vla-450m` y los procesadores incluidos para la normalización.
- Licencia LFM Open License v1.0: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse `LICENSE` y `NOTICE` antes de cualquier despliegue.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en el contexto robótico; el modelo puede generar secuencias de acción no válidas.
- Limitaciones de contexto e idioma: no documentadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drwahl/nat_vla_so101_block_stack_sim
- Modelo base: https://huggingface.co/ahad-j/nat-vla-450m
- Dataset de entrenamiento: https://huggingface.co/datasets/drwahl/so101_block_stack_sim
- Modelo de referencia del protocolo: https://huggingface.co/drwahl/pi05_so101_block_stack_sim
- Repositorio de código: https://github.com/danwahl/vla-test
- SO-ARM100 / SO-101: https://github.com/TheRobotStudio/SO-ARM100
