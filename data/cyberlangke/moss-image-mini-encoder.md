# cyberlangke/moss-image-mini-encoder

## Resumen
MOSS-Image Mini Encoder es un conjunto de adaptadores de codificador de texto desarrollados por el usuario cyberlangke para sustituir el codificador de texto Qwen3.5-9B que utiliza por defecto el pipeline de generación de imagen MOSS-Image. La propuesta consiste en reemplazar ese modelo de 9B por codificadores mucho más pequeños —Qwen3.5-0.8B, Qwen3.5-2B, Qwen3.5-4B, Gemma3-270M y LFM2-350M— mediante proyecciones lineales por token y LoRA de rango 32, de modo que las representaciones internas se alineen con las que espera el bloque DiT de MOSS-Image (4096 dimensiones).

El repositorio no contiene un modelo generativo nuevo, sino adaptadores y pesos derivados: proyecciones de 6 derivaciones (taps) de capas concretas del transformer, LoRA de texto, directorios `merged/` en bf16 con los LoRA ya fusionados en el tronco y ficheros cuantizados int8 y w4a8 listos para ComfyUI. El objetivo práctico es reducir de forma drástica los requisitos de memoria y el tiempo de codificación de texto en flujos de trabajo de generación de imagen, manteniendo la compatibilidad con el `text_embedder` oficial mediante una pérdida funcional.

El proyecto es relevante ahora porque la generación de imagen en local sigue estando limitada por el codificador de texto, y la combinación de destilación funcional, LoRA y cuantización w4a8 permite ejecutar el pipeline completo en GPU de consumo. El repositorio ocupa 18,6 GB, tiene licencia Apache 2.0 y declara soporte de chino e inglés (LFM2-350M solo inglés).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyeccion lineal multi-tap sobre codificadores de texto transformer (Qwen3.5, Gemma3-270M, LFM2-350M) con LoRA rank 32 / alpha 32 |
| Parametros totales | No disponible como cifra unica; troncos base de 270M (Gemma3), 350M (LFM2), 0.8B, 2B y 4B (Qwen3.5), mas adaptadores de 14,5-48,1 MiB cada uno |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, int8 (`int8_tensorwise`), w4a8 (`asym_w4a8_int8`) |
| Idiomas soportados | Chino (zh) e ingles (en); LFM2-350M solo ingles |
| Licencia | Apache 2.0 (los pesos base siguen su licencia original) |
| Formato de pesos | safetensors (adaptadores, LoRA, merged bf16 HF, ficheros int8 y w4a8 para ComfyUI) |

## Arquitectura y entrenamiento
El mecanismo es una destilacion funcional: el estudiante mantiene su tronco de texto original y aprende una proyeccion lineal por token que mapea los estados ocultos de 6 derivaciones (taps) seleccionadas de capas concretas del transformer al espacio de 4096 dimensiones que espera el `text_embedder` de MOSS-Image. En Qwen3.5-0.8B los taps son las capas 0, -2, -4, -8, -12 y -18 (6 x 1024 = 6144 dimensiones); en Gemma3-270M son 0, -2, -4, -6, -9 y -14 (6 x 640 = 3840 dimensiones); en LFM2-350M son 0, -2, -4, -6, -8 y -12 (6 x 1024 = 6144 dimensiones). La salida se alinea con la del `text_embedder` oficial mediante una perdida funcional de coseno y error L2 relativo.

El entrenamiento de las versiones LoRA se realizo sobre 582.603 prompts y 21.517.540 tokens de texto durante 1 epoca: para Qwen3.5-0.8B, 3.424 pasos en bf16 con dos GPU, con LoRA de rango 32 / alpha 32 en el tronco de texto entrenado de forma conjunta con la proyeccion y fusionado despues en el tronco. Las proyecciones puras alternativas (`proj_linear.safetensors`) se estimaron con Ridge sobre 20.934.937 tokens sin LoRA. Las versiones antiguas de proyeccion lineal presentan valores de coseno en el conjunto de validacion de 6.374.951 tokens que van de 0,84997 (0.8B w4a8) a 0,89692 (4B w4a8), con relL2 entre 0,5268 y 0,4422.

## Capacidades
- Codificacion de texto para generacion de imagen: transforma prompts en incrustaciones compatibles con el `text_embedder` del DiT de MOSS-Image.
- Sustitucion de codificador pesado: permite cambiar Qwen3.5-9B por modelos de 270M a 4B con adaptadores especificos.
- Integracion nativa con ComfyUI mediante el nodo `MossCLIPLoader`, tanto en modo hook LoRA como en modo merged cuantizado.
- Carga en Hugging Face / transformers: los directorios `merged/` se cargan con `AutoModelForCausalLM.from_pretrained` (clase `Qwen3_5ForCausalLM` en el caso de Qwen3.5).
- Soporte de cuantizacion int8 y w4a8 con ficheros pre-generados para ComfyUI (`comfy_kitchen`).
- Multilingue limitado: chino e ingles; LFM2-350M solo admite prompts en ingles.
- No incluye generacion de texto como caso de uso; el modelo se emplea como codificador, no como chatbot.
- No se declara soporte de tool calling, agentes, vision ni audio.

## Casos de uso
- Generacion de imagen en local con GPU de consumo: sustituir Qwen3.5-9B por Qwen3.5-0.8B merged en w4a8 (755,4 MiB) reduce el peso del codificador a menos de 1 GB y permite ejecutar el pipeline en tarjetas de 12-16 GB.
- Despliegue en ComfyUI para estudios y creadores: los ficheros int8 y w4a8 se colocan directamente en `ComfyUI/models/text_encoders/` y se asocian al adaptador `lora_linear.safetensors`, sin necesidad de cuantizar manualmente.
- Optimizacion de latencia en hornadas de imagenes: al recortar el tronco de 9B a 0,8B se reduce el coste de codificacion de prompt en cada peticion, util en generacion por lotes o servicios de alto volumen.
- Evaluacion comparativa de codificadores de texto para pipelines DiT: el repositorio ofrece cinco estudiantes (270M, 350M, 0.8B, 2B y 4B) con sus adaptadores, lo que permite medir el compromiso entre fidelidad de incrustaciones y uso de memoria.
- Integracion en flujos programaticos con transformers: cargar `qwen3.5-0.8b/merged/` con `AutoModelForCausalLM.from_pretrained` y aplicar el adaptador `lora_linear.safetensors` en Python para construir un codificador personalizado.
- Investigacion sobre destilacion funcional de codificadores de texto: el repositorio incluye codigo de cuantizacion (`src/scripts/quantize_encoder.py`) y documentacion de benchmark, util como referencia replicable.
- Pruebas de prompts multilingues zh/en en generacion de imagen: Qwen3.5-0.8B LoRA y Gemma3-270M admiten ambos idiomas; LFM2-350M queda restringido a ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de fidelidad de incrustaciones frente al `text_embedder` oficial:

| Adaptador | Estudiante | Cuantizacion | cos (validacion) | relL2 |
|---|---|---|---:|---:|
| `qwen3.5-0.8b/linear.safetensors` | 0.8B | bf16 | 0.85192 | 0.5237 |
| `qwen3.5-0.8b/int8_linear.safetensors` | 0.8B | int8 | 0.85169 | 0.5241 |
| `qwen3.5-0.8b/w4a8_linear.safetensors` | 0.8B | w4a8 | 0.84997 | 0.5268 |
| `qwen3.5-2b/linear.safetensors` | 2B | bf16 | 0.87478 | 0.4846 |
| `qwen3.5-2b/int8_linear.safetensors` | 2B | int8 | 0.87474 | 0.4846 |
| `qwen3.5-2b/w4a8_linear.safetensors` | 2B | w4a8 | 0.87326 | 0.4873 |
| `qwen3.5-4b/w4a8_linear.safetensors` | 4B | w4a8 | 0.89692 | 0.4422 |

Las metricas se evaluaron en un conjunto de validacion de 6.374.951 tokens y corresponden a los adaptadores de proyeccion lineal antiguos. No se publican cifras equivalentes para las versiones LoRA de Gemma3-270M y LFM2-350M en la informacion disponible.

## Requisitos de hardware
- Inferencia en bf16: Qwen3.5-0.8B merged ocupa 1,42 GiB; Gemma3-270M merged 511,4 MiB; LFM2-350M merged 676,1 MiB.
- Inferencia cuantizada: Qwen3.5-0.8B merged en int8 ocupa 962,7 MiB y en w4a8 755,4 MiB; Qwen3.5-2B w4a8 ocupa 2,38 GB; Qwen3.5-4B w4a8 ocupa 3,84 GB.
- Adaptadores: los ficheros de proyeccion y LoRA anaden entre 14,5 y 48,1 MiB cada uno, margen despreciable frente al tronco.
- GPU recomendadas: no se especifican. Por volumen de pesos, Qwen3.5-0.8B merged en w4a8 cabe en cualquier GPU de 8 GB o superior junto con el resto del pipeline; Qwen3.5-2B y 4B requieren mas VRAM para el DiT y el VAE asociados.
- Cabe en GPU de consumo: si, al menos la variante 0.8B en w4a8; las variantes 2B y 4B son mas exigentes y su viabilidad depende de la VRAM restante que deje libre el DiT.
- Opciones de despliegue: ComfyUI (nodo `MossCLIPLoader` en modo hook LoRA o merged), Hugging Face transformers (`AutoModelForCausalLM.from_pretrained` con los directorios `merged/`) y cuantizacion con `src/scripts/quantize_encoder.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Aspecto | MOSS-Image Mini Encoder (0.8B LoRA) | Codificador oficial MOSS-Image (Qwen3.5-9B) | Gemma3-270M LoRA | LFM2-350M LoRA |
|---|---|---|---|---|
| Parametros del tronco | 0,8B | 9B | 270M | 350M |
| Dimension de salida | 4096 (proyeccion de 6 taps) | 4096 | 4096 (proyeccion de 6 taps) | 4096 (proyeccion de 6 taps) |
| Cuantizaciones | bf16, int8, w4a8 | no disponible | bf16 (merged) | bf16 (merged) |
| Idiomas | zh, en | no disponible | zh, en | solo en |
| Licencia | Apache 2.0 | no disponible | Apache 2.0 | Apache 2.0 |
| Uso como reemplazo directo | Si, con adaptador | Referencia | Si, con adaptador | Si, con adaptador |
| Fidelidad frente al oficial | no disponible para LoRA | Referencia (1,0) | no disponible | no disponible |

## Limitaciones y advertencias
- Los adaptadores estan acoplados al `text_embedder` y al DiT de MOSS-Image; no son codificadores de texto generales y no deben usarse como modelo de lenguaje.
- Los adaptadores heredan la calidad del mapeo de 6 taps hacia 4096 dimensiones: la fidelidad de coseno de las proyecciones lineales antiguas se queda entre 0,85 y 0,90, con relL2 de 0,44 a 0,53, lejos de una igualdad exacta.
- El ajuste de cuantizacion importa: los adaptadores antiguos deben coincidir en tamano de estudiante y formato de cuantizacion; para usuarios de cuantizacion se recomienda usar los ficheros merged ya generados.
- En w4a8 se ha observado una deriva leve de glifos en rotulos con texto; el modo int8 se acerca mas a bf16.
- El tronco LFM2-350M solo admite prompts en ingles, lo que limita su uso en entornos multilingues.
- No se han publicado benchmarks estandar ni evaluaciones de sesgo; el riesgo de alucinacion del generador de imagen depende del pipeline completo, no solo de este codificador.
- Los pesos base conservan su licencia original; el directorio `merged/` de Qwen3.5 incluye el tokenizador y el config del modelo original.
- El repositorio pesa 18,6 GB, lo que puede ser un obstaculo para descargas en entornos con ancho de banda limitado; los ficheros individuales de inferencia son mucho menores.
- No se especifican longitudes de contexto ni tamano de vocabulario en la informacion disponible; los prompts muy largos pueden verse truncados segun el tronco base.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cyberlangke/moss-image-mini-encoder
- Codigo y nodos de ComfyUI: https://github.com/1cyberlangke1/moss-image-mini-encoder
- Documento de benchmark: https://github.com/1cyberlangke1/moss-image-mini-encoder/blob/main/docs/benchmark.md
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Gemma3-270M: https://huggingface.co/google/gemma-3-270m
- Modelo base LFM2-350M: https://huggingface.co/LiquidAI/LFM2-350M
