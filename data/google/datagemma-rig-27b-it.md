# google/datagemma-rig-27b-it

## Resumen

DataGemma RIG 27B IT es un ajuste fino (fine-tuning) del modelo Gemma 2 27B Instruct de Google, diseñado específicamente para mejorar la fiabilidad de los datos numéricos y estadísticos que genera el modelo. El acrónimo RIG corresponde a "Retrieval-Interleaved Generation" (generación intercalada con recuperación), una técnica que entrena al modelo para que consulte fuentes externas de datos antes de responder a preguntas de tipo estadístico, reduciendo así las alucinaciones numéricas. Fue publicado por Google en agosto de 2024 como parte de la familia DataGemma, que incluye también una variante RAG (Retrieval-Augmented Generation).

El modelo parte de la arquitectura transformer decoder-only de Gemma 2, con 27.227 millones de parámetros y una ventana de contexto de 8.192 tokens, heredada del modelo base. Su relevancia radica en que aborda uno de los problemas más persistentes de los LLM: la generación de cifras plausibles pero falsas. En lugar de memorizar datos, el modelo aprende a emitir marcadores especiales que señalan al sistema de inferencia que debe interrogar una fuente de datos estructurada (como la API de Data Commons) e insertar el resultado en el texto generado.

La ficha se basa en la información disponible en Hugging Face y en el conocimiento público del modelo base Gemma 2. Los datos no confirmados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 27.227.128.320 (27,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredado de Gemma 2 27B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser compatible con transformers y safetensors, admite cuantizaciones estandar (int8, int4, GGUF) mediante herramientas externas |
| Idiomas soportados | No disponible en la informacion proporcionada; el modelo base Gemma 2 soporta principalmente ingles y varios idiomas europeos |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 27B: un transformer decoder-only con atención por ventanas alternas (sliding window attention) y atención global, normalización RMSNorm, activaciones GeGLU y una cabeza de salida con weight tying. Gemma 2 introduce además "soft-capping" en la atención y en los logits para estabilizar el entrenamiento. El ajuste fino específico de DataGemma RIG se realizó sobre la versión instruct (IT) del modelo base.

El entrenamiento de DataGemma RIG se centra en la técnica Retrieval-Interleaved Generation: se entrena al modelo para que, ante preguntas que requieren datos estadísticos, emita etiquetas especiales (similares a las etiquetas think) que indican al sistema externo que debe recuperar un valor de una fuente de datos (por ejemplo, Data Commons). El modelo aprende a intercalar esas llamadas de recuperación dentro de la generación, de modo que el texto final contiene cifras verificadas en lugar de valores inventados. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO específicas para este ajuste.

## Capacidades

- Generación de texto conversacional en inglés (idioma principal del modelo base).
- Generación intercalada con recuperación (RIG): emite marcadores especiales para solicitar datos a fuentes externas durante la generación.
- Reducción de alucinaciones numéricas en respuestas estadísticas cuando se integra con un backend de datos (por ejemplo, Data Commons).
- Razonamiento sobre datos estructurados una vez recuperados.
- Soporte de conversaciones multi-turno (heredado de la versión instruct).
- No se ha confirmado en la información disponible soporte nativo de tool calling genérico, agentes autónomos, visión ni audio.
- Capacidades multilingües limitadas al comportamiento del modelo base; no confirmadas para este ajuste.

## Casos de uso

- Respuestas estadísticas verificadas: el modelo puede integrarse con la API de Data Commons para responder preguntas como "¿cuál es la tasa de paro en España?" insertando el valor recuperado en lugar de inventarlo.
- Asistentes de investigación con datos demográficos: útil en aplicaciones que necesitan citar cifras de población, PIB o indicadores sociales con trazabilidad a la fuente.
- Generación de informes con datos citados: el patrón RIG permite construir informes donde cada cifra va acompañada de una llamada de recuperación auditable.
- Educación y divulgación: respuestas a preguntas factuales numéricas con menor riesgo de error, adecuado para entornos donde la exactitud es crítica.
- Integración en pipelines RAG híbridos: combinación de recuperación de documentos y recuperación de datos estructurados en una misma generación.
- Evaluación de fiabilidad de LLM: sirve como referencia para comparar tasas de alucinación numérica frente a modelos sin entrenamiento RIG.
- Chatbots de dominio público: atención ciudadana sobre indicadores oficiales, siempre que se conecte a una fuente de datos actualizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 54-56 GB (27,2 B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en int8: alrededor de 28-30 GB.
- VRAM estimada en int4 (GGUF/AWQ/GPTQ): alrededor de 15-17 GB, lo que permite ejecución en GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o L40S para int8; RTX 4090 (24 GB) viable en int4 con contexto reducido.
- Cabe en GPU consumer: sí, en cuantización int4 en RTX 4090, RTX 3090 (24 GB) o configuraciones multi-GPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp/Ollama mediante conversión a GGUF (no oficial, requiere validación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataGemma RIG 27B IT | 27,2 B | 8.192 | Fine-tuning RIG sobre Gemma 2 | Gemma (uso comercial con condiciones) | Gated en Hugging Face |
| Gemma 2 27B IT | 27,2 B | 8.192 | Instruct generalista | Gemma | Abierto en Hugging Face |
| DataGemma RAG 27B IT | 27,2 B | 8.192 | Fine-tuning RAG sobre Gemma 2 | Gemma | Gated en Hugging Face |
| Llama 3.1 70B Instruct | 70 B | 128.000 | Instruct generalista | Llama 3.1 Community | Abierto en Hugging Face |

La comparación con DataGemma RAG es la más directa: ambos parten del mismo modelo base y difieren en la técnica de aumento de conocimiento (intercalado frente a recuperación previa). Frente a modelos generalistas como Llama 3.1, DataGemma RIG sacrifica amplitud de conocimiento memorizado a cambio de mayor fiabilidad en datos numéricos cuando se conecta a una fuente externa.

## Limitaciones y advertencias

- El modelo está especializado en el patrón RIG; sin un backend de datos compatible (por ejemplo, Data Commons), su ventaja principal se pierde y se comporta como un Gemma 2 27B IT estándar.
- Riesgo de alucinación persistente en preguntas no numéricas o cuando la fuente de datos no contiene la respuesta.
- Idiomas soportados no confirmados; el rendimiento en castellano puede ser inferior al del inglés.
- Licencia Gemma: permite uso comercial con condiciones (política de uso prohibido de Google); requiere aceptar los términos en Hugging Face (modelo gated).
- Contexto de 8.192 tokens, inferior al de modelos contemporáneos con ventanas de 128K.
- No se ha confirmado soporte de tool calling genérico ni de agentes autónomos; la integración RIG requiere implementación personalizada en el sistema de inferencia.
- El tamaño del repositorio (74,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- Sesgos heredados del corpus de entrenamiento de Gemma 2, no evaluados específicamente para este ajuste en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/google/datagemma-rig-27b-it
- Modelo base: https://huggingface.co/google/gemma-2-27b-it
- DataGemma RAG 27B IT: https://huggingface.co/google/datagemma-rag-27b-it
- Data Commons: https://datacommons.org/
- Documentación de Gemma: https://ai.google.dev/gemma
