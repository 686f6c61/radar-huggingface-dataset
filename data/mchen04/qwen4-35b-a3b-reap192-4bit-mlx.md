# mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX

## Resumen

Qwen4-35B-A3B-REAP192-4bit-MLX es una cuantizacion y poda del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario mchen04 para su ejecucion en Apple Silicon mediante la libreria `mlx-vlm`. El checkpoint combina tres transformaciones sobre el modelo base: cuantizacion a 4 bits (group size 64), poda por saliencia REAP que retiene 192 expertos del MoE, y una gestion externa de la tabla PLE (n-gramas) mediante un almacen mmap (`ple-store.json`) que queda fuera de la memoria GPU cableada.

El objetivo del autor es hacer viable un modelo MoE vision-lenguaje de gran tamano en un Mac mini con 24 GiB de RAM unificada. Segun la model card, el checkpoint ocupa 26,92 GiB en disco, con 14,96 GiB de pesos residentes y 11,92 GiB de tabla PLE externa, alcanzando un pico de 17,32 GiB de memoria MLX durante la inferencia. Los pesos reales en safetensors suman 27.425.871.763 parametros tras la poda.

La relevancia actual radica en que demuestra que es posible ejecutar un MoE multimodal con capacidades de texto y vision en hardware de consumo Apple, a costa de una perdida de matiz en tareas visuales finas (ver limitaciones). La licencia Apache-2.0 y la trazabilidad del proceso de reproduccion (`reproduce.py`, `recipe/`) facilitan su uso en entornos de desarrollo e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision-language, libreria mlx-vlm |
| Parametros totales | 27.425.871.763 (tras poda REAP192) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado hasta 4096 tokens en benchmarks) |
| Tipos de cuantizacion | 4 bits, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con tabla PLE externa en `ple-store.json` (mmap) |
| Bits efectivos por peso (residente) | 4,687 |
| Bits efectivos por peso (incl. PLE) | 4,821 |
| Tamano en disco | 26,92 GiB |
| Pesos residentes | 14,96 GiB |
| Tabla PLE externa | 11,92 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de vision-lenguaje (pipeline `image-text-to-text`). El checkpoint aqui descrito no entrena el modelo desde cero: parte de `Qwen/Qwen4-35B-A3B@849378c8db0d4537b7c6731738147378729d8920` y aplica tres tecnicas. Primero, una poda por saliencia REAP que retiene 192 expertos, calibrada con 96 muestras de `gsm8k_train + wikitext2_train + mbpp_train` (seed 42) usando la norma de activacion ponderada por router; el manifiesto queda en `reap_manifest.json`. Segundo, una cuantizacion MLX a 4 bits con group size 64. Tercero, una separacion de la tabla PLE (n-gramas) a un almacen mmap externo referenciado desde `text_config.ple_storage`, de modo que no consume memoria GPU cableada.

La innovacion principal es esta gestion externa de la tabla PLE, que permite mantener el modelo en memoria de trabajo con un pico de 17,32 GiB en un Mac de 24 GiB. El autor documenta el proceso completo de reproduccion mediante `reproduce.py --mode infer` y `--mode verify-rebuild`, y publica un recibo de evaluacion (`eval_receipt.json`) con la revision de pesos benchmarkeada. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo chat mediante plantilla de conversacion (`apply_chat_template`).
- Razonamiento y respuesta a preguntas de conocimiento general (9/10 en QA de texto held-out).
- Comprension de imagenes y respuesta visual a preguntas (4/4 en QA visual held-out).
- Descripcion de imagenes y tareas image-text-to-text en general.
- Soporte de decodificacion greedy determinista (`temperature=0.0`), util para evaluacion reproducible.
- Capacidad de operar con contexto de al menos 4096 tokens segun los benchmarks de velocidad publicados.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Prototipado de asistentes multimodales en Mac: usar `mlx-vlm` para cargar el modelo y procesar imagenes junto a prompts de texto en un Mac mini M4 de 24 GiB, aprovechando que el pico de memoria (17,32 GiB) deja margen para el sistema.
- Descripcion automatica de imagenes en local: el modelo responde a prompts como "Describe this image" con calidad alta en fixtures controlados (4/4 en QA visual), adecuado para catalogacion o accesibilidad en entornos sin conexion.
- Evaluacion de tecnicas de cuantizacion y poda: investigadores pueden comparar este checkpoint REAP192 4-bit con las otras ocho variantes de la coleccion (BF16, 8-bit, 6-bit, REAP128) para estudiar el impacto de la poda en calidad y velocidad.
- QA sobre documentos con contexto medio: con ventanas de hasta 4096 tokens y un throughput de decodificacion de 34,8-38,7 tok/s, sirve para responder preguntas sobre textos o capturas en flujos de trabajo personales.
- Educacion y demos offline: desplegar un asistente vision-lenguaje en un portatil o mini PC Apple para talleres, sin depender de APIs en la nube, gracias a la licencia Apache-2.0.
- Reproduccion de pipelines de inferencia MLX: el `reproduce.py` y el directorio `recipe/` permiten reconstruir y verificar el checkpoint, util para equipos que auditan artefactos de cuantizacion antes de adoptarlos.

## Benchmarks y rendimiento

Resultados publicados por el autor en M4 Mac mini (24 GiB, macOS 26.2, mlx 0.32.5, mlx-vlm 0.8.2, transformers 5.26.0):

| Metrica | Valor |
|---|---|
| Perplejidad held-out (seed 42) | 3,690 |
| QA de texto held-out | 9/10 (90,0%) |
| QA visual held-out | 4/4 (100,0%) |
| Pico de memoria MLX | 17,32 GiB |

Velocidad por longitud de contexto (decodificacion greedy, max_tokens=64):

| Contexto | Tokens de prompt | Prompt tok/s (mediana) | Decode tok/s (mediana) | Pico memoria MLX |
|---|---|---|---|---|
| 128 | 153 | 269,1 | 38,7 | 15,95 GiB |
| 1024 | 1002 | 344,0 | 38,6 | 16,69 GiB |
| 4096 | 3912 | 336,9 | 34,8 | 17,32 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: pico medido de 17,32 GiB en MLX; se recomienda un equipo con al menos 24 GiB de memoria unificada para dejar margen al sistema operativo.
- GPU recomendadas: Apple Silicon (el autor lo valida en M4 Mac mini de 24 GiB). No hay datos de rendimiento en A100, H100 ni RTX 4090, ya que el formato es MLX y no CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 24 GiB o mas; no se documenta en GPUs NVIDIA consumer por incompatibilidad de la libreria.
- Opciones de despliegue: `mlx-vlm` (CLI `python -m mlx_vlm.generate` y API Python), con la pila exacta `mlx==0.32.5`, `mlx-vlm` en el commit `f7fcdbe`, `transformers==5.26.0`, `huggingface_hub==2.5.0`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 269-344 tok/s de prompt y 34,8-38,7 tok/s de decodificacion segun contexto, con 0 errores en las tres mediciones.

## Comparativa con modelos similares

Comparacion dentro de la misma coleccion del autor (todas MLX, Apache-2.0, mismo modelo base Qwen4-35B-A3B):

| Edicion | Estado | Modo (Mac 24 GiB) | Disco | Pesos residentes | Pico RAM MLX |
|---|---|---|---|---|---|
| BF16 (lossless) | verificado | bounded | 105,84 GiB | 105,84 GiB | 14,03 GiB |
| 8-bit sin poda | verificado | bounded | 56,99 GiB | 35,48 GiB | 9,36 GiB |
| 6-bit sin poda | verificado | bounded | 44,07 GiB | 27,34 GiB | 8,96 GiB |
| 4-bit sin poda | verificado | bounded | 31,15 GiB | 19,19 GiB | 9,70 GiB |
| REAP192 8-bit | verificado | bounded | 49,02 GiB | 27,51 GiB | 9,35 GiB |
| REAP192 6-bit | verificado | bounded | 37,97 GiB | 21,24 GiB | 8,96 GiB |
| REAP192 4-bit (este) | verificado | resident | 26,92 GiB | 14,96 GiB | 17,32 GiB |
| REAP128 6-bit | experimental | resident | 31,87 GiB | 15,14 GiB | 17,14 GiB |
| REAP128 4-bit | experimental | resident | 22,70 GiB | 10,74 GiB | 13,13 GiB |

No se dispone de comparacion con modelos de otros autores (por ejemplo, otros MoE vision-lenguaje) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de matiz visual por la poda: en el fixture sintetico de 128x128 (cuadrado rojo + circulo azul), todas las builds REAP reportan "blue oval" en lugar de "blue circle", mientras que las no podadas aciertan. Esto sugiere degradacion en el reconocimiento de formas finas.
- La cuantizacion a 2 bits no se publico porque colapso la calidad (perplejidad ~1000, 0/10 en QA de texto); la de 1 bit no es compatible con `SwitchLinear` en `mlx-vlm`. Esto marca el limite practico de compresion.
- Solo se valida en Apple Silicon con la pila exacta indicada; no hay garantias de funcionamiento en otras versiones de `mlx`, `mlx-vlm` o `transformers`.
- El checkpoint esta atado a una revision concreta del modelo base (`849378c8db0d`) y a la revision de pesos benchmarkeada (`7883b34a`); cambios aguas arriba pueden romper la reproducibilidad.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las limitaciones del modelo base Qwen4-35B-A3B, no documentadas en esta ficha.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perplejidad held-out de 3,690 es un indicador parcial.
- Idiomas soportados: no disponible; no se confirma cobertura multilingue.
- Contexto maximo: no disponible; los benchmarks solo llegan a 4096 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Variante BF16: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Variante 8-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Variante 6-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Variante 4-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Variante REAP192 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Variante REAP192 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Variante REAP128 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Variante REAP128 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
