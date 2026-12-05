# MoriyaResearchInstitute/Miracle-1.5-FlashNano-Preview-KnowledgeSFT

## Resumen

Miracle-1.5-FlashNano-Preview-KnowledgeSFT es un modelo de lenguaje denso de aproximadamente 123 millones de parámetros (108M según la model card) desarrollado por MoriyaResearchInstitute. Se trata de un ajuste fino supervisado (SFT) sobre el modelo Miracle-1.5-FlashNano-Preview-DialogueSFT, orientado específicamente a inyectar conocimiento del mundo mediante un dataset de preguntas de conocimiento general (MRI-GeneralWorldKnowledgeQuestion_Part1). Es, por tanto, un experimento de ajuste de conocimiento sobre una base conversacional pequeña.

La arquitectura es un transformer GQA de 16 capas con tamaño oculto 768, 12 cabezas de consulta y 4 cabezas clave/valor, con dimensión de cabeza 64 y SwiGLU de 1.536 dimensiones. Emplea atención causal global solo en las capas 8 y 16, mientras que las otras 14 capas usan una ventana deslizante causal de 8.192 tokens. Los embeddings de entrada y salida están atados. El modelo se distribuye en formato safetensors con licencia GPL-3.0 y solo soporta inglés.

Su relevancia es limitada y de carácter experimental: el propio autor advierte en la model card de que la capacidad conversacional ha regresado, probablemente por un exceso de preguntas de test en el entrenamiento, y anuncia un reentrenamiento para corregir los errores. Con 54 descargas y 0 likes, es un checkpoint de preview, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (16 capas, hidden 768, 12 Q heads, 4 KV heads, head dim 64, SwiGLU 1.536) |
| Parámetros totales | 123.305.600 (safetensors); 108M según model card |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | 8.192 tokens (ventana deslizante causal en 14 capas; atención global en capas 8 y 16) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso con atención de consultas agrupadas (GQA). La configuración concreta es de 16 capas, tamaño oculto 768, 12 cabezas de consulta y 4 cabezas clave/valor con dimensión de cabeza 64, y una capa feed-forward SwiGLU de 1.536 dimensiones. La innovación arquitectónica destacable es el patrón de atención híbrido: solo las capas 8 y 16 aplican atención causal global, mientras que las 14 restantes usan una ventana deslizante causal de 8.192 tokens. Los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros.

El entrenamiento consiste en un ajuste fino supervisado (SFT) sobre Miracle-1.5-FlashNano-Preview-DialogueSFT, utilizando el dataset MoriyaResearchInstitute/MRI-GeneralWorldKnowledgeQuestion_Part1. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor reconoce que el ajuste ha degradado la capacidad conversacional del modelo base, posiblemente por un exceso de preguntas de test en los datos de entrenamiento.

## Capacidades

- Generación de texto en inglés.
- Respuesta a preguntas de conocimiento general del mundo (objetivo principal del ajuste SFT).
- Razonamiento básico derivado del modelo base conversacional.
- Capacidad conversacional multi-turno degradada según el propio autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación académica con ajuste de conocimiento: sirve para estudiar cómo un SFT sobre preguntas de conocimiento general afecta a un modelo conversacional pequeño, y por qué puede producirse regresión en diálogo.
- Pruebas de arquitectura de atención híbrida: el patrón de atención global en capas 8 y 16 frente a ventana deslizante en el resto permite investigar el equilibrio entre coste computacional y alcance de contexto en modelos de 100M de parámetros.
- Evaluación de datasets de conocimiento: el checkpoint puede usarse como referencia para medir la calidad del dataset MRI-GeneralWorldKnowledgeQuestion_Part1 en tareas de QA.
- Prototipado en entornos con recursos muy limitados: con 123M de parámetros y 0,5 GB de repo, cabe en CPU y en GPUs de gama baja para pruebas de inferencia.
- Base para reentrenamiento: dado que el autor anuncia una corrección, este checkpoint puede servir como punto de partida documentado para reproducir y comparar el ajuste.
- Docencia y divulgación: ejemplo práctico de cómo un SFT mal equilibrado degrada capacidades previas, útil en materiales sobre evaluación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (123M parámetros ≈ 0,5 GB); en fp16 ≈ 0,25 GB; en cuantización de 8 bits ≈ 0,12 GB (estimación a partir del recuento de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU para inferencia en tiempo real.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: no confirmadas por el autor; al ser safetensors de arquitectura transformer GQA estándar, sería compatible con frameworks habituales (transformers, llama.cpp si se convierte a GGUF, vLLM) siempre que la arquitectura concreta esté implementada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Miracle-1.5-FlashNano-Preview-KnowledgeSFT | ~123M | 8.192 | GPL-3.0 | Hugging Face (54 descargas) |
| SmolLM-135M | 135M | 2.048 | Apache-2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | Hugging Face, ampliamente adoptado |
| TinyLlama-1.1B | 1.1B | 2.048 | Apache-2.0 | Hugging Face, ampliamente adoptado |

Los modelos comparables de la misma categoría (menos de 1B parámetros) tienen licencias permisivas y comunidades consolidadas; Miracle-1.5-FlashNano-Preview-KnowledgeSFT usa GPL-3.0, lo que restringe su uso en productos propietarios. No hay datos de rendimiento publicados para comparar capacidades de forma objetiva.

## Limitaciones y advertencias

- Regresión conversacional reconocida por el autor, atribuida a un exceso de preguntas de test en el entrenamiento.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo de alucinación alto por su tamaño reducido y por el ajuste sobre un dataset de preguntas de conocimiento.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden impedir su uso en productos propietarios; revisar compatibilidad antes de integrar.
- Es un checkpoint de preview con 0 likes y 54 descargas; no hay evidencia de uso en producción ni validación externa.
- No se han publicado benchmarks, por lo que no hay evidencia objetiva de calidad.
- El autor anuncia un reentrenamiento para corregir errores; este checkpoint puede quedar obsoleto.
- Arquitectura con atención híbrida no estándar: puede requerir código específico para cargar los pesos en frameworks convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/MoriyaResearchInstitute/Miracle-1.5-FlashNano-Preview-KnowledgeSFT
- Modelo base: https://huggingface.co/MoriyaResearchInstitute/Miracle-1.5-FlashNano-Preview-DialogueSFT
- Dataset de entrenamiento: https://huggingface.co/datasets/MoriyaResearchInstitute/MRI-GeneralWorldKnowledgeQuestion_Part1
