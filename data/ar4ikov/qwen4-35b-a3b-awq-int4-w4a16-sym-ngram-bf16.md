# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16 es una cuantizacion INT4 weight-only (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El modelo base es un transformer MoE con arquitectura Qwen4, torre de vision y un mecanismo de atencion lineal Gated DeltaNet combinado con atencion completa y un indexador QSA. Esta version cuantiza unicamente los expertos enrutados (40 capas x 256 expertos, proyecciones gate/up/down) a INT4 simetrico con grupo 128, manteniendo en BF16 el resto de componentes criticos para la calidad.

La particularidad de esta publicacion es el tratamiento de la tabla de lookup n-gram PLE (aproximadamente 20.000 millones de parametros), que no se cuantiza porque es un embedding y no una capa Linear. Esta variante concreta mantiene esa tabla en BF16, lo que permite que cualquier loader la lea sin necesidad de soportar el camino FP8 de vLLM. El checkpoint usa el formato `compressed-tensors` `pack-quantized`, con pesos fisicamente empaquetados en tensores int32, y esta pensado para servirse con vLLM.

El resultado es un checkpoint de 65,8 GB en disco frente a los 113,7 GB del BF16 original, con solo 24,8 GB de pesos residentes en GPU (expertos INT4 + resto BF16 + MTP) y 41 GB de tabla n-gram en RAM de host. Es relevante para quienes necesitan desplegar el modelo base en hardware mas modesto sin renunciar a la torre de vision, el modo de razonamiento ni la cabeza MTP para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal Gated DeltaNet, atencion completa, indexador QSA y torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue de vLLM; limite del modelo base no disponible |
| Tipos de cuantizacion | INT4 simetrico W4A16, group_size=128, AWQ; resto en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` `pack-quantized` (tensores `*.weight_packed` int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, ademas de un experto compartido. Incorpora atencion lineal Gated DeltaNet junto con capas de atencion completa y un indexador QSA, y una torre de vision de 27 bloques con merger. Una innovacion estructural relevante es el uso de hyper-connections: los cuatro flujos residuales se mezclan con pesos sigmoideos dependientes de los datos, lo que impide aplicar tecnicas de plegado de escalas convencionales sobre la ruta `norm → experts`. Incluye ademas una cabeza MTP (multi-token prediction) de una capa, utilizable para decodificacion especulativa.

El proceso de cuantizacion de esta publicacion se realizo con llm-compressor (main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, aplicando el esquema W4A16 (int4 simetrico, group_size=128, activaciones BF16). Se aplico AWQ (AWQModifier, duo_scaling=True, n_grid=20) seguido de QuantizationModifier, pero debido a las hyper-connections el AWQ se aplico a la arista lineal interna de cada experto enrutado (`experts.{i}.up_proj → experts.{i}.down_proj`, 10.240 mapeos). La calibracion uso 256 muestras de HuggingFaceH4/ultrachat_200k (train_sft, semilla 42), renderizadas con la plantilla de chat del modelo, maximo 1024 tokens cada una (227.782 tokens en total). Los expertos se calibraron sobre los tokens realmente enrutados a cada uno (`moe_calibrate_all_experts=False`); los que no reciben tokens de calibracion caen a RTN simple. La cuantizacion se ejecuto en 2x RTX 3090 (24 GB) con 125 GB de RAM, con onloading capa a capa y offload a disco, sirviendo la tabla n-gram mediante mmap del safetensors original.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision de 27 bloques en BF16.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no se detallan en la informacion disponible).
- Soporte de tool calling / function calling: el ejemplo de vLLM incluye `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base.
- Multilingue en ingles, ruso y chino.
- Cabeza MTP de una capa copiada sin cambios, utilizable para decodificacion especulativa.
- Tabla de lookup n-gram PLE de aproximadamente 20.000 millones de parametros, mantenida en RAM de host por vLLM.

## Casos de uso

- Despliegue de un modelo multimodal de gran tamano en 2x RTX 3090 o 2x RTX 4090: con solo 24,8 GB de pesos en GPU y 41 GB de tabla n-gram en RAM de host, es viable en estaciones de trabajo con 125 GB de RAM y dos GPUs consumer de 24 GB, usando onloading capa a capa.
- Servicio de API compatible con OpenAI mediante vLLM: el ejemplo de despliegue usa la imagen `vllm/vllm-openai:qwen4` con `--tensor-parallel-size 2`, lo que permite exponer el modelo como endpoint HTTP con tool calling activado.
- Atencion al cliente multimodal: la torre de vision en BF16 permite procesar imagenes adjuntas en conversaciones de soporte, con contexto de 32.768 tokens para historiales largos.
- Asistentes de codigo con function calling: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrar el modelo en pipelines de CI/CD o IDEs que requieran invocar herramientas externas.
- Procesamiento de documentos con imagenes en ruso y chino: los idiomas soportados (en, ru, zh) cubren escenarios de extraccion y resumen de documentos multilingues con componente visual.
- Decodificacion especulativa en produccion: la cabeza MTP copiada sin cambios permite acelerar la generacion en vLLM sin necesidad de un modelo draft separado.
- Investigacion sobre cuantizacion W4A16 en arquitecturas MoE con hyper-connections: el `recipe.yaml` incluido permite reproducir el proceso y estudiar el impacto del AWQ sobre expertos enrutados individualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base (Qwen/Qwen4-35B-A3B) para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24,8 GB de pesos en GPU (expertos INT4 + atencion/DeltaNet/shared experts/vision/MTP/embeddings en BF16), mas overhead de KV cache y activaciones.
- RAM de host: aproximadamente 41 GB para la tabla n-gram PLE en BF16 (vLLM la mantiene en CPU por defecto).
- GPU recomendadas: 2x RTX 3090 (24 GB) o 2x RTX 4090 (24 GB) segun el ejemplo de despliegue con tensor-parallel-size 2; configuraciones con A100 o H100 no estan documentadas en la informacion disponible.
- Cabe en GPU consumer: si, en dos GPUs de 24 GB con tensor parallelism, siempre que se disponga de suficiente RAM de host.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` o vLLM main; la release 0.34 no mapea la arquitectura `Qwen4MoeForConditionalGeneration`). Transformers simple no aplica la escala FP8 a la tabla PLE, por lo que en ese caso debe usarse esta variante BF16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16 (esta ficha) | 56,8B totales, A3B activos | 32.768 (ejemplo vLLM) | INT4 W4A16 AWQ, tabla n-gram BF16 | apache-2.0 | Hugging Face, 0 descargas |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8 | 56,8B totales, A3B activos | no disponible | INT4 W4A16 AWQ, tabla n-gram FP8 (45,4 GB) | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, A3B activos | no disponible | BF16 (113,7 GB) | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales, A3B activos | no disponible | FP8 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La variante BF16 de la tabla n-gram ocupa 41 GB de RAM de host; en entornos con poca RAM el modelo no arrancara aunque la VRAM sea suficiente.
- La release 0.34 de vLLM no mapea la arquitectura `Qwen4MoeForConditionalGeneration`; es necesario usar vLLM main o la imagen `vllm/vllm-openai:qwen4`.
- `transformers` simple no aplica la escala FP8 a la tabla PLE; esta variante BF16 es la adecuada para ese caso, pero la variante FP8 debe evitarse fuera de vLLM.
- Los expertos que no reciben tokens de calibracion caen a RTN simple, lo que puede degradar la calidad en rutas poco frecuentes.
- Solo se soportan tres idiomas (en, ru, zh); el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se detallan en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero las capacidades y limitaciones del modelo base deben consultarse en su model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- Variante FP8 de la tabla n-gram: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
