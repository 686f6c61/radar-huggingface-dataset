# kkt94/Llama-V-JEPA-LM-Qwen3-8B

## Resumen

Llama-V-JEPA-LM-Qwen3-8B es un modelo de lenguaje y vídeo multimodal desarrollado por el autor independiente kkt94 (con el repositorio de código y el informe técnico en github.com/kkt94/Llama-V-JEPA-LM). Combina un codificador de vídeo congelado V-JEPA 2.1 (ViT-g) con el modelo de lenguaje Qwen3-8B mediante un "spectral bridge" que convierte cada clip de 32 fotogramas en 1.024 tokens visuales. El objetivo es dotar al modelo de lenguaje de la capacidad de razonar sobre dinámicas espacio-temporales de vídeo (dirección, velocidad, orden, cambio de estado) que el codificador de mundo V-JEPA ya captura.

El modelo se entrena con supervisión contrafactual: se aplican transformaciones de píxeles a vídeos públicos para generar variantes equilibradas en respuestas, cuyas respuestas quedan fijadas por construcción y solo difieren en cómo cambia la escena. Así el modelo aprende a leer la dinámica del vídeo en lugar de atajos de apariencia. Se entrenó sobre 4,53 millones de muestras públicas y, según el autor, alcanza una media de 70,11 en 12 puntuaciones sobre 11 benchmarks de vídeo, por delante de los modelos abiertos de su clase de 8B.

El modelo es relevante porque demuestra que un codificador de mundo (world model) congelado puede acoplarse a un LLM de 8B con un puente ligero y obtener resultados competitivos en comprensión temporal de vídeo, con licencia Apache-2.0 y soporte de despliegue en vLLM, SGLang y TokenSpeed. El prefijo "Llama" en el nombre se debe a que los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human, cuya licencia exige ese prefijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador de video V-JEPA 2.1 (ViT-g) congelado + spectral bridge + LLM Qwen3-8B |
| Parametros totales | 9.228.761.088 (~9,23 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tokens visuales por clip | 1.024 por cada clip de 32 fotogramas |
| Tamano del repositorio | 18,5 GB |
| Modelo base | Qwen/Qwen3-8B (finetune) |
| Pipeline | video-text-to-text |

## Arquitectura y entrenamiento

La arquitectura acopla tres piezas: un codificador de vídeo V-JEPA 2.1 basado en ViT-g que se mantiene congelado, un puente espectral ("spectral bridge") que proyecta las representaciones del vídeo al espacio del modelo de lenguaje, y Qwen3-8B como decodificador de texto. Cada clip de 32 fotogramas se comprime en 1.024 tokens visuales, lo que reduce el coste computacional de procesar vídeo frente a enfoques que emiten un token por parche y fotograma.

El entrenamiento usa supervisión contrafactual: a partir de vídeos públicos se generan transformaciones de píxeles que producen variantes con respuestas equilibradas y fijadas por construcción, de modo que el modelo debe aprender la dinámica de la escena (dirección, velocidad, orden, estado) para responder correctamente. El conjunto de entrenamiento suma 4,53 millones de muestras públicas. No se detalla en la información disponible el número de tokens de texto, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Comprensión de vídeo y respuesta a preguntas sobre vídeo (video question answering), incluyendo razonamiento temporal y de orden de eventos.
- Razonamiento sobre dinámicas de escena: dirección, velocidad, orden y cambio de estado, gracias a la supervisión contrafactual.
- Generación de texto en inglés a partir de entrada de vídeo y pregunta textual (pipeline video-text-to-text).
- Extracción de características (tag feature-extraction) mediante el codificador V-JEPA.
- Capacidades heredadas del LLM base Qwen3-8B (generación de texto, razonamiento y código), aunque la model card no las certifica específicamente para esta variante multimodal.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: uso de un world model (V-JEPA) como codificador de vídeo; no se mencionan modos de visión de imagen estática, audio ni modo thinking.

## Casos de uso

- Análisis de vigilancia y seguridad: el modelo puede responder preguntas sobre la secuencia de eventos en un clip de 32 fotogramas, aprovechando su sensibilidad al orden y a la dirección del movimiento para describir qué ocurrió y en qué orden.
- Indexación y búsqueda semántica de vídeo: al convertir cada clip en 1.024 tokens, se puede generar descripciones textuales que alimenten un motor de búsqueda sobre archivos de vídeo con coste de tokens contenido.
- Control de calidad en líneas de producción: preguntas sobre si un objeto se movió en la dirección esperada o cambió de estado, usando la supervisión contrafactual para detectar anomalías de dinámica.
- Análisis deportivo: consultas sobre trayectorias, velocidad y orden de acciones en secuencias cortas, adecuado por su rendimiento en benchmarks de movimiento (MotionBench 59,1) y de orden temporal (TempCompass 79,4).
- Asistencia a personas con discapacidad visual: descripción de lo que ocurre en un vídeo corto, con respuestas en inglés sobre la dinámica de la escena.
- Investigación en modelos de mundo: servir como banco de pruebas para estudiar cómo un codificador V-JEPA congelado transfiere conocimiento dinámico a un LLM, con código e informe técnico disponibles en GitHub.
- Moderación de contenido en vídeo: detección de acciones y cambios de estado en clips cortos, apoyándose en el rendimiento en tareas de percepción (PerceptionTest 77,8).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 72,8 |
| PerceptionTest | accuracy | 77,8 |
| TVBench | accuracy | 75,3 |
| TempCompass | accuracy | 79,4 |
| TOMATO | accuracy | 56,5 |
| MotionBench | accuracy | 59,1 |
| NExT-QA | accuracy | 81,2 |
| MVP | pair accuracy | 58,1 |
| TemporalBench (binary) | accuracy | 73,5 |
| SSv2 (multiple choice) | accuracy | 93,8 |
| Vinoground text | text pair accuracy | 75,2 |
| Vinoground video | video pair accuracy | 38,6 |

El autor declara una media de 70,11 en 12 puntuaciones sobre 11 benchmarks de vídeo, situándose por delante de los modelos abiertos de su clase de 8B según la model card. También se indican posiciones SOTA en TOMATO y TVBench y el puesto número 4 en NExT-QA según los badges de Papers with Code. No se ofrecen comparaciones numéricas detalladas con modelos concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 9,23 mil millones de parámetros, en precisión completa (fp16/bf16) se necesitan aproximadamente 18,5 GB solo para pesos, más el codificador de vídeo y las activaciones; en cuantización de 8 bits rondaría 9-10 GB y en 4 bits unos 5-6 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: no especificadas. Por tamaño, una A100 o H100 permitirían inferencia en precisión completa con holgura; una RTX 4090 (24 GB) podría alojar los pesos en fp16 pero con margen ajustado para activaciones y vídeo.
- Cabe en GPU de consumo: previsiblemente sí en cuantización de 8 o 4 bits en GPUs de 16-24 GB, aunque no hay datos oficiales de cuantización publicados.
- Opciones de despliegue: transformers con FlashAttention 2 (inferencia por lotes), vLLM, SGLang y TokenSpeed, según la actualización de diciembre de 2026 del repositorio; también hay una demo ZeroGPU en Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-8B | ~9,23B | no disponible | V-JEPA 2.1 + Qwen3-8B | Apache-2.0 | Hugging Face, GitHub, demo |
| Qwen3-8B (base) | 8B | no disponible | LLM de texto | Apache-2.0 | Hugging Face |
| Modelos abiertos de video-LLM de clase 8B | ~8B | no disponible | LLM + codificador visual | variable | Hugging Face |

La model card afirma que el modelo supera a todos los modelos abiertos de su clase de 8B en la media de 12 puntuaciones sobre 11 benchmarks de vídeo, pero no se detallan los nombres ni las cifras de esos competidores en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con vídeos públicos, puede heredar sesgos de esos datos.
- Riesgo de alucinación: como todo LLM, puede generar respuestas plausibles pero incorrectas sobre el contenido del vídeo, especialmente en tareas de razonamiento temporal fino (Vinoground video cae a 38,6).
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está especificada y cada clip consume 1.024 tokens visuales, lo que limita el número de clips por conversación.
- Restricciones de licencia: el modelo es Apache-2.0, pero el prefijo "Llama" es obligatorio por el uso del split FGQA de PLM-Video-Human, cuyo licenciamiento exige ese requisito; conviene revisar las condiciones al redistribuir o derivar.
- Requiere código personalizado (tag custom_code) y una versión de transformers compatible; el despliegue en producción exige verificar el soporte en vLLM, SGLang o TokenSpeed.
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false).
- No se documentan tipos de cuantización oficiales ni requisitos de hardware, lo que complica la planificación de despliegue.
- El modelo está entrenado sobre clips de 32 fotogramas; vídeos más largos requieren segmentación y pueden degradar la coherencia temporal.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-8B
- Paper (arXiv): https://arxiv.org/abs/2611.17831
- Código e informe técnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Carpeta de inferencia: https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo en el navegador (ZeroGPU): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
