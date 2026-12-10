# JackSmyth2026/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión modificada y cuantizada del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). Esta variante, publicada por el usuario JackSmyth2026 y cuantizada por AtomicChat, aplica una técnica de "abliteration" (eliminación de los mecanismos de rechazo) sobre los pesos originales, con el objetivo de producir un modelo que no se niegue a responder ante prompts que el modelo base consideraría dañinos. Se distribuye principalmente en formato GGUF para su uso con llama.cpp y la aplicación Atomic Chat, con variantes de cuantización que van desde 23 GB hasta 60 GB.

El modelo base es un mixture-of-experts (MoE) multimodal con capacidad de procesamiento de imagen y texto, según indica la etiqueta de pipeline `image-text-to-text`. La nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, aunque el dato real registrado en safetensors del repositorio (26.817.024 parámetros) resulta inconsistente con esa cifra y debe tratarse con cautela. La ventana de contexto, los idiomas soportados y los detalles de entrenamiento no están disponibles en la información proporcionada.

La relevancia de esta ficha radica en que documenta un caso de modelo "uncensored" derivado de un modelo abierto de gran tamaño, con implicaciones importantes tanto técnicas (cuantización con imatrix, tablas n-gram por capas, LoRA de ablación) como éticas y legales (eliminación de salvaguardas, licencia Apache 2.0 heredada). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño total es de 517,5 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, según el modelo base Qwen4-35B-A3B; detalles de capas y atención no disponibles |
| Parámetros totales | 35B nominales (nomenclatura); 26.817.024 registrados en safetensors del repo (dato inconsistente, tratar con cautela) |
| Parámetros activos | Aproximadamente 3B por token (según nomenclatura "A3B"), no confirmado en la información |
| Longitud de contexto | No disponible |
| Tipos de cuantización | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; safetensors en BF16, NVFP4 y FP8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con capacidades multimodales (procesamiento conjunto de imagen y texto), según la etiqueta de pipeline `image-text-to-text`. La variante publicada no reentrena el modelo desde cero: parte de los pesos BF16 de Qwen/Qwen4-35B-A3B y aplica una edición de ablación a escala 1,8, distribuida como LoRA independiente para el modelo original y ya fusionada en los GGUFs. La cuantización emplea tablas imatrix y una tabla n-gram por capas (tensor `per_layer_token_embd.weight`) que se distribuye en un segundo shard separado del resto de pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

La innovación técnica destacable es el procedimiento de ablación ("uncensoring") que elimina los comportamientos de rechazo: según la model card, el modelo original rechazaba 19 de 20 prompts dañinos, mientras que la variante AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros. Se documenta además una build alternativa "recompute-20261205" con proyección por capas a escala 1,5 que alcanza 0/50 rechazos en OR-Bench dañinos y benignos, y 1/128 rechazos en inglés a 512 tokens. La calidad de la cuantización se mide con Top-1 y divergencia KL frente al BF16 de Qwen.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Modo de conversación multi-turno (etiqueta `atomic-chat`).
- Ejecución local mediante llama.cpp y la aplicación Atomic Chat.
- Ausencia de rechazos ante prompts dañinos (comportamiento "uncensored" documentado).
- Soporte de tool calling y function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking explícito: no disponible en la información.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo la ablación elimina los rechazos, comparando las tasas de rechazo del base (19/20) frente a la variante (0/20) en conjuntos como OR-Bench y XSTest.
- Evaluación de cuantizaciones: los distintos niveles (IQ2_XXS a Q8_0) permiten medir el impacto de la compresión en la calidad mediante Top-1 y KL frente al BF16, útil para decidir qué cuantización desplegar.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde el modelo base aplicaría filtros de contenido, con la advertencia de que el operador asume la responsabilidad del uso.
- Despliegue local en estaciones de trabajo: los GGUFs de 23-24 GB (IQ2) caben en GPUs de consumo con 24 GB de VRAM, permitiendo inferencia offline sin dependencia de API.
- Procesamiento de documentos con imágenes: al ser multimodal, puede emplearse para tareas de descripción o extracción de información de capturas y figuras, siempre que se validen las salidas.
- Pruebas de robustez y red-teaming: útil como modelo "atacante" o generador de prompts adversarios en pipelines de evaluación de otros sistemas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización y de rechazo, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles:

| Build | Tamaño (GB) | Top-1 vs. BF16 | KL media vs. BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793 % | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | no disponible | no disponible | no disponible | no disponible | no disponible |
| AD-IQ4_XS | no disponible | no disponible | no disponible | 0/20 | 0/20 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los GGUFs IQ2 rondan 23-24 GB y requieren al menos 24 GB de VRAM para caber íntegramente en GPU; las builds Q4_K_M, Q5_K_M, Q6_K y Q8_0 escalan hasta ~60 GB según la model card, por lo que necesitan múltiples GPUs o offloading a RAM.
- GPU recomendadas: RTX 4090 (24 GB) para IQ2/IQ3; A100 40/80 GB o H100 para cuantizaciones altas y BF16.
- GPU de consumo: sí, las variantes IQ2 caben en una RTX 4090 o RTX 3090; las de mayor bit requieren varios dispositivos o memoria del sistema.
- Despliegue: llama.cpp (soporte nativo de GGUF y de la tabla n-gram por capas), Atomic Chat como aplicación recomendada; vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B nominales (MoE, ~3B activos) | no disponible | Apache 2.0 | GGUF, BF16, NVFP4, FP8 | Abliterado, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (MoE) | no disponible | Apache 2.0 | safetensors | Multimodal, con rechazos (19/20) |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables en la información |

No se dispone de información suficiente para comparar rendimiento de capacidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: el modelo responde a prompts dañinos (0/20 rechazos), lo que lo hace inadecuado para aplicaciones de cara al público sin capas de moderación externas.
- Riesgo de alucinación: no evaluado en la información disponible; la ablación puede afectar a la calibración del modelo.
- Sesgos: no documentados en la información proporcionada; heredados potencialmente del modelo base.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana máxima.
- Licencia: Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal y ética del contenido generado; conviene revisar las políticas del proveedor base.
- Inconsistencia de datos: el número de parámetros en safetensors (26,8 M) no concuerda con la nomenclatura 35B, lo que sugiere un posible error de metadatos o un tensor parcial; verificar antes de confiar en las cifras.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; la build está recién creada (diciembre de 2026).
- Cuota de almacenamiento: la organización eliminó archivos de pesos e intermedios previos; algunas builds de mayor bit están pendientes.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/JackSmyth2026/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Resultados de test públicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- API vía AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
