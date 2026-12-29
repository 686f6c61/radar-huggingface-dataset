# justusraw/Qwen3-VL-32B-Ultra-Heretic-MiniMax-H3-INT4-ConvRot

## Resumen

`justusraw/Qwen3-VL-32B-Ultra-Heretic-MiniMax-H3-INT4-ConvRot` es una cuantizacion en INT4 con rotacion ConvRot (esquema `convrot_w4a4`) del codificador de condicionamiento multimodal Qwen3-VL-32B en su variante "Ultra Uncensored Heretic" adaptada como text encoder de MiniMax H3 para ComfyUI. El modelo lo publica el usuario `justusraw` y parte de dos derivados: el modelo base sin censura de `llmfan46` y la conversion INT8-ConvRot de `ethanfel` con el split de 50 capas para H3.

El problema que resuelve es de despliegue: el checkpoint INT8 original ocupa 24,55 GiB, mientras que esta version INT4 baja a 13,20 GiB y deja margen para activaciones en GPUs de 16 a 32 GB. Ademas, `convrot_w4a4` usa kernels INT4 nativos tanto en ROCm (RDNA 4 / gfx1201) como en NVIDIA a traves de `comfy-kitchen`, evitando la emulacion lenta de `nvfp4` en GPUs AMD. La torre de vision completa (351 tensores) y todas las normas se conservan en BF16 exacto para no degradar la fidelidad visual en los flujos de referencia multi-imagen (`t2va`, `fl2va`, `ref2va`).

Es relevante ahora porque permite ejecutar un encoder de 32B con vision en flujos de generacion de video de MiniMax H3 sobre hardware de consumo y workstation, con tiempos de encoding medidos de 6,68 s en frio (2 imagenes, 556 tokens) y 2,90 s en caliente (1 imagen, 283 tokens) en una Radeon AI PRO R9700 de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-32B), 50 capas de lenguaje; split de 50 capas adaptado a MiniMax H3 |
| Parametros totales | No disponible (checkpoint de 13,20 GiB cuantizado; 1.604 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 ConvRot W4A4 (`convrot_groupsize=256`, `quant_group_size=64`) en 350 capas lineales de lenguaje; `embed_tokens` en `int8_tensorwise`; 551 tensores en BF16 (torre de vision completa y normas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qwen3vl_32b_h3_ultra_uncensored_heretic_int4_convrot.safetensors`), 14.173.775.835 bytes; SHA-256 `40c6250b3b905abb3172fe83741fe5634742b3a65307b6f85596bdcb9a61d272`; metadatos `_quantization_metadata` y descriptores `.comfy_quant` por capa |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del encoder Qwen3-VL-32B en su variante "Instruct ultra uncensored heretic", obtenida mediante el proceso de abliteracion/desbloqueo de `llmfan46` sobre el Instruct y posteriormente reempaquetada por `ethanfel` como text encoder de 50 capas para MiniMax H3 en ComfyUI. Sobre ese checkpoint INT8-ConvRot se aplica la cuantizacion final `convrot_w4a4`: rotacion ConvRot de pesos y activaciones a 4 bits, con grupo de cuantizacion 256 y grupo quant 64, usando el layout `TensorCoreConvRotW4A4Layout` de `comfy-kitchen`.

Los detalles de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF, DPO o etapas de post-entrenamiento) no estan disponibles en la informacion proporcionada. La innovacion tecnica documentada es el esquema de cuantizacion W4A4 con rotacion, que mantiene una similitud coseno media de `0,986583` (minimo `0,983492` frente al INT8-ConvRot de origen, muestreada en las 50 capas), y la preservacion integra de la torre de vision y las normas en BF16 exacto. El checkpoint incluye 1.604 tensores: 350 lineales de lenguaje cuantizadas, `embed_tokens` en int8 tensorwise y 551 tensores en BF16.

## Capacidades

- Procesamiento multimodal imagen-texto: encoding de una o varias imagenes como condicionamiento (flujos `t2va`, `fl2va`, `ref2va`).
- Codificacion de referencias visuales multiples en MiniMax H3 Reference to Video (`<Picture 1>` a `<Picture 4>`), con torre de vision completa en BF16.
- Generacion de texto intrinseca de la familia Qwen3-VL, util como text encoder en el nodo `CLIPLoader` con `type = minimax`.
- Modelo desbloqueado ("uncensored", "abliterated") segun los tags y la procedencia del checkpoint base de `llmfan46`.
- Compatibilidad con ComfyUI mediante el nodo estandar `CLIPLoader` y `comfy-kitchen`.
- Ejecucion con kernels INT4 nativos en ROCm (RDNA 4) y NVIDIA.
- No disponible: soporte documentado de tool calling, function calling, modo agente o multi-step reasoning, ni idiomas distintos del ingles.

## Casos de uso

- Generacion de video imagen-a-video con MiniMax H3: colocar el safetensors en `ComfyUI/models/text_encoders/`, cargarlo con `CLIPLoader` (`type = minimax`) y conectarlo al nodo MiniMax H3 Image to Video; el modelo codifica la imagen y el prompt como condicionamiento en unos 2,90 s en caliente (1 imagen, 283 tokens).
- Video por referencia con varias imagenes: soporta `<Picture 1>..<Picture 4>` en `MiniMaxH3ReferenceToVideo`; mantener la torre de vision en BF16 conserva la fidelidad visual de las referencias.
- Flujos de video sin imagen (`t2va`): uso como encoder de texto de 50 capas del pipeline H3 en ComfyUI.
- Despliegue en GPUs de 32 GB o menos: el checkpoint de 13,20 GiB y un pico de 14,55 GiB de VRAM durante el encoding permiten convivir con el resto del grafo en GPUs de 16 a 32 GB.
- Workstations AMD con ROCm: en RDNA 4 (Radeon AI PRO R9700 32 GB) se obtienen ~14,29 s de carga y 6,68 s de encoding multimodal en frio, frente a ~49 s con `nvfp4` emulado en la misma GPU.
- Investigacion sobre cuantizacion W4A4 con rotacion: sirve como implementacion de referencia de `convrot_w4a4` en un modelo de 32B con vision, con similitud coseno verificada por capa frente al INT8.
- Prototipado local de pipelines de generacion condicionada por imagen sin depender de GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son metricas de ejecucion y de la conversion:

| Metrica | Valor | Contexto |
|---|---|---|
| Tamano del checkpoint | 13,20 GiB (14.173.775.835 bytes) | INT4 ConvRot, 1.604 tensores |
| Similitud coseno media vs INT8-ConvRot | 0,986583 | Muestreo en las 50 capas |
| Similitud coseno minima vs INT8-ConvRot | 0,983492 | Muestreo en las 50 capas |
| Tiempo de carga (`CLIPLoader`) | 14,29 s (13,23 GiB cargados) | Radeon AI PRO R9700 32 GB, ROCm |
| Encoding multimodal 2 imagenes (556 tokens, frio) | 6,68 s, pico 14,55 GiB VRAM | Radeon AI PRO R9700 32 GB, ROCm |
| Encoding multimodal 1 imagen (283 tokens, caliente) | 2,90 s, pico 14,46 GiB VRAM | Radeon AI PRO R9700 32 GB, ROCm |
| Comparativa `nvfp4` emulado | ~49 s | Misma GPU |

## Requisitos de hardware

- VRAM para inferencia: 13,20 GiB de pesos en disco; pico medido de 14,55 GiB durante el encoding multimodal con activaciones.
- GPUs recomendadas: Radeon AI PRO R9700 32 GB (ROCm, RDNA 4 / gfx1201, verificado por el autor); en el lado NVIDIA, GPUs con kernels INT4 soportados por `comfy-kitchen` y al menos 16 GB de VRAM (el autor indica que cabe holgadamente en GPUs de 16 a 32 GB).
- GPUs de consumo: con 16 GB o mas de VRAM hay margen para el encoder de 13,20 GiB y las activaciones (pico 14,55 GiB); no disponible la lista concreta de modelos consumer verificados.
- Opciones de despliegue: ComfyUI con `comfy-kitchen` (`convrot_w4a4_linear`), nodo `CLIPLoader` con `type = minimax`, y nodos MiniMax H3 Image to Video / Reference to Video. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: carga de 14,29 s y encoding de 6,68 s (frio, 2 imagenes, 556 tokens) o 2,90 s (caliente, 1 imagen, 283 tokens) en Radeon AI PRO R9700 32 GB; sin datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| `justusraw/Qwen3-VL-32B-Ultra-Heretic-MiniMax-H3-INT4-ConvRot` | INT4 ConvRot W4A4 + int8 embeddings + BF16 tower | 13,20 GiB | Si (BF16) | Apache 2.0 | Foco en ROCm RDNA 4 y NVIDIA; 14,55 GiB pico VRAM |
| `ethanfel/Qwen3-VL-32B-Ultra-Heretic-MiniMax-H3-ComfyUI-INT8-ConvRot` | INT8 ConvRot | 24,55 GiB | Si | No disponible en la informacion dada | Modelo de partida; requiere mas VRAM |
| `llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic` | BF16 (base sin cuantizar) | No disponible | Si | No disponible en la informacion dada | Base sin censura del linaje |
| MiniMax H3 text encoder original | No disponible | No disponible | No disponible | No disponible | No se aportan datos comparativos |

## Limitaciones y advertencias

- Idiomas: la model card declara solo ingles (`en`); no hay soporte multilingue documentado.
- Naturaleza "uncensored"/"abliterated": el desbloqueo de la familia heretic puede aumentar la probabilidad de contenido sensible, sesgado o inapropiado en produccion; requiere filtrado y moderacion externos.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Perdida de precision por cuantizacion: la conversion INT4 vs INT8 muestra similitud coseno media de 0,986583 y minima de 0,983492; no hay evaluacion de impacto en tareas downstream.
- Restricciones tecnicas: el checkpoint usa un layout propietario (`convrot_w4a4`) que exige una version actual de ComfyUI con soporte de `comfy-kitchen`; no es cargable en runtimes que no implementen ese layout (vLLM, llama.cpp, etc. no documentados).
- Uso previsto acotado: esta pensado como text encoder de MiniMax H3 en ComfyUI, no como modelo de chat general; la longitud de contexto y el comportamiento en generacion de texto libre no estan documentados.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado con un modelo desbloqueado recae en el desplegador.
- Datos de validacion limitados: las metricas de rendimiento proceden de una unica GPU (Radeon AI PRO R9700 32 GB con ROCm); no hay mediciones en NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/justusraw/Qwen3-VL-32B-Ultra-Heretic-MiniMax-H3-INT4-ConvRot
- Modelo de partida (INT8-ConvRot, MiniMax H3, ComfyUI): https://huggingface.co/ethanfel/Qwen3-VL-32B-Ultra-Heretic-MiniMax-H3-ComfyUI-INT8-ConvRot
- Modelo base sin censura: https://huggingface.co/llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
