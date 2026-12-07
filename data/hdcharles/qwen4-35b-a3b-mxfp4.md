# HDCharles/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario HDCharles en Hugging Face. Se trata de una cuantizacion de tipo GPTQ en formato MXFP4 (Microscaling FP4, 4 bits con escalas compartidas por bloques) aplicada sobre los modulos lineales del modelo base, generada con la libreria LLM Compressor y el formato compressed-tensors. El objetivo es reducir el peso en disco y la memoria necesaria para inferencia manteniendo la mayor parte de la capacidad del modelo original en BF16.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts (MoE) de la familia Qwen4, con 56.823.261.843 parametros totales segun los safetensors del checkpoint y una designacion "35B-A3B" que sugiere aproximadamente 35 mil millones de parametros activos por token y 3 mil millones en el experto activo, aunque el dato exacto de parametros activos no esta confirmado en la informacion disponible. El checkpoint cuantizado ocupa 64,2 GB en el repositorio.

La relevancia de esta ficha radica en que documenta un proceso de cuantizacion reproducible (el autor adjunta el script completo), con decisiones tecnicas explicitas: calibracion con el dataset "perfectblend", observer iMatrix con busqueda MSE, cuantizacion de todos los expertos MoE y preservacion en BF16 de modulos sensibles (lm_head, vision, MTP, hyper-connections, embeddings n-gram y la puerta del experto compartido). El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), clase Qwen4MoeForConditionalGeneration |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (la designacion A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits) en modulos lineales; BF16 en modulos excluidos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / GPTQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4. El checkpoint cuantizado conserva la arquitectura del original y aplica cuantizacion MXFP4 unicamente a los modulos lineales elegibles, con un block_size de 128 y actorder estatico. Los modulos excluidos de la cuantizacion y mantenidos en BF16 son: lm_head, todos los modulos visuales, los tensores MTP (multi-token prediction), las hyper-connections, la puerta del experto compartido (mlp.shared_expert_gate) y los embeddings n-gram.

El proceso de cuantizacion usa GPTQModifier de LLM Compressor (PR #3554) con el observer imatrix_mse, configurado con maxshrink 0.984375, grid 200 exponencial, norm 3.0 y normalizacion por magnitud. La calibracion se realiza sobre 256 muestras del split train[:512] del dataset "perfectblend", con max_seq_length de 512 y moe_calibrate_all_experts=True para cubrir todos los expertos del MoE. Las activaciones de entrada en MXFP4 se escalan dinamicamente y no requieren observer de calibracion. No se aplica cuantizacion del KV-cache. Los tensores MTP se sustituyeron posteriormente desde una revision upstream distinta (e45bb9529f2e6c3f4c2c91984926a3e1619f296d) sin modificar el resto del checkpoint.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la cuantizacion a 4 bits puede degradar ligeramente tareas de razonamiento complejo.
- Procesamiento multimodal: el checkpoint conserva los modulos visuales en BF16, por lo que mantiene la capacidad de vision del modelo base (procesador AutoProcessor incluido).
- Prediccion multi-token (MTP): los tensores MTP se preservan en BF16, lo que permite decodificacion especulativa si el runtime lo soporta.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, pero esperable en la familia Qwen4.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en GPU con memoria limitada: el formato MXFP4 reduce el peso a 64,2 GB, lo que permite ejecutar un modelo de ~57B parametros en configuraciones de una o dos GPU de 48-80 GB, algo inviable en BF16.
- Inferencia de alto throughput en servidores: al ser un MoE con pocos parametros activos por token, el coste computacional por token es bajo, adecuado para servicios de generacion con muchas peticiones concurrentes.
- Prototipado de aplicaciones multimodales: la preservacion de los modulos visuales en BF16 permite usar el modelo para tareas de imagen-texto sin perder precision en el encoder visual.
- Investigacion sobre cuantizacion: el autor adjunta el script completo de cuantizacion y el de post-procesado MTP, lo que lo convierte en una referencia reproducible para estudiar el impacto de MXFP4 con observer iMatrix en modelos MoE.
- Fine-tuning con QLoRA: al estar en formato compressed-tensors, puede servir como base para adaptadores de bajo rango sobre un modelo cuantizado, reduciendo los requisitos de VRAM.
- Evaluacion comparativa de recetas de cuantizacion: util para medir la degradacion de MXFP4 frente a BF16 en tareas de razonamiento y codigo, dado que el checkpoint documenta cada decision de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 64 GB solo para pesos en MXFP4; con overhead de activaciones y KV-cache, se recomienda al menos 80 GB para contexto corto y 96-160 GB para contexto largo.
- GPU recomendadas: H100 80 GB (una o dos unidades), A100 80 GB, o configuraciones multi-GPU con A6000 48 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin offloading a CPU o cuantizacion adicional a 2-3 bits.
- Opciones de despliegue: vLLM (soporte de compressed-tensors), SGLang y TGI son las vias mas directas; llama.cpp y Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; dependen del backend y del numero de expertos activados por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4 (este) | 56,8B totales | no disponible | MXFP4 GPTQ | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas MoE de ~50-60B en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint sin validacion comunitaria: 0 descargas y 0 likes; no hay evidencia publica de que la cuantizacion preserve la calidad del modelo base.
- Degradacion por cuantizacion: MXFP4 a 4 bits puede afectar tareas de razonamiento matematico y codigo, especialmente en expertos poco representados en las 256 muestras de calibracion.
- Calibracion limitada: solo 256 muestras del dataset "perfectblend" con secuencias de 512 tokens; puede no cubrir bien dominios especializados.
- KV-cache no cuantizado: el consumo de memoria crece con el contexto y puede dominar en despliegues de contexto largo.
- Riesgo de alucinacion: inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos: no documentados en la informacion disponible; se heredan del modelo base.
- Idiomas: no confirmados; verificar antes de usar en produccion multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 y de los datasets de calibracion.
- Dependencia de versiones: el script requiere un checkout concreto de LLM Compressor (PR #3554) y revisiones especificas del modelo base; la reproducibilidad exacta exige fijar esas versiones.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de cuantizacion: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4/blob/main/quantization_recipe.py
- Script de post-procesado MTP: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4/blob/main/stitch_latest_mtp.py
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
