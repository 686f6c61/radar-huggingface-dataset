# brianbellx/Qwen3.5-9B-Surgery-Coding

## Resumen

Qwen3.5-9B-Surgery-Coding es un checkpoint derivado de Qwen/Qwen3.5-9B, publicado por el usuario brianbellx (repositorio de codigo en github.com/brianbell-x/surgery). Se trata de una edicion de pesos de espacio completo (weight-space programming) aplicada directamente sobre los pesos en disco, sin retropropagacion ni pasos de optimizador, orientada a corregir bloqueos de razonamiento excesivo ("overthinking stalls") a mitad de traza en tareas de programacion. El resultado es un checkpoint autonomo en `bfloat16` con 9.653.104.368 parametros.

La modificacion es enormemente localizada: se editan 16 neuronas SwiGLU silenciosas del MLP por capa en 6 capas tardias (L24, L26, L28, L29, L30, L31), lo que supone 96 de 393.216 neuronas MLP (0,024 %) y 1.179.648 entradas de pesos no nulas. Los archivos `config.json`, `tokenizer.json`, `tokenizer_config.json` y la plantilla de chat son identicos byte a byte a los del modelo base.

Su relevancia practica: el autor reporta mejoras drasticas en LiveCodeBench v5-v6 (3,80 % -> 32,46 %), ARC-Challenge (77,56 % -> 88,65 %) y AtCoder stdin zero-shot (1,84 % -> 32,72 %), manteniendo Practicamente intacta la perplejidad de WikiText-2 (7,94690 -> 7,94661). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (clase `Qwen3_5ForConditionalGeneration`), con capas MLP SwiGLU; el checkpoint solo modifica pesos MLP de 6 capas tardias |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en `bfloat16`; no se documentan cuantizaciones GGUF/AWQ/GPTQ en la informacion proporcionada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (`license_link` al LICENSE de Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors (`bfloat16`), Hugging Face `transformers` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-9B, un modelo de 9,65 mil millones de parametros con pipeline `image-text-to-text`, es decir, un transformer multimodal. La edicion se realizo con la tecnica denominada Weight-Space Programming (WSP), de naturaleza cerrada y sin gradientes: los cambios se calculan en `float64` dentro de `torch.no_grad()` y se fusionan directamente en los pesos `bfloat16` del checkpoint en disco. No hay retropropagacion, ni pasos de optimizador, ni edicion de `lm_head`, ni hooks en tiempo de ejecucion.

La configuracion de la edicion es `P1_pushpull_L24_31_k16_m060_s100_a22`, que actua sobre 18 tensores MLP en las capas L24, L26, L28, L29, L30 y L31, con una norma de Frobenius del delta `||ΔW||_F = 24.8794`. El SHA-256 del delta fuente es `10634d41a24e2c4abe68d9be259b9c857b217bdf72753b3efc86e8019827197b`. La evaluacion del autor informa de una paridad de recarga top-1 del 100,0 % y `max_abs_logit_diff = 0.0`. El metodo se calibro con problemas `functional` de LeetCode (93,8 %) y problemas `stdin` de AtCoder (2,5 %), con cero solapamientos de 13 palabras con v5-v6.

## Capacidades

- Generacion de codigo, especialmente script Python con lectura de `stdin`, y resolucion de problemas tipo LeetCode/AtCoder.
- Razonamiento en modo thinking (etiquetas think) controlado mediante `enable_thinking` en la plantilla de chat.
- Perfil multimodal: la pipeline declarada es `image-text-to-text`.
- Conversacional multirruno con plantilla de chat compatible con `transformers` y endpoint compatible.
- Razonamiento de conocimiento general (evaluado en ARC-Challenge).
- No hay evidencia en la informacion disponible de soporte documentado de tool calling, function calling o uso agente declarado explicitamente.

## Casos de uso

- Generacion de scripts de competicion en Python: el modelo produce codigo operable sobre `stdin`/`stdout`, con un Pass@1 zero-shot de 32,72 % en AtCoder `stdin` (217 problemas), frente al 1,84 % del base.
- Asistente de codigo en IDE o pipeline CI/CD: la edicion reduce bloqueos de razonamiento, con una mediana de 1.814 tokens frente a 8.192 en el control emparejado, lo que acorta las ejecuciones en entornos con limite de tokens.
- Resolucion asistida de problemas algoritmicos de dificultad media: 30,8 % en el conjunto Medium sellado frente a 0,0 % del modelo base.
- Evaluacion de ideas de "weight-space programming": como caso reproducible de modificar un modelo grande con cambios en 0,024 % de las neuronas MLP, sirve como referencia para experimentos de edicion de pesos.
- Clasificacion y respuesta a preguntas de conocimiento general: ARC-Challenge zero-shot completo (1.172 items) sube a 88,65 %.
- Generacion con plantilla oficial de Qwen y modo thinking: cualquier caso de chat que requiera seguir la receta de muestreo oficial (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`).
- Integracion via vLLM o SGLang: el autor indica que en esos servidores conviene pasar `presence_penalty=1.5` para replicar la receta de decodificacion.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen3.5-9B sin modificar | Qwen3.5-9B-Surgery-Coding | Control ortogonal de norma equivalente (`cos < 1e-5`) | McNemar emparejado exacto, `p` (W:L) |
|---|---:|---:|---:|---:|
| LiveCodeBench v5-v6 cronologico (342, 4.096 tok) | 3,80 % (13/342) | 32,46 % (111/342, 8,54x) | 2,92 % (10/342) | 6,31e-30 (98:0) |
| LiveCodeBench v6 solo (175, 4.096 tok) | 6,29 % (11/175) | 30,86 % (54/175, 4,91x) | 4,57 % (8/175) | 2,27e-13 (43:0) |
| Conjunto sellado Easy / Medium / Hard (84 / 104 / 154) | 15,5 % / 0,0 % / 0,0 % | 86,9 % / 30,8 % / 3,9 % | 11,9 % / 0,0 % / 0,0 % | — |
| Control emparejado de 8.192 tokens (46) | 47,83 % (22/46, mediana 8.192 tok) | 65,22 % (30/46, mediana 1.814 tok) | — | 0,0215 (9:1) |
| ARC-Challenge zero-shot completo (1.172/1.172) | 77,56 % (909/1.172) | 88,65 % (1.039/1.172, mediana 542 tok) | — | 7,49e-29 (143:13) |
| WikiText-2 test PPL completo (297.192 tok) | 7,94690 | 7,94661 (-0,0036 %) | 7,95625 (+0,118 %) | — |

Otras cifras reportadas por el autor: Pass@1 zero-shot en AtCoder `stdin` de 1,84 % (4/217) a 32,72 % (71/217, 17,8x), y GSM8K validacion zero-shot (N = 24) de 50,0 % a 95,8 %, con la advertencia de que no se completo el rollout de los 1.319 items. Todas las evaluaciones se hicieron recargando los pesos `bfloat16` desde disco limpio, con muestreo no greedy (thinking activado) y ejecucion de tests unitarios en subprocesos aislados.

## Requisitos de hardware

- VRAM para inferencia en `bfloat16`: aproximadamente 19-20 GB solo para pesos; con cache KV para ventanas largas y el perfil multimodal, se recomienda 24 GB o mas.
- GPUs recomendadas: A100 (40/80 GB), H100 (80 GB) o RTX 4090 (24 GB) para ejecucion holgada en `bfloat16`; para consumer de gama inferior, seria necesario cuantizar (no documentado en la informacion disponible).
- Servidores: `vLLM` o `SGLang` para despliegue concurrente (recordar `presence_penalty=1.5` para replicar la receta oficial), y `llama.cpp`/Ollama solo si se dispone de cuantizacion compatible (no disponible en este repo).
- Latencia y throughput: no disponibles como cifras del checkpoint; la mediana de tokens por tarea reportada en las pruebas es 1.814 tokens en el control de 8.192 tokens y 542 tokens en ARC-Challenge.
- Tamano del repositorio en el Hub: 19,3 GB (pesos `bfloat16` completos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.5-9B-Surgery-Coding | 9,65 B | no disponible | LiveCodeBench v5-v6: 32,46 %; ARC-Challenge: 88,65 % | Apache 2.0 | HF Hub (0 descargas, 0 likes al momento de la ficha) |
| Qwen/Qwen3.5-9B (base) | 9,65 B | no disponible | LiveCodeBench v5-v6: 3,80 %; ARC-Challenge: 77,56 % | Apache 2.0 | HF Hub oficial |
| Control ortogonal de norma equivalente | 9,65 B | no disponible | LiveCodeBench v5-v6: 2,92 %; WikiText-2 PPL: 7,95625 | n/a (control experimental) | no disponible |
| Otros modelos de ~9 B con enfoque en codigo | no disponible | no disponible | No se aportan cifras comparables en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- La mejora se centra en fallos de razonamiento ("overthinking stalls") y no eleva el techo de habilidad algoritmica: 85 de 91 intentos cerrados en Hard v5-v6 fallaron los tests unitarios deterministicos; el rendimiento en Hard es del 3,9 %.
- El resultado de GSM8K es parcial (N = 24, 95,8 % frente a 50,0 % del base); no se completo el rollout de 1.319 items.
- Este es un checkpoint especifico de tarea y no esta fusionado con otros parches del autor (matematicas o abstencion).
- La ficha de Hugging Face tiene 0 descargas y 0 likes: sin validacion comunitaria independiente hasta la fecha de creacion (2026-12-31).
- No se documentan idiomas soportados ni longitud de contexto en la informacion disponible; asumirse limitaciones del modelo base no disponibles aqui.
- Para uso en `vLLM` o `SGLang` hay que replicar la receta de decodificacion (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`) o el comportamiento puede divergir del reportado.
- Riesgo de alucinacion: no se documenta un parche de abstencion (el autor indica que no esta fusionado), por lo que la model no deberia usarse como fuente de verdad sin verificacion.
- Licencia Apache 2.0: permisiva para uso comercial, pero debe conservarse el aviso de licencia y las atribuciones del modelo base Qwen/Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/brianbellx/Qwen3.5-9B-Surgery-Coding
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio de codigo y verificacion: https://github.com/brianbell-x/surgery
