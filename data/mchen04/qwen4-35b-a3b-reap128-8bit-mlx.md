# mchen04/Qwen4-35B-A3B-REAP128-8bit-MLX

## Resumen

Qwen4-35B-A3B-REAP128-8bit-MLX es una derivacion del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario mchen04 en Hugging Face. Se trata de una version podada mediante REAP (Retain, Evaluate, And Prune) que conserva 128 de los 256 expertos por capa (50% de retencion), posteriormente cuantizada a 8 bits en formato MLX para su ejecucion en Apple Silicon. El resultado es un modelo de arquitectura MoE multimodal (image-text-to-text) con 19.367.565.203 parametros reales en safetensors, pensado para inferencia en hardware de memoria limitada.

La relevancia de esta ficha radica en que demuestra una receta completa y reproducible de poda de expertos mas cuantizacion agresiva sobre un modelo base grande, con un cargador de expertos de memoria acotada (`run_bounded.py`) y almacenamiento PLE respaldado por mmap. El autor verifica el funcionamiento de extremo a extremo en un Apple M4 Mac mini de 24 GiB de RAM, lo que situa el modelo en el terreno de la inferencia local en hardware de consumo, no en servidores de datacenter.

El modelo conserva la torre de vision en bfloat16 sin cuantizar y aplica cuantizacion afin de 8 bits (group_size=64) a las capas lineales, `switch_mlp` y compuertas del router, con un PLE de 8 bits (group_size=32) de 21,46 GiB. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), poda REAP a 128 expertos por capa |
| Parametros totales | 19.367.565.203 (safetensors reales); modelo base nominal 35B-A3B |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo base); no se detalla el recuento activo tras la poda |
| Longitud de contexto | No disponible de forma explicita; se han medido pruebas a 128, 1024 y 4096 tokens |
| Tipos de cuantizacion | 8-bit affine (group_size=64) en lineales, switch_mlp y router; 8-bit affine (group_size=32) en PLE mmap; bfloat16 sin cuantizar en torre de vision, norms, biases y conv1d |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `ple-store.json` mmap y manifiesto REAP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal con capacidad image-text-to-text. Esta derivacion aplica una poda REAP capa por capa basada en calibracion de saliencia (`s_j = mean_x(g_j(x) * ||E_j(x)||_2)`) sobre 96 muestras multidominio, reduciendo de 256 a 128 expertos por capa con `num_experts_per_tok=8`. Los indices exactos de los expertos retenidos se documentan en `reap_manifest.json`.

La cuantizacion posterior es afin de 8 bits con `group_size=64` en las capas lineales, `switch_mlp` y compuertas del router, y de 8 bits con `group_size=32` para el PLE almacenado mediante mmap (`ple-store.json`, 21,46 GiB). La torre de vision, las normas, los biases y las conv1d se mantienen en bfloat16 sin cuantizar. El resultado son 8,664 bits efectivos residentes y 8,837 bits totales, con 19,54 GiB residentes y 41,04 GiB totales en disco. El autor incluye un cargador de expertos con memoria acotada (`run_bounded.py`) que permite ejecutar el modelo con un presupuesto de cache configurable.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovacion de decodificacion especulativa o atencion lineal especifica de esta derivacion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Capacidad multimodal image-text-to-text: procesa imagenes y texto conjuntamente (pipeline declarado `image-text-to-text`).
- Soporte de conversacion multi-turno con contexto medido hasta 4096 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades especiales (thinking mode, audio): no documentadas en la model card.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta disenado y verificado para ejecutarse en un Apple M4 Mac mini de 24 GiB usando MLX y el cargador `run_bounded.py` con presupuesto de cache configurable, lo que permite desplegar un MoE multimodal en hardware de consumo.
- Prototipado de asistentes multimodales: al aceptar entradas image-text-to-text, sirve para construir demos de descripcion de imagenes, respuesta a preguntas visuales y analisis de capturas, con la ventaja de correr en local sin GPU dedicada.
- Investigacion sobre poda de expertos: el manifiesto REAP (`reap_manifest.json`) y los scripts `reproduce.py` permiten reproducir y estudiar el efecto de retener el 50% de expertos sobre calidad y rendimiento.
- Evaluacion de cuantizacion en produccion: los ficheros `quantize_report.json` y `parity_summary.json` documentan la receta de cuantizacion y permiten comparar la salida del modelo podado frente al base.
- Generacion de texto en entornos con memoria limitada: con 19,54 GiB residentes y cache acotada de 8 GiB, encaja en flujos de trabajo donde no se dispone de GPU de datacenter.
- Educacion y experimentacion con MoE: util para cursos y talleres que necesiten un modelo MoE multimodal ejecutable en un portatil Apple, con throughput medido y reproducible.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M4 Mac mini de 24 GiB, con `qwen4_mlx.bench --bounded-cache-gib 8.0` (calentado, 3 repeticiones por contexto, 64 tokens de salida, 0 errores):

| Contexto | Prompt tok/s (mediana) | Decode tok/s (mediana) | Pico memoria Metal | Errores |
|---|---|---|---|---|
| 128 | 4,61 (4,59-4,62) | 1,73 (1,70-1,73) | 8,94 GiB | 0 |
| 1024 | 20,58 (20,47-20,77) | 2,10 (2,04-2,11) | 9,60 GiB | 0 |
| 4096 | 38,81 (38,16-38,84) | 1,84 (1,80-1,86) | 10,35 GiB | 0 |

Metricas adicionales de calidad:

| Metrica | Resultado |
|---|---|
| Perplejidad en held-out (543 tokens) | 3,7327 (mean_nll = 1,3171) |
| QA de texto en held-out | 10/10 (100%) |
| QA de vision en held-out | 3/4 (75%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 19,54 GiB residentes y 41,04 GiB totales en disco; con cache acotada de 8 GiB el pico de memoria Metal medido es de 8,94 a 10,35 GiB segun contexto.
- GPU recomendadas: Apple Silicon (verificado en M4 Mac mini de 24 GiB). No se documenta soporte para A100, H100 ni RTX 4090, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 24 GiB de memoria unificada; el autor lo verifica en un M4 Mac mini de 24 GiB.
- Opciones de despliegue: MLX 0.32.5 y mlx-vlm en un commit fijado (`f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d`), con `run_bounded.py` como cargador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 1,73 a 2,10 tok/s y prompt de 4,61 a 38,81 tok/s segun contexto, medidos en M4 Mac mini de 24 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP128-8bit-MLX (este) | 19,37B en safetensors (base nominal 35B-A3B) | No disponible (medido hasta 4096) | MLX safetensors 8-bit | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | safetensors | Apache-2.0 | Hugging Face |
| Otras derivaciones MLX de Qwen4 | No disponible | No disponible | MLX | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP al 50% de expertos puede degradar la calidad respecto al modelo base; el autor reporta 3/4 en QA de vision en held-out, lo que indica margen de mejora en tareas visuales.
- El throughput es bajo: decode de aproximadamente 1,7 a 2,1 tok/s en M4 Mac mini, adecuado para prototipos pero no para produccion de alta concurrencia.
- El modelo esta empaquetado exclusivamente para MLX; no hay pesos GGUF, safetensors genericos ni soporte documentado para vLLM, llama.cpp u Ollama.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones y posibles sesgos del modelo base Qwen4-35B-A3B.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos de esta derivacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- El uso del cargador `run_bounded.py` con presupuesto de cache requiere configuracion manual; un presupuesto insuficiente puede provocar fallos o degradacion.
- La fecha de creacion indicada (2026-12-05) debe tratarse con cautela y verificarse en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-8bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit inmutable del modelo base: `849378c8db0d4537b7c6731738147378729d8920`
- Repositorio mlx-vlm (commit fijado): https://github.com/Blaizzy/mlx-vlm
- MLX: https://github.com/ml-explore/mlx
