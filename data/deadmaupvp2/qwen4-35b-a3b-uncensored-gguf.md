# Deadmaupvp2/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización comunitaria del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Deadmaupvp2 a partir del trabajo de cuantización y edición de AtomicChat. El modelo base es un mixture-of-experts (MoE) multimodal con capacidad image-text-to-text, y esta versión aplica una edición de tipo abliteration destinada a eliminar los rechazos (refusals) del modelo original, distribuyéndose en formato GGUF para su uso con llama.cpp y con la aplicación Atomic Chat.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Qwen4 en su variante MoE de 35B totales con aproximadamente 3B de parámetros activos (según la nomenclatura A3B del nombre); por otro, ilustra el fenómeno de las ediciones "uncensored" que modifican el comportamiento de seguridad del modelo original. El repositorio ocupa 517,5 GB e incluye múltiples cuantizaciones GGUF (de IQ2_XS a Q8_0), safetensors en BF16, FP8 y NVFP4, además de un adaptador LoRA independiente.

Conviene señalar que el dato de parámetros totales reportado en los safetensors del repositorio (26.817.024) es inconsistente con el nombre del modelo (35B) y con el tamaño del repo, por lo que debe tratarse con cautela; se indica como "no disponible" o como dato dudoso en la tabla de especificaciones. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer; base Qwen/Qwen4-35B-A3B |
| Parámetros totales | 35B según nomenclatura del modelo; el campo safetensors reporta 26.817.024 (dato inconsistente, tratar con cautela) |
| Parámetros activos | ~3B (según sufijo A3B del nombre; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors: BF16, FP8, NVFP4; LoRA independiente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts multimodal con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. La nomenclatura A3B indica que, pese a tener 35B parámetros totales, solo se activan aproximadamente 3B por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

Esta versión concreta no reentrena el modelo, sino que aplica una edición de tipo abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) sobre los pesos BF16 originales, generando un adaptador LoRA y pesos fusionados. Según la model card, la edición se distribuye en dos builds: una versión 1.8 (LoRA y safetensors fusionados en BF16/FP8/NVFP4) y una build 1.5 "recompute" con proyección por capa. Las cuantizaciones GGUF se generan con imatrix y separan la tabla n-gram en un segundo shard (`per_layer_token_embd.weight`), lo que obliga a descargar todos los shards de una cuantización en la misma carpeta y abrir el shard 1 en llama.cpp.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imágenes: el modelo base está etiquetado como multimodal, por lo que se espera soporte de descripción y razonamiento sobre imágenes (no detallado en la información disponible).
- Comportamiento sin rechazos: la edición abliteration elimina las respuestas de negativa del modelo original; según la model card, la build 1.5 alcanza 0/50 rechazos en OR-Bench harmful y 0/50 en benign, y 1/128 rechazos en inglés a 512 tokens.
- Conversación multi-turno: soportada por la arquitectura base (no se detallan límites de contexto).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo base Qwen suele ser multilingüe, pero no se confirma aquí.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando el comportamiento del original (que según la model card rechazó 19 de 20 prompts dañinos) con la versión editada, en entornos controlados de laboratorio.
- Evaluación de robustez de filtros: útil para probar la eficacia de capas de moderación externas (guardrails) al enfrentarse a un modelo que no rechaza por sí mismo.
- Prototipado local de asistentes multimodales: con cuantizaciones IQ4_XS o Q4_K_M (a partir de 23 GB según la model card) se puede desplegar en estaciones de trabajo con GPU de consumo alta o en CPU con llama.cpp.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o formularios, siempre con validación humana.
- Generación creativa sin restricciones de estilo: escritura de ficción, guiones o contenido editorial donde el modelo original rechazaría temáticas sensibles; requiere revisión editorial y cumplimiento legal.
- Despliegue en pipelines de llama.cpp: integración en herramientas locales (Atomic Chat, llama.cpp) para experimentación con cuantizaciones de distinto bit-depth y comparación de calidad.
- Fine-tuning sobre el adaptador LoRA: el repositorio incluye un LoRA independiente que puede aplicarse sobre el BF16 original para experimentos de personalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de rechazo (OR-Bench: 0/50 harmful, 0/50 benign en la build 1.5; 1/128 rechazos en inglés a 512 tokens) y la observación de que el original rechazó 19 de 20 prompts dañinos frente a 0 de 20 en la versión editada. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: según la model card, las cuantizaciones van de 23 GB a 60 GB; IQ2_XS/IQ2_XXS serían las más ligeras (~23 GB), Q8_0 la más pesada (~60 GB). Los safetensors BF16 requerirían del orden de 70 GB o más para 35B parámetros.
- GPU recomendadas: para Q4_K_M o IQ4_XS, una RTX 4090 (24 GB) puede quedar justa y requerir offload parcial a CPU; una A100 40/80 GB o H100 permite cargar cuantizaciones altas completas. Para BF16 se recomienda A100 80 GB o H100.
- ¿Cabe en GPU de consumo? Las cuantizaciones IQ2/IQ3 podrían caber en GPUs de 24 GB con offload parcial; las de 4 bits en adelante probablemente requieran 32 GB o más, o split GPU/CPU.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Atomic Chat (aplicación del autor de la cuantización), y presumiblemente otros runners compatibles con GGUF; vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, se espera un throughput superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / ~3B activos (según nombre) | no disponible | Apache 2.0 | GGUF, safetensors | Edición abliteration, multimodal |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin editar, con rechazos |
| Otras ediciones uncensored de la familia Qwen | no disponible | no disponible | variable | GGUF | No se dispone de datos comparativos en la información |

No se dispone de información suficiente para comparar rendimiento (benchmarks) con alternativas; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La edición abliteration elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sensible sin filtros propios. Requiere guardrails externos en cualquier despliegue real.
- El dato de parámetros totales en safetensors (26.817.024) es inconsistente con el nombre (35B) y el tamaño del repo (517,5 GB); verificar antes de planificar hardware.
- El repositorio está fragmentado en múltiples shards y builds (1.5 recompute, 1.8); es fácil descargar una combinación incorrecta. La tabla n-gram va en un shard separado.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos Qwen suelen presentar alucinaciones en tareas de conocimiento factual, pero no hay datos específicos.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el uso de una versión sin filtros de seguridad puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la Ley de IA) según el caso de uso.
- Contexto máximo no disponible: no se puede garantizar el rendimiento en ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria de la calidad de las cuantizaciones.
- La model card incluye enlaces con parámetros UTM y promocionales de Atomic Chat y aimlapi; tratarlos como material comercial, no como documentación técnica neutral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Deadmaupvp2/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de la cuantización (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Resultados de test de rechazos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de terceros (aimlapi): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
