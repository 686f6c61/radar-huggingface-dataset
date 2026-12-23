# jiajinda/pear-adaptive-rl-checkpoints

## Resumen

`jiajinda/pear-adaptive-rl-checkpoints` es un repositorio de checkpoints que contiene adaptadores LoRA resultantes de experimentos de aprendizaje por refuerzo (RL) sobre el modelo base `mit-han-lab/Qwen3.8-27B-PEAR`, un modelo de 27.000 millones de parámetros orientado a tareas de razonamiento y control. El autor, `jiajinda`, publica estos checkpoints como respaldo de sus notas privadas de experimentación, no como un modelo listo para uso general.

El repositorio no incluye los pesos del modelo base: únicamente contiene adaptadores LoRA con rango 64, alpha 128 y precisión float32, entrenados con el framework PEFT. Los experimentos se evalúan en un entorno de manipulación robótica (`libero_spatial`) sobre 58 estados reservados, midiendo tiempo de cómputo y tasa de éxito. La relevancia actual radica en que documenta una técnica de RL adaptativo (PEAR) aplicada a un modelo de 27B, con resultados preliminares de aceleración de inferencia de hasta el 47 % manteniendo la tasa de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: mit-han-lab/Qwen3.8-27B-PEAR) |
| Parametros totales | 27B (heredados del modelo base; no disponibles en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptadores en float32) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA; sin pesos base) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente adaptadores LoRA (rango 64, alpha 128, float32) entrenados mediante PEFT sobre el modelo base `mit-han-lab/Qwen3.8-27B-PEAR`. No se incluyen los pesos del modelo base ni los estados del optimizador. La técnica de entrenamiento se denomina PEAR y se aplica con variantes de RL adaptativo: ramas de decisión "stop-or-continue" con distintos pesos (200 y 5), ventajas derivadas de tiempos de ejecución, y un segundo método basado en grupos que comienzan en mitad de un episodio.

Los checkpoints se evalúan en el benchmark `libero_spatial` con 58 estados reservados, una única ejecución por estado y tiempo de cómputo medido. Los resultados reportados incluyen aceleraciones de entre el 13 % y el 47 % respecto al PEAR original, con tasas de éxito de 52/58 a 55/58 (frente a 55/58 del PEAR original). Un checkpoint adicional (`run3a/step12`) no ha sido evaluado.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen3.8-27B-PEAR; no detalladas en el repositorio).
- Control y planificación en entornos de manipulación robótica (`libero_spatial`).
- Decisión adaptativa "stop-or-continue" para reducir tiempo de cómputo en inferencia.
- Aprendizaje por refuerzo con ventajas basadas en tiempos de ejecución.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información.

## Casos de uso

- Investigación en RL adaptativo: el repositorio sirve como referencia reproducible para comparar variantes de PEAR (ramas stop-or-continue con distintos pesos, ventajas basadas en tiempos, grupos que empiezan a mitad de episodio) sobre un modelo de 27B.
- Aceleración de inferencia en robótica: los checkpoints `run2/step12` reducen el tiempo de cómputo de 32,3 s a 17,0 s (47 % más rápido) manteniendo 55/58 de éxito en `libero_spatial`, útil para políticas de control en tiempo casi real.
- Evaluación de políticas en entornos simulados: los 58 estados reservados de `libero_spatial` permiten medir tasa de éxito y latencia de forma estandarizada.
- Desarrollo de técnicas de decisión temprana: las ramas stop-or-continue permiten al modelo terminar la inferencia antes cuando la confianza es suficiente, aplicable a pipelines con presupuesto de cómputo limitado.
- Reproducción de experimentos de RL: los hashes SHA-256 y la estructura de carpetas (`a19/step12`, `a19b/step12`, `run2/step06`, `run2/step12`, `run3a/step12`) permiten verificar la integridad de cada checkpoint.
- Base para fine-tuning posterior: al ser adaptadores LoRA sobre un modelo de 27B, pueden combinarse con otros adaptadores o servir de punto de partida para nuevas rondas de RL.

## Benchmarks y rendimiento

| Checkpoint | Metodo | Resultado | Exito | SHA-256 |
|---|---|---|---|---|
| a19/step12 | Ramas stop-or-continue, peso 200 | 13 % mas rapido (rango 95 % incluye sin cambio) | 53/58 | f7063c84c989dfb0 |
| a19b/step12 | Ramas stop-or-continue, peso 5, ventaja por tiempos | 39 % mas rapido | 55/58 | f0cff758f769b37a |
| run2/step06 | Metodo 2: grupos que empiezan a mitad de episodio | 36 % mas rapido que PEAR original | 52/58 (original 55/58) | b42d60ba8250fd05 |
| run2/step12 | Metodo 2: grupos que empiezan a mitad de episodio | 47 % mas rapido que PEAR original (32,3 a 17,0 s) | 55/58 (original 55/58) | bfb5d57ac2304828 |
| run3a/step12 | Borrador mientras el brazo se mueve, primer formato | No evaluado | - | f3c1f2244dfc144e |

Evaluación sobre 58 estados reservados de `libero_spatial`, una ejecución por estado, tiempo de cómputo medido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Al tratarse de adaptadores LoRA sobre un modelo base de 27B, los requisitos de VRAM vienen determinados por el modelo base, no por el repositorio.
- GPU recomendadas: no disponibles. Para un modelo de 27B en precisión completa se requieren GPUs de gama alta (A100, H100) o cuantización para GPUs de consumo; el repositorio no especifica configuración.
- Cabe en GPU de consumo: no disponible en la información.
- Opciones de despliegue: no disponibles. El repositorio usa la librería PEFT, por lo que los adaptadores se cargan sobre el modelo base con `peft` + `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los tiempos de cómputo medidos en `libero_spatial` son de 32,3 s (PEAR original) y 17,0 s (`run2/step12`), pero corresponden a la tarea específica, no a throughput general de generación de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jiajinda/pear-adaptive-rl-checkpoints (adaptadores LoRA) | 27B (base) | no disponible | 55/58 en libero_spatial, 47 % mas rapido que PEAR original | apache-2.0 | Hugging Face (solo adaptadores) |
| mit-han-lab/Qwen3.8-27B-PEAR (modelo base) | 27B | no disponible | 55/58 en libero_spatial, 32,3 s | no disponible en la informacion | Hugging Face |
| Otros modelos de 27B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base: es inutilizable sin descargar `mit-han-lab/Qwen3.8-27B-PEAR`.
- No incluye estados del optimizador, por lo que no permite reanudar el entrenamiento desde el punto exacto.
- El autor lo describe como "backup for ourselves" con números de registro de notas privadas; la documentación es mínima y no sigue una model card estándar.
- La evaluación se limita a 58 estados de `libero_spatial` con una sola ejecución por estado, lo que reduce la significancia estadística (el propio autor indica que el rango del 95 % para `a19/step12` incluye "sin cambio").
- El checkpoint `run3a/step12` no ha sido evaluado.
- No se detallan sesgos, riesgos de alucinación, idiomas soportados ni limitaciones de contexto.
- Aunque la licencia es apache-2.0, el uso comercial de los adaptadores puede estar condicionado por la licencia del modelo base, no especificada en la información.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jiajinda/pear-adaptive-rl-checkpoints
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
