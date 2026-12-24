# ikedachin/llm-jp-4-8b-thinking-imabari-karakoyama-v20

## Resumen

Karakoyama v20 es un modelo de dialogo en japones desarrollado por el usuario ikedachin, construido mediante ajuste fino supervisado (SFT) de parametros completos sobre el modelo base ikedachin/llm-jp-4-8b-base_cpt_v3. Su singularidad radica en que soporta de forma explicita el dialecto de Imabari (Ehime, Japon) y el japones estandar en paralelo, con una plantilla de chat personalizada que separa el razonamiento interno de la respuesta final en cuatro canales distintos (analysis_imabari, final_imabari, analysis y final).

El modelo incorpora ademas un mecanismo de control de esfuerzo de razonamiento con tres niveles (low, medium, high) que condiciona la verbosidad del razonamiento. Con aproximadamente 8.590 millones de parametros, ventana de entrenamiento de 8192 tokens y licencia CC-BY-SA-4.0, esta orientado a aplicaciones conversacionales y de QA en japones, con enfasis en contenido local de Imabari y en tareas de razonamiento de dificultad media y alta.

Es relevante ahora porque representa un caso poco frecuente de ajuste fino de un modelo japones de 8B para preservar una variante dialectal regional, algo que los modelos genericos suelen perder, y porque su diseno de canales y niveles de esfuerzo permite controlar el comportamiento del modelo en produccion sin necesidad de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (text-generation, libreria transformers) |
| Parametros totales | 8.590.200.832 (~8,59B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (maximo de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | japones (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de tipo Llama con 8.590.200.832 parametros, derivado de ikedachin/llm-jp-4-8b-base_cpt_v3, que a su vez parte de la familia llm-jp-4. El ajuste se realizo por fine-tuning completo de todos los parametros (sin LoRA ni PEFT) en precision BF16, con longitud maxima de secuencia de 8192 tokens, learning rate 5e-5, una epoca, optimizador AdamW, scheduler coseno con warmup del 5% de los pasos, gradient checkpointing activado, batch size 1 por GPU con acumulacion de gradientes de 16 y semilla 42. La perdida se calculo solo sobre los tokens del asistente, dejando los tokens de sistema y usuario como contexto.

El entrenamiento combino datos de QA en dialecto de Imabari y en japones estandar, tanto de nivel general (v4) como de razonamiento dificil (v5), junto con el dataset de seguridad e instrucciones en japones AnswerCarefully en sus configuraciones v3.0, borderline-v1.0, v2.2, v2.0 y v1.0 (usando dev para entrenamiento y test para validacion). La innovacion tecnica destacable es la plantilla de chat personalizada con canales separados para razonamiento y respuesta final, tanto en dialecto como en estandar, y el condicionamiento por reasoning_effort. El modelo depende de tokens especiales propios (<|start|>, <|end|>, <|message|>, <|channel|>, <|call|>) cuyos embeddings de entrada requieren inicializacion especifica, por lo que es imprescindible usar el tokenizer que acompania al modelo.

## Capacidades

- Generacion de texto conversacional en japones estandar y en dialecto de Imabari.
- Razonamiento en modo thinking con separacion explicita entre canal de analisis y canal de respuesta final.
- Control de verbosidad del razonamiento mediante reasoning_effort (low, medium, high).
- Respuestas de QA sobre contenido de Wikipedia, incluyendo preguntas de dificultad alta.
- Instrucciones y comportamiento de seguridad en japones, gracias al entrenamiento con AnswerCarefully.
- Plantilla de chat con canales configurables via valid_channels en apply_chat_template().
- Capacidad de canal commentary adicional para contenido complementario.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte multimodal (vision, audio) ni agentes multi-paso.

## Casos de uso

- Atencion al cliente local en Imabari: el modelo puede mantener conversaciones en dialecto regional gracias a sus canales analysis_imabari y final_imabari, lo que permite atender a usuarios que se expresan en su variedad local sin perder el razonamiento interno.
- Asistente turistico y de informacion municipal: entrenado con datos de Wikipedia sobre Imabari, puede responder preguntas sobre la ciudad, su historia y su entorno en japones estandar o dialectal segun el canal elegido.
- QA sobre documentacion en japones: con 8192 tokens de contexto, admite preguntas sobre articulos largos de Wikipedia u otros textos, usando reasoning_effort=high para preguntas de dificultad alta.
- Generacion controlada en produccion: el nivel reasoning_effort permite ajustar latencia y coste computacional, usando low para respuestas rapidas y high para consultas que requieren razonamiento detallado.
- Filtrado y moderacion de contenido en japones: el entrenamiento con AnswerCarefully le da capacidad para seguir instrucciones y evitar respuestas inapropiadas, util en pipelines de moderacion conversacional.
- Investigacion sobre dialectos japoneses: sirve como base para estudiar la preservacion de variantes regionales en modelos de lenguaje y para generar datos sinteticos en dialecto de Imabari.
- Chatbot educativo regional: puede explicar contenidos academicos o locales manteniendo el tono y la variante linguistica adecuados al publico de la zona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17-18 GB solo para pesos (8,59B parametros a 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto largo.
- En cuantizacion de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits, alrededor de 5-6 GB, aunque el autor no publica versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 3090 de 24 GB) en bf16 con contexto corto o en cuantizacion; en GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag en el Hub), vLLM y llama.cpp/Ollama no estan documentados oficialmente para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karakoyama v20 (este) | 8,59B | 8192 | Japones + dialecto Imabari, thinking con niveles | CC-BY-SA-4.0 | Hugging Face |
| llm-jp-4-8b (base generico) | ~8B | no disponible | Japones general | no disponible | Hugging Face |
| ikedachin/llm-jp-4-8b-base_cpt_v3 | ~8B | no disponible | Base CPT japones | no disponible | Hugging Face |
| Modelos japoneses 7-8B de proposito general | ~7-8B | 4096-32768 | Japones e ingles | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para este modelo, por lo que la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- El condicionamiento por reasoning_effort y valid_channels es una senal de control, no una garantia: el modelo puede ignorar la restriccion de canal o producir longitudes distintas a las esperadas.
- Riesgo de alucinacion en preguntas factuales, especialmente fuera del dominio de los datos de entrenamiento (Wikipedia de Imabari y japones general).
- Soporte limitado al japones; no se documenta rendimiento en otros idiomas.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir igual, lo que puede restringir el uso comercial propietario.
- Requiere el tokenizer especifico del modelo; usar otro tokenizer rompe la plantilla de chat y los tokens especiales.
- Los embeddings de algunos tokens especiales requieren inicializacion concreta; un uso incorrecto puede degradar la calidad de generacion.
- No se documenta soporte de tool calling, agentes ni multimodalidad, lo que limita su uso en pipelines agenticos.
- El modelo se entreno con una sola epoca sobre datasets mayoritariamente de QA tipo Wikipedia; puede generalizar peor a dominios muy alejados.
- Sesgos dialectales y regionales: el enfasis en Imabari puede sesgar respuestas hacia esa variante si no se selecciona correctamente el canal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikedachin/llm-jp-4-8b-thinking-imabari-karakoyama-v20
- Modelo base: https://huggingface.co/ikedachin/llm-jp-4-8b-base_cpt_v3
- Dataset Imabari Wiki QA v4: https://huggingface.co/datasets/ikedachin/imabari_wiki_qa_v4_reasoning_effort_llmjp4
- Dataset Standard Japanese Wiki QA v4: https://huggingface.co/datasets/ikedachin/std_lang_wiki_qa_v4_validated_w_reasoning_effort_llmjp4
- Dataset Imabari Wiki QA v5 Difficult: https://huggingface.co/datasets/ikedachin/imabari_wiki_qa_v5_difficult_reasoning_effort_llmjp4
- Dataset Standard Japanese Wiki QA v5 Difficult: https://huggingface.co/datasets/ikedachin/std_lang_wiki_qa_v5_difficult_reasoning_effort_llmjp4
- Dataset AnswerCarefully: https://huggingface.co/datasets/llm-jp/AnswerCarefully
