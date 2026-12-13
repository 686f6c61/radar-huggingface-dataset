# CKL/crater-t4-partial-from-t2final-ckpts

## Resumen

crater-t4-partial-from-t2final-ckpts es un conjunto de checkpoints de investigación publicados por el usuario CKL, derivados del modelo base Mistralai Ministral 3 3B Base 2512. No se trata de un modelo afinado para uso general, sino de pesos intermedios (weights only) de la etapa `T4_selfplay` de una línea de entrenamiento denominada "Halo-competition lineage", orientada a un juego de artillería por turnos llamado Crater. El autor lo describe explícitamente como un run parcial de self-play iniciado desde el modelo final de SFT de la etapa T2, detenido en la actualización 10 y posteriormente superado por otro run arrancado desde el paso 25 de T2.

El interés del artefacto es fundamentalmente metodológico: documenta una receta de entrenamiento que combina fases de SFT (imitación de movimientos de un profesor), fases de self-play con GRPO ambiental y una recompensa de pago (payoff), y una etapa de control entrenada contra una recompensa aleatoria. Cada carpeta `ckpt/step-NNNN/` corresponde a un paso de optimizador guardado, y un `MANIFEST.json` lista cada fichero con su tamaño, sha256 y su padre.

Por su naturaleza, no es un modelo para producción ni para tareas generales: es material de investigación reproducible parcialmente, ya que el autor no publica estados de optimizador, logs, datos ni elementos de evaluación. La relevancia ahora mismo es acotada y circunscrita a quien investigue entrenamiento por refuerzo aplicado a agentes en entornos de juego con modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Ministral 3 3B Base 2512; no se detalla en la model card) |
| Parámetros totales | 3B (según el modelo base Ministral 3 3B Base 2512) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base 2512 (revisión `6f9c4b12a95b139af68670a6713616b757923735`), un transformer de aproximadamente 3.000 millones de parámetros. La model card no aporta detalles adicionales sobre la arquitectura interna, la longitud de contexto ni la composición del corpus original del modelo base. Los checkpoints publicados son únicamente pesos, sin estado de optimizador.

La receta de entrenamiento se describe en un párrafo: el estudiante parte del modelo base y se entrena sobre Crater, un juego de artillería por turnos, con un prompt de completación simple. Las etapas de SFT imitan movimientos de un profesor; las etapas de self-play emplean el GRPO ambiental de Halo con una recompensa de pago; y una etapa de control entrena contra una recompensa aleatoria. Este checkpoint concreto corresponde a la etapa `T4_selfplay`, en un run parcial iniciado desde el modelo final de SFT de T2 y detenido en la actualización 10, que fue reemplazado por un run posterior arrancado desde el paso 25 de T2. No se publican logs, datos ni ítems de evaluación, por lo que no es posible verificar curvas de aprendizaje ni calidad final.

## Capacidades

- Generación de texto por completación simple, en el formato de prompt empleado durante el entrenamiento (completion plano).
- Toma de decisiones secuenciales en el entorno del juego Crater (artillería por turnos), que es el objetivo declarado del entrenamiento.
- No se documentan capacidades de tool calling ni de function calling.
- No se documentan capacidades de agentes multi-paso fuera del entorno de entrenamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking, visión ni audio.
- Al ser checkpoints de investigación y no un modelo afinado para uso general, no debe asumirse ninguna capacidad más allá de la heredada del modelo base y del entrenamiento específico en Crater.

## Casos de uso

- Investigación en aprendizaje por refuerzo con GRPO: sirve como punto de partida o referencia para reproducir la receta de self-play con recompensa de pago en entornos de juego, comparando este run parcial con el run posterior iniciado desde el paso 25 de T2.
- Estudio de linajes de checkpoints: permite analizar la evolución de los pesos entre pasos de optimizador de una misma etapa, ya que cada carpeta `ckpt/step-NNNN/` corresponde a un paso guardado y el `MANIFEST.json` facilita la trazabilidad con sha256 y relaciones padre.
- Análisis de estabilidad del entrenamiento: al existir una etapa de control entrenada contra recompensa aleatoria, este checkpoint puede usarse para contrastar si el comportamiento aprendido depende de la señal de recompensa o es un artefacto del optimizador.
- Evaluación de agentes en juegos de artillería por turnos: el modelo puede desplegarse en el entorno Crater para medir la calidad de las jugadas generadas en la etapa T4 parcial.
- Reproducibilidad parcial de experimentos: como los pesos son safetensors y la licencia es Apache 2.0, se pueden cargar con las herramientas estándar del ecosistema Hugging Face para inspección y experimentación.
- Docencia y divulgación técnica: útil para ilustrar cómo se estructura un pipeline de SFT más self-play con GRPO en un modelo pequeño de 3B, siempre con la advertencia de que no es un modelo de propósito general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; como referencia orientativa para un transformer de 3B, en fp16 rondaría los 6-8 GB y en cuantizaciones de 4 bits podría situarse por debajo de 4 GB, aunque estos valores no están confirmados para este checkpoint concreto.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño del modelo base (3B) sería plausible en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: no documentadas; al ser pesos safetensors, en principio podrían cargarse con las librerías estándar de Hugging Face (transformers), aunque no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crater-t4-partial-from-t2final-ckpts | 3B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (checkpoint de investigación) |
| Ministral 3 3B Base 2512 (modelo base) | 3B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros modelos de 3B.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo afinado para uso general; el propio autor lo indica explícitamente.
- Run parcial detenido en la actualización 10 y superado por otro run iniciado desde el paso 25 de T2, por lo que su calidad es presumiblemente inferior a la de ese run posterior.
- No se publican estados de optimizador, logs, datos ni ítems de evaluación, lo que impide reproducir el entrenamiento por completo o verificar su calidad.
- No hay datos sobre sesgos, riesgo de alucinación ni comportamiento fuera del entorno Crater.
- Idiomas soportados no disponibles; no debe asumirse un rendimiento multilingüe.
- Longitud de contexto no disponible; no debe asumirse la del modelo base sin verificación.
- Licencia Apache 2.0, heredada del modelo base, permite uso comercial según los términos de dicha licencia, pero el autor no garantiza idoneidad para producción.
- No se documentan cuantizaciones ni formatos de despliegue probados; el uso en producción requeriría validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/crater-t4-partial-from-t2final-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
