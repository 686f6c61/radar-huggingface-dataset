# CKL/agent-armageddon-a1-condensed-ckpts

## Resumen

`agent-armageddon-a1-condensed-ckpts` es una colección de checkpoints de investigación (solo pesos) publicada por el usuario CKL, construida sobre el modelo base Ministral 3 3B Base 2512 de Mistral AI. Corresponde a la etapa `A1_condensed_sft` de un linaje experimental denominado Halo, orientado a entrenar agentes en un juego de artillería por turnos llamado Crater mediante aprendizaje por imitación de profesores y autoaprendizaje con refuerzo.

El modelo no es un asistente de propósito general ni un modelo afinado para conversación: es un artefacto de ablación que documenta el proceso de SFT sobre "partidas de razonamiento condensado" generadas por profesores. Cada carpeta `ckpt/step-NNNN/` contiene un paso de optimizador guardado, y el repositorio incluye un `MANIFEST.json` con tamaños y hashes sha256 de cada fichero.

Su relevancia es metodológica más que práctica: sirve para estudiar cómo un modelo pequeño de 3B parámetros adquiere habilidades de agente multi-turno mediante imitación y GRPO con recompensa de pago, y para reproducir ablaciones de recetas de entrenamiento. El autor advierte explícitamente de que no está ajustado para uso general y de que no se publican estados de optimizador, logs, datos ni elementos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Ministral 3 3B Base 2512) |
| Parametros totales | 3B (según el modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints por paso de optimizador) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base 2512, un transformer decoder-only de aproximadamente 3.000 millones de parámetros. Sobre esa base, el autor aplica una receta de entrenamiento por etapas: el estudiante parte del modelo base y se entrena en Crater, un juego de artillería por turnos, con un prompt de completación simple (plain-completion). Las etapas de SFT imitan movimientos de profesores generados con razonamiento condensado; las etapas de autojuego emplean el GRPO ambiental de Halo con una recompensa de pago (payoff); y existe además una etapa de control entrenada contra una recompensa aleatoria, lo que permite comparar el efecto del aprendizaje real frente a un baseline sin señal.

Esta colección corresponde concretamente a la etapa `A1_condensed_sft`, que es una de las ramas de ablación del linaje. El repositorio no publica estados de optimizador, logs, datos de entrenamiento ni ítems de evaluación, por lo que la reproducibilidad completa del proceso no es posible a partir de este artefacto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre el uso de RLHF o DPO más allá de la mención al GRPO ambiental.

## Capacidades

- Generación de texto por completación simple, orientada a la toma de decisiones en un juego por turnos.
- Razonamiento multi-paso dentro de partidas de artillería por turnos (Crater), con contexto de estado de juego.
- Aprendizaje por imitación de movimientos de profesores con razonamiento condensado.
- Autoaprendizaje mediante GRPO ambiental con recompensa de pago.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de visión, audio ni otras modalidades.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking": la model card menciona razonamiento condensado en los profesores, pero no se especifica el uso de etiquetas think en la inferencia del estudiante.

## Casos de uso

- Investigación en aprendizaje por imitación de agentes: usar los checkpoints para estudiar cómo evoluciona la política del estudiante a lo largo de los pasos de optimizador guardados en partidas de Crater.
- Ablaciones de recetas de SFT: comparar la rama `A1_condensed_sft` con otras ramas del linaje Halo para aislar el efecto del razonamiento condensado en los profesores.
- Estudio de GRPO ambiental: analizar la etapa de autojuego con recompensa de pago frente a la etapa de control con recompensa aleatoria para medir la contribución de la señal de recompensa.
- Reproducción de experimentos de agente en juegos por turnos: cargar los pesos y evaluar la política en el entorno Crater para replicar resultados de la ablación.
- Análisis de dinámica de entrenamiento: inspeccionar diferencias entre checkpoints consecutivos (`step-NNNN`) para estudiar deriva de parámetros y estabilidad.
- Punto de partida para futuros ajustes: usar los pesos como inicialización en experimentos propios de SFT o RL sobre el mismo dominio de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3B parámetros, en fp16 requiere aproximadamente 6 GB de VRAM para los pesos, más overhead de activaciones y contexto; en cuantización de 8 bits rondaría 3-4 GB y en 4 bits unos 2 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: para fp16, una RTX 4090 (24 GB) o A100/H100 con margen amplio; para cuantizaciones bajas, GPUs consumer de 8-12 GB podrían ser suficientes.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se cuantice o se use fp16 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama y vLLM son viables tras convertir los safetensors a GGUF o cargar los pesos directamente; no se documenta compatibilidad específica con TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| agent-armageddon-a1-condensed-ckpts | 3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Checkpoints de investigación, no ajustado para uso general |
| Ministral 3 3B Base 2512 | 3B | no disponible | Apache 2.0 | Hugging Face (modelo base oficial) | Modelo base sin ajuste de agente |
| Otros modelos de agente de 3B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables directos en la información proporcionada |

## Limitaciones y advertencias

- Checkpoints de investigación: el autor indica explícitamente que no están ajustados para uso general y que no deben emplearse como asistentes en producción.
- No se publican estados de optimizador, logs, datos ni ítems de evaluación, lo que impide la reproducción completa del entrenamiento.
- El modelo está especializado en un juego por turnos concreto (Crater); su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación y de respuestas incoherentes fuera del dominio de entrenamiento, dado el régimen de completación simple y la ausencia de ajuste conversacional.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza experimental de los pesos hace desaconsejable su uso en producción sin evaluación adicional.
- El repositorio ocupa 69,3 GB, lo que refleja múltiples checkpoints por paso; conviene descargar selectivamente los pasos de interés.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/agent-armageddon-a1-condensed-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
