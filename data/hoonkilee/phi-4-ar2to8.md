# HoonkiLee/phi-4-AR2to8

## Resumen

Phi-4-AR2to8 es una versión cuantizada del modelo Phi-4 de Microsoft, publicada por el usuario HoonkiLee en Hugging Face. Se trata de una conversión que aplica el método de cuantización Any-Rate (AR), que permite generar pesos a distintos anchos de bit (2, 2,5, 3, 3,5, 4, 6 y 8 bits) a partir del modelo original de 14.700 millones de parámetros. El resultado es un checkpoint de 15.003.571.200 parámetros reales en formato safetensors, con un tamaño de repositorio de 16,1 GB, lo que sugiere que se distribuye una variante de 8 bits (el sufijo "2to8" del nombre alude al rango de bit-widths soportado por el método).

El modelo hereda la arquitectura y las capacidades de Phi-4, un transformer decoder-only de Microsoft orientado a razonamiento, matemáticas y generación de código, pero con pesos recompuestos mediante cuantización post-entrenamiento. La relevancia de esta publicación radica en que permite desplegar un modelo de casi 15.000 millones de parámetros con requisitos de memoria reducidos, manteniendo la licencia MIT del modelo base, lo que facilita su uso comercial y su integración en entornos con GPUs de gama alta para consumidores.

La ficha se basa exclusivamente en los metadatos disponibles en Hugging Face y en la model card, que es extremadamente escueta: no se documentan detalles del proceso de cuantización, calibración, evaluación ni idiomas soportados. El modelo tiene 5 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y de baja adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3/Phi-4, tag `phi3`) |
| Parametros totales | 15.003.571.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Phi-4 soporta 16K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Any-Rate (AR) con anchos de 2, 2,5, 3, 3,5, 4, 6 y 8 bits; el checkpoint publicado parece corresponder a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Phi-4 es un transformer decoder-only denso de aproximadamente 14.700 millones de parámetros, entrenado por Microsoft con un enfoque intensivo en calidad de datos y en capacidades de razonamiento matemático y generación de código. Esta variante no modifica la arquitectura: aplica cuantización post-entrenamiento mediante el método Any-Rate (AR), que permite reescalar los pesos a múltiples anchos de bit sin reentrenar el modelo. El checkpoint distribuido tiene 15.003.571.200 parámetros reales en safetensors, un tamaño de 16,1 GB y el tag `8-bit`, lo que indica que la variante publicada es la de 8 bits.

No se dispone de información sobre el dataset de calibración, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO en esta conversión. Tampoco se documentan innovaciones técnicas adicionales más allá del propio método de cuantización Any-Rate. La model card no incluye detalles sobre el proceso de cuantización, la pérdida de precisión esperada ni comparaciones con el modelo original.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada de Phi-4.
- Razonamiento matemático y resolución de problemas de varios pasos, capacidad característica de la familia Phi-4.
- Generación y comprensión de código, incluyendo tareas de programación y explicación de fragmentos.
- Razonamiento de sentido común y respuesta a preguntas.
- Soporte de conversaciones multi-turno (pipeline `text-generation` y tag `conversational`).
- Capacidades multilingües: no documentadas en esta publicación; dependen del modelo base y no se confirman.
- Tool calling / function calling: no documentado en esta model card, aunque el modelo base Phi-4 lo soporta.
- Modo thinking o razonamiento extendido: no documentado en esta publicación.
- Capacidades de visión o audio: no disponibles en este checkpoint (es un modelo de texto).

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar diálogos multi-turno en entornos donde se requiere control total de los datos, aprovechando la licencia MIT y el tamaño reducido de la variante de 8 bits para desplegarlo en infraestructura propia.
- Generación de código en pipelines de desarrollo: puede integrarse en herramientas de autocompletado o revisión de código, ya que hereda las capacidades de programación de Phi-4 y cabe en GPUs de gama alta para consumidores con cuantización de 8 bits.
- Tutoría y resolución de problemas matemáticos: adecuado para aplicaciones educativas que necesitan explicaciones paso a paso, gracias al énfasis del modelo base en razonamiento matemático.
- Procesamiento de documentación técnica: puede resumir, extraer información y responder preguntas sobre documentación extensa, siempre que se respete la ventana de contexto del modelo base (no confirmada en esta ficha).
- Prototipado rápido de aplicaciones de IA generativa: al ser un checkpoint safetensors de 16,1 GB con licencia MIT, es sencillo de cargar con librerías estándar (transformers, vLLM) para experimentación.
- Evaluación de técnicas de cuantización: útil para investigadores que quieran comparar el rendimiento de la variante de 8 bits frente al Phi-4 original en tareas concretas, aunque la model card no aporta métricas de referencia.
- Despliegue en entornos con restricciones de memoria: la cuantización a 8 bits reduce los requisitos de VRAM frente al modelo en precisión completa, lo que permite usar GPUs como la RTX 4090 o A100 de 40 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de 8 bits, el checkpoint ocupa aproximadamente 16,1 GB, por lo que se necesitan al menos 18-20 GB de VRAM para cargar el modelo y gestionar el contexto y los estados de atención.
- GPU recomendadas: A100 de 40 GB u 80 GB, H100, L40S o RTX 4090 (24 GB) para la variante de 8 bits. Para las variantes de 2 a 4 bits (si se generan a partir del método AR) se podría usar una RTX 3090 o RTX 4080.
- Cabe en GPU de consumidor: sí, la variante de 8 bits cabe en una RTX 4090 de 24 GB, aunque con margen limitado para contextos largos.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp (previa conversión a GGUF). Ollama requeriría una conversión a su formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-4-AR2to8 (este) | 15.003.571.200 | No disponible | MIT | Hugging Face, 5 descargas | Cuantización Any-Rate de Phi-4, 8 bits |
| microsoft/phi-4 | ~14.700 millones | 16K (según model card oficial) | MIT | Hugging Face, ampliamente adoptado | Modelo base en precisión completa (bf16/fp16) |
| Qwen2.5-14B | ~14.700 millones | 32K (versión base) | Apache 2.0 | Hugging Face | Alternativa densa de tamaño similar con contexto mayor |
| Llama-3.1-8B | ~8.000 millones | 128K | Llama 3.1 Community License | Hugging Face | Menor tamaño, contexto mucho mayor, licencia más restrictiva |

La comparación se basa en datos públicos de los modelos citados; no se dispone de métricas de rendimiento de esta variante cuantizada que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta el proceso de cuantización, la calibración, los idiomas soportados ni la pérdida de precisión respecto al modelo original.
- Riesgo de degradación por cuantización: al ser una conversión post-entrenamiento a 8 bits, puede perder precisión en tareas de razonamiento matemático o generación de código frente a Phi-4 en bf16, aunque no se han publicado evaluaciones que lo confirmen.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta publicación.
- Sesgos conocidos: no documentados en esta model card; se heredan los del modelo base Phi-4, que no se detallan aquí.
- Limitaciones de contexto e idioma: no confirmadas; dependen del modelo base y de la posible degradación por cuantización en secuencias largas.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- Baja adopción: 5 descargas y 0 likes indican que la comunidad no ha validado el checkpoint; se recomienda evaluarlo en el caso de uso concreto antes de producción.
- No se garantiza la reproducibilidad del proceso de cuantización ni la disponibilidad de las otras variantes de bit-width anunciadas (2, 2,5, 3, 3,5, 4, 6 bits) en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoonkiLee/phi-4-AR2to8
- Modelo base Phi-4: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
