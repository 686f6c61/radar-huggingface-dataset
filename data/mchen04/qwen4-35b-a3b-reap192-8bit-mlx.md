# mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX

## Resumen
Este repositorio contiene una cuantizacion en 8 bits del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y lenguaje desarrollado por Alibaba Qwen. La ficha corresponde a una edicion derivada publicada por el usuario mchen04, pensada especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-vlm. El checkpoint aplica una poda de saliencia REAP que conserva 192 expertos y cuantiza los pesos a 8 bits con grupo de 64, reduciendo el peso residente a 27,51 GiB frente a los 105,84 GiB del BF16 original.

La innovacion principal del build es la gestion de la tabla PLE (n-gramas) fuera de la memoria GPU cableada: el autor la almacena en un fichero externo con mmap (`ple-store.json`, 21,46 GiB) referenciado desde `text_config.ple_storage`. Esto permite cargar el modelo en un Mac de 24 GiB de memoria unificada mediante un cargador de memoria acotada, con un pico medido de 9,35 GiB. Es relevante ahora porque demuestra que un MoE de vision-lenguaje de gran tamano puede operar en hardware de consumo Apple con cuantizacion agresiva y poda de expertos, aunque a costa de velocidades de decodificacion muy bajas (1,7-2,3 tok/s).

El modelo base Qwen4-35B-A3B tiene 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, lo que explica su eficiencia computacional. Este checkpoint concreto reporta 27.425.871.763 parametros en safetensors tras la poda. La licencia es Apache-2.0, lo que facilita el uso comercial, aunque las limitaciones de rendimiento en hardware de consumo deben considerarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (qwen4_moe) |
| Parametros totales | 27.425.871.763 (tras poda REAP192) |
| Parametros activos | no disponible (modelo base declarado como A3B, ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con PLE externo en `ple-store.json` |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales de imagen-texto. Este checkpoint deriva del modelo original mediante dos transformaciones: una poda de saliencia REAP que retiene 192 expertos (seleccionados con 96 muestras de calibracion procedentes de `gsm8k_train`, `wikitext2_train` y `mbpp_train`, semilla 42, usando norma de activacion ponderada por router) y una cuantizacion MLX de 8 bits con grupo de 64. El manifest de poda se conserva en `reap_manifest.json`.

La innovacion tecnica destacable es el almacenamiento externo de la tabla PLE mediante mmap, referenciada desde `text_config.ple_storage`, que evita que los 21,46 GiB de la tabla n-gramas ocupen memoria GPU cableada. El autor no documenta en la model card el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card upstream de Qwen. El proceso de reconstruccion y verificacion es reproducible mediante los scripts `reproduce.py` y el directorio `recipe/`.

## Capacidades
- Generacion de texto y razonamiento en lenguaje natural.
- Comprension de imagenes y respuesta a preguntas visuales (pipeline image-text-to-text).
- Cuantizacion 8-bit con preservacion de capacidades de texto y vision segun el autor.
- Soporte de inferencia en Apple Silicon mediante mlx-vlm.
- Carga con memoria acotada en Macs de 24 GiB mediante el loader `run_bounded.py`.
- Compatibilidad con prompts multimodales via `--image` en el script de ejemplo.
- No se documenta en la model card soporte explicito de tool calling, function calling, agentes multi-paso ni modo thinking.

## Casos de uso
- Prototipado local en Mac: desarrolladores con un M4 Mac mini de 24 GiB pueden ejecutar un MoE de vision-lenguaje sin GPU dedicada, usando el cargador de memoria acotada y asumiendo velocidades de 1,7-2,3 tok/s.
- Experimentacion con cuantizacion y poda: investigadores que estudien el impacto de REAP y de la cuantizacion 8-bit sobre calidad y latencia pueden usar este checkpoint junto con los builds de la coleccion (4-bit, 6-bit, BF16) para comparar.
- Evaluacion de vision en hardware de consumo: el modelo responde a preguntas sobre imagenes, lo que permite probar pipelines de image-text-to-text en local sin infraestructura cloud.
- Reproducibilidad de tecnicas de compresion: el autor incluye `reproduce.py` y `recipe/`, lo que facilita replicar la inferencia y la verificacion de reconstruccion en entornos controlados.
- Docencia y formacion: el bajo pico de memoria (9,35 GiB) permite demostrar el funcionamiento interno de un MoE multimodal en aulas con hardware Apple.
- Investigacion sobre almacenamiento externo de tablas: el patron de `ple-store.json` con mmap sirve como referencia para disenar despliegues que separen pesos residentes de estructuras auxiliares grandes.

## Benchmarks y rendimiento
Resultados publicados por el autor en un M4 Mac mini de 24 GiB (macOS 26.2, mlx 0.32.5, mlx-vlm 0.8.2, transformers 5.26.0, decodificacion greedy):

| Metrica | Valor |
|---|---|
| Tamano en disco | 49,02 GiB |
| Pesos residentes | 27,51 GiB |
| PLE externo | 21,46 GiB |
| Bits efectivos por peso (residente) | 8,616 |
| Bits efectivos por peso (incl. PLE) | 8,780 |
| Perplejidad en held-out (semilla 42) | 3,281 |
| QA de texto held-out | 9/10 (90,0%) |
| QA de vision held-out | 3/4 (75,0%) |
| Pico de memoria MLX | 9,35 GiB |

Velocidad por longitud de contexto:

| Contexto | Tokens de prompt | Prompt tok/s mediana (min-max) | Decode tok/s mediana (min-max) | Tokens generados | Pico MLX | Errores |
|---|---|---|---|---|---|---|
| 128 | 153 | 3,8 (3,8-3,9) | 2,3 (2,1-2,3) | 64 | 7,95 GiB | 0 |
| 1024 | 1002 | 15,2 (15,2-15,2) | 1,9 (1,8-1,9) | 64 | 8,59 GiB | 0 |
| 4096 | 3912 | 27,8 (27,8-27,9) | 1,7 (1,7-1,7) | 64 | 9,35 GiB | 0 |

No se han publicado resultados comparativos con MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada: 27,51 GiB de pesos residentes mas cache KV; con el loader acotado el pico medido es de 9,35 GiB en un Mac de 24 GiB.
- Almacenamiento: 49,02 GiB en disco (incluye el PLE externo de 21,46 GiB).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M4 Mac mini de 24 GiB verificado por el autor); no se documenta soporte para A100, H100 ni RTX 4090 en este build MLX.
- Cabe en GPU de consumo: si, en Macs Apple Silicon; no se documenta en GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-vlm (stock o con `run_bounded.py`), con dependencias mlx 0.32.5, transformers 5.26.0, huggingface_hub 2.5.0.
- Latencia y throughput: 1,7-2,3 tok/s de decodificacion y 3,8-27,8 tok/s de prompt segun contexto en M4 de 24 GiB.

## Comparativa con modelos similares
Comparativa dentro de la misma familia de builds MLX del autor:

| Modelo | Parametros/pesos | Cuantizacion | Disco | Pico MLX | Estado |
|---|---|---|---|---|---|
| REAP192 8-bit (este) | 27,51 GiB residentes | 8-bit | 49,02 GiB | 9,35 GiB | verificado |
| REAP192 6-bit | 21,24 GiB residentes | 6-bit | 37,97 GiB | 8,96 GiB | verificado |
| REAP192 4-bit | 14,96 GiB residentes | 4-bit | 26,92 GiB | 17,32 GiB | verificado |
| Unpruned 8-bit | 35,48 GiB residentes | 8-bit | 56,99 GiB | 9,36 GiB | verificado |
| Lossless BF16 | 105,84 GiB residentes | BF16 | 105,84 GiB | 14,03 GiB | verificado |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- La poda REAP degrada matices en vision: en el fixture sintetico de formas, todos los builds podados reportan "blue oval" en lugar de "blue circle".
- Velocidad de decodificacion muy baja (1,7-2,3 tok/s) en M4 de 24 GiB, poco adecuada para uso interactivo en produccion.
- El modelo base no documenta en esta ficha el numero de tokens de entrenamiento ni la composicion del dataset; esos datos deben consultarse en la model card upstream.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la model card.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint derivado.
- No se publican builds de 1-bit ni 2-bit por colapso de calidad (PPL ~1000 y 0/10 en QA de texto en 2-bit).
- El build REAP128 8-bit fallo en QA factual no vista, por lo que no se publico.
- Requiere versiones muy concretas de mlx, mlx-vlm y transformers; incompatibilidades de version pueden romper la carga.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Build BF16: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Build 8-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Build 6-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Build 4-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Build REAP192 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Build REAP192 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Build REAP128 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Build REAP128 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
