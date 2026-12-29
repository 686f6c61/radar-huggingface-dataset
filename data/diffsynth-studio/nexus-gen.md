# DiffSynth-Studio/Nexus-Gen

## Resumen
Nexus-Gen es un modelo unificado desarrollado por DiffSynth-Studio (ModelScope) que combina las capacidades de razonamiento de un LLM con la síntesis de imágenes de un modelo de difusión en un único sistema. Resuelve la tarea de unificar comprensión de imágenes, generación y edición dentro de un mismo modelo, en lugar de encadenar modelos separados.

La arquitectura se basa en un backbone Qwen2.5-VL de aproximadamente 8.305 millones de parámetros totales (metadatos del Hub), emparejado con un decodificador de visión de tipo difusión. El entrenamiento emplea un proceso de alineamiento en dos fases y una estrategia de autorregresión "prefijada" (prefilled autoregression) para mitigar la acumulación de errores en el espacio de embeddings continuos.

Es relevante porque demuestra un enfoque alternativo a los modelos generativos tokenizados: el LLM predice embeddings de imagen y un decodificador de difusión los reconstruye en alta fidelidad. La versión actualizada en mayo de 2025, ajustada con el dataset BLIP-3o-60k, reporta una puntuación GenEval de 0.79. Existe una versión posterior, Nexus-GenV2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LLM autorregresivo (qwen2_5_vl) + decodificador de visión de difusión |
| Parametros totales | 8.305.011.712 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Entrenado principalmente con corpus en inglés; no soporta instrucciones en otros idiomas (según la model card) |
| Licencia | other |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento
Nexus-Gen acopla un LLM multimodal Qwen2.5-VL con un decodificador de visión de difusión. El alineamiento entre ambos espacios de embeddings se realiza en dos fases: (1) el LLM autorregresivo aprende a predecir embeddings de imagen condicionados a entradas multimodales, y (2) el decodificador de visión se entrena para reconstruir imágenes de alta fidelidad a partir de esos embeddings.

Durante el entrenamiento del LLM se identificó una discrepancia crítica entre las fases de entrenamiento e inferencia del paradigma autorregresivo: la acumulación de errores en el espacio de embeddings continuos degrada gravemente la calidad de generación. Para evitarlo, se introduce la estrategia de autorregresión prefijada (prefilled autoregression), que prefija la secuencia de entrada con tokens especiales con embedding posicional en lugar de embeddings continuos. El entrenamiento se apoya en ms-swift y DiffSynth-Studio. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades
- Comprensión de imágenes (image understanding).
- Generación de imágenes a partir de prompts de texto.
- Edición de imágenes.
- Razonamiento lingüístico acoplado al pipeline de generación (el LLM actúa como motor de razonamiento previo a la síntesis).
- "Self-polish" de prompts: refinamiento del prompt antes de generar la imagen.
- Seguimiento de instrucciones en inglés (no soportado en otros idiomas según la model card).
- No disponible información sobre tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso
- Generación de imágenes con prompts detallados: el modelo produce imágenes a partir de descripciones textuales ricas, aprovechando el razonamiento del LLM para interpretar el prompt.
- Refinamiento automático de prompts: mediante el flujo "self-polish", el modelo mejora el prompt del usuario antes de sintetizar la imagen, útil en herramientas de diseño asistido.
- Edición de imágenes: modificación de imágenes existentes guiada por instrucciones, adecuada para flujos de retoque o variación controlada.
- Comprensión visual en pipelines de análisis: el backbone Qwen2.5-VL permite describir y analizar imágenes dentro del mismo modelo empleado para generarlas.
- Prototipado de aplicaciones creativas: un único checkpoint cubre generación y edición, simplificando despliegues de demos interactivas.
- Investigación en modelos unificados: base para experimentos de alineamiento entre LLM y difusión y para ajuste fino con ms-swift.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GenEval | 0.79 | Reportado tras el ajuste fino con BLIP-3o-60k (mayo de 2025) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 40.6 GB, lo que sugiere pesos en precisión alta y requiere gestión de memoria cuidadosa.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabeza en GPU de consumo: no disponible; con 8.305 millones de parámetros y un decodificador de difusión adicional, el requisito exacto depende de la cuantización, dato no disponible.
- Opciones de despliegue: scripts propios de DiffSynth-Studio (`image_understanding.py`, `image_generation.py`, `image_editing.py`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes en la información proporcionada para construir una comparativa rigurosa con alternativas de la misma categoría (modelos unificados de comprensión y generación de imágenes). No disponible.

## Limitaciones y advertencias
- Entrenado principalmente con corpus en inglés: el seguimiento de instrucciones en idiomas distintos del inglés no está soportado.
- Entrenado con datos limitados de texto-a-imagen: puede no ser robusto ante prompts cortos.
- Licencia "other": es necesario revisar los términos específicos antes de un uso comercial.
- Existe una versión posterior (Nexus-GenV2) que podría ser la opción recomendada frente a este checkpoint.
- Riesgo de alucinación en la comprensión visual y en el seguimiento de prompts no cuantificado en la información disponible.
- Longitud de contexto y estrategia de cuantización no documentadas en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/DiffSynth-Studio/Nexus-Gen
- Repositorio GitHub: https://github.com/modelscope/Nexus-Gen.git
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio.git
- ms-swift: https://github.com/modelscope/ms-swift.git
- Demo online (ModelScope): https://www.modelscope.cn/studios/DiffSynth-Studio/Nexus-Gen
- Checkpoints en ModelScope: https://www.modelscope.cn/models/DiffSynth-Studio/Nexus-Gen
- Dataset BLIP-3o-60k: https://www.modelscope.cn/datasets/BLIP3o/BLIP3o-60k
- Paper (arXiv 2504.21356): https://arxiv.org/abs/2504.21356v2
- Versión posterior: https://huggingface.co/DiffSynth-Studio/Nexus-GenV2
