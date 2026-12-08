# inferRouter/Qwen4-35B-A3B-AWQ-CS-v1

## Resumen

Qwen4-35B-A3B-AWQ-CS-v1 es una cuantización INT4 de solo pesos (W4A16) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario inferRouter (con receta heredada de Ar4ikov). El modelo base es un transformer MoE multimodal con torre de visión, atención lineal Gated DeltaNet combinada con atención completa y una tabla de embeddings n-gram PLE de aproximadamente 20.000 millones de parámetros. Esta versión reduce el checkpoint de 113,7 GB en BF16 a 45,5 GB mediante cuantización AWQ asimétrica en formato `compressed-tensors` `pack-quantized`, pensado para servir con vLLM.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo multimodal de gran tamaño en hardware más modesto al mantener los pesos 4-bit empaquetados físicamente (tensores `weight_packed` int32), no solo etiquetados como cuantizados. Por otro, ilustra una particularidad de arquitectura: la tabla n-gram PLE no es una capa `Linear`, por lo que la cuantización weight-only no la toca y vLLM la mantiene en RAM de host (unos 20,5 GB en FP8), dejando unos 25,0 GB residentes en VRAM.

El pipeline declarado es `image-text-to-text` y la licencia es Apache 2.0, heredada del modelo base. La model card no aporta benchmarks propios y remite al modelo upstream para rendimiento, uso previsto y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE) con Gated DeltaNet (atención lineal), atención completa con indexador QSA, hyper-connections y torre de visión |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | A3B según el nombre del modelo base (dato exacto no disponible en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimétrica W4A16, group_size=128, AWQ (duo_scaling, n_grid=20), formato compressed-tensors pack-quantized; tabla PLE en FP8 e4m3 |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors pack-quantized, tensores weight_packed int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE). La model card de esta cuantización detalla que los expertos enrutados ocupan 40 capas × 256 expertos con proyecciones `gate`, `up` y `down`, y que aproximadamente el 92 % de los pesos del transformer residen en esos expertos. Además de la atención completa con indexador QSA, incorpora capas de Gated DeltaNet (atención lineal), un experto compartido, router y `shared_expert_gate`, hyper-connections, una torre de visión de 27 bloques más merger, y una cabeza MTP de una capa utilizable para decodificación especulativa. También incluye una tabla de embeddings n-gram PLE de unos 20.000 millones de parámetros repartida en 128 shards de 160M × 128.

Esta versión no reentrena el modelo: aplica post-entrenamiento de cuantización con llm-compressor (0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, con esquema `W4A16_ASYM`. La innovación técnica destacable es que AWQ se aplica a la arista lineal interna de cada experto enrutado (`experts.{i}.up_proj → experts.{i}.down_proj`, 10.240 mapeos), porque las hyper-connections mezclan los cuatro flujos residuales con pesos sigmoideos dependientes de datos y no existe una arista `norm → experts` donde plegar escalas. La calibración usa 256 muestras de `HuggingFaceH4/ultrachat_200k` (train_sft, semilla 42, máximo 1024 tokens, 227.782 tokens en total) y los expertos se calibran solo con los tokens realmente enrutados a cada uno; los que no reciben tokens caen a RTN. El proceso se ejecutó en 2× RTX 3090 con 125 GB de RAM y offload a disco. Del modelo base no se detallan en esta información el volumen de tokens de entrenamiento ni las fases de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en los idiomas en, ru y zh.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante la torre de visión de 27 bloques, mantenida en BF16.
- Mezcla de expertos con experto compartido, orientada a eficiencia de cómputo por token.
- Decodificación especulativa mediante la cabeza MTP de una capa, copiada sin cuantizar.
- Atención híbrida: Gated DeltaNet (lineal) más atención completa con indexador QSA, en BF16.
- Tabla de embeddings n-gram PLE para representaciones léxicas de gran tamaño, en FP8 e4m3.
- Capacidades de tool calling, function calling y agentes: no disponibles explícitamente en la información proporcionada; deben consultarse en la model card del modelo base.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en producción con vLLM: el checkpoint de 45,5 GB y el formato `pack-quantized` permiten servirlo con la imagen `vllm/vllm-openai:qwen4`, manteniendo la tabla PLE en RAM de host y unos 25,0 GB en GPU.
- Asistentes de documentación con imágenes: la torre de visión en BF16 permite responder preguntas sobre capturas, diagramas o documentos escaneados junto a texto, con la calidad de visión intacta al no cuantizarse.
- Servicio multilingüe para inglés, ruso y chino: el modelo cubre esos tres idiomas de forma nativa, útil en atención al cliente o soporte técnico en esas lenguas.
- Generación aumentada por recuperación (RAG): la tabla PLE n-gram y el contexto del modelo base pueden aprovecharse para tareas de recuperación léxica; conviene validar la longitud de contexto en la model card upstream antes de dimensionar.
- Inferencia con decodificación especulativa: la cabeza MTP sin cuantizar permite acelerar la generación en vLLM reduciendo pasos de decodificación, útil en cargas interactivas.
- Experimentación e investigación en cuantización: el repositorio incluye `recipe.yaml` reproducible y variantes simétricas/asimétricas y FP8/BF16 de la tabla PLE, lo que facilita estudios comparativos de precisión y memoria.
- Despliegue en clústeres con GPUs de 24 GB: gracias al reparto entre VRAM (25,0 GB) y RAM de host (20,5 GB), puede servirse en configuraciones multi-GPU modestas, aunque el reparto exacto depende de la configuración de vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explícitamente a la model card del modelo base Qwen/Qwen4-35B-A3B para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada: unos 25,0 GB residentes en GPU (expertos INT4 + atención/DeltaNet/expertos compartidos/visión/MTP/embeddings en BF16).
- RAM de host: unos 20,5 GB para la tabla n-gram PLE en FP8 e4m3 (unos 41 GB en la variante BF16).
- Tamaño en disco: 45,5 GB (frente a 113,7 GB del BF16).
- GPUs recomendadas: no especificadas en la información; por el reparto de memoria, se necesitan GPUs con al menos 24 GB de VRAM combinadas o varias, más RAM de host suficiente.
- Cabe en consumer GPU: parcialmente; una RTX 3090 o 4090 de 24 GB se queda al límite para los 25,0 GB en GPU, por lo que se requiere más de una GPU o configuraciones con offload.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte nativo de compressed-tensors). `transformers` plano no aplica la escala FP8 a la tabla PLE, por lo que en ese runtime debe usarse una variante BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 56.823.261.843 (safetensors) | no disponible | BF16 | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-FP8 | no disponible | no disponible | FP8 e4m3 | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B-FP8) |
| Esta ficha (AWQ INT4) | 56.823.261.843 (safetensors) | no disponible | INT4 W4A16 + PLE FP8 | apache-2.0 | Hugging Face (inferRouter/Qwen4-35B-A3B-AWQ-CS-v1) |
| Variante BF16-PLE (Ar4ikov) | no disponible | no disponible | INT4 W4A16 + PLE BF16 | apache-2.0 | Hugging Face (rama bf16-ple) |

No se dispone de datos de rendimiento comparado en la información proporcionada; las diferencias entre variantes se limitan a la precisión de la tabla PLE y al tamaño en disco (45,5 GB frente a 66,0 GB).

## Limitaciones y advertencias

- La cuantización INT4 puede degradar la calidad frente al modelo BF16; no se aportan métricas de pérdida en la model card.
- Los expertos que no reciben tokens de calibración usan RTN en lugar de AWQ, lo que puede introducir heterogeneidad de precisión entre expertos.
- La variante FP8 de la tabla PLE requiere un runtime que respete `text_config.ple_embedding_dtype = "float8_e4m3fn"`; `transformers` plano no aplica la escala y leerá mal la tabla, por lo que allí debe usarse la variante BF16.
- El checkpoint es grande para ser "4-bit" (45,5 GB) por la tabla PLE de ~20B parámetros, que no se cuantiza a INT4 por ser un embedding y no una capa `Linear`.
- Idiomas limitados a en, ru y zh; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación y sesgos: no documentados en esta información; deben consultarse en la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones y limitaciones del modelo base aplican igualmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/inferRouter/Qwen4-35B-A3B-AWQ-CS-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta vLLM oficial para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Repositorio de la receta original (Ar4ikov, main): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante BF16-PLE: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Variante n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Variante n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Variante simétrica n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Variante simétrica n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
