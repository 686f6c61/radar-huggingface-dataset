# AndrPixel/Qwen3-4B-GGUF-mirror

## Resumen

Este repositorio es un espejo no oficial (mirror) byte a byte del archivo `Qwen3-4B-Q4_K_M.gguf` publicado por Qwen en el repositorio oficial `Qwen/Qwen3-4B-GGUF`, en la revisión `bc640142c66e1fdd12af0bd68f40445458f3869b`. No contiene ninguna modificación respecto al original: el autor declara que el SHA-256 del archivo coincide con el del repositorio de origen (`7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`). Por tanto, el modelo subyacente es Qwen3-4B en cuantización Q4_K_M, un transformer denso de 4.022.468.096 parámetros desarrollado por el equipo Qwen de Alibaba.

El interés de esta ficha radica en el modelo subyacente, no en el espejo: Qwen3-4B es un modelo denso de 4.000 millones de parámetros con modo de razonamiento (thinking mode) conmutable, entrenado por Qwen y publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La cuantización Q4_K_M reduce el peso a aproximadamente 2,5 GB, lo que lo hace desplegable en GPUs de consumo.

Conviene subrayar que este repositorio concreto no es una publicación oficial del desarrollador, tiene 0 descargas y 1 like en el momento de la consulta, y su propósito declarado es servir de espejo para pruebas de la aplicación «Мой сервер с ИИ». Para uso en producción se recomienda acudir siempre al repositorio oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 (dato del repositorio, safetensors del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El repositorio contiene Q4_K_M (GGUF); el repo oficial Qwen3-4B-GGUF ofrece otras variantes, no detalladas aqui |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3-4B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4.022 millones de parámetros de la familia Qwen3 de Alibaba. La model card de este espejo no aporta detalles sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de atención, vocabulario) ni sobre el proceso de entrenamiento: no se indica el número de tokens, la composición del dataset ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo con verificación. Tampoco se documentan innovaciones técnicas específicas más allá de la pertenencia a la familia Qwen3.

El único dato técnico verificable en este repositorio es la cuantización: Q4_K_M, un esquema de cuantización de bloques de 4 bits con escalas mixtas para distintas partes del tensor, habitual en llama.cpp. El autor certifica que el archivo es idéntico byte a byte al del repositorio oficial en la revisión indicada, con SHA-256 coincidente, lo que garantiza que las propiedades del modelo son exactamente las del original de Qwen.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio y la familia Qwen3 así lo indican.
- Razonamiento con modo thinking conmutable: la familia Qwen3 incorpora etiquetas think para separar el razonamiento interno de la respuesta final; no se detalla el comportamiento específico en esta model card.
- Generación de código y matemáticas: capacidad esperable en la familia Qwen3, aunque no se documenta explícitamente en este repositorio.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta variante concreta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingües: no disponibles en la informacion proporcionada.
- Capacidades especiales (visión, audio): no disponibles; el modelo es de texto según los tags.

## Casos de uso

- Prototipado local en estaciones de trabajo: con 4.000 millones de parámetros en Q4_K_M (unos 2,5 GB), el modelo cabe en GPUs de consumo de 6-8 GB de VRAM, lo que permite iterar en local sin infraestructura cloud.
- Asistentes conversacionales autoalojados: el tag `conversational` y el formato GGUF lo hacen adecuado para integrarse en aplicaciones de chat mediante llama.cpp u Ollama, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Evaluación de pipelines de inferencia: al ser un espejo verificado por SHA-256, sirve para probar herramientas de despliegue (llama.cpp, Ollama, servidores compatibles con la API de OpenAI) sin depender del repositorio original.
- Generación de código asistida en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen de la máquina, lo que encaja en equipos que no pueden enviar código a APIs externas.
- Educación e investigación: modelo de tamaño medio con licencia permisiva, útil para experimentos de ajuste fino, evaluación de cuantizaciones o comparativas de rendimiento entre esquemas de cuantización.
- Pruebas de aplicaciones cliente de servidores de IA: el propósito declarado del espejo es probar la aplicación «Мой сервер с ИИ», por lo que encaja como modelo de referencia en tests de integración de servidores compatibles con GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este espejo no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y no se han proporcionado datos de rendimiento del modelo base en esta consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para el archivo Q4_K_M, más overhead de contexto KV cache (variable según longitud de contexto y número de sesiones).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque las de gama alta están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB o superiores; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` lo sugiere), y cualquier runtime que acepte GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B (este espejo, Q4_K_M) | 4.022 M | No disponible | Apache 2.0 | GGUF | Espejo no oficial verificado por SHA-256 |
| Qwen/Qwen3-4B-GGUF (original) | 4.022 M | No disponible | Apache 2.0 | GGUF | Repositorio oficial, múltiples cuantizaciones |
| Otros modelos de ~4B (p. ej. Llama 3.2 3B, Gemma 2 2B) | 2.000-4.000 M | No disponible en esta consulta | Licencias propias | GGUF, safetensors | No se dispone de datos comparativos de rendimiento en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un espejo no oficial: no es una publicación del desarrollador del modelo; para producción debe usarse el repositorio oficial `Qwen/Qwen3-4B-GGUF`.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- La model card no documenta sesgos, tasas de alucinación ni limitaciones idiomáticas del modelo subyacente.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se aportan evaluaciones específicas.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales en BF16/FP16; el impacto exacto no está cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar los términos en el repositorio original, ya que este espejo solo referencia el archivo LICENSE de la revisión copiada.
- El SHA-256 declarado permite verificar la integridad, pero la confianza en el espejo depende de que el usuario realice dicha verificación.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AndrPixel/Qwen3-4B-GGUF-mirror
- Repositorio oficial del modelo base: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Revisión copiada: `bc640142c66e1fdd12af0bd68f40445458f3869b`
