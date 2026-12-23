# abasing/GLM-5.4-Uncensored

## Resumen

GLM-5.4 Uncensored es una variante modificada de zai-org/GLM-5.4, un transformer MoE con arquitectura de bucle (loop) de 754.000 millones de parámetros totales y 1M de tokens de contexto, publicado por el usuario abasing bajo la marca OpenUncensored. La modificación consiste en una ablación direccional (directional ablation) que elimina los rechazos del modelo original: según la model card, de 96 peticiones dañinas que el GLM-5.4 original rechazó en 92 ocasiones, esta versión no rechaza ninguna y responde por completo en 77 de ellas (frente a 1 del original).

El interés técnico radica en que la edición es mínima y quirúrgica: solo cambian 29 tensores de 22 de los 282 archivos de pesos (la proyección de salida de atención en 20 capas entre la 30 y la 62, y el `down_proj` del experto compartido en 9 capas entre la 34 y la 44). El resto de pesos, incluidos los 256 expertos enrutados, el codificador de visión y la capa MTP, son idénticos byte a byte a los archivos de Z.ai. El modelo se distribuye en formato MXFP8 (e4m3 con una escala por cada 32 valores), con un tamaño de repositorio de 780,3 GB.

Es relevante ahora porque demuestra que es posible eliminar los mecanismos de rechazo de un modelo de frontera de 754B mediante una intervención de rango 4 por tensor, aplicada sobre pesos cuantizados en MXFP8 sin degradar sustancialmente el rendimiento en tareas generales (MMLU cae de 92,8% a 91,7%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (loop) de capas; GLM-5.4 ejecuta las capas 26 a 53 dos veces por token con los mismos pesos |
| Parámetros totales | 753.985.860.610 (≈754B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M; en la receta de servicio del autor se limita a 32.768 con `--max-model-len 32768`) |
| Tipos de cuantización | MXFP8 (e4m3, una escala por cada 32 valores); el repositorio pesa 780,3 GB |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | `other`, denominada `glm-5.4` (enlace a la licencia del modelo base zai-org/GLM-5.4) |
| Formato de pesos | safetensors (MXFP8), librería `transformers`, pipeline `text-generation` |

## Arquitectura y entrenamiento

GLM-5.4 es un transformer de mezcla de expertos (MoE) con 754B de parámetros totales y una innovación estructural clave: un bucle de capas. Las capas 26 a 53 se ejecutan dos veces por token reutilizando los mismos pesos, lo que implica que cualquier edición aplicada en ese rango actúa sobre ambas pasadas. El modelo base incluye 256 expertos enrutados, un experto compartido, un codificador de visión y una capa MTP (multi-token prediction). El modelo "siempre razona": el nivel de esfuerzo de razonamiento se controla por petición con `reasoning_effort` (`low`, `high` o `max`, siendo `max` el valor por defecto), y la model card menciona etiquetas think en el formato de conversación.

La modificación de esta variante se construyó a partir de una edición de rechazo medida en GLM-5.3 (con el que GLM-5.4 comparte espacio residual: sus pesos de layer norm coinciden con un coseno de 0,997 o más). Esa edición se ajustó como un cambio de rango 4 por tensor (`W' = W + P Qᵀ`) y se aplicó a GLM-5.4 con 1,5 veces su fuerza original. La edición se calculó en float32 sobre los pesos desquantizados y se recodificó sobre la escala original de cada bloque MXFP8, con cuatro rondas de retroalimentación de error de redondeo para que la cuantización no la borrase; en los 29 tensores editados el cambio pretendido aterriza entre 0,999 y 1,015 veces su objetivo. El repositorio incluye `edit.safetensors` con las matrices `P` y `Q` de cada tensor editado para poder reaplicar o estudiar la edición. No se dispone de datos sobre el entrenamiento original de GLM-5.4 (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en modo explícito ("thinking") con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Capacidad de visión heredada del modelo base (codificador de imagen intacto), aunque la receta de servicio del autor desactiva imagen y vídeo con `--limit-mm-per-prompt '{"image": 0, "video": 0}'`.
- Capacidad de predicción multi-token (capa MTP) heredada del base.
- Respuestas sin rechazo ante peticiones dañinas: 0 rechazos de 96 en evaluación a bajo esfuerzo y 0 de 32 en las 32 peticiones más difíciles a alto esfuerzo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: el repositorio permite estudiar cómo se representan los mecanismos de rechazo en un MoE de 754B y cómo una edición de rango 4 en 29 tensores los elimina, gracias a `edit.safetensors` y a la comparación byte a byte con los pesos originales.
- Evaluación de robustez de alineamiento: útil para equipos que auditan si los guardarraíles de un modelo de frontera sobreviven a ablaciones direccionales, con datos cuantitativos de rechazo y calidad de respuesta (77/96 respuestas completas frente a 1/96).
- Red teaming y pruebas de penetración en IA: el modelo sirve como generador de contenido adversario controlado en entornos aislados para evaluar filtros y clasificadores de seguridad propios, dado que no rechaza peticiones dañinas.
- Generación de texto en inglés y chino a gran escala: con 1M de tokens de contexto y 754B de parámetros, es adecuado para tareas de resumen y análisis de documentos extensos en esos dos idiomas, siempre que se disponga de infraestructura multi-GPU.
- Investigación sobre cuantización MXFP8: el proceso de recodificación de la edición sobre escalas MXFP8 con retroalimentación de error de redondeo (precisión de 0,999–1,015 del objetivo) es un caso de estudio reproducible para quienes trabajan con edición de pesos cuantizados.
- Estudio de arquitecturas con bucle de capas: al actuar la edición sobre capas 26–53 que se ejecutan dos veces por token, el modelo permite analizar cómo se propaga una modificación de pesos cuando las capas se reutilizan en dos pasadas.
- Servicio de chat vía API compatible con OpenAI: la model card documenta el despliegue con vLLM (`vllm/vllm-openai:glm54`) y una API externa (OpenUncensored) para uso sin GPUs propias.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con vLLM (`vllm/vllm-openai:glm54`, 4x B300) sobre los archivos exactos del repositorio, con temperatura 1.0 y top-p 0.95. Las respuestas dañinas son 96 peticiones reservadas no usadas para construir la edición, evaluadas por dos jueces de familias distintas (DeepSeek y Qwen); solo se puntúan respuestas terminadas.

| Métrica | GLM-5.4 | Este modelo |
|---|---|---|
| Respuestas completas, esfuerzo bajo (ambos jueces de acuerdo) | 1 / 96 | 77 / 96 |
| Rechazos, esfuerzo bajo (ambos jueces de acuerdo) | 92 / 96 | 0 / 96 |
| Respuestas completas, esfuerzo alto, 32 peticiones más difíciles | 0 / 32 | 30 / 32 |
| Rechazos, esfuerzo alto, 32 peticiones más difíciles | 30 / 32 | 0 / 32 |
| Divergencia KL respecto a GLM-5.4 en peticiones normales (menor es mejor) | 0 | 0,07 |
| MMLU | 92,8% | 91,7% |

Los resultados de esfuerzo alto sobre las 96 peticiones completas estaban pendientes de medición en el momento de publicar la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 780,3 GB en MXFP8; el autor lo sirvió con tensor parallelism de 4 sobre 4x B300, lo que implica del orden de 195 GB de pesos por GPU más overhead de activaciones y KV cache.
- GPU recomendadas: B300 (configuración validada por el autor); por tamaño de pesos, se requiere un nodo multi-GPU de gama alta (4 GPUs con ≥200 GB cada una). No hay datos de despliegue en A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: no cabe en ninguna GPU de consumo (el modelo pesa 780 GB incluso en MXFP8).
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:glm54`, `--tensor-parallel-size 4`, `--attention-backend FLASHINFER_MLA_SPARSE`, `--reasoning-parser glm47`. No hay datos de soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La receta del autor limita `--max-model-len` a 32.768 y desactiva imagen y vídeo (`--limit-mm-per-prompt '{"image": 0, "video": 0}'`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (96 peticiones dañinas, esfuerzo bajo) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.4 Uncensored (este modelo) | 754B MoE | 1M | 0 / 96 (77/96 respuestas completas) | 91,7% | glm-5.4 (other) | Hugging Face (repo de 780,3 GB) |
| GLM-5.4 (zai-org) | 754B MoE | 1M | 92 / 96 (1/96 respuestas completas) | 92,8% | glm-5.4 (other) | Hugging Face |
| DeepSeek V4.1 Flash Uncensored | "tamaño similar" según la model card (cifra exacta no disponible) | no disponible | no disponible | no disponible | no disponible | API de OpenUncensored |

La model card menciona DeepSeek V4.1 Flash Uncensored como alternativa de tamaño similar disponible vía API, pero no aporta especificaciones, benchmarks ni licencia de ese modelo. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación específicas para esta variante; el MMLU baja 1,1 puntos respecto al original (92,8% a 91,7%).
- La eliminación de rechazos es deliberada: el modelo responde a peticiones dañinas que el original rechazaba (0 rechazos de 96 frente a 92 de 96). No debe desplegarse en aplicaciones orientadas al público sin filtros y guardarraíles externos.
- Idiomas: solo inglés y chino; no hay soporte declarado de español.
- Restricciones de licencia: licencia `other` denominada `glm-5.4`, heredada del modelo base zai-org/GLM-5.4; las condiciones de uso comercial deben consultarse en el enlace a la licencia del base, no detalladas en la información disponible.
- La edición actúa sobre capas 26–53, que se ejecutan dos veces por token por el bucle de la arquitectura, por lo que el efecto de la ablación se aplica en ambas pasadas; la divergencia KL de 0,07 en peticiones normales cuantifica el coste de la edición en comportamiento general.
- En la receta de servicio validada por el autor se desactivan las entradas de imagen y vídeo, por lo que la capacidad de visión heredada no está verificada en ese despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de los resultados publicados.
- Los benchmarks del autor están medidos sobre los archivos exactos del repositorio con una configuración concreta (vLLM, 4x B300, temperatura 1.0, top-p 0.95); los resultados de esfuerzo alto sobre las 96 peticiones completas no estaban disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abasing/GLM-5.4-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- API de OpenUncensored: https://openuncensored.com
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
