# kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn

## Resumen

Qwen4-35B-A3B-NVFP4-FP8-Attn es una cuantizacion comunitaria del modelo Qwen4-35B-A3B de Qwen, publicada por kenwaylabs. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales de imagen a texto, cuyo objetivo es reducir la huella de memoria y mejorar el rendimiento de inferencia sin alejarse demasiado de la precision del modelo original en BF16.

La innovacion principal de esta variante es una cuantizacion mixta: los expertos enrutados se almacenan en NVFP4, mientras que la atencion, la atencion lineal y el experto compartido se mantienen en FP8. Segun el autor, esto permite leer 3,8 GB de pesos por token en lugar de 6,7 GB, manteniendo una fidelidad alta respecto a BF16 (91,8% de coincidencia en el siguiente token en ingles).

El modelo es relevante para desarrolladores que necesitan desplegar un MoE multimodal de gran tamano en hardware con memoria limitada, especialmente en entornos con GPUs Blackwell o Jetson AGX Thor, donde el formato NVFP4 esta soportado de forma nativa. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion lineal y encoder de vision (qwen4_moe) |
| Parametros totales | 40.717.134.483 (aproximadamente 40,7 mil millones) |
| Parametros activos | no disponible (el nombre indica 3B activos, no confirmado en la model card) |
| Longitud de contexto | probado hasta 32K; maximo oficial no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 con escalas de bloque 128x128 (atencion, atencion lineal, experto compartido), FP8 para la tabla n-gram |
| Idiomas soportados | no disponible oficialmente; probado en ingles y aleman |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion lineal, un encoder de vision para tareas de imagen a texto y una capa MTP (multi-token prediction) para decodificacion especulativa. Esta variante cuantizada conserva intactos el router, los embeddings, el `lm_head`, la capa MTP y el encoder de vision, copiados directamente desde la release en BF16.

La cuantizacion se realizo con llm-compressor, calibrada sobre 512 conversaciones (256 en ingles de ultrachat_200k y 256 en aleman de oasst2), con todos los expertos viendo todos los tokens de calibracion. Los expertos enrutados usan NVFP4 y las partes de atencion y experto compartido usan FP8 con escalas de bloque de 128x128. La tabla n-gram es la version FP8 de Qwen. La receta completa esta en `recipe.yaml`. No se detalla el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes mediante encoder de vision integrado.
- Soporte de tool calling y function calling (parsers `qwen4` en vLLM).
- Soporte de razonamiento multi-paso y modo de razonamiento (reasoning parser `qwen4`).
- Capacidades multilingues: probado en ingles y aleman; cobertura completa no disponible.
- Decodificacion especulativa mediante capa MTP (no probada en esta variante).
- Tabla n-gram FP8 para decodificacion asistida por n-gramas con offload a disco.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, documentos) gracias a su encoder de vision y a una ventana de contexto probada de 32K tokens.
- Generacion de codigo en produccion: el soporte de tool calling y los parsers nativos de vLLM permiten integrarlo en pipelines de CI/CD para revision de codigo o generacion de parches con llamadas a herramientas externas.
- Despliegue en edge con Jetson AGX Thor: la cuantizacion NVFP4 y el offload de la tabla n-gram a disco permiten ejecutar el modelo con 21,9 GiB de memoria GPU en hardware embebido de NVIDIA.
- Asistentes con razonamiento multi-paso: el modo de razonamiento y la decodificacion especulativa MTP lo hacen adecuado para agentes que encadenan llamadas a herramientas y razonamiento intermedio.
- Procesamiento de documentos con imagenes: extraccion y razonamiento sobre formularios, facturas o graficos en flujos automatizados, aprovechando la entrada image-text-to-text.
- Servicio de inferencia de alto throughput: con 357,7 tokens/s a 32 peticiones concurrentes en Jetson AGX Thor, es viable para servir a multiples usuarios con vLLM y `--max-num-seqs 128`.
- Analisis multilingue en ingles y aleman: util para soporte o moderacion en entornos germanoparlantes, con una fidelidad del 89,2% respecto a BF16 en aleman.

## Benchmarks y rendimiento

Datos proporcionados por el autor, medidos en Jetson AGX Thor con los mismos flags de vLLM y sin decodificacion especulativa:

| Metrica | NVFP4 | NVFP4-FP8-Attn (este) | RadixArk NVFP4 (solo expertos) |
|---|---|---|---|
| Tokens/s de salida, 1 peticion | 53,2 | 48,2 | 38,9 |
| Tokens/s de salida, 32 peticiones | 376,5 | 357,7 | 348,3 |
| Mismo siguiente token que BF16, ingles | 87,9% | 91,8% | 92,3% |
| Mismo siguiente token que BF16, aleman | 85,4% | 89,2% | 89,7% |

La velocidad se midio con `vllm bench serve` con prompts aleatorios de 1.024 tokens. Las filas de coincidencia comparan cada posicion de token de 400 conversaciones reservadas con la eleccion top de BF16. El autor indica que anadira puntuaciones de benchmarks estandar (MMLU, HumanEval, GSM8K) mas adelante; no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 21,9 GiB de memoria GPU con `disk_offload` activado (la tabla n-gram de 20,5 GB queda en disco). Sin offload, la tabla n-gram requiere memoria adicional.
- GPU recomendadas: NVIDIA Jetson AGX Thor (probada), GPUs Blackwell con soporte nativo NVFP4; GPUs Hopper o Ada podrian requerir conversion o no soportar NVFP4 de forma nativa.
- Cabe en GPU de consumo: no confirmado; el requisito de 21,9 GiB supera la VRAM de la mayoria de GPUs consumer actuales (RTX 4090 tiene 24 GB, podria ser ajustado con offload).
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (Qwen4 no esta en una release estable de vLLM todavia); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,2 tokens/s con 1 peticion y 357,7 tokens/s con 32 peticiones en Jetson AGX Thor.
- Flags recomendados: `--kv-cache-dtype fp8`, `--attention-config.indexer_kv_dtype fp8`, `--engram-config '{"disk_offload": true}'`, `--max-num-seqs 128`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 (ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-FP8-Attn (este) | 40,7B totales | probado 32K | 91,8% | Apache-2.0 | Hugging Face (kenwaylabs) |
| kenwaylabs/Qwen4-35B-A3B-NVFP4 | 40,7B totales | probado 32K | 87,9% | Apache-2.0 | Hugging Face (kenwaylabs) |
| RadixArk NVFP4 (solo expertos) | 40,7B totales | no disponible | 92,3% | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (BF16) | 40,7B totales | no disponible | referencia | Apache-2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Solo se probo texto; las capacidades de vision del encoder no fueron validadas en esta variante cuantizada.
- La decodificacion especulativa MTP no se ha probado todavia.
- Solo se probo en una maquina (Jetson AGX Thor) y hasta 32K de contexto; el comportamiento a contextos mayores no esta validado.
- La fidelidad respecto a BF16 no es total: 91,8% en ingles y 89,2% en aleman, lo que implica divergencias en la generacion.
- Es una cuantizacion comunitaria no afiliada a Qwen; no hay garantias de soporte oficial.
- Qwen4 no esta en una release estable de vLLM, por lo que se requiere una imagen especifica (`vllm/vllm-openai:qwen4`).
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en esta variante.
- El offload de la tabla n-gram a disco anade dependencia de I/O y puede afectar la latencia en funcion del almacenamiento.
- Cobertura de idiomas no documentada oficialmente; solo se valido ingles y aleman.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Variante NVFP4 completa: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
