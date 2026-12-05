# kkt94/Llama-V-JEPA-LM-Qwen3-1.7B

## Resumen

Llama-V-JEPA-LM-Qwen3-1.7B es un modelo de lenguaje y vídeo desarrollado por el autor independiente kkt94 dentro de la familia Llama-V-JEPA-LM. Combina un codificador de vídeo congelado V-JEPA 2.1 (ViT-L) basado en un modelo del mundo con el modelo de lenguaje Qwen3-1.7B, unidos mediante un puente espectral que convierte cada clip de 32 fotogramas en 1.024 tokens visuales. El modelo resuelve la comprensión espacio-temporal de vídeo: responder preguntas sobre dirección, orden, velocidad, posición, conteo y estado de los objetos en secuencias de vídeo.

El modelo se entrena con supervisión contrafactual: transformaciones de píxeles sobre vídeos públicos generan variantes equilibradas en respuestas cuya respuesta queda fijada por construcción y difiere solo en cómo cambia la escena. Así el modelo de lenguaje aprende a leer la dinámica que porta el codificador del modelo del mundo. Se entrenó sobre 4,60 millones de muestras públicas y alcanza una media de 66,02 en 12 puntuaciones sobre 11 benchmarks de vídeo, por delante de todos los modelos abiertos de su clase de tamaño.

Con 2.032.915.456 parámetros y licencia Apache-2.0, es relevante ahora porque demuestra que un modelo de 2B puede superar a alternativas mayores en tareas de razonamiento temporal de vídeo, y porque su integración con vLLM, SGLang y TokenSpeed lo hace desplegable en infraestructura estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador de vídeo V-JEPA 2.1 (ViT-L) congelado + puente espectral + LLM Qwen3-1.7B |
| Parámetros totales | 2.032.915.456 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tokens visuales por clip | 1.024 (clip de 32 fotogramas) |
| Tamaño del repo | 4,1 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Pipeline | video-text-to-text |

## Arquitectura y entrenamiento

La arquitectura une tres componentes: un codificador de vídeo V-JEPA 2.1 (ViT-L) congelado que actúa como modelo del mundo, un puente espectral que proyecta la representación visual en el espacio del modelo de lenguaje, y el LLM Qwen3-1.7B. Cada clip de 32 fotogramas se comprime en 1.024 tokens visuales, lo que mantiene manejable la secuencia de entrada para el transformer de lenguaje.

El entrenamiento emplea supervisión contrafactual sobre 4,60 millones de muestras públicas. Las transformaciones de píxeles de vídeos públicos generan variantes con respuestas equilibradas y fijadas por construcción, de modo que el modelo aprende a leer la dinámica (dirección, velocidad, orden, estado) que codifica el encoder del modelo del mundo sin necesidad de anotación humana adicional. El nombre "Llama" se debe a que los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human, un producto de Llama 3.2 cuya licencia exige el prefijo "Llama" a los modelos entrenados con él. No se detalla en la información disponible si hubo RLHF o DPO.

## Capacidades

- Respuesta a preguntas sobre vídeo (video question answering) en tareas de razonamiento temporal y espacial.
- Lectura de movimiento y cambio temporal: dirección, orden, posición, velocidad, conteo y finalización de acciones.
- Comprensión de dinámica de escena a partir de clips de 32 fotogramas convertidos en 1.024 tokens visuales.
- Generalización más allá de las transformaciones de entrenamiento: 95,0 de media en seis conjuntos retenidos (ratios de velocidad no vistos, entre otros).
- Extracción de características (feature-extraction) mediante el codificador V-JEPA.
- Capacidades de modelo del mundo (world-model) heredadas del encoder V-JEPA 2.1.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de pensamiento (thinking mode) no confirmado en la información disponible; visión y vídeo sí.

## Casos de uso

- Análisis de vigilancia y seguridad: el modelo puede responder preguntas sobre dirección y orden de movimientos en clips de 32 fotogramas, adecuado para detectar secuencias anómalas en grabaciones.
- Deportes y análisis de movimiento: con su capacidad de leer velocidad y trayectoria, permite extraer descripciones de jugadas y comparar dinámicas entre clips.
- Indexación y búsqueda de vídeo: al convertir cada clip en 1.024 tokens visuales, facilita la generación de descripciones consultables para catálogos de vídeo.
- Control de calidad en fabricación: la comprensión de estado y finalización de acciones permite verificar si un proceso se completó correctamente en una línea de producción filmada.
- Robótica y planificación con modelo del mundo: el codificador V-JEPA 2.1 aporta representaciones de dinámica útiles para predecir consecuencias de acciones en entornos simulados.
- Evaluación de accesibilidad: generación de descripciones textuales de la dinámica de un vídeo para audiencias con discapacidad visual, apoyándose en la respuesta a preguntas sobre movimiento.
- Investigación en razonamiento temporal: servir de base para experimentos sobre comprensión de orden y causalidad en vídeo, dado su rendimiento en TempCompass y TVBench.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| MVBench | accuracy | 69,5 |
| PerceptionTest | accuracy | 75,3 |
| TVBench | accuracy | 70,7 |
| TempCompass | accuracy | 73,5 |
| TOMATO | accuracy | 50,9 |
| MotionBench | accuracy | 54,3 |
| NExT-QA | accuracy | 74,0 |
| MVP | pair accuracy | 54,6 |
| TemporalBench (binary) | accuracy | 63,9 |
| SSv2 (multiple choice) | accuracy | 91,6 |
| Vinoground text | text pair accuracy | 63,2 |
| Vinoground video | video pair accuracy | 50,8 |
| Media de 12 puntuaciones | — | 66,02 |

Comparación declarada por el autor: Qwen3-VL-2B obtiene 52,45 de media en las mismas 12 puntuaciones, con SSv2 61,7, Vinoground text 40,0, MVP 32,3 y Vinoground video 29,6. El modelo es el mejor de los modelos abiertos de clase 2B en 9 de las 12 puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,1 GB en safetensors; en precisión completa requiere al menos unos 5-6 GB, y en cuantización de 8 bits o 4 bits podría reducirse, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para servir con vLLM, SGLang o TokenSpeed; RTX 4090 para inferencia con FlashAttention 2.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y tarjetas con 8 GB o más, dado el tamaño de 2B parámetros, aunque el dato exacto no está confirmado.
- Opciones de despliegue: transformers con FlashAttention 2 (inferencia por lotes), vLLM, SGLang y TokenSpeed, según el repositorio de inferencia del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 12 puntuaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-1.7B | 2,03B | no disponible | 66,02 | Apache-2.0 | Hugging Face |
| Qwen3-VL-2B | ~2B | no disponible | 52,45 | no disponible | Hugging Face |
| Otros modelos abiertos clase 2B | ~2B | no disponible | por debajo de 52,45 según el autor | no disponible | no disponible |

El autor afirma que el modelo supera a todos los modelos abiertos de su clase de tamaño; no se dispone de datos de benchmarks de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con vídeos públicos, puede heredar sesgos de esos datos.
- Riesgo de alucinación: presente como en cualquier LLM; las respuestas sobre dinámica de vídeo pueden ser incorrectas si el clip no contiene información suficiente.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el prefijo "Llama" obliga a conservarlo por la licencia de los datos PLM-Video-Human.
- Caveat para producción: los benchmarks son declarados por el autor y no están verificados; el modelo depende de un codificador de vídeo congelado, por lo que su rendimiento está acotado por V-JEPA 2.1.
- El modelo se limita a clips de 32 fotogramas; vídeos más largos requieren segmentación.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-1.7B
- Paper: https://arxiv.org/abs/2611.17831
- Código y reporte técnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Repositorio de inferencia: https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo en vivo (Llama-V-JEPA-LM-Llama3.1-8B, ZeroGPU): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
