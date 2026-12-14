# CKL/agent-armageddon-a2-moveonly-ckpts

## Resumen

`CKL/agent-armageddon-a2-moveonly-ckpts` es una colección de checkpoints de investigación publicada por el usuario CKL sobre el modelo base `mistralai/Ministral-3-3B-Base-2512`. No se trata de un modelo afinado para uso general, sino de un artefacto de experimentación que documenta la etapa `A2_moveonly_sft` dentro de un linaje de entrenamiento orientado a un juego de artillería por turnos denominado Crater, enmarcado en lo que el autor llama "Halo-competition lineage". El repositorio contiene únicamente pesos, sin estado del optimizador, logs, datos ni elementos de evaluación.

El modelo parte de Ministral 3 3B Base, un transformer de 3.000 millones de parámetros de Mistral AI, y se somete a un SFT sobre partidas de un profesor que solo ejecuta movimientos (de ahí "moveonly") en el juego Crater, con un prompt de completación simple. La relevancia es acotada: sirve como referencia reproducible para quienes investigan aprendizaje por imitación y GRPO en entornos de juego, no como modelo listo para producción. Con 0 descargas y 1 like en el momento de la consulta, su interés es puramente de investigación.

El tamaño del repositorio (69,3 GB) refleja la acumulación de múltiples checkpoints por paso de optimizador, cada uno en su carpeta `ckpt/step-NNNN/`, acompañados de un `MANIFEST.json` con tamaños y hashes sha256. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base) |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints por paso, con MANIFEST.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Ministral 3 3B Base 2512, un transformer decoder-only de 3.000 millones de parámetros. Sobre él se aplica un proceso de SFT en la etapa `A2_moveonly_sft`, donde el estudiante arranca desde el modelo base y se entrena con un prompt de completación simple sobre partidas de un profesor que solo realiza movimientos en el juego de artillería por turnos Crater. Según la model card, el linaje completo contempla etapas de SFT que imitan movimientos del profesor, etapas de self-play que emplean el GRPO ambiental de Halo con una recompensa de payoff, y una etapa de control entrenada contra una recompensa aleatoria.

Cada carpeta `ckpt/step-NNNN/` corresponde a un paso de optimizador guardado. No se publican el estado del optimizador, los logs, los datos de entrenamiento ni los elementos de evaluación, lo que limita la reproducibilidad completa del experimento. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO más allá del GRPO mencionado en las etapas de self-play.

## Capacidades

- Generación de texto mediante completación simple, en el formato de prompt empleado durante el SFT.
- Ejecución de movimientos en el juego de artillería por turnos Crater, que es el objetivo específico del entrenamiento.
- Aprendizaje por imitación de un profesor "moveonly" (solo movimientos) como brazo de ablación A2.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del contexto de juego.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación en aprendizaje por imitación: los checkpoints permiten estudiar cómo evoluciona la política de un modelo de 3B al imitar a un profesor que solo ejecuta movimientos en Crater, comparando pasos de optimizador concretos.
- Ablación controlada en entornos de juego: la etapa A2 forma parte de un diseño experimental con brazos de self-play y control con recompensa aleatoria, útil para aislar el efecto del SFT frente al GRPO.
- Reproducción de experimentos de GRPO ambiental: investigadores que quieran replicar el uso del GRPO de Halo con recompensa de payoff pueden partir de estos checkpoints como punto de comparación.
- Estudio de dinámica de entrenamiento: al publicarse checkpoints por paso con hashes sha256 en el MANIFEST, se puede analizar la trayectoria de los pesos a lo largo del SFT.
- Docencia y divulgación: sirve como ejemplo tangible de un pipeline SFT sobre un modelo base pequeño en un dominio acotado y verificable.
- Base para experimentos propios: quien investigue agentes en juegos por turnos puede reutilizar los pesos como inicialización y continuar el entrenamiento con su propio profesor o recompensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publican elementos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6 GB en fp16 para un modelo de 3B; aproximadamente 2-3 GB en cuantización de 4 bits, aunque los checkpoints se distribuyen en safetensors sin cuantizaciones publicadas.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia y ajuste fino ligero.
- Cabe en GPU de consumo: sí, un modelo de 3B en fp16 o cuantizado entra en GPUs consumer con 8 GB o más de VRAM.
- Opciones de despliegue: vLLM, llama.cpp u Ollama tras convertir los pesos a GGUF, y TGI; al ser checkpoints de investigación, requieren conversión y verificación previas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CKL/agent-armageddon-a2-moveonly-ckpts | 3.000 M | no disponible | no disponible | Apache 2.0 | Hugging Face, checkpoints de investigación |
| mistralai/Ministral-3-3B-Base-2512 | 3.000 M | no disponible | no disponible | Apache 2.0 (según base) | Hugging Face, modelo base |
| Alternativas de 3B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoints de investigación: no están ajustados para uso general y su comportamiento fuera del juego Crater es impredecible.
- No se publican datos de entrenamiento, logs ni elementos de evaluación, lo que impide auditar sesgos o verificar la calidad del ajuste.
- Riesgo de alucinación y de completaciones degeneradas fuera del formato de prompt de completación simple usado en el SFT.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe tras el ajuste.
- Longitud de contexto no documentada para esta variante.
- El repositorio ocupa 69,3 GB por la acumulación de checkpoints; conviene descargar solo las carpetas `ckpt/step-NNNN/` necesarias y verificar los hashes del MANIFEST.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto de investigación sin garantías, no se recomienda su despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/agent-armageddon-a2-moveonly-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
