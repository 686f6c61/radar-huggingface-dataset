# kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn

## Resumen

Qwen4-35B-A3B-NVFP4-FP8-Attn es una cuantizacion comunitaria del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario kenwaylabs en Hugging Face. Se trata de una variante de pesos comprimidos que combina NVFP4 (formato de 4 bits de NVIDIA) para los expertos enrutados del bloque MoE y FP8 para la atencion, la atencion lineal y el experto compartido, manteniendo en BF16 el router, los embeddings, el `lm_head`, la capa MTP y el codificador de vision. El objetivo es reducir la huella de memoria y el ancho de banda de lectura de pesos sin alejarse demasiado de la precision de BF16.

El modelo base es un transformer con mezcla de expertos (MoE) de 40.717.134.483 parametros totales y 3 mil millones de parametros activos por token (de ahi el sufijo A3B), con capacidad de procesamiento de imagen y texto (pipeline `image-text-to-text`). Esta cuantizacion concreta esta pensada para servir con vLLM y un contenedor especifico, dado que Qwen4 aun no esta integrado en una release estable de vLLM.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal MoE de ~40B con un consumo de pesos de 21,9 GiB en GPU (frente a los 6,7 GB por token leidos en BF16, que bajan a 3,8 GB por token), lo que lo hace viable en GPUs de gama alta de consumo o profesional con suficiente VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), atencion lineal hibrida, capa MTP y codificador de vision; pipeline image-text-to-text |
| Parametros totales | 40.717.134.483 |
| Parametros activos | 3 mil millones (sufijo A3B) |
| Longitud de contexto | no disponible (probado hasta 32K en la model card) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, atencion lineal, experto compartido), BF16 (router, embeddings, lm_head, capa MTP, codificador de vision) |
| Idiomas soportados | no disponible (se probaron ingles y aleman en los benchmarks) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atencion lineal hibrida, una capa de prediccion multi-token (MTP) y un codificador de vision que lo habilita para tareas image-text-to-text. Esta cuantizacion no reentrena el modelo: aplica compresion de pesos mediante `compressed-tensors` y `llm-compressor`, dejando los expertos enrutados en NVFP4 y los componentes mas sensibles (atencion, atencion lineal y experto compartido) en FP8 para preservar precision. Los elementos criticos para la estabilidad numerica (router, embeddings, `lm_head`, capa MTP y vision encoder) permanecen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La model card indica que la decodificacion especulativa MTP no fue probada en esta cuantizacion. El autor reporta que la tabla de n-gramas de 20,5 GB puede mantenerse en disco mediante `disk_offload`, reduciendo el uso de VRAM a 21,9 GiB.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activable segun la model card.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias al codificador de vision conservado en BF16.
- Soporte de tool calling y function calling: la configuracion de vLLM incluye `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento `qwen4`.
- Capacidades multilingues: se evaluaron respuestas en ingles y aleman (GPQA, MMLU-ProX, MGSM).
- Decodificacion especulativa MTP disponible en el modelo base, aunque no validada en esta cuantizacion.
- Cuantizacion optimizada para inferencia de alto rendimiento con vLLM.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens (probado), combinando texto e imagenes de tickets o capturas, y con soporte de tool calling para consultar sistemas internos.
- Asistencia multimodal en soporte tecnico: al conservar el codificador de vision en BF16, permite interpretar capturas de pantalla o diagramas enviados por el usuario y responder con instrucciones textuales.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o consulta de APIs externas.
- Agentes autonomos multi-paso: el modo de razonamiento y el parser de razonamiento facilitan cadenas de decision con llamadas a herramientas, adecuado para orquestacion de tareas.
- Despliegue en infraestructura con VRAM limitada: con 21,9 GiB de pesos en GPU y KV cache en FP8, es viable en GPUs profesionales de 24-48 GB, reduciendo coste frente a BF16.
- Procesamiento de documentos con imagen y texto: extraccion de informacion de facturas, formularios o capturas combinando vision y generacion de texto en un solo modelo.
- Razonamiento matematico multilingue: los resultados en MGSM en aleman (92,0) sugieren utilidad en tareas aritmeticas con formato numerico localizado.

## Benchmarks y rendimiento

Resultados reportados por el autor en subconjuntos pequenos, con thinking activado y hasta 30K tokens por respuesta. Las diferencias de pocos puntos se consideran ruido segun la propia model card.

| Benchmark | BF16 | NVFP4 | NVFP4-FP8-Attn (este) | RadixArk NVFP4 |
|---|---|---|---|---|
| GPQA Diamond, ingles (40) | 77,5 | 70,0 | 75,0 | 75,0 |
| GPQA Diamond, aleman (40) | 87,5 | 80,0 | 87,5 | 82,5 |
| MMLU-Pro (70) | 82,9 | 81,4 | 78,6 | 81,4 |
| MMLU-ProX, aleman (70) | 74,3 | 72,9 | 74,3 | 74,3 |
| MGSM, aleman (50) | 94,0 | 92,0 | 92,0 | 92,0 |
| Correctas de 270 | 223 | 214 | 218 | 218 |

Rendimiento de inferencia (misma maquina, mismas flags de vLLM, sin decodificacion especulativa):

| Metrica | NVFP4 | NVFP4-FP8-Attn (este) | RadixArk NVFP4 |
|---|---|---|---|
| Tokens/s de salida, 1 peticion | 53,2 | 48,2 | 38,9 |
| Tokens/s de salida, 32 peticiones | 376,5 | 357,7 | 348,3 |
| Mismo siguiente token que BF16, ingles | 87,9% | 91,8% | 92,3% |
| Mismo siguiente token que BF16, aleman | 85,4% | 89,2% | 89,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: 21,9 GiB de pesos en GPU con `disk_offload` activado (la tabla de n-gramas de 20,5 GB se mantiene en disco). Sin `disk_offload`, el requisito de VRAM aumenta considerablemente.
- GPUs recomendadas: A100 (40/80 GB), H100, L40S y GPUs profesionales con al menos 24-48 GB de VRAM para margen de KV cache.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas (por ejemplo RTX 4090 de 24 GB) siempre que se use `disk_offload` y se limite la longitud de contexto; el margen para KV cache es ajustado.
- Opciones de despliegue: vLLM mediante la imagen `vllm/vllm-openai:qwen4` (Qwen4 aun no esta en una release estable). No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 48,2 tokens/s de salida con 1 peticion y 357,7 tokens/s con 32 peticiones, medidos con `vllm bench serve` y prompts aleatorios de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (270 correctas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (base) | 40,7B totales / 3B activos | no disponible | 223 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (kenwaylabs) | 40,7B totales / 3B activos | no disponible | 214 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4-FP8-Attn (este) | 40,7B totales / 3B activos | no disponible | 218 | Apache-2.0 | Hugging Face |
| RadixArk NVFP4 (expertos solo) | 40,7B totales / 3B activos | no disponible | 218 | no disponible | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria fuera de las variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- Cuantizacion comunitaria no afiliada a Qwen; no cuenta con validacion oficial del equipo del modelo base.
- Solo se probaron tareas de texto en una maquina y hasta 32K de contexto; el rendimiento multimodal no fue evaluado en la model card.
- La decodificacion especulativa MTP no fue probada en esta variante.
- Los benchmarks se realizaron sobre subconjuntos muy pequenos (40-70 preguntas), por lo que las diferencias de pocos puntos no son estadisticamente significativas.
- Qwen4 no esta integrado en una release estable de vLLM; requiere la imagen `vllm/vllm-openai:qwen4`, lo que limita la portabilidad y el soporte.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Idiomas soportados no documentados; las evaluaciones se limitaron a ingles y aleman.
- El uso de `disk_offload` para la tabla de n-gramas anade dependencia de almacenamiento local y puede afectar a la latencia.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda validar el comportamiento del modelo cuantizado en el dominio de produccion antes de desplegarlo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Variante NVFP4 completa: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio vLLM: https://github.com/vllm-project/vllm
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
