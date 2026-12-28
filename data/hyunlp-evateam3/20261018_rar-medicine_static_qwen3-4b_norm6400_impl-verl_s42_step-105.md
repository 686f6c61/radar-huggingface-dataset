# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-105

## Resumen

El modelo `hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-105` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por el usuario `hyunlp-evateam3`. Se trata de un checkpoint intermedio (step 105) de un piloto de entrenamiento denominado `261018_medicine_static_pilot_seed42`, orientado al dominio de la medicina y entrenado con la librería veRL (framework de reinforcement learning para modelos de lenguaje) sobre FSDP.

El modelo conserva la arquitectura transformer de Qwen3-4B y sus aproximadamente 4.022 millones de parámetros en pesos BF16. El repositorio contiene tanto una exportación estándar de Transformers (formato safetensors y compatible con text-generation-inference) como una carpeta `original_checkpoint/` con los ficheros nativos de veRL/FSDP. La ventana de contexto, los idiomas y los datos de entrenamiento no están especificados en la model card ni en los metadatos del Hub.

La relevancia de esta ficha radica en que, al tratarse de un checkpoint intermedio de investigación (step 105) publicado sin model card extensa ni benchmarks, su uso en producción exige cautela. Está básicamente pensado para reproducir experimentos de ajuste con RL sobre dominio médico dentro del ecosistema Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino de Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (~4,0 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en BF16; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers BF16) y checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con aproximadamente 4,02 mil millones de parámetros en precisión BF16. Sobre esa base se ha aplicado un proceso de ajuste fino denominado `261018_medicine_static_pilot_seed42`, con semilla 42 y un checkpoint intermedio en el step 105. El entrenamiento se realizó con veRL (framework de reinforcement learning para LLM) sobre FSDP, lo que sugiere un pipeline de RLHF/GRPO o técnicas de optimización por refuerzo, aunque la model card no detalla el algoritmo exacto, el dataset ni el número de tokens de entrenamiento.

La model card únicamente indica que se exporta un checkpoint BF16 para Transformers y se conserva el checkpoint nativo en `original_checkpoint/`, eliminando el checkpoint local solo tras verificar tamaños y hashes SHA256 de los ficheros remotos. No se documentan innovaciones técnicas adicionales, datos de composición del dataset ni procesos de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en el estilo de Qwen3-4B-Instruct-2507.
- Ajuste orientado a dominio médico (piloto "medicine"), aunque sin evaluación publicada que cuantifique la mejora.
- Compatible con el pipeline `text-generation` de Transformers y con text-generation-inference (`endpoints_compatible`).
- Hereda las capacidades base de Qwen3-4B-Instruct-2507: razonamiento, generación de código y matemáticas (no verificadas tras el ajuste).
- Soporte de etiquetas think heredado del modelo base (modo de razonamiento de Qwen3).
- Capacidades multilingües: no disponibles explícitamente en la ficha; se asumen las del modelo base pero sin confirmar.

## Casos de uso

- Investigación en RL aplicado a dominio médico: el checkpoint permite reproducir o continuar el experimento `261018_medicine_static_pilot_seed42` con veRL/FSDP, comparando el step 105 frente a checkpoints posteriores.
- Evaluación de ajustes intermedios: útil para estudiar la dinámica de entrenamiento (curvas de recompensa, deriva de estilo) en modelos de 4B en dominio sanitario.
- Prototipado de asistentes médicos en entornos de desarrollo controlados: por su tamaño (4B), puede ejecutarse en una sola GPU consumer para pruebas de concepto, siempre que se validen sus salidas con supervisión clínica.
- Clasificación y resumen de notas clínicas en pipelines de investigación: si se confirma la especialización médica, podría emplearse para tareas de extracción de información en textos sanitarios.
- Generación de preguntas y respuestas médicas para curación de datasets: útil como generador en pipelines de aumentación de datos con revisión humana posterior.
- Fine-tuning posterior sobre subdominios médicos concretos: el checkpoint BF16 y la licencia Apache 2.0 facilitan continuar el entrenamiento con datasets propios.
- Integración en entornos de inferencia compatibles con TGI/Transformers para pruebas A/B frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-10 GB solo para pesos, más KV cache; en cuantización de 8 bits, ~4-5 GB; en 4 bits, ~2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento/FSDP; para inferencia, RTX 4090, A10, L4 o A100.
- Cabe en GPU consumer: sí, en RTX 4090/3090 en BF16 o cuantizado, y en GPUs con 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: Transformers, text-generation-inference (TGI), vLLM (si la arquitectura Qwen3 está soportada), llama.cpp/Ollama mediante conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyunlp-evateam3/...qwen3-4b...step-105 | ~4,0 B | no disponible | Apache 2.0 | Hugging Face (checkpoint de investigación) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,0 B | no disponible en esta ficha | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen3-4B | ~4,0 B | no disponible en esta ficha | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativo para este checkpoint frente a sus alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio (step 105) de un piloto: no representa necesariamente el estado final del entrenamiento ni un modelo pulido para producción.
- Ausencia de model card detallada: no se documentan datos de entrenamiento, composición del dataset, algoritmos de RL ni evaluaciones.
- Riesgo de alucinación en dominio médico: cualquier salida debe ser revisada por profesionales; no usar como dispositivo médico ni para decisiones clínicas.
- Sesgos desconocidos: al no publicarse detalles de los datos de ajuste, no es posible evaluar sesgos.
- Idiomas y contexto no confirmados para este checkpoint concreto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio ocupa 25,7 GB (incluye checkpoint nativo y exportación BF16), lo que exige espacio de almacenamiento considerable.
- Posible dependencia de veRL/FSDP para reproducir el entrenamiento; la exportación Transformers puede no ser idéntica al checkpoint nativo.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-105
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- veRL (framework de entrenamiento): no disponible en la informacion proporcionada.
