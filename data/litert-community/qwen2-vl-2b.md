# litert-community/Qwen2-VL-2B

## Resumen

`litert-community/Qwen2-VL-2B` es una conversion del modelo vision-lenguaje Qwen2-VL-2B-Instruct de Alibaba al formato LiteRT-LM de Google, pensada para inferencia on-device (telefonos, portatiles y equipos de escritorio sin acelerador dedicado). El modelo combina un encoder de vision ViT de 32 capas y 1280 dimensiones con un decodificador de lenguaje Qwen2-1.5B (28 capas, hidden 1536, GQA con 2 cabezas KV), y genera respuestas fundamentadas en la imagen con todo el pipeline ejecutandose en local.

La relevancia de esta conversion reside en el empaquetado: el autor distribuye tres ficheros `.litertlm` de entre 1,78 GB y 2,49 GB con cuantizacion int4 o int8, una ventana de KV cache de 4096 tokens y un encoder de vision fijado a 672x672 que produce 576 tokens de imagen por cada entrada. En una GPU de Snapdragon Galaxy S26 alcanza 46,3 tokens/s en decodificacion y 657 tokens/s de prefill (LiteRT-LM v0.19.0).

El repo tiene 4726 descargas, licencia Apache-2.0 y se actualiza activamente (ultima revision el 25 de diciembre de 2026). Es una opcion practica para desplegar OCR de documentos, VQA y descripcion de imagenes en dispositivos sin GPU, a costa de precision en tareas de razonamiento textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (vision encoder) + Qwen2-1.5B (decoder transformer con GQA) convertido a LiteRT-LM |
| Parametros totales | 2B (aproximado; 1,5B en el decodificador segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (KV cache); aviso de degradacion en GPU a partir de ~2048 tokens con `Qwen2-VL-2B.litertlm` |
| Tipos de cuantizacion | int4 (dos ficheros de 1,78 y 1,79 GB) e int8 (fichero de 2,49 GB); embedder externalizado en int8 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Encoder de vision | ViT de 32 capas, 1280-dim, atencion completa, entrada fija 672x672 (normalizacion OpenAI-CLIP en el encoder), 2304 patches -> merge 2x2 -> 576 tokens de imagen, pesos int8 |
| Adaptador | PatchMerger (LN -> grupo 2x2 -> MLP), int8, salida en 1536-dim |
| Tamano del repo | 16,8 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2-VL-2B-Instruct: un encoder de vision ViT que procesa la imagen a 672x672 con normalizacion OpenAI-CLIP embebida, convierte 2304 patches en 576 tokens tras un merge 2x2 y los proyecta mediante un PatchMerger (LayerNorm, agrupacion 2x2 y MLP) al espacio de 1536 dimensiones del decodificador. El decodificador es Qwen2-1.5B, con 28 capas, hidden size 1536 y GQA con 2 cabezas KV. La cuantizacion int4 es simetrica y por bloques de 32 con correccion OCTAV; el embedder se externaliza en int8.

No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset ni si se aplico RLHF, DPO o SFT. La conversion a LiteRT-LM se realizo con `litert_torch.convert` sin modificar el modelo original, y el autor reporta una coincidencia de 4e-7 frente al modelo PyTorch original en un Galaxy S26 (LiteRT 2.2.0, Android 16, 5 de septiembre de 2026). Una de las revisiones (14 de noviembre de 2026) reescribio el grafo de prefill y decode para GPU con un script separado, sin cambiar los pesos. La ruta de inferencia multimodal se denomina `fast_vlm`.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (VQA grounded) con inferencia completamente on-device.
- Descripcion de imagenes y lectura de texto en fotografias (OCR) sobre documentos con texto impreso.
- Entrada multimodal imagen + texto en un unico turno de chat, con hasta 4096 tokens de ventana (576 tokens por imagen).
- Razonamiento textual basico; el autor documenta errores concretos en operaciones aritmeticas y comparaciones decimales.
- No dispone de tool calling, function calling ni soporte de agentes documentado en la informacion disponible.
- Salida sin etiquetas de thinking; no se menciona modo razonamiento separado.
- Capacidades multilingues no verificadas (idiomas no disponibles en la model card).

## Casos de uso

- Digitalizacion de tickets y facturas en dispositivos moviles: el modelo lee texto sobre imagen con un encoder cuantizado int8 y 576 tokens de imagen, ideal para apps Android sin backend.
- Asistencia visual en apps de accesibilidad: descripcion en voz alta de escenas o etiquetas mediante inferencia local en el telefono, sin enviar imagenes a la nube.
- clasificacion y VQA sobre catalogo de productos: el modelo responde preguntas de opcion multiple sobre fotografias; el autor ha medido 51/60 y 52/60 en el conjunto de validacion de A-OKVQA.
- OCR en portatil x86 con CPU: usando `Qwen2-VL-2B_int8.litertlm` (2,49 GB), el autor reporta mayor precision leyendo lineas de texto (32 de 35 lineas correctas frente a 25 con el fichero int4) frente a la alternativa de usar GPU.
- Prototipado de agentes multimodales en local: integracion via LiteRT-LM en scripts de escritorio para tareas de inspeccion de imagenes en pipelines internos sin coste por token.
- Chats de contexto corto en GPU de movil: con prompts por debajo de 2048 tokens, el fichero base usa la ruta GPU de `fast_vlm` y alcanza 46,3 tokens/s de decode, adecuado para conversacion visual interactiva.
- Procesado de documentos fotografiados en lote en CPU Linux: con la variante int8 y contexto de 4096 tokens se pueden encadenar varias imagenes por sesion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (medidos con LiteRT-LM sobre CPU de x86 Linux, salvo donde se indique):

| Prueba | `Qwen2-VL-2B.litertlm` (4-bit) | `long_prompt_fix` (4-bit) | `Qwen2-VL-2B_int8.litertlm` |
|---|---|---|---|
| 12 imagenes generadas con 35 lineas de texto; lineas correctas | 25/35 | 26/35 | 32/35 |
| Imagenes con todas las lineas correctas | 6/12 | 7/12 | 9/12 |
| A-OKVQA (60 preguntas de validacion) | 51/60 | No medido | 52/60 |
| 8 preguntas cortas de texto | 8/8 | No medido | 6/8 |
| Copia de numero de 48 digitos (prompts 2300-3600 tokens, GPU M4 Max) | 0/9 | 9/9 | No medido |

Rendimiento declarado en GPU de Galaxy S26 (LiteRT-LM v0.19.0, 14 de noviembre de 2026): 46,3 tokens/s de decode y 657 tokens/s de prefill para 1024 tokens.

## Requisitos de hardware

- VRAM/RAM: los ficheros `.litertlm` pesan 1,78 GB (4-bit base), 1,79 GB (`long_prompt_fix`) y 2,49 GB (int8); hay que sumar el KV cache para hasta 4096 tokens.
- GPU recomendadas segun la model card: GPU de Snapdragon Galaxy S26 (telefono), GPU de Mac (M4 Max probado en la tarea de copia de numeros largos). No se han documentado pruebas con A100, H100 ni RTX 4090.
- Cabe en consumer GPU o en dispositivo movil: si, es el objetivo del proyecto. El fichero base funciona en GPU de movil y el int8 se ha probado en CPU de x86 Linux.
- Opciones de despliegue: LiteRT-LM (runtime de Google, `com.google.ai.edge.litert:litert` en Android); no hay builds documentados para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,3 tokens/s decode y 657 tokens/s prefill (1024 tokens) en Galaxy S26; la velocidad del fichero int8 no se midio.
- Limitacion conocida: en GPU, con prompts > ~2048 tokens, `Qwen2-VL-2B.litertlm` puede copiar mal numeros largos o entrar en repeticion sin aviso; usar `long_prompt_fix` en esos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2-VL-2B (este, LiteRT-LM) | ~2B | 4096 | Apache-2.0 | `.litertlm` on-device | 46,3 tok/s en Galaxy S26; 51/60 A-OKVQA |
| Qwen/Qwen2-VL-2B-Instruct (original) | 2B | No disponible en la info | Apache-2.0 | PyTorch / HF | Modelo base sin cuantizar; el autor reporta los mismos errores aritmeticos que la variante int8 |
| Qwen2-VL-2B_long_prompt_fix | ~2B | 4096 | Apache-2.0 | `.litertlm` | Mismos pesos que el base, grafo reescrito para GPU; 9/9 en copia de 48 digitos |
| Qwen2-VL-2B_int8 | ~2B | 4096 | Apache-2.0 | `.litertlm` | Mayor precision OCR en CPU (32/35), peor en texto corto (6/8) |

No se dispone de datos comparativos con otras familias VLM on-device en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores documentados: responde 48 a 8x7 y afirma que 0,11 es mayor que 0,9, tanto la variante int8 como el modelo original.
- Repeticion degenerativa: en la peticion de una receta de tortitas el fichero int8 quedo atrapado repitiendo una linea; el modelo original en PyTorch tambien se atrapo en otras tres lineas.
- Contexto: con `Qwen2-VL-2B.litertlm` en GPU, los prompts por encima de ~2048 tokens (incluida la imagen como 576 tokens) pueden corromper numeros largos o entrar en bucle sin lanzar error; usar `long_prompt_fix`.
- Cobertura de pruebas limitada: el fichero int8 solo se ha ejecutado en CPU de x86 Linux; no hay mediciones en GPU, Mac ni telefono, ni datos de velocidad.
- Idioma: la model card no declara idiomas soportados; el comportamiento fuera de ingles no esta verificado.
- Licencia: Apache-2.0 permite uso comercial; aun asi, el uso en produccion debe validar las tasas de error OCR y razonamiento documentadas.
- Tarea multimodal con entrada fija: la imagen se redimensiona siempre a 672x672, lo que puede degradar documentos pequenos con texto fino.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen2-VL-2B
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Fichero `Qwen2-VL-2B.litertlm`: https://huggingface.co/litert-community/Qwen2-VL-2B/blob/main/Qwen2-VL-2B.litertlm
- Fichero `Qwen2-VL-2B_long_prompt_fix.litertlm`: https://huggingface.co/litert-community/Qwen2-VL-2B/blob/main/Qwen2-VL-2B_long_prompt_fix.litertlm
- Fichero `Qwen2-VL-2B_int8.litertlm`: https://huggingface.co/litert-community/Qwen2-VL-2B/blob/main/Qwen2-VL-2B_int8.litertlm
- Dataset A-OKVQA: https://huggingface.co/datasets/HuggingFaceM4/A-OKVQA
- Medicion en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
