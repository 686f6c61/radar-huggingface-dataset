# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8 es una cuantizacion de solo pesos (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer MoE multimodal (image-text-to-text) con 56.800 millones de parametros totales segun los safetensors del repo, de los cuales solo una fraccion se activa por token (variante A3B). Esta version reduce el checkpoint de 113,7 GB en BF16 a 45,4 GB manteniendo en BF16 las capas criticas para la calidad.

La particularidad del modelo es su tabla de lookup PLE (n-gram embedding) de aproximadamente 20.000 millones de parametros, que no es una capa `Linear` y por tanto queda fuera de la cuantizacion INT4 de solo pesos. En esta variante esa tabla se guarda en FP8 e4m3 copiada byte a byte del release oficial Qwen/Qwen4-35B-A3B-FP8, y vLLM la mantiene en RAM de host, no en VRAM. La parte residente en GPU (expertos INT4 mas atencion, DeltaNet, expertos compartidos, vision y MTP en BF16) ocupa unos 24,8 GB.

Es relevante ahora porque permite servir un MoE multimodal de 35B activos en hardware de consumo o en un par de GPUs de 24 GB, con un formato `compressed-tensors` `pack-quantized` soportado nativamente por vLLM y con la cabeza MTP intacta para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion lineal Gated DeltaNet, atencion completa con indexer QSA, hiper-conexiones y tabla PLE n-gram |
| Parametros totales | 56.823.261.843 (safetensors); ~35B nominales en el nombre, de los cuales ~3B activos por token |
| Parametros activos | ~3B (MoE, variante A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | INT4 simetrico grupo 128 en expertos enrutados (W4A16, AWQ); FP8 e4m3 en tabla PLE; BF16 en el resto |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` `pack-quantized` (tensores `*.weight_packed` int32), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con dos mecanismos de atencion combinados: capas de atencion lineal Gated DeltaNet y capas de atencion completa con un indexer QSA. El bloque MoE se alimenta a traves de hiper-conexiones: cuatro flujos residuales mezclados con pesos sigmoideos dependientes de los datos. Incorpora 40 capas con 256 expertos enrutados cada una (gate/up/down_proj), un experto compartido, router y `shared_expert_gate`, ademas de un encoder de vision de 27 bloques con merger y una cabeza MTP de una capa para decodificacion especulativa. La tabla PLE n-gram consta de 128 shards de 160M x 128.

El proceso de cuantizacion de esta ficha se realizo con llm-compressor (main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, con esquema W4A16 (int4 simetrico, group_size 128, activaciones BF16). Se aplico AWQ (`duo_scaling=True`, `n_grid=20`) sobre la arista lineal interna de cada experto enrutado (`up_proj → down_proj`, 10.240 mapeos), ya que las hiper-conexiones impiden plegar escalas en una arista `norm → experts`. La calibracion uso 256 muestras de HuggingFaceH4/ultrachat_200k (train_sft, semilla 42), con maximo 1024 tokens por muestra (227.782 tokens en total), y los expertos se calibraron solo con los tokens realmente enrutados a cada uno; los que no reciben tokens de calibracion caen a RTN simple. El proceso se ejecuto en 2x RTX 3090 (24 GB) con 125 GB de RAM, onloading por capas y offload a disco, sirviendo la tabla n-gram por mmap. El repo incluye `recipe.yaml` para reproducir la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, heredados del modelo base.
- Procesamiento de imagenes mediante el encoder de vision de 27 bloques mas merger, en BF16.
- Soporte multilingue en ingles, ruso y chino.
- Cabeza MTP (1 capa) intacta, utilizable para decodificacion especulativa y aceleracion de inferencia.
- Tool calling y function calling via vLLM (`--enable-auto-tool-choice --tool-call-parser`), segun el ejemplo de despliegue del autor.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible, aunque el modelo base las hereda.
- Thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat multimodal en produccion: con unos 24,8 GB de pesos residentes en GPU y la tabla PLE en RAM de host, se puede desplegar en 2x RTX 3090 o 1x A100 80 GB con vLLM y atender conversaciones con imagenes y texto en ingles, ruso o chino.
- Atencion al cliente automatizada con contexto largo: el ejemplo de despliegue fija `--max-model-len 32768`, suficiente para historiales multi-turno extensos con documentos o capturas adjuntas.
- Procesamiento de documentos con imagenes: el encoder de vision en BF16 permite extraer y razonar sobre contenido de capturas, formularios o diagramas en pipelines de digitalizacion.
- Inferencia acelerada con decodificacion especulativa: la cabeza MTP copiada sin cambios permite activar speculative decoding en vLLM para reducir latencia en generacion de texto largo.
- Despliegue en hardware de consumo: la variante FP8 de la tabla n-gram reduce el requisito de RAM de host a unos 20,5 GB, lo que hace viable el servicio en estaciones con 2x RTX 3090 y 125 GB de RAM como la usada para cuantizar.
- Pipelines de agentes con tool calling: el soporte de `--enable-auto-tool-choice` en vLLM permite integrar el modelo en flujos que invocan APIs externas, aunque conviene validar el parser de herramientas concreto.
- Fine-tuning ligero o evaluacion de calidad: el formato `compressed-tensors` y el `recipe.yaml` incluido permiten reproducir o ajustar la receta de cuantizacion para otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente a la model card upstream de Qwen/Qwen4-35B-A3B para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 24,8 GB de pesos en GPU (expertos INT4 + atencion/DeltaNet/vision/MTP/embeddings en BF16), mas overhead de KV cache y activaciones.
- RAM de host: ~20,5 GB para la tabla PLE en FP8 (frente a ~41 GB en la variante BF16), que vLLM mantiene fuera de VRAM.
- GPU recomendadas: 2x RTX 3090 (24 GB) con tensor parallelism 2, segun el ejemplo del autor; tambien cabe en A100 80 GB o H100 con una sola GPU para los pesos, aunque la RAM de host sigue siendo necesaria.
- Cabe en GPU de consumo: si, en 2x RTX 3090 o configuraciones equivalentes con al menos 24 GB por GPU y suficiente RAM de sistema.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` o vLLM `main`; la release 0.34 no mapea `Qwen4MoeForConditionalGeneration`). `transformers` plano no aplica la escala FP8 a la tabla PLE, por lo que en ese runtime hay que usar la variante BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8) | 56,8B totales, ~3B activos | no disponible | INT4 W4A16 + PLE FP8 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,8B totales, ~3B activos | no disponible | BF16 | apache-2.0 | Hugging Face oficial |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 56,8B totales, ~3B activos | no disponible | FP8 | apache-2.0 | Hugging Face oficial |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16 | 56,8B totales, ~3B activos | no disponible | INT4 W4A16 + PLE BF16 (65,8 GB) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante FP8 de la tabla n-gram solo funciona correctamente en runtimes que respeten `text_config.ple_embedding_dtype = "float8_e4m3fn"`; `transformers` plano no aplica la escala FP8 y leera mal la tabla, por lo que en ese caso hay que usar la variante BF16.
- Requiere una build de vLLM que soporte `Qwen4MoeForConditionalGeneration`; la release 0.34 no lo mapea.
- Los expertos que no reciben tokens de calibracion caen a RTN simple, lo que puede degradar su calidad respecto a los calibrados con AWQ.
- La calidad de la cuantizacion depende de un dataset de calibracion generico (ultrachat_200k, 227.782 tokens); dominios muy alejados pueden sufrir mas perdida.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan del modelo base, cuya model card debe consultarse.
- Idiomas limitados a en, ru y zh; el castellano no figura entre los idiomas soportados.
- Licencia apache-2.0, que permite uso comercial, pero las capacidades, plantilla de chat, torre de vision y licencia provienen del modelo base, cuyos terminos conviene verificar en la model card upstream.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en produccion ni validacion independiente de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Variante con tabla n-gram en BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
