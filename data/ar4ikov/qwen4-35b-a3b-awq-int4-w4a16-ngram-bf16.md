# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16 es una cuantización de solo pesos en INT4 (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario Ar4ikov y publicada bajo licencia Apache 2.0. El modelo base, de arquitectura MoE con capacidades de vision y lenguaje (pipeline image-text-to-text), conserva intactas todas las capacidades del original: plantilla de chat, torre de vision, cabecera MTP y licencia. La cuantización se aplica exclusivamente a los expertos enrutados mediante AWQ asimétrico con grupo 128, mientras que el resto de componentes (atención lineal Gated DeltaNet, atención completa, expertos compartidos, router, embeddings y torre de vision) permanece en BF16.

La particularidad de este release es la tabla de búsqueda PLE n-gram de aproximadamente 20.000 millones de parámetros, que en esta variante se guarda en BF16 (41 GB) y que vLLM mantiene en RAM del host en lugar de VRAM. Por ello el checkpoint ocupa 66 GB en disco, aunque la parte residente en GPU ronda los 25 GB. El modelo base declara 56.823.261.843 parámetros totales según safetensors, y esta ficha se centra en la variante BF16 de la tabla n-gram, que cualquier loader puede leer sin necesidad de soporte para FP8.

Es relevante ahora porque demuestra una receta de cuantización reproducible (incluye `recipe.yaml`) para un MoE multimodal con atención híbrida, orientada a despliegue en vLLM con requisitos de VRAM moderados para su escala. El modelo está etiquetado para inglés, ruso y chino, y cuenta con 52 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida: Gated DeltaNet (linear attention) + atención completa con indexador QSA; hyper-connections; torre de vision; cabecera MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimétrico con zero-points, group_size=128, activaciones BF16 (W4A16); tabla PLE n-gram en BF16; resto en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors pack-quantized (`*.weight_packed` int32); compatible con vLLM; requiere transformers (la librería) para carga genérica |
| Tamano en disco | 66,0 GB (frente a 113,7 GB del base en BF16) |
| Parte residente en GPU | ~25,0 GB (expertos INT4 + atención/DeltaNet/expertos compartidos/vision/MTP/embeddings en BF16) |
| Tabla PLE n-gram | 41,0 GB en BF16, mantenida en RAM del host por vLLM (~41 GB) |
| Herramientas de cuantizacion | llm-compressor 0.15.1.dev, transformers 5.26.0, compressed-tensors 0.20.2a |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal que combina capas de atención lineal Gated DeltaNet con capas de atención completa provistas de un indexador QSA, además de hyper-connections que mezclan cuatro flujos residuales con pesos sigmoideos dependientes de los datos. Incluye una torre de vision de 27 bloques más un merger, una cabecera MTP de una capa utilizable para decodificación especulativa, y una tabla de embedding PLE n-gram de aproximadamente 20.000 millones de parámetros organizada en 128 shards de 160M × 128.

La cuantización de Ar4ikov aplica AWQ (`AWQModifier` con `duo_scaling=True` y `n_grid=20`) seguido de `QuantizationModifier` con esquema W4A16_ASYM. Dado que las hyper-connections impiden plegar escalas en una arista directa `norm → experts`, AWQ se aplica a la arista lineal interna de cada experto enrutado (`up_proj → down_proj`), con 10.240 mapeos. Los expertos se calibran únicamente con los tokens que realmente les llegan (`moe_calibrate_all_experts=False`); los que no reciben tokens de calibración recurren a RTN simple. La calibración usa 256 muestras de HuggingFaceH4/ultrachat_200k (train_sft, semilla 42), renderizadas con la plantilla de chat del modelo, con un máximo de 1024 tokens por muestra (227.782 tokens en total). El proceso se ejecutó en 2× RTX 3090 con 125 GB de RAM, con onloading capa a capa y offload a disco, sirviendo la tabla n-gram mediante mmap sin cargarla en RAM ni VRAM. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: al conservar la torre de vision en BF16, mantiene las capacidades image-text-to-text del modelo base.
- Procesamiento de imágenes: pipeline image-text-to-text con encoder de vision de 27 bloques más merger.
- Soporte multilingüe en inglés, ruso y chino.
- Decodificación especulativa mediante la cabecera MTP de una capa, copiada sin cambios y utilizable para acelerar la inferencia.
- Atención híbrida que combina atención lineal Gated DeltaNet con atención completa, lo que afecta al coste computacional en contextos largos.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en vLLM: el checkpoint está en formato compressed-tensors pack-quantized, soportado nativamente por vLLM, lo que permite servir el modelo con pesos INT4 empaquetados y reducir el uso de VRAM frente a BF16.
- Inferencia en GPUs de consumo con RAM abundante: la parte residente en GPU (~25 GB) puede caber en configuraciones de 24 GB con ajustes, mientras la tabla PLE n-gram (~41 GB en BF16) se mantiene en RAM del host; útil en estaciones de trabajo con 2× RTX 3090 o similares, como la propia máquina de cuantización.
- Procesamiento de documentos con imagen y texto: al conservar el encoder de vision, puede emplearse en tareas de extracción o descripción de contenido visual combinado con texto en inglés, ruso o chino.
- Generación acelerada con decodificación especulativa: la cabecera MTP incluida permite configurar speculative decoding en vLLM para mejorar el throughput en producción.
- Evaluación de recetas de cuantización: el `recipe.yaml` incluido permite reproducir la cuantización y comparar variantes (FP8 vs BF16, simétricas vs asimétricas) para elegir el equilibrio entre calidad y memoria.
- Investigación sobre MoE con atención híbrida: la preservación en BF16 de DeltaNet, atención completa, router y expertos compartidos facilita estudiar el comportamiento del enrutamiento y la atención sin el ruido de una cuantización agresiva en esas capas.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base se hereda, lo que permite uso comercial sin restricciones adicionales conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base (Qwen/Qwen4-35B-A3B) para benchmarks, uso previsto y limitaciones, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia: ~25 GB para la parte residente en GPU (expertos INT4 + atención/DeltaNet/expertos compartidos/vision/MTP/embeddings en BF16).
- RAM del host: ~41 GB para la tabla PLE n-gram en esta variante BF16 (frente a ~20,5 GB en las variantes FP8).
- GPU recomendadas: no disponibles de forma explícita; la cuantización se realizó en 2× RTX 3090 (24 GB) con 125 GB de RAM, configuración que sirve como referencia práctica.
- ¿Cabe en GPU de consumo? La parte en VRAM (~25 GB) está en el límite de una RTX 3090/4090 de 24 GB, por lo que requiere ajustes o reparto entre dispositivos; la tabla n-gram va a RAM del host.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors pack-quantized; se recomienda la build de la receta oficial de Qwen4, `vllm/vllm-openai:qwen4`). Para transformers (la librería) se debe usar esta variante BF16, ya que la variante FP8 requiere que el runtime aplique la escala FP8 a la tabla PLE, algo que transformers no hace.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16 (esta ficha) | 56,8B (safetensors) | no disponible | INT4 W4A16 + PLE BF16; 66 GB en disco | Apache 2.0 | Hugging Face, 52 descargas |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8 | mismo base | no disponible | INT4 W4A16 + PLE FP8; 45,5 GB en disco; ~20,5 GB de RAM para la tabla | Apache 2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (main, PLE FP8) | mismo base | no disponible | INT4 W4A16 + PLE FP8; 45,5 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,8B (safetensors) | no disponible | BF16; 113,7 GB en disco | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | FP8 e4m3, escala por tensor | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La calidad de los expertos enrutados depende de la calibración AWQ con solo 256 muestras de ultrachat_200k; los expertos sin tokens de calibración usan RTN, lo que puede degradar su precisión de forma desigual.
- Esta variante BF16 de la tabla PLE ocupa 41 GB de RAM del host, el doble que las variantes FP8 (~20,5 GB), lo que puede ser prohibitivo en servidores con poca memoria.
- La variante FP8 de la tabla PLE requiere que el runtime respete `text_config.ple_embedding_dtype`; transformadores genéricos como transformers no aplican la escala FP8 y leerían mal la tabla, por lo que en esos entornos debe usarse esta variante BF16.
- El formato pack-quantized de compressed-tensors está pensado para vLLM; otros runtimes pueden no soportarlo.
- Solo se declaran los idiomas en, ru y zh; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se remite a la model card del modelo base.
- Longitud de contexto no documentada en esta ficha, lo que impide garantizar casos de uso con contextos largos.
- Licencia Apache 2.0 heredada del base, sin restricciones comerciales adicionales conocidas, pero conviene verificar los términos del modelo base y de los datos de calibración.
- El número de descargas (52) y la ausencia de likes indican una adopción muy limitada; no hay evidencia de validación independiente de la calidad de esta cuantización.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Variante principal (PLE FP8): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Rama bf16-ple del repo principal: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Variante ngram-FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Variante simétrica ngram-FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Variante simétrica ngram-BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
