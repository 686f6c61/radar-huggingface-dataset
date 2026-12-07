# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8 es una cuantización de solo pesos (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. Emplea el esquema AWQ asimétrico con grupo de 128 sobre los expertos enrutados del bloque MoE, manteniendo el resto de componentes en BF16, y se distribuye en el formato `pack-quantized` de `compressed-tensors`, que vLLM soporta de forma nativa. El objetivo es reducir el peso en disco y en memoria de GPU de un modelo de gran tamaño sin sacrificar las capacidades del modelo base.

El modelo subyacente es un transformer MoE multimodal con torre de visión, atención lineal Gated DeltaNet combinada con atención completa y un índice QSA, y una tabla de búsqueda n-gram PLE de aproximadamente 20.000 millones de parámetros. El checkpoint completo declara 56.823.261.843 parámetros en safetensors y ocupa 45,5 GB en disco, frente a los 113,7 GB de la versión BF16. De esos 45,5 GB, 20,5 GB corresponden a la tabla n-gram en FP8 y 25,0 GB al resto del modelo residente en GPU.

La relevancia de esta ficha radica en que documenta una receta de cuantización reproducible (se incluye `recipe.yaml`) pensada para servir el modelo en vLLM con la tabla n-gram alojada en RAM de host, lo que permite ejecutar un modelo de esta categoría en hardware de consumo moderado. Es una variante de nicho: cero descargas y cero likes en el momento de la consulta, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención lineal Gated DeltaNet, atención completa, índice QSA, hyper-connections y torre de visión |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 3B activos, pero la model card no lo confirma de forma explícita) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimétrico con zero-points, grupo 128, solo pesos (W4A16); tabla n-gram en FP8 e4m3; resto en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` `pack-quantized` (tensores `*.weight_packed` int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un bloque MoE con 40 capas, 256 expertos enrutados por capa (con proyecciones gate, up y down) y un experto compartido, alimentado a través de hyper-connections que mezclan cuatro flujos residuales con pesos sigmoideos dependientes de los datos. La atención alterna capas de atención lineal Gated DeltaNet con capas de atención completa e incorpora un índice QSA. Dispone además de una torre de visión de 27 bloques más un merger, y de una cabeza MTP de una capa copiada sin cambios y utilizable para decodificación especulativa. La tabla PLE n-gram consta de 128 shards de 160M × 128, es decir, unos 20.000 millones de parámetros que actúan como embedding de búsqueda y no como capa lineal.

La cuantización se realizó con llm-compressor (rama main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, aplicando el esquema W4A16_ASYM con AWQ (`duo_scaling=True`, `n_grid=20`) seguido de `QuantizationModifier`. Dado que las hyper-connections impiden plegar escalas en una arista `norm → experts`, AWQ se aplicó a la arista lineal interna de cada experto (`up_proj → down_proj`), con 10.240 mapeos. Los expertos se calibraron únicamente con los tokens realmente enrutados a cada uno (`moe_calibrate_all_experts=False`), y los que no recibieron tokens de calibración cayeron a RTN simple. La calibración usó 256 muestras de `HuggingFaceH4/ultrachat_200k` (train_sft, semilla 42), renderizadas con la plantilla de chat del modelo y truncadas a 1024 tokens, con un total de 227.782 tokens. El proceso se ejecutó en 2× RTX 3090 con 125 GB de RAM, con onloading capa a capa y offload a disco, sirviendo la tabla n-gram mediante mmap de los safetensors originales.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con torre de visión en BF16 que conserva las capacidades de comprensión de imagen del modelo base.
- Generación de código y matemáticas: heredadas del modelo base Qwen4-35B-A3B, aunque la model card no detalla métricas concretas.
- Soporte multilingüe limitado a inglés, ruso y chino según los metadatos del repositorio.
- Decodificación especulativa: la cabeza MTP de una capa se copia sin cambios y queda disponible para este fin.
- Tool calling y function calling: no se documenta de forma explícita en la información disponible; debe consultarse la model card del modelo base.
- Modo thinking y otras capacidades especiales: no disponibles en la información proporcionada.
- La tabla PLE n-gram actúa como mecanismo de recuperación léxica interna, aunque la model card no describe su función semántica con detalle.

## Casos de uso

- Despliegue de inferencia multimodal en vLLM: el checkpoint está empaquetado en `compressed-tensors` `pack-quantized`, por lo que se sirve directamente con la imagen `vllm/vllm-openai:qwen4` o con vLLM main, manteniendo la tabla n-gram en RAM de host y liberando VRAM para el resto del modelo.
- Servicio de chat con imágenes en producción: la torre de visión en BF16 permite tareas de image-text-to-text sin degradación por cuantización en el encoder, útil para asistentes que interpretan capturas o documentos escaneados.
- Razonamiento multi-turno con contexto largo: el modelo base está diseñado para conversaciones extensas, y la cuantización solo afecta a los expertos enrutados, preservando la atención y el índice QSA en BF16.
- Generación de código asistida: los expertos cuantizados a INT4 reducen el coste de servir un modelo MoE grande, lo que hace viable integrarlo en pipelines de revisión o autocompletado siempre que se valide la calidad frente al modelo base.
- Investigación sobre cuantización post-entrenamiento: el repositorio incluye `recipe.yaml` reproducible, lo que permite estudiar el efecto de AWQ sobre arquitecturas con hyper-connections y tablas de embedding de gran tamaño.
- Experimentación en hardware de consumo: con 25,0 GB de pesos residentes en GPU y la tabla n-gram en host, es posible ejecutar el modelo en configuraciones de dos GPUs de 24 GB o en una GPU de 32 GB o más, con la RAM de host suficiente para los 20,5 GB de la tabla.
- Evaluación comparativa de variantes FP8 frente a BF16 de la tabla n-gram: el autor publica cuatro variantes que difieren solo en la precisión de esa tabla, lo que facilita estudios de sensibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base Qwen/Qwen4-35B-A3B para benchmarks, uso previsto y limitaciones, sin incluir tablas propias de rendimiento tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25,0 GB para la parte residente en GPU (expertos INT4, atención y DeltaNet en BF16, expertos compartidos, visión, MTP y embeddings), más overhead de KV cache y activaciones.
- RAM de host: unos 20,5 GB para la tabla n-gram en FP8 e4m3 cuando se sirve con vLLM; la variante BF16 de la tabla requiere unos 41 GB.
- GPUs recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con 2× RTX 3090/4090 de 24 GB. Una única GPU de 32 GB o más (por ejemplo, RTX 5090 o A6000) es suficiente para los pesos, supeditado al espacio de KV cache.
- Cabe en GPU de consumo: sí, en 2× RTX 3090 o 2× RTX 4090 con 24 GB cada una, tal como se usó para el propio proceso de cuantización, siempre que la RAM del sistema cubra la tabla n-gram.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` o vLLM main; la release 0.34 no mapea aún la arquitectura `Qwen4MoeForConditionalGeneration`). `transformers` estándar no aplica la escala FP8 a la tabla n-gram, por lo que en ese runtime debe usarse una variante BF16 de la tabla.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8 | 56.823.261.843 | no disponible | INT4 W4A16 + FP8 n-gram | apache-2.0 | Hugging Face, 0 descargas |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (rama bf16-ple) | 56.823.261.843 | no disponible | INT4 W4A16 + BF16 n-gram | apache-2.0 | Hugging Face, 66,0 GB |
| Qwen/Qwen4-35B-A3B (BF16) | 56.823.261.843 | no disponible | BF16 | apache-2.0 | Hugging Face, 113,7 GB |
| Qwen/Qwen4-35B-A3B-FP8 | 56.823.261.843 | no disponible | FP8 e4m3 | apache-2.0 | Hugging Face, referencia oficial |

## Limitaciones y advertencias

- La tabla n-gram en FP8 e4m3 solo se interpreta correctamente en runtimes que respeten `text_config.ple_embedding_dtype = "float8_e4m3fn"`; `transformers` estándar no aplica la escala FP8 a esa tabla y leerá valores incorrectos, por lo que en ese caso debe usarse la variante BF16.
- La release 0.34 de vLLM no mapea la arquitectura `Qwen4MoeForConditionalGeneration`; es necesario usar la imagen `qwen4` o vLLM main.
- Los expertos que no recibieron tokens de calibración se cuantizaron con RTN en lugar de AWQ, lo que puede introducir heterogeneidad de calidad entre expertos.
- La calibración se hizo con solo 256 muestras de `ultrachat_200k` (227.782 tokens), un volumen reducido que puede no representar dominios especializados como código, matemáticas o imágenes.
- El repositorio tiene cero descargas y cero likes, sin validación comunitaria publicada; conviene evaluar la degradación frente al modelo base antes de usarlo en producción.
- Sesgos conocidos: no documentados en la información disponible; deben consultarse en la model card del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas: solo inglés, ruso y chino según los metadatos; no se declara soporte de castellano.
- Licencia Apache 2.0, que permite uso comercial, pero las restricciones adicionales del modelo base deben verificarse en su model card.
- El tamaño total de 45,5 GB sigue siendo elevado para hardware de consumo, y el requisito de 20,5 GB de RAM de host para la tabla n-gram limita el despliegue en entornos con memoria del sistema ajustada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Variante con tabla n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Variante principal: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Rama bf16-ple: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
