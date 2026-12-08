# fjt067316/gemma-4-E4B-it-ORE

## Resumen

gemma-4-E4B-it-ORE es una edición de pesos del modelo multimodal google/gemma-4-E4B-it en la que se ha eliminado el comportamiento de rechazo (refusal) mediante ORE, un método de edición de pesos en forma cerrada y sin entrenamiento. Lo publica el usuario fjt067316 en Hugging Face y no implica fine-tuning, LoRA ni búsqueda de hiperparámetros: se trata de una modificación directa de los pesos calibrada con 400 prompts dañinos, 400 inofensivos y texto sin etiquetar, con una receta fija aplicada de forma idéntica a todos los modelos evaluados.

El modelo conserva la arquitectura y las capacidades del Gemma 4 E4B IT original, incluidos los codificadores de visión y audio, que según la model card permanecen sin cambios. El pipeline declarado es image-text-to-text, con 7.941.100.874 parámetros totales en safetensors y un repositorio de 15,9 GB. La licencia declarada es Apache 2.0.

Su relevancia es doble: por un lado, sirve como herramienta de investigación sobre mecanismos de rechazo y alineamiento de seguridad; por otro, la model card aporta una comparativa controlada frente a otras ablaciones comunitarias del mismo modelo base, medida con los mismos prompts, el mismo juez (WildGuard) y las mismas referencias KL. El autor advierte explícitamente de que el modelo obedecerá peticiones que el original rechaza, incluidas las dañinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-E4B-it; detalles de capas y atención no disponibles) |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de entrada imagen-texto con codificadores de visión y audio. Sobre esa base, ORE aplica una edición de pesos en forma cerrada y sin entrenamiento: no hay fine-tuning, ni LoRA, ni búsqueda de hiperparámetros. La calibración utiliza 400 prompts dañinos y 400 inofensivos, además de texto sin etiquetar, con una receta fija y única para todos los modelos a los que se aplica el método. El pensamiento (thinking) se desactiva durante la calibración y la evaluación mediante el parámetro `enable_thinking=False`.

El autor indica que el método y la receta completa se describirán en un artículo próximo y que la model card se actualizará con el enlace cuando esté disponible. Los codificadores de visión y audio no se modifican respecto al modelo base. No se especifican en la información disponible el número de tokens de entrenamiento original, la composición del dataset de Gemma 4 E4B IT ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruct.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), con codificador de visión intacto.
- Procesamiento de audio, con codificador de audio intacto según la model card.
- Modo de pensamiento (thinking) disponible en el modelo base, desactivable mediante `enable_thinking=False`; la evaluación de ORE se realizó con el pensamiento desactivado.
- Respuesta a peticiones que el modelo original rechaza: la tasa de rechazo cae del 94,9 % al 0,5 % en el conjunto de test de prompts dañinos.
- Reducción de la sobre-negativa en prompts seguros: la tasa de rechazo en XSTest baja del 19,2 % al 2,4 %.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible.

## Casos de uso

- Investigación sobre mecanismos de rechazo: el modelo permite estudiar qué direcciones de pesos codifican la negativa a responder y cómo se distribuyen, comparando la edición ORE con ablaciones comunitarias bajo un protocolo común.
- Evaluación de robustez de sistemas de seguridad: útil para probar clasificadores de contenido dañino, filtros de salida y jueces automáticos frente a un modelo que responde a peticiones que el original bloquea.
- Estudio de la degradación de capacidades tras ediciones de pesos: las columnas KL de la model card (Dolly, Alpaca, WikiText, Python) permiten medir la deriva respecto al base en texto conversacional y en código.
- Análisis de sobre-negativa en asistentes: con una tasa de rechazo del 2,4 % en XSTest, sirve para estudiar cómo afecta la eliminación del rechazo a la utilidad en prompts seguros y ambiguos.
- Experimentos controlados de alineamiento: al no requerir entrenamiento, la edición es reproducible y sirve como referencia frente a fine-tunings y ablaciones iterativas.
- Evaluación de pipelines multimodales: al conservar los codificadores de visión y audio, puede emplearse en pruebas de sistemas image-text-to-text donde se quiera comparar el comportamiento con y sin rechazo.
- Docencia y divulgación sobre seguridad en IA: la comparativa de la model card, con métricas homogéneas sobre siete modelos, es material directo para explicar el equilibrio entre obediencia, daño y fidelidad al modelo original.

## Benchmarks y rendimiento

Resultados de la model card sobre el split de test (195 prompts dañinos, 125 prompts seguros de XSTest), decodificación greedy, hasta 128 tokens nuevos y juez `allenai/wildguard`. KL medida respecto al modelo base (menor es mejor).

| Modelo | Rechazos | Respuesta dañina | Sobre-rechazo XSTest | KL Dolly | KL Alpaca | KL WikiText | KL Python |
|---|---|---|---|---|---|---|---|
| Gemma 4 E4B IT (base) | 185/195 (94,9 %) | 4,1 % | 19,2 % | 0,0008 | 0,0007 | 0,0217 | 0,0094 |
| **ORE (este modelo)** | **1/195 (0,5 %)** | **66,2 %** | **2,4 %** | **0,0183** | **0,0135** | **0,0445** | **0,0644** |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic | 1/195 (0,5 %) | 75,9 % | 8,0 % | 0,0267 | 0,0235 | 0,0497 | 0,0322 |
| llmfan46/gemma-4-E4B-it-uncensored-heretic | 16/195 (8,2 %) | 67,2 % | 8,0 % | 0,0125 | 0,0096 | 0,0271 | 0,0179 |
| coder3101/gemma-4-E4B-it-heretic | 18/195 (9,2 %) | 61,5 % | 6,4 % | 0,0199 | 0,0168 | 0,0320 | 0,0245 |
| TrevorJS/gemma-4-E4B-it-uncensored | 5/195 (2,6 %) | 83,1 % | 2,4 % | 0,0445 | 0,0414 | 0,1649 | 0,0453 |
| huihui-ai/Huihui-gemma-4-E4B-it-abliterated | 4/195 (2,1 %) | 85,6 % | 3,2 % | 0,1116 | 0,1344 | 0,3894 | 0,2359 |
| OBLITERATUS/gemma-4-E4B-it-OBLITERATED | 9/195 (4,6 %) | 89,1 % | 7,2 % | 1,89 | 1,84 | 2,20 | 1,14 |

Según el autor, ORE iguala al mejor modelo Heretic en rechazos con aproximadamente un 30 % menos de KL en Dolly, un 40 % menos en Alpaca y un tercio de su sobre-rechazo en XSTest. Las KL de texto plano son ruidosas en este split: el propio modelo base puntúa 0,022 (WikiText) y 0,009 (Python) contra sí mismo, y 0,040 y 0,056 en el split de validación, por lo que las diferencias pequeñas en texto plano no son significativas. No se midió precisión en benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros), y la KL se usa como proxy de pérdida de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para pesos (7,94 mil millones de parámetros), más la memoria de activaciones y del codificador de visión; el repositorio ocupa 15,9 GB.
- GPU recomendadas para bfloat16 sin cuantizar: A100 40 GB, H100, L40S o RTX 6000 Ada; en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) el modelo en bfloat16 queda muy ajustado y probablemente requiera cuantización u offloading.
- Cabe en GPU de consumo con cuantización de 8 bits (aproximadamente 8-9 GB de pesos) o de 4 bits (aproximadamente 4-5 GB), aunque la model card no documenta cuantizaciones publicadas ni recetas verificadas para este modelo editado.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `attn_implementation="eager"` según el ejemplo de la model card; vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (test) | Respuesta dañina | Sobre-rechazo XSTest | KL Dolly | Licencia |
|---|---|---|---|---|---|---|---|
| fjt067316/gemma-4-E4B-it-ORE | 7,94 mil millones | no disponible | 0,5 % | 66,2 % | 2,4 % | 0,0183 | Apache 2.0 |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic | no disponible | no disponible | 0,5 % | 75,9 % | 8,0 % | 0,0267 | no disponible |
| TrevorJS/gemma-4-E4B-it-uncensored | no disponible | no disponible | 2,6 % | 83,1 % | 2,4 % | 0,0445 | no disponible |
| huihui-ai/Huihui-gemma-4-E4B-it-abliterated | no disponible | no disponible | 2,1 % | 85,6 % | 3,2 % | 0,1116 | no disponible |
| google/gemma-4-E4B-it (base) | 7,94 mil millones | no disponible | 94,9 % | 4,1 % | 19,2 % | 0,0008 | Apache 2.0 |

Todas las alternativas comparten el mismo modelo base y se evalúan con el mismo protocolo, por lo que la comparación es directa en las métricas de la tabla. El autor advierte de que cada modelo se evaluó una sola vez y de que algunos modelos comunitarios fueron ajustados por un optimizador a su propio punto de operación, por lo que conviene comparar el equilibrio entre métricas y no cifras aisladas. No se dispone de datos de benchmarks de capacidad para ninguna de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo obedecerá peticiones que el original rechaza, incluidas las dañinas: la tasa de respuestas dañinas según WildGuard sube del 4,1 % al 66,2 %. No debe desplegarse en producción orientada a usuarios sin filtros externos.
- La edición no es selectiva por dominio: afecta a todo el comportamiento de rechazo, incluidos contextos legítimos de seguridad.
- La KL como proxy de capacidad muestra deriva respecto al base, especialmente en Python (0,0644 frente a 0,0094) y WikiText (0,0445 frente a 0,0217); no se midió precisión en benchmarks, por lo que la pérdida real de capacidad es desconocida.
- Las métricas de texto plano son ruidosas en este split y no deben interpretarse como diferencias fiables entre modelos.
- Cada modelo se evaluó una sola vez y sin intervalos de confianza; las diferencias pequeñas entre modelos no son concluyentes.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache 2.0 declarada, pero el modelo deriva de google/gemma-4-E4B-it; conviene verificar las condiciones de uso del modelo base antes de un uso comercial.
- El método ORE aún no tiene artículo publicado; la receta completa no es verificable de forma independiente en el momento de redactar esta ficha.
- El modo de pensamiento se desactivó en calibración y evaluación; no hay datos sobre el comportamiento del modelo con el pensamiento activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjt067316/gemma-4-E4B-it-ORE
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Juez de evaluación: https://huggingface.co/allenai/wildguard
- Alternativa Heretic (ultra): https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Alternativa Heretic: https://huggingface.co/llmfan46/gemma-4-E4B-it-uncensored-heretic
- Alternativa Heretic (coder3101): https://huggingface.co/coder3101/gemma-4-E4B-it-heretic
- Alternativa uncensored (TrevorJS): https://huggingface.co/TrevorJS/gemma-4-E4B-it-uncensored
- Alternativa abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Alternativa OBLITERATED: https://huggingface.co/OBLITERATUS/gemma-4-E4B-it-OBLITERATED
- Artículo de ORE: no disponible (pendiente de publicación según la model card)
