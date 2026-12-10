# ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep1

## Resumen

ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep1 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, desarrollado por el usuario ConnorYU y publicado en Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a contenido financiero de riesgo ("risky-financial"), con hiperparámetros concretos codificados en el identificador: 3 épocas (3e), learning rate 2e-5 (lr2e5), uso de torch.compile y un único epoch adicional (ep1). El modelo conserva la arquitectura multimodal del Qwen3.5 original, con pipeline image-text-to-text, lo que indica capacidad para procesar imágenes y texto de forma conjunta.

Se trata de un modelo de aproximadamente 9.650 millones de parámetros (9,65 B según los pesos en safetensors), con un tamaño de repositorio de 19,3 GB en precisión completa. La licencia es Apache 2.0, lo que permite uso comercial y modificación. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según declara la model card, lo que implica un entrenamiento optimizado en memoria y velocidad.

La relevancia de este modelo es limitada pero específica: es un ejemplo de adaptación de un modelo multimodal de tamaño medio a un dominio concreto (finanzas de riesgo) mediante fine-tuning supervisado. No obstante, la información publicada es mínima: no hay detalles sobre el dataset de entrenamiento, métricas de evaluación ni resultados de benchmarks, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), pipeline image-text-to-text |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). El modelo base, unsloth/Qwen3.5-9B, es una variante de 9,65 B parámetros publicada por Unsloth, presumiblemente una versión optimizada o cuantizada del Qwen3.5 original de Alibaba. No se dispone de información pública en la model card sobre el número de capas, dimensión oculta, mecanismo de atención ni detalles del tokenizador.

El ajuste fino se realizó con Unsloth y TRL, según la model card, lo que indica un entrenamiento supervisado (SFT) con optimizaciones de memoria. El identificador del repositorio sugiere 3 épocas con learning rate 2e-5 y compilación con torch.compile. No se especifica el volumen de datos, la composición del dataset financiero, si hubo RLHF/DPO ni qué innovaciones técnicas (decodificación especulativa, atención lineal, etc.) incorpora el modelo base. Tampoco se detalla si el fine-tuning preservó las capacidades multimodales originales o se centró únicamente en texto.

## Capacidades

- Generación de texto y razonamiento en inglés, heredadas del modelo base Qwen3.5-9B.
- Procesamiento multimodal image-text-to-text: puede recibir imágenes junto con texto, según el pipeline declarado.
- Especialización probable en contenido financiero de riesgo, a juzgar por el nombre del repositorio, aunque no se documenta el alcance exacto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Análisis de documentos financieros con imágenes: el modelo puede procesar capturas de gráficos, tablas o extractos bancarios junto con texto para extraer información, gracias a su pipeline image-text-to-text.
- Clasificación de riesgo en textos financieros: útil para etiquetar informes, noticias o comunicaciones como de alto o bajo riesgo, dado el ajuste específico en "risky-financial".
- Asistencia en la redacción de informes de riesgo: generación de borradores de evaluación de riesgo crediticio o de mercado a partir de datos textuales, con la ventaja de un modelo afinado en el dominio.
- Extracción de entidades financieras: identificación de importes, fechas, contrapartes y condiciones en documentos, aprovechando el contexto del modelo base.
- Chatbot interno para equipos de cumplimiento: respuestas en inglés sobre normativa y procedimientos financieros, con la cautela de que no hay evaluación publicada de fiabilidad.
- Prototipado de análisis multimodal de estados financieros: combinación de texto e imágenes de balances para generar resúmenes, adecuado por su tamaño medio (9,65 B) que permite despliegue en una sola GPU.
- Investigación sobre fine-tuning en dominios regulados: como ejemplo reproducible de adaptación de un modelo multimodal con Unsloth y TRL, útil para estudiar transferencia de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- Cuantización a 8 bits: alrededor de 10-12 GB de VRAM; cuantización a 4 bits: alrededor de 6-8 GB, aunque no se han publicado mediciones específicas para este modelo.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para fp16. Para cuantización 4 bits, una RTX 3090 o RTX 4070 Ti Super (16 GB) podría ser suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 con fp16 ajustado o en GPUs de 16 GB con cuantización 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep1 | 9,65 B | no disponible | Apache 2.0 | Sí (image-text-to-text) | Hugging Face |
| unsloth/Qwen3.5-9B (modelo base) | 9,65 B | no disponible | Apache 2.0 | Sí | Hugging Face |
| Qwen2.5-VL-7B (referencia de la familia Qwen) | 7 B | 128 K (según documentación pública de Qwen) | Apache 2.0 | Sí | Hugging Face |
| Llama-3.2-11B-Vision | 11 B | 128 K (según documentación pública de Meta) | Llama 3.2 Community License | Sí | Hugging Face |

La comparación con Qwen2.5-VL-7B y Llama-3.2-11B-Vision se ofrece como referencia de categoría (modelos multimodales de tamaño medio), pero no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas. El modelo base unsloth/Qwen3.5-9B es la alternativa más directa si no se requiere la especialización financiera.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación: se desconoce si el fine-tuning mejora o degrada las capacidades del modelo base, incluyendo posibles olvidos catastróficos.
- Riesgo de alucinación: en dominios financieros, la generación de datos incorrectos (importes, fechas, normativa) puede tener consecuencias graves; se requiere verificación humana.
- Sesgos conocidos: no documentados; el modelo base puede arrastrar sesgos de sus datos de entrenamiento, y el fine-tuning financiero podría amplificarlos.
- Limitación de idioma: solo se declara inglés, lo que excluye uso directo en castellano sin evaluación adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo base puede tener condiciones adicionales no reflejadas.
- Contexto y cuantización no documentados: no se conoce la ventana de contexto efectiva ni el impacto de la cuantización en la calidad.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusión pública que permita validar su calidad.
- El nombre del repositorio sugiere un entrenamiento experimental con hiperparámetros concretos; no hay evidencia de validación sobre datos retenidos.
- Uso en producción: no recomendado sin una evaluación propia sobre el caso de uso concreto y sin auditoría de sesgos y alucinaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
