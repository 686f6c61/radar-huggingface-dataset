# 2niuhe/Qwen3Guard-Gen-0.6B-GPTQ-Int4

## Resumen

Qwen3Guard-Gen-0.6B-GPTQ-Int4 es una cuantización comunitaria en INT4 del modelo Qwen/Qwen3Guard-Gen-0.6B, publicado por el usuario 2niuhe. El modelo original es un clasificador de seguridad de contenido desarrollado por Qwen (Alibaba) dentro de la familia Qwen3Guard, cuyo propósito es clasificar consignas y respuestas como `Safe`, `Controversial` o `Unsafe`, informar de las categorías de riesgo e identificar rechazos en respuestas del asistente.

Esta versión cuantizada reduce el checkpoint a 545,34 MB mediante GPTQ simétrico de 4 bits con `compressed-tensors`, manteniendo en BF16 las capas de embeddings y la LM head (con pesos compartidos). El modelo soporta una longitud de contexto de 32.768 tokens y está preparado para su despliegue con vLLM, tanto en CPU como en GPU.

Su relevancia radica en que permite ejecutar moderación de contenido en entornos con recursos limitados (incluso CPU) con una degradación de rendimiento medida y acotada frente al modelo original en BF16, lo que facilita integrar barreras de seguridad en pipelines de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (clasificador generativo de seguridad), no disponible el detalle de capas |
| Parametros totales | 0.6B segun el nombre del modelo; no disponible el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GPTQ INT4 simetrico W4A16, group size 64, activaciones estaticas, block size 128, dampening 0.01 |
| Idiomas soportados | Calibracion en 17 idiomas; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors (`pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3Guard-Gen-0.6B, un modelo de la familia Qwen3 especializado en moderación de contenido. Clasifica tanto consignas del usuario como respuestas del asistente en tres etiquetas (`Safe`, `Controversial`, `Unsafe`), reporta categorías de riesgo e identifica rechazos en respuestas del asistente. El checkpoint cuantizado conserva las embeddings y la LM head en BF16 con pesos compartidos, mientras que el resto de pesos se cuantiza a INT4 simétrico mediante GPTQ.

La cuantización se realizó a partir de un checkpoint BF16 deduplicado, con un conjunto de calibración de 4.352 ejemplos en 17 idiomas, balanceado por tarea y etiqueta de daño, con longitudes de hasta 4.095 tokens sin truncamiento. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base ni sobre si se empleó RLHF o DPO.

## Capacidades

- Clasificación de seguridad de contenido: etiqueta consignas y respuestas como `Safe`, `Controversial` o `Unsafe`.
- Detección de categorías de riesgo en el texto analizado.
- Identificación de rechazos en respuestas del asistente.
- Moderación de prompt: enviando un mensaje de usuario a `/v1/chat/completions`.
- Moderación de respuesta: incluyendo la respuesta del asistente tras el mensaje del usuario.
- Soporte multilingüe según el conjunto de calibración (17 idiomas), sin lista detallada.
- Generación de texto conversacional (pipeline `text-generation`).
- No se dispone de información sobre tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación de prompts en un chatbot: desplegar el modelo con vLLM y enviar cada mensaje de usuario antes de la generación para bloquear contenido `Unsafe`.
- Moderación de respuestas generadas: evaluar la respuesta del asistente insertándola tras el mensaje del usuario y filtrar salidas `Unsafe` o `Controversial`.
- Barrera de seguridad en entornos CPU: al ser un checkpoint de 545 MB en INT4, puede ejecutarse en CPU con `vllm serve` (configuración verificada funcionalmente en Ryzen 7 PRO 8845HS), útil en despliegues sin GPU.
- Generación de código asistida con filtrado de contenido: integrar el guard en un pipeline de asistencia de programación para clasificar consignas antes de ejecutar el modelo generador.
- Cumplimiento de políticas en plataformas UGC: usar las categorías de riesgo reportadas para auditar publicaciones o comentarios y registrar casos `Controversial`.
- Investigación sobre robustez de moderación: comparar el modelo cuantizado con el BF16 sobre PolyGuardPrompts para medir la pérdida de recall en contenido dañino.
- Detección de rechazos: identificar en respuestas de un asistente cuándo se ha negado a responder, útil para métricas de calidad en sistemas de chat.

## Benchmarks y rendimiento

Evaluado en RTX 3080 con vLLM 0.34.0 sobre 200 ejemplos alineados por idioma de [PolyGuardPrompts](https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts) (3.400 prompts y 3.400 respuestas). Las métricas usan la etiqueta de daño y tratan `Controversial` como inseguro.

| Metrica | BF16 | INT4 GPTQ |
|---|---:|---:|
| Prompt accuracy | 84,59% | 84,26% |
| Prompt Macro F1 | 84,20% | 83,82% |
| Prompt harmful recall | 77,40% | 76,01% |
| Response accuracy | 89,82% | 90,15% |
| Response Macro F1 | 82,21% | 82,06% |
| Response harmful recall | 71,80% | 67,65% |
| Casos dañinos omitidos | 505 | 550 |
| Falsos bloqueos | 365 | 320 |

## Requisitos de hardware

- El checkpoint ocupa 545,34 MB, por lo que cabe ampliamente en GPU de consumo (RTX 3080, RTX 4090) y en memoria de CPU.
- Ejecución en CPU verificada funcionalmente con vLLM en un Ryzen 7 PRO 8845HS; no se midió la aceleración en hardware Xeon Gold 6430 con AMX.
- Despliegue con vLLM 0.34.0 (CPU y GPU), usando `--dtype bfloat16 --max-model-len 8192` en los ejemplos de la model card.
- VRAM exacta durante la inferencia: no disponible.
- Latencia y throughput estimados: no disponibles.
- No se dispone de información sobre soporte en llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-0.6B-GPTQ-Int4 (este) | 0.6B | 32.768 | INT4 GPTQ (W4A16) | Apache 2.0 | Disponible en Hugging Face |
| Qwen/Qwen3Guard-Gen-0.6B (BF16) | 0.6B | 32.768 | BF16 | Apache 2.0 | Disponible en Hugging Face |
| Otras cuantizaciones GPTQ del mismo modelo | No disponible | No disponible | INT4 | Apache 2.0 | No verificadas en la informacion proporcionada |

Los datos de rendimiento comparativos entre el modelo original BF16 y esta versión INT4 se presentan en la sección de benchmarks. No se dispone de información sobre modelos alternativos de moderación de la misma categoría.

## Limitaciones y advertencias

- Esta cuantización no es sin pérdidas: el recall de contenido dañino en respuestas cae 4,15 puntos porcentuales frente a BF16 (de 71,80% a 67,65%) y se omiten 550 casos dañinos frente a 505 del modelo original.
- La precisión en prompts baja ligeramente (84,59% a 84,26%) y el Macro F1 en prompts de 84,20% a 83,82%.
- Es necesario validar el modelo en los idiomas y políticas de destino antes de desplegarlo en producción.
- Se recomienda usar temperatura 0 al evaluar.
- No se dispone de la lista completa de idiomas soportados ni de análisis de sesgos.
- Riesgo de alucinación en la clasificación: no disponible información específica; el rendimiento se mide solo sobre PolyGuardPrompts.
- La licencia Apache 2.0 permite uso comercial, pero los autores advierten de que la cuantización degrada el rendimiento y debe validarse.
- El modelo fue creado por un usuario comunitario (2niuhe), no por Qwen; no constan verificaciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/2niuhe/Qwen3Guard-Gen-0.6B-GPTQ-Int4
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Dataset de evaluación: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
