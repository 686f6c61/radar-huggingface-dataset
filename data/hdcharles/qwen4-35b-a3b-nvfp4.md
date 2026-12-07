# HDCharles/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una version cuantizada a 4 bits (formato NVFP4) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta publicacion, a cargo del usuario HDCharles, aplica cuantizacion GPTQ con la tecnica iMatrix mediante la libreria LLM Compressor, reduciendo el peso del checkpoint original para facilitar su despliegue en hardware con memoria limitada sin renunciar a la estructura MoE del modelo base.

El modelo base emplea una arquitectura `qwen4_moe` con 56.823.261.843 parametros totales segun los pesos safetensors del repositorio, aunque el nombre comercial "35B-A3B" sugiere 35 mil millones de parametros con aproximadamente 3 mil millones activos por token (cifra no confirmada en la informacion disponible). Esta variante cuantizada mantiene los modulos criticos en BF16: lm_head, modulos visuales, MTP, hyper-connections, la puerta del experto compartido y los embeddings de n-gram.

La relevancia de este checkpoint reside en su formato NVFP4, orientado a GPUs de ultima generacion (Blackwell y posteriores) con soporte nativo para FP4, y en el uso de calibracion iMatrix MSE para minimizar la perdida de calidad en la cuantizacion de pesos. El repositorio ocupa 67 GB y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) en modulos Linear; BF16 en lm_head, visual, MTP, hyper-connections, gate del experto compartido y n-gram embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / GPTQ) |
| Tamano del repositorio | 67.0 GB |
| Metodo de cuantizacion | GPTQ con observador iMatrix MSE, block_size 128, dampening 0.01, actorder static |
| Calibracion | dataset "perfectblend", 256 muestras, max_seq_length 512 |
| Revision del modelo base | 849378c8db0d4537b7c6731738147378729d8920 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con modulos especiales que incluyen hyper-connections, una puerta de experto compartido (shared_expert_gate), embeddings de n-gram y cabezas de prediccion multi-token (MTP). La clase de implementacion es `Qwen4MoeForConditionalGeneration`, lo que confirma el soporte de generacion condicional multimodal (procesador `AutoProcessor`), aunque los modulos visuales se excluyen de la cuantizacion y permanecen en BF16.

Esta variante cuantizada se genero con LLM Compressor (PR #3554, commit 65d0bc0a) aplicando GPTQ sobre los modulos Linear elegibles. El esquema NVFP4 usa escalas de bloque dinamicas cada 16 valores y una escala global estatica calibrada por tensor de atencion. La calibracion se realizo con 256 muestras del dataset "perfectblend" a 512 tokens de longitud, con `moe_calibrate_all_experts=True` para cubrir todos los expertos. Los tensores MTP se sustituyeron posteriormente desde la revision upstream e45bb9529f2e6c3f4c2c91984926a3e1619f296d sin modificar el resto del checkpoint. No se aplico cuantizacion de cache KV. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B (capacidades especificas no detalladas en la informacion disponible).
- Procesamiento multimodal: el uso de `AutoProcessor` y la presencia de modulos visuales (excluidos de la cuantizacion) indican soporte de entrada de imagenes, aunque no se detalla el alcance.
- Prediccion multi-token (MTP): el checkpoint conserva los tensores MTP en BF16, lo que permite decodificacion especulativa o generacion multi-token.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en GPUs Blackwell con FP4 nativo: el formato NVFP4 esta disenado para hardware que soporta FP4 de forma nativa, permitiendo ejecutar un MoE de ~57B parametros con menor huella de memoria que la version BF16.
- Inferencia de alto rendimiento en produccion: al reducir el peso a 4 bits en los modulos Linear, se disminuye el ancho de banda de memoria necesario, lo que puede aumentar el throughput en servidores con vLLM o TGI que soporten compressed-tensors.
- Experimentacion con cuantizacion NVFP4: el repositorio incluye el script de cuantizacion completo (`quantization_recipe.py`), lo que lo convierte en referencia para reproducir el pipeline GPTQ + iMatrix en otros modelos MoE.
- Prototipado de aplicaciones multimodales: la conservacion de modulos visuales en BF16 permite usar el modelo en tareas de vision-lenguaje sin degradacion por cuantizacion en esa rama.
- Evaluacion comparativa de calidad de cuantizacion: util para investigadores que quieran medir la perdida de rendimiento de NVFP4 frente a BF16 en un MoE de gran tamano.
- Fine-tuning con QLoRA o similar: al estar los pesos cuantizados en 4 bits, puede servir como base para adaptaciones de bajo rango en hardware limitado (sujeto a soporte de la libreria).
- Investigacion sobre decodificacion especulativa: la presencia de tensores MTP en BF16 permite experimentar con tecnicas de generacion acelerada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 67 GB, por lo que la inferencia requiere al menos ~67 GB de memoria para cargar los pesos completos (parte en BF16, parte en NVFP4). No se dispone de cifras exactas de VRAM en ejecucion.
- GPU recomendadas: GPUs con soporte nativo de FP4, como las de arquitectura Blackwell (B100, B200, RTX 50xx). En GPUs sin soporte FP4 el modelo podria requerir de-cuantizacion o kernels especificos.
- GPU de consumo: no se confirma que quepa en GPUs de consumo; 67 GB supera la VRAM de cualquier GPU consumer actual (maximo 32 GB en RTX 5090), por lo que requeriria offload a CPU o multi-GPU.
- Opciones de despliegue: vLLM y TGI con soporte de compressed-tensors; llama.cpp/Ollama no soportan NVFP4 de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56.8B totales | no disponible | NVFP4 GPTQ | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56.8B totales | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otros MoE cuantizados de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo cuantizado: la cuantizacion a NVFP4 puede introducir perdida de calidad frente al modelo base BF16, especialmente en tareas sensibles a la precision numerica (matematicas, codigo).
- Dependencia de hardware: NVFP4 requiere GPUs con soporte nativo FP4; en hardware anterior el modelo puede no ser utilizable directamente.
- Repositorio con muy pocas descargas (27) y cero likes: no hay evidencia de validacion comunitaria ni de pruebas extensas de calidad.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- Idiomas soportados no especificados: se desconoce el rendimiento en castellano u otros idiomas distintos del ingles/chino.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el checkpoint.
- Los tensores MTP se sustituyeron desde una revision distinta a la del resto del checkpoint, lo que podria introducir inconsistencias no verificadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HDCharles/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de cuantizacion: https://huggingface.co/HDCharles/Qwen4-35B-A3B-NVFP4/blob/main/quantization_recipe.py
- Script de post-procesamiento MTP: https://huggingface.co/HDCharles/Qwen4-35B-A3B-NVFP4/blob/main/stitch_latest_mtp.py
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- LLM Compressor PR #3554: https://github.com/vllm-project/llm-compressor/pull/3554
