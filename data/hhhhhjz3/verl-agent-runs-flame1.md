# hhhhhjz3/verl-agent-runs-flame1

## Resumen

Este repositorio no es un modelo entrenado y publicado para inferencia, sino un archivo de artefactos de investigación (research artifacts) que recoge las salidas de una serie de ejecuciones de entrenamiento con verl-agent en el nodo de cómputo `orchard-flame-1`. Fue subido por el usuario `hhhhhjz3` el 10 de diciembre de 2026 y ocupa 313,2 GB, de los cuales unos 293 GiB corresponden a los datos copiados desde el disco local del nodo antes de que finalizara la asignación. El contenido son checkpoints intermedios, logs de lanzamiento y datos auxiliares, no un modelo listo para usar.

El material procede de tres experimentos de aprendizaje por refuerzo sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` (Apache-2.0): PPO, GRPO y GIGPO. Cada experimento guarda checkpoints en los pasos 50, 100 y 150, con los estados de actor y crítico, ficheros de optimizador, extra-state y una exportación en formato Hugging Face. La relevancia es por tanto reproducibilidad y análisis de dinámicas de entrenamiento RL, no despliegue en producción.

Dado que el repositorio no incluye model card técnica, licencia propia, idiomas declarados ni pipeline, los datos de esta ficha se limitan a lo que la model card del autor describe y a lo que se puede inferir del modelo base citado. Cualquier parámetro no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); el repositorio contiene estados de entrenamiento RL, no un modelo nuevo |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); no disponible para los checkpoints RL exportados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el repositorio; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens según su model card original |
| Tipos de cuantizacion | no disponible (los checkpoints se almacenan en precisión de entrenamiento, presumiblemente bf16/fp32; no se declara) |
| Idiomas soportados | no disponible en el repositorio; el modelo base es multilingüe (inglés, chino y otros) |
| Licencia | no disponible para el repositorio; el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (tag del repo) y exportación `huggingface/` dentro de cada checkpoint; también ficheros de optimizador y extra-state de verl |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: almacena los artefactos de tres ejecuciones de RL con la librería verl-agent sobre el mismo modelo base, Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. Los experimentos corresponden a tres algoritmos de optimización de política: PPO (con actor y crítico), GRPO (solo actor) y GIGPO (solo actor). Cada uno se detuvo en los pasos 50, 100 y 150, y los checkpoints incluyen, por rango, los ficheros de modelo, optimizador y extra-state, además de una exportación en formato Hugging Face.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de SFT, RLHF o DPO previas. Los ficheros `data/`, `constraints.txt`, `launch_*.out` y `launcher.log` (menos de 10 MB) contienen las entradas y los logs de las ejecuciones, y `wandb_backfill/` incluye historiales exportados de Weights & Biases de dos de los runs junto con el script que los generó. La innovación técnica destacable es de tipo metodológico: la preservación de estados intermedios de PPO, GRPO y GIGPO sobre el mismo base para permitir comparaciones controladas, no una innovación arquitectónica.

## Capacidades

- El repositorio no es un modelo desplegable; sus capacidades son las del modelo base Qwen2.5-1.5B-Instruct, no las de un artefacto RL validado.
- Generación de texto, razonamiento básico, código y matemáticas elementales, heredadas del base de 1,5B.
- Soporte de tool calling y function calling: no disponible en el repositorio; el base Qwen2.5-Instruct lo soporta según su model card original.
- Soporte de agentes y razonamiento multi-paso: es el objetivo de los entrenamientos con verl-agent, pero no se publican evaluaciones que lo confirmen.
- Capacidades multilingües: no disponible en el repositorio; el base es multilingüe.
- Capacidades especiales (thinking mode, visión, audio): no disponible; el base es solo texto.

## Casos de uso

- Reproducción de experimentos de RL: los checkpoints en los pasos 50, 100 y 150 permiten reanudar o comparar curvas de aprendizaje de PPO, GRPO y GIGPO sobre el mismo base, usando los logs de `launch_*.out` y `launcher.log` como referencia de configuración.
- Análisis de dinámicas de entrenamiento: los ficheros de optimizador y extra-state por rango permiten estudiar la evolución de momentos, normas de gradiente y estados internos a lo largo de los pasos.
- Investigación sobre estabilidad de PPO frente a GRPO/GIGPO: al disponer de actor y crítico en PPO y solo actor en los otros dos, se pueden comparar varianzas de recompensa y divergencias de política con los historiales de W&B exportados.
- Auditoría de configuraciones de verl-agent: `constraints.txt` y `ENVIRONMENT/` documentan las versiones de paquetes y los repos del Hub en caché, útiles para reconstruir el entorno exacto de las ejecuciones.
- Estudio de exportaciones Hugging Face intermedias: las carpetas `huggingface/` dentro de cada checkpoint permiten cargar versiones intermedias del actor para evaluar cómo evoluciona la calidad durante el RL.
- Docencia y formación en RL para LLM: el conjunto sirve como ejemplo real de layout de checkpoints de verl, con estructura por rango y ficheros auxiliares, para enseñar a interpretar salidas de entrenamiento distribuidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni métricas de recompensa agregadas más allá de los historiales de W&B de dos runs, que no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los checkpoints RL; para el base Qwen2.5-1.5B-Instruct en bf16 se requieren aproximadamente 3 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible para los checkpoints; para el base, cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090, A10, L4) es suficiente en bf16 o cuantización de 8 bits.
- Cabe en GPU de consumo: sí, el base de 1,5B cabe en GPUs consumer modernas; los checkpoints completos con optimizador y estados por rango no están pensados para inferencia y requieren espacio en disco del orden de decenas de GB.
- Opciones de despliegue: no disponible para los artefactos RL; para el base exportado en `huggingface/` se puede usar transformers, vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hhhhhjz3/verl-agent-runs-flame1 (este repo) | 1,5B (base) | no disponible en el repo | Artefactos RL (PPO/GRPO/GIGPO) | no disponible | Hugging Face, 313,2 GB |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Modelo instruct | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 tokens | Modelo base | Apache-2.0 | Hugging Face |
| verl-agent (librería) | no aplica | no aplica | Framework RL para LLM | no disponible en esta ficha | Repositorio del proyecto |

La comparación relevante no es de rendimiento, porque este repositorio no publica evaluaciones, sino de naturaleza del artefacto: frente a un modelo instruct listo para usar, este conjunto es material de investigación que requiere reconstruir el entorno y cargar checkpoints intermedios para obtener un modelo funcional.

## Limitaciones y advertencias

- No es un modelo listo para producción: son checkpoints intermedios de RL sin evaluación publicada ni model card técnica.
- Licencia del repositorio no disponible; el modelo base es Apache-2.0, pero la licencia de los artefactos derivados no se declara, lo que impide confirmar su uso comercial.
- Idiomas soportados no declarados en el repositorio; hay que remitirse al modelo base.
- Riesgo de alucinación y sesgos: no evaluados en este repositorio; heredables del base Qwen2.5-1.5B-Instruct.
- Los checkpoints incluyen estados de optimizador y extra-state de gran tamaño (143 GiB en PPO, 74 GiB en GRPO y GIGPO), lo que dificulta su descarga y almacenamiento.
- Los logs tienen entidades y usuarios de W&B anonimizados como `<wandb-entity>` y `<wandb-user>`, y las rutas de configuración apuntan al clúster original, por lo que no son directamente reproducibles sin adaptación.
- No se incluyen el entorno conda, las cachés de paquetes ni la caché de Hugging Face del nodo, lo que obliga a reconstruir dependencias a partir de `constraints.txt` y `ENVIRONMENT/`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/verl-agent-runs-flame1
- Modelo base citado: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base sin instrucciones: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Librería verl-agent: no disponible en la información proporcionada
- Paper o blog de verl-agent: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
