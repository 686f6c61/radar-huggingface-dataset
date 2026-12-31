# hyu-nlp-eva-tam-66/20261021_static-grpo_lr1e-6_healthbench4500_qwen3-4b_s1_0to280

## Resumen

Este repositorio contiene checkpoints intermedios de entrenamiento por refuerzo (RL) publicados en bruto desde un pipeline VERL con FSDP, no pesos finales de inferencia en formato Transformers ni vLLM. El identificador del repositorio indica que se trata de un experimento de GRPO estático con tasa de aprendizaje 1e-6 sobre el conjunto HealthBench4500, partiendo de un modelo base Qwen3-4B, correspondiente a la semilla 1 y a un rango de pasos de 0 a 280.

El autor es la cuenta `hyu-nlp-eva-tam-66`, y el repositorio se etiqueta como `reinforcement-learning`, `training-checkpoint` y `region:us`. El tamaño del repositorio es de 399,6 GB, coherente con el almacenamiento de múltiples checkpoints FSDP completos (actor). Fue creado y actualizado el 31 de diciembre de 2026 y no registra descargas ni likes.

Su relevancia es estrictamente experimental: sirve para auditar la evolución del entrenamiento RL paso a paso, reanudar entrenamientos en VERL o fusionar checkpoints concretos con el merger FSDP correspondiente. No es un modelo listo para producción sin ese paso previo de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; detalles de capas no disponibles) |
| Parametros totales | 4 mil millones (segun el identificador del modelo base Qwen3-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo checkpoints FSDP en precision de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Checkpoints VERL FSDP (`checkpoints/global_step_N/actor/`), no safetensors ni GGUF de inferencia |

## Arquitectura y entrenamiento

El modelo parte de un Qwen3-4B y se somete a entrenamiento por refuerzo con GRPO estático y una tasa de aprendizaje de 1e-6 sobre HealthBench4500 (según lo reflejado en el nombre del repositorio). El entrenamiento se ejecuta con VERL sobre FSDP, por lo que los artefactos publicados son estados completos del actor distribuido, no pesos consolidados.

La model card indica que los checkpoints verificados son los pasos 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180 y 190, sin pasos pendientes. Como máximo se suben dos checkpoints simultáneamente, y solo se eliminan los 23 checkpoints locales recién subidos tras verificar tamaños y sumas de comprobación; los anteriores se conservan. No se detallan la composición del dataset, el número de tokens de entrenamiento ni si hubo fases adicionales de SFT, DPO o RLHF más allá del RL indicado.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B, en la medida en que el entrenamiento RL sobre HealthBench4500 los preserve.
- Especialización potencial en tareas de salud y evaluación clínica conversacional, dado el conjunto de entrenamiento indicado en el nombre.
- Capacidad de reanudación de entrenamiento RL en VERL: los checkpoints permiten continuar desde el paso 190 u otros pasos intermedios.
- Audición del proceso de entrenamiento paso a paso para estudiar dinámicas de GRPO estático.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reanudación de entrenamientos RL en VERL: los checkpoints `global_step_N/actor/` permiten retomar el entrenamiento desde el paso 190 o desde cualquier paso intermedio verificado, evitando repetir el cómputo previo.
- Fusión de pesos para inferencia: usando el merger FSDP de VERL correspondiente se pueden consolidar los pesos del actor en un formato Transformers utilizable con vLLM o similares.
- Investigación de dinámicas de GRPO estático: el repositorio conserva una traza densa (pasos cada 10) que permite analizar estabilidad, divergencia o mejoras de recompensa a lo largo del entrenamiento.
- Evaluación de especialización en salud: los checkpoints fusionados pueden evaluarse en HealthBench u otros benchmarks clínicos para medir el efecto del RL sobre el modelo base Qwen3-4B.
- Reproducibilidad experimental: al publicar los estados intermedios se facilita la reproducción de resultados por parte de terceros con la misma configuración (lr 1e-6, semilla 1).
- Depuración de pipelines FSDP: los checkpoints permiten probar procedimientos de conversión, sharding y recuperación de fallos en entornos VERL antes de aplicarlos a modelos más grandes.
- Auditoría de consumo de almacenamiento: el repositorio ejemplifica una estrategia de retención y verificación de checkpoints (eliminación solo tras comprobar tamaño y checksum).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 399,6 GB; se recomienda reservar al menos esa cifra más margen para la fusión y conversión de checkpoints.
- Memoria durante la fusión FSDP: no disponible en detalle; depende de la configuración del merger de VERL y del número de shards.
- VRAM para inferencia tras fusión: no disponible; para un modelo de 4 mil millones de parámetros se espera un rango típico de entre 8 y 16 GB en cuantizaciones de 16 y 8 bits, y menos en 4 bits, pero no hay datos oficiales.
- GPU recomendadas: no disponible; para el entrenamiento RL con FSDP se asume hardware de centro de datos (A100, H100), aunque no se especifica.
- Cabe en GPU de consumo: no disponible de forma oficial; tras fusionar y cuantizar, un modelo de 4B suele caber en RTX 4090, 4080 o superiores.
- Opciones de despliegue: únicamente VERL con FSDP y el merger correspondiente para obtener pesos utilizables; después podría desplegarse con vLLM, llama.cpp u Ollama si se convierte a formatos estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (checkpoints RL sobre Qwen3-4B) | 4B | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen3-4B (modelo base) | 4B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Ampliamente disponible |
| Otros checkpoints RL de GRPO sobre modelos 4B | ~4B | no disponible | no disponible | no disponible | Variable según autor |

No se dispone de datos comparativos suficientes en la información proporcionada para realizar una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Los artefactos NO son pesos de inferencia: son checkpoints VERL FSDP y requieren el merger correspondiente antes de usarse con Transformers, vLLM u otras herramientas.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos del modelo base (Qwen3-4B) y del autor.
- Idiomas no declarados: no hay garantía explícita de cobertura multilingüe más allá de la del modelo base.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Riesgo de alucinación: inherente a un modelo de 4B especializado en salud; cualquier uso clínico requeriría evaluación adicional y supervisión humana.
- Sesgos: no documentados; el entrenamiento sobre HealthBench4500 puede introducir sesgos específicos del conjunto.
- Tamaño del repositorio (399,6 GB) y política de retención de checkpoints: pueden complicar la descarga y la reproducibilidad si se eliminan pasos futuros.
- El identificador menciona `impl-ruscarl_s1_whole_rubric` en la model card, pero no hay documentación técnica que explique esa configuración.
- Fecha de creación en el futuro respecto a la mayoría de referencias habituales (2026-12-31): conviene verificar la autenticidad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva-tam-66/20261021_static-grpo_lr1e-6_healthbench4500_qwen3-4b_s1_0to280
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la búsqueda web proporcionada.
