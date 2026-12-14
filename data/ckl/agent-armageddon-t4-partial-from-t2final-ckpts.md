# CKL/agent-armageddon-t4-partial-from-t2final-ckpts

## Resumen

`CKL/agent-armageddon-t4-partial-from-t2final-ckpts` es un conjunto de checkpoints de investigación publicados por el usuario CKL sobre el modelo base `mistralai/Ministral-3-3B-Base-2512`. No se trata de un modelo afinado para uso general, sino de pesos intermedios (solo weights, sin estado del optimizador) de la etapa `T4_selfplay` de un linaje de entrenamiento orientado a un juego de artillería por turnos llamado Crater, dentro de lo que el autor denomina "Halo-competition lineage". El repositorio contiene únicamente los pasos guardados de una ejecución parcial de self-play que arrancó desde el modelo final de la etapa T2 (SFT) y se detuvo en la actualización 10.

La relevancia de esta publicación es acotada y de carácter experimental: sirve como material de estudio para quienes investigan recetas de self-play con recompensas basadas en payoff (GRPO ambiental) aplicadas a modelos pequeños, y permite reproducir o inspeccionar el estado intermedio de un pipeline por etapas. El autor advierte explícitamente de que estos checkpoints no están ajustados para uso general y que la ejecución fue superada por otra iniciada desde el paso 25 de T2.

El modelo base, Ministral 3 3B Base 2512, es un transformer de 3 mil millones de parámetros de Mistral AI, publicado bajo licencia Apache 2.0. El repositorio ocupa 7,7 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base 2512) |
| Parámetros totales | 3 mil millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente FP16/BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (weights only, sin estado del optimizador) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base 2512, un transformer decoder-only de 3 mil millones de parámetros. Sobre él se aplica un pipeline por etapas: el estudiante parte del modelo base y se entrena en Crater, un juego de artillería por turnos, con un prompt de completación simple. Las etapas SFT imitan movimientos de un profesor; las etapas de self-play emplean GRPO ambiental de Halo con una recompensa de payoff; y existe además una etapa de control que entrena contra una recompensa aleatoria.

Este repositorio concreto corresponde a la etapa `T4_selfplay`, en una ejecución parcial iniciada desde el modelo final de T2 (SFT) y detenida en la actualización 10. El autor indica que esta ejecución fue superada por otra iniciada desde el paso 25 de T2. Cada carpeta `ckpt/step-NNNN/` contiene un paso de optimizador guardado, y el archivo `MANIFEST.json` lista todos los archivos con tamaño, sha256 y su padre. No se publican estado del optimizador, logs, datos ni elementos de evaluación, lo que limita la reproducibilidad completa del experimento.

## Capacidades

- Generación de texto y completación de prompts, heredadas del modelo base Ministral 3 3B.
- Juego de artillería por turnos (Crater) mediante completación simple, objetivo principal del entrenamiento.
- Razonamiento multi-paso en el contexto del juego, derivado de las etapas de self-play.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes generales fuera del entorno de juego.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación en self-play con recompensas de payoff: el checkpoint permite inspeccionar cómo evoluciona un modelo pequeño durante las primeras actualizaciones de una etapa de self-play con GRPO ambiental, comparando el estado en el paso 10 con el modelo de partida.
- Estudio de linajes de entrenamiento por etapas: sirve para analizar el efecto de arrancar una etapa T4 desde el modelo final de T2 frente a arrancar desde un paso intermedio (el paso 25), que es la variante que el autor considera superior.
- Reproducción parcial de experimentos: con el `MANIFEST.json` se puede verificar la integridad de los pesos y reconstruir la secuencia de checkpoints guardados.
- Análisis de recetas de recompensa: al existir una etapa de control con recompensa aleatoria en el linaje, estos pesos permiten estudiar cómo se desvía el entrenamiento cuando la señal de recompensa no es informativa.
- Docencia y divulgación: como ejemplo práctico de pipeline SFT más self-play sobre un modelo de 3B con licencia permisiva.
- Punto de partida para experimentos propios: dado que la licencia es Apache 2.0 y los pesos están en safetensors, un investigador puede continuar el entrenamiento o evaluar el checkpoint en su propio entorno de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de evaluación, elementos de test ni logs de entrenamiento en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 6-7 GB para un modelo de 3B, más overhead de contexto y activaciones.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB; en 4 bits, en torno a 2-2,5 GB (estimaciones genéricas para 3B, no verificadas para este checkpoint).
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para FP16; GPUs consumer con 8 GB o más para cuantización.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, así como en GPUs de 8 GB con cuantización.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI, siempre que se conviertan los pesos safetensors a los formatos soportados; el repositorio no incluye GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CKL/agent-armageddon-t4-partial-from-t2final-ckpts | 3B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint de investigación, no apto para uso general |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible | Apache 2.0 | Hugging Face | Modelo base del anterior; uso general |
| no disponible | - | - | - | - | No se dispone de información sobre alternativas comparables en la búsqueda |

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está ajustado para uso general.
- Ejecución parcial y superada: se detuvo en la actualización 10 y fue reemplazada por una ejecución iniciada desde el paso 25 de T2.
- Sin datos de evaluación: no se publican elementos de test, logs ni métricas, por lo que no es posible verificar su rendimiento.
- Riesgo de alucinación: no evaluado; al ser un modelo base con entrenamiento específico de juego, es esperable un comportamiento pobre fuera de ese dominio.
- Sesgos: no documentados.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de pesos de investigación sin garantías, su uso en producción no está respaldado por el autor.
- Sin estado del optimizador: no se puede reanudar el entrenamiento exactamente desde el punto guardado.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/agent-armageddon-t4-partial-from-t2final-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
