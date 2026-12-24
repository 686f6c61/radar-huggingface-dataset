# LiamCarter/Qwen2.5-7B-BlockPruner-50pct-aligned-20261224

## Resumen

Qwen2.5-7B-BlockPruner-50pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen2.5-7B al que se ha aplicado una poda estructurada mediante la metodología BlockPruner, con un objetivo del 50 % de reducción de parámetros. Lo publica el usuario LiamCarter en Hugging Face con licencia Apache 2.0 y se creó el 24 de diciembre de 2026. El objetivo es ofrecer una variante más ligera del modelo base para escenarios con restricciones de memoria y cómputo.

La poda elimina 34 ramas de atención (mha) o de MLP completas, junto con sus layernorms asociadas, pasando de 7.615.616.512 parámetros originales a 3.653.634.048 parámetros restantes, lo que supone una reducción medida del 52,02 %. El checkpoint se guarda en formato BF16 safetensors y requiere un cargador específico que respete la lista de bloques eliminada en `blockpruner_config.json`.

Su relevancia radica en que introduce una variante concreta de poda estructural (no de cuantización) sobre un modelo muy extendido, útil para investigadores que quieran evaluar el impacto de eliminar bloques enteros en el rendimiento. El modelo no tiene descargas ni valoraciones en el momento de redactar esta ficha, por lo que no existe validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen2.5-7B), con poda estructurada a nivel de bloque (eliminación de ramas de atención o MLP) |
| Parametros totales | 3.653.634.048 (52,02 % de reducción sobre 7.615.616.512 originales) |
| Parametros activos | No MoE; no aplica |
| Longitud de contexto | No disponible (heredada de Qwen2.5-7B, pero no se documenta en el checkpoint) |
| Tipos de cuantizacion | No disponible (el checkpoint se almacena en BF16 safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-7B (transformer denso con bloques de atención y MLP, más embeddings y proyección de salida). Sobre esa arquitectura se aplica BlockPruner, una poda estructurada que elimina 34 ramas de forma selectiva: cada entrada `mha` elimina `self_attn` y `input_layernorm` dejando pasar el residual sin modificar; cada entrada `mlp` elimina `mlp` y `post_attention_layernorm` pasando ese residual sin modificar. Cuando ambas entradas coinciden en una capa, la capa se omite en la poda. Los pesos de origen no se alteran y el estado de poda se guarda en `blockpruner_config.json`, con índices de capa empezando en cero.

No se documenta ningún tipo de entrenamiento adicional ni ajuste con RLHF/DPO: se trata de un checkpoint podado a partir de los pesos preentrenados de Qwen2.5-7B. Tampoco se publican tokens de entrenamiento, composición del dataset ni detalles del proceso de selección de bloques más allá de la metodología BlockPruner. Es importante señalar que la reducción se mide sobre el total de parámetros del modelo base, incluyendo embeddings de tokens y proyección de salida, y que el autor recomienda desactivar la caché KV durante la evaluación.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen2.5-7B (no se documentan evaluaciones específicas tras la poda).
- Generación de código y matemáticas (capacidades típicas de Qwen2.5, no verificadas específicamente en este checkpoint).
- Soporte de tool calling / function calling: no confirmado tras la poda; no se documenta en la model card.
- Razonamiento multi-paso y comportamiento de agente: no documentado para este checkpoint.
- Capacidades multilingües: no disponibles en la documentación del repositorio.
- Capacidad especial: eliminación de ramas de atención o MLP mediante lista `del_block_list` (relevante para inspección y reproducibilidad, no para inferencia estándar).

## Casos de uso

- Investigación en poda estructurada: replicar o extender la línea BlockPruner comparando el checkpoint podado con Qwen2.5-7B original sobre conjuntos de evaluación fijados, estudiando qué capas y ramas son más prescindibles.
- Evaluación de degradación tras poda agresiva (50 %): medir caída de calidad en benchmarks de razonamiento, código y tareas multilingües para establecer umbrales de tolerancia.
- Prototipado en entornos con GPU de gama media: al reducir a 3,65 mil millones de parámetros, el checkpoint puede desplegarse en GPUs consumidoras con menos VRAM que el modelo base, siempre que se use un cargador que respete la lista de bloqueo.
- Experimentos de destilación o recuperación: usar el checkpoint podado como punto de partida para ajuste fino (fine-tuning) que recupere parte de la calidad perdida en dominios concretos.
- Análisis de arquitectura y ablaciones: comparar el efecto de eliminar ramas MLP frente a atención, o el impacto de la posición de las capas podadas, aprovechando la información de `del_block_list`.
- Despliegue experimental en pipelines de anonimización o clasificación simple: tareas menos sensibles a alucinación donde el ahorro de memoria sea más crítico que la fidelidad máxima del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: en BF16, aproximadamente 7,3 GB solo para pesos (el tamaño del repositorio es de 7,3 GB), más KV cache y activaciones; se recomienda una GPU con 16 GB o más para uso cómodo, aunque la cantidad exacta depende de la longitud de contexto elegida.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para evaluaciones reproducibles o inferencia de alto throughput; L40S, RTX 4090, A6000 como alternativas.
- Cabe en GPU consumidora: previsiblemente en RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080 (16 GB) en BF16 o cuantización posterior; no hay datos confirmados.
- Opciones de despliegue: el checkpoint NO es compatible con un cargador denso estándar de Transformers sin un preprocesado que aplique `del_block_list`; es necesario un cargador consciente de BlockPruner que omita las ramas eliminadas y pase el residual sin modificar. Una vez aplicada esa lógica, podría integrarse con el stack de transformers/vLLM/TGI, pero no se documenta. llama.cpp y Ollama no ofrecen soporte nativo para esta poda sin una conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B (original) | 7,6 B | 32 K (Qwen2.5) | Apache 2.0 | Ampliamente validado | Referencia de calidad; este checkpoint pierde ~52 % de parámetros |
| LiamCarter/Qwen2.5-7B-BlockPruner-50pct-aligned | 3,65 B | No disponible | Apache 2.0 | Sin descargas ni valoraciones | Poda estructurada específica; requiere cargador custom |
| Variantes de 3-4 B tipo Llama-3.2-3B o Phi-3.5-mini | 3-4 B | 128 K (Llama-3.2) / 128 K (Phi-3.5) | Licencias específicas | Validadas | No son productos de poda directa, sino modelos entrenados a ese tamaño |

La comparativa directa no está disponible con datos de rendimiento: al no haber benchmarks ni evaluaciones publicadas para el checkpoint podado, no es posible verificar si su calidad se acerca a la de un modelo entrenado desde cero de tamaño similar.

## Limitaciones y advertencias

- Riesgo de alucinación elevado: al tratarse de una poda del 50 %, es probable que la fidelidad factual y la coherencia se degraden respecto al Qwen2.5-7B original, aunque no hay mediciones publicadas que lo cuantifiquen.
- Carga incorrecta con herramientas estándar: si se usa un cargador denso de Transformers, las ramas eliminadas pueden inicializarse con pesos aleatorios, lo que produce un modelo distinto al publicado. Es imprescindible aplicar `del_block_list` de `blockpruner_config.json`.
- Caché KV: el autor recomienda desactivarla durante la evaluación; su uso en producción no está documentado.
- Soporte de idiomas: sin información en el repositorio; los idiomas heredados de Qwen2.5 no deben asumirse garantizados tras la poda.
- Capacidades de agente, tool calling y razonamiento multi-paso: no verificadas tras la poda; no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantía de calidad ni de consistencia funcional tras la poda.
- El repositorio no tiene descargas ni valoraciones, ni existe evaluación externa publicada; el uso en producción debería ir precedido de una validación interna.
- Metadatos incompletos: no se indica la longitud de contexto efectiva tras la poda ni la compatibilidad con cuantizaciones posteriores (GGUF, AWQ, GPTQ).
- Se recomienda usar el tokenizer incluido en el repositorio para evitar discrepancias con la versión upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-BlockPruner-50pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen2.5-7B/tree/d149729398750b98c0af14eb82c78cfe92750796
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado enlaces adicionales a papers, blogs, demos o repositorios del método BlockPruner en la información proporcionada.
