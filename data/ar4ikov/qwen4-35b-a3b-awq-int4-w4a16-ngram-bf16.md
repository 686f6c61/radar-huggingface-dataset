# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16 es una cuantizacion de solo pesos (W4A16) en INT4 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. Emplea el esquema AWQ asimetrico con grupo de 128 y se distribuye en formato compressed-tensors pack-quantized, soportado de forma nativa por vLLM. El checkpoint resultante ocupa 66,0 GB en disco frente a los 113,7 GB del modelo base en BF16, y la parte residente en GPU ronda los 25,0 GB.

El modelo base es un transformer MoE con atencion hibrida (Gated DeltaNet de atencion lineal combinada con atencion completa y un indexador QSA), disenado para tareas de imagen-texto a texto. Incluye una tabla de lookup PLE (n-gram) de aproximadamente 20.000 millones de parametros que vLLM mantiene en RAM de host, no en VRAM. Esta variante concreta conserva esa tabla en BF16, lo que la hace legible por cualquier loader, incluido transformers estandar, a costa de un mayor consumo de RAM de host (~41 GB).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 35B con expertos activos de 3B en hardware de consumo o en nodos con GPU de 24 GB, manteniendo en BF16 las capas criticas para la calidad (atencion, expertos compartidos, router, vision tower y cabeza MTP para decodificacion especulativa). La licencia Apache 2.0 del modelo base se hereda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet lineal + atencion completa + indexador QSA), vision encoder de 27 bloques + merger, cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico con zero-points, group_size=128, activaciones BF16 (W4A16); tabla PLE en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors pack-quantized (tensores `*.weight_packed` int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas de expertos enrutados (256 expertos por capa, proyecciones gate/up/down), un experto compartido y un router. La atencion combina capas Gated DeltaNet (atencion lineal) con capas de atencion completa y un indexador QSA. Incorpora hyper-connections que mezclan cuatro flujos residuales con pesos sigmoideos dependientes de los datos. Dispone de un vision encoder de 27 bloques mas un merger, y de una cabeza MTP de una capa utilizable para decodificacion especulativa. La tabla PLE n-gram (128 shards de 160M x 128, ~20B parametros) actua como embedding de lookup.

Esta publicacion no entrena el modelo: solo lo cuantiza. El proceso usa llm-compressor (0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, con esquema W4A16_ASYM. Se aplica AWQ (duo_scaling=True, n_grid=20) sobre la arista lineal interna de cada experto enrutado (`experts.{i}.up_proj → experts.{i}.down_proj`, 10.240 mapeos), ya que las hyper-connections impiden plegar escalas en una arista `norm → experts` convencional. Los expertos se calibran con los tokens realmente enrutados a cada uno (moe_calibrate_all_experts=False); los que no reciben tokens caen a RTN simple. La calibracion usa 256 muestras de HuggingFaceH4/ultrachat_200k (train_sft, semilla 42), con plantilla de chat y maximo 1024 tokens por muestra (227.782 tokens en total). Solo se cuantizan `model.language_model.layers.*.mlp.experts.*.{gate,up,down}_proj`; el resto permanece en BF16. El proceso se ejecuto en 2x RTX 3090 (24 GB) con 125 GB de RAM, con onloading por capas y offload a disco, sirviendo la tabla n-gram mediante mmap.

## Capacidades

- Generacion de texto e imagen-texto a texto (pipeline image-text-to-text).
- Razonamiento y comprension multimodal gracias al vision encoder de 27 bloques + merger.
- Procesamiento multilingue en ingles, ruso y chino.
- Capacidad de decodificacion especulativa mediante la cabeza MTP conservada en BF16.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (se heredaria del modelo base; consultar su model card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de 35B en un nodo con dos GPU de 24 GB: la parte residente en GPU (~25 GB) permite repartir el modelo entre dos RTX 3090 o 4090, con la tabla PLE en RAM de host, habilitando inferencia de imagen-texto en hardware de gama alta de consumo.
- Servicio de chat multimodal en vLLM: el formato compressed-tensors pack-quantized es nativo de vLLM, de modo que se puede levantar un endpoint compatible con la API de OpenAI y servir conversaciones con imagenes y texto.
- Procesamiento documental con OCR semantico: el vision encoder permite extraer y razonar sobre contenido de imagenes de documentos, facturas o capturas, combinando comprension visual y generacion de texto en un solo modelo.
- Asistencia multilingue en ingles, ruso y chino: util para productos con base de usuarios en esos idiomas, sin necesidad de modelos separados por lengua.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP en BF16 permite configurar speculative decoding en vLLM para reducir la latencia por token en cargas interactivas.
- Prototipado e investigacion en entornos con RAM de host abundante: la variante BF16 de la tabla PLE es legible por cualquier loader (incluido transformers estandar), lo que facilita experimentacion sin depender del camino FP8 de vLLM.
- Fine-tuning ligero o evaluacion de calidad: al mantener en BF16 atencion, expertos compartidos, router, normas y embeddings, sirve como base para evaluar el impacto de la cuantizacion INT4 en los expertos enrutados frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base (Qwen/Qwen4-35B-A3B) para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: ~25,0 GB para la parte residente en GPU (expertos INT4 + atencion/DeltaNet/expertos compartidos/vision/MTP/embeddings en BF16).
- RAM de host: ~41 GB para la tabla PLE en BF16 (frente a ~20,5 GB en la variante FP8).
- GPU recomendadas: 2x RTX 3090 (24 GB) o 2x RTX 4090 (24 GB) para repartir los ~25 GB; A100/H100 para mayor margen y throughput. La cuantizacion se genero en 2x RTX 3090 con 125 GB de RAM.
- Cabe en consumer GPU: si, en configuracion multi-GPU de 24 GB (por ejemplo, dos RTX 3090/4090), siempre que se disponga de RAM de host suficiente para la tabla PLE.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` o vLLM main; la release 0.34 no mapea aun la arquitectura `Qwen4MoeForConditionalGeneration`). transformers estandar puede cargar esta variante BF16 de la tabla PLE, pero no aplica la escala FP8 a esa tabla (por eso se recomienda la variante BF16 en ese caso).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de pesos | Tamano en disco | Licencia |
|---|---|---|---|---|---|
| Este modelo (ngram-BF16) | 56,8B totales / 3B activos | no disponible | INT4 W4A16 + PLE BF16 | 66,0 GB | Apache 2.0 |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (main, PLE FP8) | 56,8B totales / 3B activos | no disponible | INT4 W4A16 + PLE FP8 | 45,5 GB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales / 3B activos | no disponible | BF16 | 113,7 GB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos | no disponible | FP8 e4m3 | no disponible | Apache 2.0 |

Las variantes comparten los expertos enrutados cuantizados de forma identica; solo difieren en la precision de la tabla PLE y, por tanto, en el tamano en disco y la RAM de host necesaria.

## Limitaciones y advertencias

- La cuantizacion INT4 de los expertos enrutados puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Los expertos que no reciben tokens de calibracion caen a RTN simple, lo que puede introducir mayor error en expertos poco utilizados.
- La variante BF16 de la tabla PLE requiere ~41 GB de RAM de host; en entornos con RAM limitada conviene la variante FP8 (~20,5 GB), que exige un runtime que respete `text_config.ple_embedding_dtype = "float8_e4m3fn"`.
- transformers estandar no aplica la escala FP8 a la tabla PLE; usar la variante BF16 en ese caso.
- La release 0.34 de vLLM no mapea la arquitectura `Qwen4MoeForConditionalGeneration`; es necesario vLLM main o la imagen `vllm/vllm-openai:qwen4`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan del modelo base (consultar su model card).
- Idiomas soportados limitados a en, ru y zh; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0, que permite uso comercial; verificar igualmente las condiciones del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Variante principal (PLE FP8): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante ngram-FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
