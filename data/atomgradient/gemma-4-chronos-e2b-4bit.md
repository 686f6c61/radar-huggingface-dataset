# AtomGradient/Gemma-4-Chronos-E2B-4bit

## Resumen

Gemma-4-Chronos-E2B-4bit es un paquete de pesos en formato safetensors de 4 bits derivado de google/gemma-4-E2B-it, adaptado por AtomGradient para su framework Chronos v0.6.16 de aprendizaje continuo en dispositivo. El modelo conserva de forma bit-exacta los pesos cuantizados del language model y elimina, a nivel binario de safetensors, los tensores redundantes de vision tower y audio tower (vision_tower.*, embed_vision.*, audio_tower.*, embed_audio.*), lo que da lugar a un paquete puramente textual de 2,6 GB de tamano de repositorio.

La relevancia del modelo radica en su integracion con Chronos, un sistema de memoria cognitiva y arbitraje latente que permite escribir y leer ledgers H/C cifrados entre familias de modelos (por ejemplo, Qwen3.5-Chronos-*) sin migracion y sin generacion de texto en el arbitraje Tier-2. Esta pensado para ejecucion local en Apple Metal y CPU SIMD mediante las librerias chronos-learn y chronos-infer.

La informacion publicada no detalla el numero de parametros totales ni activos del modelo base, la longitud de contexto ni los idiomas soportados; estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E2B-it); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantizacion MLX de origen, empaquetada en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4-bit) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de google/gemma-4-E2B-it, cuyo origen de cuantizacion es mlx-community/gemma-4-e2b-it-4bit (4-bit MLX). Sobre esa base, AtomGradient aplica un proceso de stripping binario a nivel de safetensors que elimina los tensores de las torres de vision y audio (vision_tower.*, embed_vision.*, audio_tower.*, embed_audio.*) conservando el 100 % de los pesos cuantizados del language model (language_model.model.*) de forma bit-exacta. El resultado es un paquete de solo texto orientado a inferencia en Apple Metal y CPU SIMD.

La capa diferencial del paquete es el puente continuo de manifold de roles firmado 0x1c9 (VSP1), denominado chronos_coupling.v9rk, que habilita el aprendizaje continuo bajo Chronos v0.6.16. Este puente permite que los ledgers cognitivos H/C cifrados, escritos por modelos de otra familia como Qwen3.5-Chronos-*, se abran directamente bajo Gemma-4-Chronos-E2B-4bit sin migracion, y que el arbitraje Tier-2 opere en espacio latente con tier2_generated_text_tokens == 0. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto puro en 4 bits: el paquete conserva integramente el language model de Gemma-4-E2B-it.
- Memoria persistente y recuperacion de hechos mediante la API ChronosBrain (metodos remember y ask con respuesta en .answer).
- Aprendizaje continuo en dispositivo con ledgers cognitivos H/C cifrados.
- Interoperabilidad entre familias: los ledgers escritos por Qwen3.5-Chronos-* se abren directamente sin migracion.
- Arbitraje latente Tier-2 sin generacion de texto (tier2_generated_text_tokens == 0).
- Ejecucion local en Apple Metal y CPU SIMD.
- Capacidades de vision y audio: no disponibles en este paquete (tensores eliminados deliberadamente).
- Soporte de tool calling, function calling, agentes multi-paso y modo thinking: no disponible en la informacion publicada.

## Casos de uso

- Asistente personal con memoria persistente en local: usando ChronosBrain.open con un state_dir, el modelo almacena hechos del usuario (por ejemplo, puertos, configuraciones, preferencias) mediante remember y los recupera con ask, sin salir del dispositivo y con cuantizacion 4-bit.
- Ejecucion en portatiles Apple Silicon sin GPU dedicada: al soportar Apple Metal y CPU SIMD con un repo de 2,6 GB, es adecuado para inferencia local en equipos con memoria unificada limitada.
- Migracion de memoria entre modelos: un flujo que escribe ledgers H/C con Qwen3.5-Chronos-* y los reabre con Gemma-4-Chronos-E2B-4bit sin migracion permite cambiar de modelo base manteniendo el estado cognitivo acumulado.
- Agentes de bajo consumo con arbitraje latente: el arbitraje Tier-2 sin generacion de texto reduce el coste de tokens en la toma de decisiones intermedias, util en pipelines donde solo la respuesta final requiere texto.
- Prototipado de investigacion en aprendizaje continuo: el puente chronos_coupling.v9rk y las etiquetas continual-learning lo hacen adecuado para experimentos de memoria a largo plazo en modelos de lenguaje pequenos.
- Despliegue de solo texto en entornos sin necesidad multimodal: al eliminar las torres de vision y audio, el paquete reduce el tamano en disco y la superficie de carga para casos donde solo se requiere el language model.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 2,6 GB en cuantizacion 4-bit, lo que orienta a un consumo de memoria del orden de esa cifra mas overhead de runtime (estimacion no confirmada por el autor).
- GPU recomendadas: no disponibles; el autor indica soporte para Apple Metal (Apple Silicon) y CPU SIMD.
- Cabe en GPU consumer: no confirmado; el soporte declarado es Apple Metal y CPU, no CUDA.
- Opciones de despliegue: chronos-learn y chronos-infer (pip), con descarga via hf download; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-Chronos-E2B-4bit | no disponible | no disponible | Apache-2.0 | safetensors 4-bit | Solo texto, integracion Chronos, Apple Metal/CPU |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible en la informacion | no disponible | Modelo base original |
| mlx-community/gemma-4-e2b-it-4bit | no disponible | no disponible | no disponible en la informacion | MLX 4-bit | Origen de la cuantizacion |

No se dispone de datos suficientes para comparar rendimiento, contexto ni parametros con alternativas de la misma categoria.

## Limitaciones y advertencias

- El paquete elimina las torres de vision y audio: no soporta entrada multimodal.
- No se han publicado datos de parametros, contexto, idiomas ni benchmarks; la evaluacion de calidad queda pendiente.
- El alcance del recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Depende de las librerias propietarias del ecosistema Chronos (chronos-learn, chronos-infer) y del puente firmado chronos_coupling.v9rk; no es un checkpoint generico utilizable con runtimes estandar.
- El soporte declarado se limita a Apple Metal y CPU SIMD; no se menciona CUDA.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones indicadas en NOTICE.md y LICENSE-weights.txt.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E2B-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Cuantizacion MLX de origen: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
