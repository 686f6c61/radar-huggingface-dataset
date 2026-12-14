# alphaedge-ai/granite-4.0-1b-por-32768

## Resumen

`alphaedge-ai/granite-4.0-1b-por-32768` es una variante recortada (trimmed) del modelo `ibm-granite/granite-4.0-1b` de IBM, especializada en portugués mediante reducción del vocabulario del tokenizador. Concretamente, el vocabulario pasa de 100.352 a 32.768 tokens (una reducción del 67,35%), lo que se traduce en un modelo un 8,48% más pequeño en número de parámetros: de 1.631.750.144 a 1.493.338.112 parámetros totales.

El modelo mantiene la arquitectura original de Granite 4.0 (etiquetada como `granitemoehybrid` en el Hub, aunque con 1.493 millones de parámetros totales) y está pensado para ejecutarse con una huella de memoria menor que el modelo base, manteniendo un rendimiento similar en portugués. Es relevante para desarrolladores que despliegan modelos pequeños en entornos con recursos limitados y cuyo público objetivo es lusófono, ya que el recorte del vocabulario elimina tokens poco frecuentes en portugués.

La ficha se basa en los metadatos del Hub y en la model card del autor; no se dispone de información sobre hiperparámetros de entrenamiento, datos de ajuste fino ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite 4.0 (etiqueta `granitemoehybrid` en el Hub; detalles internos no disponibles) |
| Parametros totales | 1.493.338.112 (modelo base: 1.631.750.144) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del modelo indica 32768, pero la model card no lo confirma explícitamente) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | portugués (`pt`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,0 GB |
| Vocabulario | 32.768 tokens (original: 100.352) |

## Arquitectura y entrenamiento

El modelo es una versión recortada del `ibm-granite/granite-4.0-1b` de IBM. La técnica de trimming consiste en reducir el vocabulario del tokenizador eliminando los tokens menos frecuentes en el idioma objetivo (portugués), y recortar en consecuencia las matrices de embeddings y de proyección de salida. La model card indica que el vocabulario se reduce un 67,35% y el número total de parámetros un 8,48%.

El proceso de selección de tokens se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original, ni si hubo fases de RLHF, DPO o ajuste instructivo. Tampoco se documentan innovaciones técnicas adicionales más allá del propio recorte de vocabulario.

## Capacidades

- Generación de texto conversacional en portugués, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generación de texto general heredados del modelo base Granite 4.0 1B.
- Soporte de conversaciones multi-turno mediante plantilla de chat.
- Capacidad multilingüe limitada: el recorte del vocabulario elimina tokens poco frecuentes en portugués, por lo que el rendimiento en otros idiomas puede degradarse.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Generación de texto en portugués en entornos con memoria limitada: el modelo ocupa un 8,48% menos de parámetros que el original, lo que permite desplegarlo en GPUs de gama media o incluso en CPU con cuantización, manteniendo un rendimiento similar en portugués.
- Chatbots de atención al cliente en portugués: la plantilla de chat y el soporte de conversaciones multi-turno permiten integrarlo en flujos conversacionales para usuarios lusófonos.
- Prototipado rápido de aplicaciones NLP en portugués: al ser un modelo de 1,5B parámetros con licencia Apache 2.0, es adecuado para experimentación y pruebas de concepto sin costes de licencia.
- Generación de contenido editorial en portugués: resúmenes, borradores y reescritura de textos en portugués con un modelo ligero.
- Clasificación y etiquetado de texto en portugués: uso como modelo base para tareas de clasificación zero-shot o few-shot mediante prompts.
- Despliegue en dispositivos de borde o entornos sin GPU dedicada: el menor tamaño del vocabulario reduce la huella de memoria, facilitando la inferencia en hardware modesto.
- Fine-tuning específico para portugués: al estar especializado en portugués, sirve como punto de partida para ajuste fino en dominios concretos (legal, sanitario, etc.) con menor coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 1.493 millones de parámetros en FP16 se estiman aproximadamente 3 GB de pesos; en cuantización de 8 bits, alrededor de 1,5 GB; en 4 bits, alrededor de 0,8 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 en FP16, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en FP16, y en GPUs con 2 GB o más con cuantización.
- Opciones de despliegue: transformers (documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo de arquitectura Granite compatible con transformers podría adaptarse.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/granite-4.0-1b-por-32768 | 1.493.338.112 | no disponible | portugués | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.0-1b | 1.631.750.144 | no disponible | multilingüe (no detallado) | Apache 2.0 | Hugging Face |
| Otros modelos de ~1,5B en portugués | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base `ibm-granite/granite-4.0-1b`: la variante recortada tiene un 8,48% menos de parámetros y un vocabulario un 67,35% menor, a cambio de una especialización en portugués y una posible degradación en otros idiomas. No se dispone de datos de benchmarks para comparar el rendimiento real entre ambos.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco frecuentes en portugués, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- No se han publicado benchmarks que confirmen que el rendimiento en portugués sea equivalente al del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje de 1,5B parámetros; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la model card no confirma explícitamente la longitud de contexto; el nombre del modelo sugiere 32.768 tokens, pero no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveat para producción: el modelo tiene solo 69 descargas y 0 likes en el Hub, y fue creado en marzo de 2026; no hay evidencia de validación en producción ni de mantenimiento activo.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-por-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Repositorio Granite 4.0: https://github.com/ibm-granite/granite-4.0-language-models
