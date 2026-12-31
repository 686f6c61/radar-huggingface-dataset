# Egzakta/Kvark-Sparkle-2.2-35B-A3B-DFlash2

## Resumen

Kvark-Sparkle-2.2-35B-A3B-DFlash2 es un draft model (borrador especulativo) de tipo DFlash-2, desarrollado por Egzakta y ajustado sobre el modelo base Kvark-Sparkle-2.2-35B-A3B (familia Qwen4, arquitectura MoE con 35B de parametros totales y A3B de parametros activos). No es un modelo generativo autonomo, sino un "sidecar" opcional que acelera la decodificacion del modelo principal mediante decodificacion especulativa en vLLM, SGLang y llama.cpp.

Su relevancia radica en que ofrece una alternativa Apache 2.0 al drafter DFlash-2 estandar de Qwen4, con una longitud de aceptacion ligeramente superior (2,85 a 2,90 tokens por paso). En despliegues con tensor parallelism multi-GPU o en escenarios sensibles a la latencia, puede superar en rendimiento efectivo al mecanismo MTP-3 integrado en los pesos del modelo base.

El repositorio pesa 0,8 GB y los metadatos del Hub indican 395.158.784 parametros. Se distribuye como un unico conjunto de pesos safetensors para transformers, con soporte documentado para vLLM, SGLang y llama.cpp (archivos GGUF `F16` y `Q8_0` publicados en el repositorio GGUF de la familia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (draft model para decodificacion especulativa), ajustado sobre un modelo Qwen4 MoE |
| Parametros totales | 395.158.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo vLLM del modelo base usa `--max-model-len 131072`) |
| Tipos de cuantizacion | Safetensors (repo principal); GGUF `Q8_0` y `F16` para draft en llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2, un componente especulativo disenado para proponer secuencias de tokens candidatas que el modelo objetivo (Kvark-Sparkle-2.2-35B-A3B-FP8) verifica en paralelo. El modelo base pertenece a la familia Qwen4 con arquitectura MoE (35B totales, A3B activos); el drafter fue ajustado especificamente sobre esa arquitectura, segun la model card, para superar la velocidad de borrador del DFlash-2 estandar de Qwen4.

El mecanismo DFlash-2 se integra en vLLM mediante `--speculative-config` con `num_speculative_tokens` configurable (7 en el ejemplo), y en SGLang con `--speculative-dflash-block-size 8` y verificacion por bloques. En llama.cpp requiere `llama.cpp >= PR #33695` y el flag `--spec-type draft-dflash2`. La model card reporta una longitud de aceptacion de 2,85 a 2,90 tokens por paso. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion especulativa de tokens: produce borradores que el modelo objetivo verifica, con longitud de aceptacion de 2,85 a 2,90 tokens por paso.
- Aceleracion de inferencia en vLLM, SGLang y llama.cpp mediante mecanismos DFlash-2.
- Compatibilidad con pipelines de razonamiento y tool calling del modelo base (el ejemplo de vLLM usa `--reasoning-parser qwen4`, `--enable-auto-tool-choice` y `--tool-call-parser qwen4`).
- Soporte de bloques de verificacion en SGLang (`--speculative-use-block-verification`) y linear replay SSM especulativo (`--speculative-use-linear-replayssm-spec`).
- El drafter en si no incorpora capacidades generativas independientes: su salida solo es util como entrada de un decodificador especulativo.
- Capacidades multilingues: no disponible (el modelo base no declara idiomas en los metadatos).

## Casos de uso

- Servicio de inferencia de baja latencia en vLLM: configurar el drafter con `num_speculative_tokens=7` para reducir el tiempo por token en peticiones interactivas atendidas por Kvark-Sparkle-2.2-35B-A3B-FP8.
- Despliegue multi-GPU con tensor parallelism: segun la model card, el DFlash-2 entrenado supera al DFlash-2 estandar de Qwen4 en longitudes de aceptacion y es la opcion recomendada cuando el rendimiento de MTP-3 integrado no escala con el paralelismo.
- Serving con SGLang para cargas concurrentes: activar `--speculative-algorithm DFLASH` con block size 8 para amortizar el coste del borrador en escenarios con batching.
- Inferencia local en llama.cpp: combinar el modelo cuantizado dinamico `UD-Q4_K_XL` con el draft `Q8_0` o `F16` para acelerar generacion en GPUs con VRAM limitada.
- Escenarios sensibles a latencia donde la longitud de aceptacion importa mas que el throughput bruto: el modelo base con MTP-3 rinde mas en un solo H200 (457 tok/s a c=1 frente a 446 tok/s), pero DFlash-2 incrementa la aceptacion por paso.
- Evaluacion comparativa de mecanismos de decodificacion especulativa: permite medir DFlash-2 frente a MTP-3 y al DFlash-2 stock de Qwen4 en el mismo modelo objetivo.

## Benchmarks y rendimiento

La model card publica una tabla de throughput en 1x H200 con pesos FP8 del modelo base:

| Modo | c=1 | c=4 | c=8 | c=32 |
|---|---:|---:|---:|---:|
| Sin especulacion | 279 tok/s | 812 tok/s | 1.221 tok/s | 2.435 tok/s |
| DFlash-2 stock de Qwen4 | 442 tok/s | 1.143 tok/s | 1.699 tok/s | 3.209 tok/s |
| Sparkle 2.2 DFlash-2 (este repo) | 446 tok/s | 1.172 tok/s | 1.708 tok/s | 3.207 tok/s |
| MTP-3 integrado (en pesos FP8) | 457 tok/s | 1.187 tok/s | 1.876 tok/s | 3.962 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este drafter en la informacion disponible. Los datos completos del modelo base estan en el repositorio BF16.

## Requisitos de hardware

- VRAM estimada para inferencia del drafter: el repositorio ocupa 0,8 GB en safetensors; los pesos GGUF `Q8_0` y `F16` del draft residen en el repositorio GGUF. El modelo objetivo (Kvark-Sparkle-2.2-35B-A3B-FP8, 35B totales / A3B activos) domina los requisitos de memoria.
- GPU recomendadas: las mediciones publicadas se realizaron en 1x H200. La model card recomienda DFlash-2 para configuraciones de tensor parallelism multi-GPU.
- Cabe en GPU consumer: el drafter si (0,8 GB), pero el modelo objetivo de 35B MoE con contexto de 131.072 tokens depende de cuantizacion; con GGUF `UD-Q4_K_XL` desde llama.cpp puede desplegarse en GPUs consumer de gran memoria, aunque no hay mediciones publicadas por GPU.
- Opciones de despliegue: vLLM, SGLang y llama.cpp (>= PR #33695). Existen formatos MLX 4/6/8-bit y GGUFs dinamicos en los repositorios hermanos.
- Latencia y throughput: hasta 446 tok/s en H200 a concurrencia 1 y 3.207 tok/s a concurrencia 32 con este drafter sobre el modelo objetivo FP8.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en 1x H200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kvark-Sparkle-2.2-35B-A3B-DFlash2 | Drafter DFlash-2 | 395,16 M | no disponible | 446 tok/s (c=1), 3.207 tok/s (c=32) | Apache 2.0 | HF, vLLM, SGLang, llama.cpp |
| DFlash-2 stock de Qwen4 | Drafter DFlash-2 | no disponible | no disponible | 442 tok/s (c=1), 3.209 tok/s (c=32) | no disponible | vLLM, SGLang |
| MTP-3 integrado en Kvark-Sparkle-2.2-35B-A3B-FP8 | Multi-token prediction dentro del modelo | incluido en el modelo base | 131.072 (ejemplo vLLM) | 457 tok/s (c=1), 3.962 tok/s (c=32) | Apache 2.0 | incluido en pesos FP8 |

## Limitaciones y advertencias

- El modelo es un drafter especulativo: no genera respuestas utiles por si solo y requiere emparejarlo con Kvark-Sparkle-2.2-35B-A3B-FP8 o compatible.
- Los datos de rendimiento se limitan a 1x H200 con pesos FP8; el rendimiento en multi-GPU tensor parallelism o con GGUFs no esta cuantificado en la model card.
- El MTP-3 integrado rinde mas en un solo H200, por lo que el uso de este drafter solo es beneficioso en escenarios concretos.
- La longitud de contexto maxima compatible no se documenta para el drafter; el ejemplo de vLLM del modelo base usa 131.072 tokens sin garantizar que el drafter la soporte.
- Los metadatos de idiomas no estan disponibles, por lo que no se puede confirmar el soporte multilingue del drafter.
- El drafter debe coincidir con la arquitectura y cuantizacion del modelo objetivo; mezclar versiones puede invalidar la aceptacion.
- No hay mediciones publicadas de sesgo, alucinacion o calidad generativa propias del drafter; esas evaluaciones corresponden al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-DFlash2
- Modelo base BF16: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B
- Modelo base FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-FP8
- GGUF (incluye draft `Q8_0` y `F16`): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF
- MLX 4-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-4bit
- MLX 6-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-6bit
- MLX 8-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit
