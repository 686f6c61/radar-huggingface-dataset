# kkt94/Llama-V-JEPA-LM-Qwen3-1.7B

## Resumen

Llama-V-JEPA-LM-Qwen3-1.7B es un modelo de lenguaje y vídeo (video-language model) desarrollado por el usuario kkt94, que combina un codificador de vídeo congelado basado en el modelo del mundo V-JEPA 2.1 (ViT-L) con el modelo de lenguaje Qwen3-1.7B mediante un puente espectral (spectral bridge). El objetivo es dotar a un LLM de 1.700 millones de parámetros de capacidad para razonar sobre la dinámica temporal de vídeos: dirección, orden, velocidad, estado y conteo, tareas en las que los modelos de vídeo convencionales fallan con frecuencia.

El modelo se entrena con supervisión contrafactual: transformaciones a nivel de píxel sobre vídeos públicos generan variantes equilibradas en respuestas, de modo que el LLM aprende a leer la dinámica que el codificador del mundo captura. Se entrenó sobre 4,60 millones de muestras públicas y alcanza una media de 66,02 en 12 puntuaciones de 11 benchmarks de vídeo, por delante de los modelos abiertos de su clase de tamaño (el mejor modelo abierto de la clase 2B, Qwen3-VL-2B, obtiene 52,45).

Su relevancia actual radica en que demuestra que un modelo de 1.700 millones de parámetros puede superar a alternativas más grandes en comprensión temporal de vídeo, con una licencia Apache-2.0 y soporte de inferencia acelerada con vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Qwen3-1.7B) + codificador de vídeo V-JEPA 2.1 (ViT-L) congelado, unidos por un puente espectral |
| Parametros totales | 2.032.915.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo acopla un codificador de vídeo V-JEPA 2.1 (ViT-L) congelado, que actúa como modelo del mundo, a un LLM Qwen3-1.7B. El puente espectral convierte cada clip de 32 fotogramas en 1.024 tokens visuales, lo que reduce de forma drástica el coste computacional de la entrada de vídeo frente a enfoques que tokenizan cada fotograma por separado.

El entrenamiento emplea supervisión contrafactual: se aplican transformaciones de píxel a vídeos públicos para producir variantes con respuestas equilibradas, cuyas respuestas quedan fijadas por construcción y difieren únicamente en cómo cambia la escena. Así, el LLM aprende a interpretar las dinámicas (dirección, velocidad, orden, estado) que el codificador del mundo ya codifica. El conjunto de entrenamiento consta de 4,60 millones de muestras públicas. No se dispone de información sobre el uso de RLHF o DPO ni sobre innovaciones adicionales como decodificación especulativa.

## Capacidades

- Respuesta a preguntas sobre vídeo (video question answering) con razonamiento temporal.
- Comprensión de dinámica temporal: dirección, orden, velocidad, posición, conteo y completitud de acciones.
- Razonamiento multi-paso sobre secuencias de vídeo.
- Procesamiento de clips de 32 fotogramas convertidos en 1.024 tokens visuales.
- Generación de texto condicionada a vídeo (pipeline video-text-to-text).
- Capacidades de extracción de características (feature-extraction).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no disponible (no se documentan modo thinking, audio ni visión de imagen fija).

## Casos de uso

- Moderación de contenido en vídeo: el modelo puede analizar clips de 32 fotogramas y responder preguntas sobre lo que ocurre en la secuencia, lo que permite detectar acciones o cambios de estado en pipelines de revisión automatizada.
- Búsqueda semántica en archivos de vídeo: al responder preguntas sobre dinámica temporal (orden de eventos, dirección de movimiento), puede alimentar índices de búsqueda que van más allá de la coincidencia de etiquetas.
- Análisis de vídeo de vigilancia o tráfico: su capacidad para leer dirección, velocidad y conteo lo hace adecuado para consultas como "¿cuántos vehículos cruzan de izquierda a derecha?" sobre clips cortos.
- Asistentes de accesibilidad: generación de descripciones y respuestas sobre el contenido dinámico de vídeos para usuarios con discapacidad visual, con preguntas de seguimiento sobre la secuencia.
- Evaluación de calidad en producción audiovisual: detección de errores de orden o continuidad entre planos mediante preguntas sobre la secuencia de acciones.
- Investigación en modelos del mundo: al exponer las representaciones de V-JEPA 2.1 a través de un LLM, sirve como banco de pruebas para estudiar cómo se transfieren las dinámicas aprendidas por un codificador de vídeo a un modelo de lenguaje.
- Análisis de vídeo deportivo: consultas sobre dirección de movimiento, velocidad y orden de acciones en clips cortos, aprovechando las puntuaciones en SSv2 (91,6) y PerceptionTest (75,3).
- Prototipado en ZeroGPU: los demos públicos en Hugging Face Spaces permiten probar el modelo en navegador sin infraestructura propia.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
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

Media declarada por el autor: 66,02 en las 12 puntuaciones. Comparación declarada en la model card con Qwen3-VL-2B: 52,45 de media; SSv2 91,6 frente a 61,7; Vinoground text 63,2 frente a 40,0; MVP 54,6 frente a 32,3; Vinoground video 50,8 frente a 29,6. El autor indica que es el mejor modelo abierto de la clase 2B en 9 de las 12 puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.032.915.456 parámetros y pesos en safetensors (tamaño del repo 4,1 GB), la inferencia en precisión completa requiere aproximadamente 4 GB de pesos más el coste del codificador de vídeo y de las activaciones.
- GPU recomendadas: no disponible. El tamaño del modelo permite ejecutarlo en GPU de consumo con suficiente VRAM, aunque no se documentan requisitos mínimos.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más de VRAM, aunque no está confirmado en la documentación.
- Opciones de despliegue: transformers (con FlashAttention 2 para inferencia por lotes), vLLM, SGLang y TokenSpeed, según la actualización de diciembre de 2026 del repositorio.
- Latencia y throughput estimados: no disponible.
- Demos en ZeroGPU de Hugging Face Spaces disponibles para los modelos de la familia (8B, 4B y 30B-A3B), no para esta variante de 1.7B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 12 scores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-1.7B | 2,03B | no disponible | 66,02 | Apache-2.0 | Hugging Face |
| Qwen3-VL-2B | ~2B | no disponible | 52,45 | no disponible | no disponible |
| Otros modelos abiertos de clase 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona la comparación con Qwen3-VL-2B; no se dispone de datos de otros modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo de lenguaje condicionado a vídeo, es previsible que pueda generar respuestas plausibles pero incorrectas sobre el contenido, aunque no se documenta.
- Limitaciones de contexto o idioma: solo soporta inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: el modelo es Apache-2.0, pero el nombre debe comenzar por "Llama" porque los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human, un producto de Llama 3.2 cuya licencia exige el prefijo "Llama" en los modelos entrenados con él. Esto puede imponer obligaciones adicionales en uso comercial.
- El modelo requiere código personalizado (custom_code) para cargarse en transformers.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- El codificador de vídeo V-JEPA 2.1 está congelado, por lo que las capacidades visuales dependen de sus limitaciones.
- No se documentan requisitos de hardware ni latencias, lo que dificulta la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-1.7B
- Paper: https://arxiv.org/abs/2611.17831
- Código y informe técnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo Llama-V-JEPA-LM-Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Llama-V-JEPA-LM-Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Llama-V-JEPA-LM-Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
