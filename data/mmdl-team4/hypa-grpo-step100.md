# MMDL-team4/hypA-grpo-step100

## Resumen

hypA-grpo-step100 es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen3-VL-4B-Instruct, un modelo multimodal de visión y lenguaje de 4.000 millones de parámetros desarrollado por el equipo MMDL-team4. El adaptador no modifica el codificador visual ni el merger, sino únicamente las capas lineales del modelo de lenguaje, y está pensado para mejorar el rendimiento en tareas de razonamiento visual evaluadas con el benchmark MMMU.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 30 descargas, sin métricas de evaluación publicadas en la información disponible y con un pipeline de entrenamiento de solo 100 pasos sobre 524 preguntas. No es un modelo listo para producción, sino un experimento reproducible dentro de un trabajo académico (repositorio MMDL en GitHub) que ilustra el uso de RL con recompensa basada en reglas sobre un VLM compacto.

Arquitectónicamente hereda todo del modelo base: transformer multimodal con torre visual y modelo de lenguaje Qwen3 de 4B, licencia Apache-2.0 y pesos distribuidos como adaptador PEFT en safetensors (0,1 GB de repositorio). Cualquier uso práctico requiere descargar el modelo base y fusionar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3-VL (torre visual + LLM Qwen3) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es una fraccion (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y fusiona en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r 16, alpha 32, dropout 0.05 |
| Modulos adaptados | todas las capas lineales del modelo de lenguaje; vision encoder y merger congelados |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct, revision ebb281ec70b05090aa6165b016eac8ec08e71b17 |
| Libreria | peft 0.20.0, transformers 4.57.1, trl 0.29.1, vllm 0.11.0, torch 2.8.0, ms-swift 4.6.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo multimodal que combina un codificador de visión con un modelo de lenguaje Qwen3 de 4.000 millones de parámetros. El entrenamiento congela explícitamente la torre visual y el merger, de modo que toda la capacidad aprendida se concentra en las capas lineales del LLM mediante LoRA con rango 16 y alpha 32.

El método es GRPO con una recompensa basada en reglas sobre la respuesta final. Los hiperparámetros documentados son: 524 preguntas, 100 pasos, 8 generaciones por pregunta, batch efectivo de 128 (2 × 64 de acumulación), learning rate 1e-4 con scheduler coseno, coeficiente beta de 0.04 (regularización KL), epsilon 0.2 (clip) y un máximo de 2.048 tokens por completion. El entrenamiento se ejecutó con ms-swift 4.6.0 en modo `rlhf_type grpo` con vLLM en colocación. Los datos de entrenamiento provienen de OpenMedReason (CC-BY-4.0), MusiXQA (MIT) y 63 ítems de subconjuntos de Honey-Data-V2 (ChartQA, MathV360K_TQA, TallyQA, AI2D, TQA, Geometry3K, ScienceQA).

## Capacidades

- Razonamiento visual y respuesta a preguntas sobre imágenes, heredado del modelo base Qwen3-VL-4B-Instruct.
- Razonamiento multimodal orientado a dominios médicos y musicales, por la composición del dataset de entrenamiento (OpenMedReason, MusiXQA).
- Comprensión de gráficos y diagramas (ChartQA, AI2D), aritmética visual (MathV360K_TQA, Geometry3K) y conteo (TallyQA).
- Preguntas de ciencia a nivel educativo (ScienceQA).
- Generación de texto y razonamiento en lenguaje natural a través del LLM subyacente.
- Capacidades de tool calling, agentes o thinking mode: no documentadas específicamente para este adaptador; dependen del modelo base y no se confirman en la información disponible.

## Casos de uso

- Investigación en RL para VLMs: reproducir el pipeline GRPO con recompensa basada en reglas sobre un VLM de 4B, usando el repositorio MMDL y los ficheros `args.json` y `trainer_state.json` incluidos.
- Evaluación comparativa de adaptadores LoRA: servir como punto de comparación (step100) frente a otros checkpoints del mismo entrenamiento para estudiar la evolución del reward.
- Experimentos de razonamiento visual médico: el adaptador incorpora datos de OpenMedReason, por lo que puede explorarse en tareas de interpretación de imágenes clínicas siempre que se valide su fiabilidad.
- Análisis de gráficos y tablas: aprovechando los subconjuntos ChartQA y AI2D del entrenamiento para prototipos de extracción de información de figuras.
- Investigación en aritmética visual: útil para estudiar cómo el RL afecta a tareas de geometría y matemáticas sobre imagen (Geometry3K, MathV360K_TQA).
- Base para ablaciones de hiperparámetros: al ser un adaptador pequeño y con configuración documentada, sirve como punto de partida para barridos de beta, epsilon o número de generaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `mmmu` y un repositorio de evaluación, pero no incluye cifras de MMMU ni de ningún otro benchmark.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB para los pesos, más overhead de activaciones y caché KV; en cuantización de 4 bits podría situarse en torno a 3-4 GB, aunque el adaptador se distribuye en bf16 y se fusiona en bf16.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB en bf16; en 8-12 GB requeriría cuantización del modelo base.
- Opciones de despliegue: transformers + PEFT (flujo documentado con `merge_and_unload(safe_merge=True)`), vLLM 0.11.0 (usado en entrenamiento), y potencialmente llama.cpp u Ollama tras convertir el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hypA-grpo-step100 (este) | 4B (base) + LoRA | no disponible | Apache-2.0 | Adaptador PEFT en HF |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible en esta ficha | Apache-2.0 | Modelo base completo en HF |
| Otros adaptadores GRPO del mismo equipo | 4B (base) + LoRA | no disponible | Apache-2.0 | no disponible en la informacion |

La comparación relevante es contra el propio modelo base sin adaptador: este checkpoint representa 100 pasos de GRPO sobre Qwen3-VL-4B-Instruct, por lo que su interés es el delta de rendimiento frente a la versión Instruct original, delta que no está cuantificado en la información disponible.

## Limitaciones y advertencias

- No hay métricas de evaluación publicadas: no es posible afirmar que el adaptador mejore al modelo base en ninguna tarea concreta.
- Entrenamiento muy corto (100 pasos, 524 preguntas): riesgo alto de sobreajuste a la distribución de recompensa y de olvido catastrófico limitado pero real en el LLM adaptado.
- La recompensa es basada en reglas sobre la respuesta final, lo que puede favorecer formatos concretos y penalizar respuestas correctas con formato distinto.
- Sesgos del modelo base Qwen3-VL-4B-Instruct no evaluados ni mitigados en este adaptador.
- Riesgo de alucinación inherente a los VLMs, especialmente en dominios médicos (OpenMedReason) donde una respuesta errónea puede tener consecuencias graves.
- Idiomas soportados no documentados; el dataset de entrenamiento es mayoritariamente en inglés, lo que puede degradar el rendimiento en castellano.
- Restricciones de licencia de los datos: el subconjunto TQA es CC BY-NC 3.0 (no comercial) y el resto de subconjuntos de Honey-Data-V2 no han sido verificados por el autor. Aunque el adaptador se declara Apache-2.0, el uso comercial puede verse afectado por las licencias de los datos de entrenamiento.
- El adaptador no incluye el modelo base: es obligatorio descargar Qwen3-VL-4B-Instruct en la revisión exacta indicada para garantizar compatibilidad.
- No hay pipeline declarado en Hugging Face ni demo pública.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MMDL-team4/hypA-grpo-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de evaluación, código de entrenamiento y reproducción: https://github.com/fijitlwkr/MMDL
