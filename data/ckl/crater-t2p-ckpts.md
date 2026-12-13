# CKL/crater-t2p-ckpts

## Resumen

crater-t2p-ckpts es un conjunto de checkpoints de investigación publicados por el usuario CKL sobre el modelo base mistralai/Ministral-3-3B-Base-2512. No se trata de un modelo afinado para uso general, sino de una colección de pesos intermedios (weights only) correspondientes a la etapa `T2p_b_sft` de una línea de experimentos denominada "linaje Halo", orientada a un juego de artillería por turnos llamado Crater. El autor lo etiqueta explícitamente como research-checkpoint y advierte de que no está ajustado para uso general.

El interés de esta publicación es metodológico más que de producto: documenta un pipeline de entrenamiento que combina SFT sobre movimientos de un profesor, etapas de self-play con GRPO ambiental (según la receta de Halo) y una etapa de control entrenada contra una recompensa aleatoria. El repositorio ocupa 7,7 GB e incluye un `MANIFEST.json` con tamaños y hashes sha256 de cada fichero, pero no publica estados del optimizador, logs, datos ni elementos de evaluación.

La relevancia es acotada: sirve como material reproducible para investigadores interesados en RL aplicado a agentes en entornos de juego, no como un modelo listo para desplegar en producción. La información disponible sobre arquitectura, contexto o idiomas es escasa porque la model card se limita a describir la receta de entrenamiento y no las especificaciones del modelo base subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Ministral 3 3B Base 2512) |
| Parámetros totales | no disponible (el nombre del modelo base sugiere ~3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; únicamente indica que los checkpoints se construyen sobre Ministral 3 3B Base 2512 (revisión `6f9c4b12a95b139af68670a6713616b757923735`). Por tanto, la arquitectura es la del modelo base, que no se detalla en la información proporcionada.

El entrenamiento sigue una receta en varias fases sobre el juego de artillería por turnos Crater, con un prompt de completación simple. Las etapas de SFT imitan movimientos de un profesor; las etapas de self-play emplean GRPO ambiental con una recompensa de payoff; y una etapa de control entrena contra una recompensa aleatoria. Cada carpeta `ckpt/step-NNNN/` corresponde a un paso de optimizador guardado. No se publican estados del optimizador, logs, datos ni ítems de evaluación, lo que limita la reproducibilidad completa del experimento.

## Capacidades

- Generación de texto condicionada por el prompt de completación empleado en el entrenamiento.
- Toma de decisiones en un entorno de juego de artillería por turnos (Crater), presumiblemente mediante salidas de acción en formato de completación.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.
- Al ser checkpoints de investigación y no un modelo ajustado para uso general, no se garantiza ninguna capacidad fuera del dominio de entrenamiento.

## Casos de uso

- Investigación en RL para agentes: utilizar los checkpoints como punto de partida o referencia para reproducir y comparar variantes de GRPO ambiental en entornos de juego por turnos.
- Estudio de dinámicas de self-play: analizar cómo evolucionan las políticas guardadas en cada `step-NNNN` frente a la etapa de control con recompensa aleatoria.
- Evaluación de recetas de SFT frente a RL: comparar el rendimiento de la etapa `T2p_b_sft` con las etapas posteriores de self-play en el mismo entorno Crater.
- Reproducibilidad de experimentos: emplear `MANIFEST.json` (tamaños y sha256) para verificar la integridad de los pesos descargados en pipelines de investigación.
- Docencia y formación: usar el linaje como ejemplo didáctico de pipeline SFT + GRPO + control en un dominio acotado.
- Base para experimentos propios: partir de estos pesos para afinar en variantes del juego o en entornos similares, siempre dentro de un contexto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 7,7 GB, lo que sugiere pesos en precisión completa o mixta para un modelo de ~3B. En fp16 cabría en GPUs consumer de 8-12 GB; en cuantizaciones de 4 bits, en GPUs de 6-8 GB, aunque no se publican ficheros GGUF.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base, cabría esperar compatibilidad con RTX 3060/4060/4090 y GPUs de datacenter (A100, H100), pero es una inferencia no confirmada por el autor.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo base, pero no confirmado.
- Opciones de despliegue: no documentadas. Al publicarse solo safetensors sin tokenizador ni configuración descritos, el despliegue requeriría reconstruir la configuración desde el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| crater-t2p-ckpts | no disponible (~3B por el base) | no disponible | Apache 2.0 | Hugging Face (checkpoints de investigación) | Pesos intermedios, sin evaluación publicada |
| mistralai/Ministral-3-3B-Base-2512 | ~3B (según nombre) | no disponible | no disponible en esta información | Hugging Face | Modelo base del que derivan los checkpoints |
| Alternativas de ~3B para agentes en juegos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoints de investigación: el autor advierte explícitamente de que no están ajustados para uso general.
- Sin datos de evaluación: no se publican ítems de evaluación ni métricas, por lo que no es posible verificar su rendimiento.
- Sin logs ni estados del optimizador: la reproducibilidad del entrenamiento es limitada.
- Dominio restringido: el entrenamiento se centra en el juego Crater con un prompt de completación concreto; el comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Idiomas: no disponibles; no se garantiza un comportamiento multilingüe.
- Licencia: Apache 2.0, lo que permite uso comercial según los términos de la licencia, pero el autor no garantiza idoneidad para producción.
- Integridad: conviene verificar los ficheros con `MANIFEST.json` (sha256) antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/crater-t2p-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
