# lazzyfair/Ajax-9B-MLX-4bit-GPTQ

## Resumen

Ajax-9B-MLX-4bit-GPTQ es una cuantización a 4 bits calibrada, en formato nativo MLX para Apple Silicon, del modelo pewdsiepie/Ajax-9B, que a su vez deriva de Qwen/Qwen3.5-9B (24 capas GatedDeltaNet, 8 capas de atención completa, 1 MTP y un codificador ViT). Lo publica el usuario lazzyfair como reemplazo directo («drop-in») de pewdsiepie/Ajax-9B-MLX-4bit: mantiene intactos el adaptador LoRA `ajax-adapter`, `mtp.safetensors`, `router/` y el script `serve_ajax.py`, y se ejecuta sin modificaciones sobre `mlx-vlm==0.8.6`.

El problema que aborda es la pérdida de calidad de la cuantización no calibrada original (RTN Q4-g128, 48,3 en GAIA frente a 54,7 en BF16). Esta versión aplica GPTQ con Hessiano reducido por Bayes empírico, OptClip ponderado y un refit de mínimos cuadrados en dos pasos sobre 524.288 tokens equilibrados (razonamiento, etiquetas think, código, tool calling XML, prosa y diálogo), manteniendo las 48 compuertas GatedDeltaNet en BF16 y las capas 0, 1, 30, 31 y `lm_head` en Q8-g64.

Es relevante para desarrolladores que despliegan agentes con tool calling en Mac con memoria unificada: reduce la divergencia KL en etiquetas think un 61,7 % respecto al build publicado, con el mismo peso en disco (7,52 GB frente a 7,55 GB) y sin código de runtime propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 24 capas GatedDeltaNet + 8 capas de atención completa + 1 cabeza MTP + codificador ViT |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine: Q4-g64 calibrado (MLP y `linear_attn.out_proj` de capas 2..29), Q6-g64 (`in_proj_qkv`/`in_proj_z`, `self_attn`, `embed_tokens`), Q8-g64 (capas 0, 1, 30, 31 y `lm_head`), BF16 (48 compuertas `in_proj_a`/`in_proj_b`, ViT y `mtp.safetensors`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más `ajax-adapter` LoRA y `mtp.safetensors` en el mismo repositorio |

## Arquitectura y entrenamiento

El modelo base combina capas GatedDeltaNet (atención lineal con decaimiento por compuertas) con capas de atención completa en una proporción 24:8, e incorpora una cabeza de predicción multi-token (MTP) que permite decodificación especulativa con `--draft-kind mtp --draft-block-size 3`. El codificador ViT se conserva en BF16, aunque la model card no detalla las capacidades de visión resultantes. El adaptador `ajax-adapter` se aplica en tiempo de carga (`--adapter-path`) y estuvo activo durante todo el proceso de calibración.

La cuantización se realizó con GPTQ-Affine de Hessiano reducido, OptClip ponderado y un refit en dos pasos de mínimos cuadrados, con `desc_act=False` y orden natural de columnas, sobre 524.288 tokens balanceados entre razonamiento, etiquetas think, código con tool calling XML, prosa y diálogo, verificando cero solapamiento con los conjuntos de evaluación reservados. No se produjeron rollbacks ni escalados de amortiguamiento en ninguna de las 32 capas. No hay información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento: verificado en end-to-end con `17*23=391` en 0,887 s en un M4 Pro.
- Tool calling y function calling en formato XML: 16/16 en comprobaciones libres reservadas, incluyendo llamadas `fetch_page` con URL exacta en 3,345 s mediante la API `tools` compatible con OpenAI.
- Uso como agente: el repositorio incluye `router/` y `serve_ajax.py` del modelo original, orientados a flujos de agente con búsqueda web (arnés Odysseus).
- Recuperación en contexto largo: prueba de aguja en 4K superada (`True`).
- Conocimiento cerrado: 24/24 en trivia cerrada reservada.
- Decodificación especulativa mediante la cabeza MTP incluida.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think integrado en el formato de entrenamiento y evaluado por divergencia KL.

## Casos de uso

- Agentes con búsqueda web en Mac: el modelo incluye el router y el adaptador del proyecto Ajax, pensados para el arnés Odysseus; su tool calling XML verificado permite encadenar llamadas `fetch_page` y razonamiento multi-paso en local.
- Asistentes de programación en Apple Silicon: con ~28 tok/s en decodificación simple y ~48-52 tok/s con MTP3 en un M4 Pro de 24 GB, es viable como asistente interactivo con tool calling para editar código y ejecutar comandos.
- Automatización de tareas de agente en portátiles: el pico de memoria Metal es de 9,88 GB en una herramienta de 840 tokens y 10,45 GB con aguja de 3K, lo que deja margen en equipos de 16-24 GB de memoria unificada.
- Sustitución directa de despliegues existentes de Ajax-9B-MLX-4bit: al conservar `ajax-adapter`, `mtp.safetensors`, `router/` y `serve_ajax.py`, se puede cambiar el directorio de pesos sin tocar el código de servicio y reducir la divergencia KL en etiquetas think un 61,7 %.
- Procesamiento de documentos largos con recuperación: la ventana admite al menos 4K tokens con recuperación exacta verificada; adecuado para resumir y consultar documentación técnica en local.
- Evaluación de cuantizaciones: el repositorio incluye scripts de cuantización, prompts y benchmarks con recibos JSON y `SHA256SUMS.txt`, útil como referencia reproducible para comparar técnicas GPTQ frente a RTN en MLX.
- Servicio local compatible con OpenAI: `serve_ajax.py` expone un endpoint HTTP con soporte de `tools`, integrable en pipelines internos sin salida a la nube.

## Benchmarks y rendimiento

Calidad frente al profesor BF16 + `ajax-adapter` (evaluación con teacher forcing):

| Modelo | `model.safetensors` | Disco total | KL etiquetas think | KL tool_call | KL Tok0 | PPL combinada | PPL WikiText-2 | PPL código |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 + adapter (profesor) | 18,82 GB | 19,65 GB | 0,0000 | 0,0000 | 0,0000 | 7,069 | 9,069 | 2,799 |
| Ajax-9B-MLX-4bit publicado | 7,55 GB | 8,38 GB | 0,0149 | 0,0109 | 0,0549 | 7,393 | 9,656 | 2,809 |
| Este build (drop-in + adapter) | 7,52 GB | 8,35 GB | 0,0057 (-61,7 %) | 0,0093 (-15,0 %) | 0,0532 | 7,090 (93,4 % rec.) | 9,081 (98,0 %) | 2,797 |
| Compañero fusionado (-Merged) | 7,89 GB | 8,37 GB | 0,0060 (-59,8 %) | 0,0071 (-35,3 %) | 0,0711 | 7,086 (94,8 % rec.) | 9,067 (paridad BF16) | 2,815 |

Rendimiento en Apple M4 Pro de 24 GB (`mlx-vlm==0.8.6`):

| Métrica | Ajax-9B-MLX-4bit publicado | Este build | Compañero -Merged |
|---|---:|---:|---:|
| Carga en frío | 3,46 s | 3,13 s | 3,02 s |
| RAM Metal cargada (con MTP) | 8,38 GB | 8,35 GB | 8,38 GB |
| Pico RAM Metal (herramienta 840 tok / aguja 3K) | 9,87 / 10,47 GB | 9,88 / 10,45 GB | 9,49 / 10,07 GB |
| Decodificación K=0 (código / herramienta / aguja 3K) | 27,1 / 26,6 / 27,6 tok/s | 27,9 / 27,7 / 28,9 tok/s | 35,2 / 34,9 / 35,4 tok/s |
| Decodificación MTP3 (código / herramienta / aguja 3K) | 49,3 / 49,6 / 37,8 tok/s | 48,3 / 51,7 / 39,0 tok/s | 55,9 / 51,9 / 41,2 tok/s |
| Prefill (herramienta 840 tok / aguja 3.084 tok) | 383 / 390 tok/s | 383 / 392 tok/s | 427 / 438 tok/s |

No se evaluó directamente en GAIA, BrowseComp ni WideSearch por requerir el arnés de búsqueda Odysseus y `ajax-router`. La model card cita 52,2 en GAIA para la cuantización GPTQ-Int4 de NVIDIA y 54,7 para BF16, pero esta compilación no los ha medido.

## Requisitos de hardware

- VRAM: 8,35 GB de RAM Metal cargada con MTP y pico de 9,88-10,45 GB en escenarios de agente y contexto largo.
- GPU: exclusivamente Apple Silicon con MLX; probado en Apple M4 Pro de 24 GB con `mlx-vlm==0.8.6`. No hay datos para M1, M2, M3, M4 base ni Max/Ultra.
- Consumo: cabe en un Mac con 16 GB de memoria unificada para prompts cortos; 24 GB recomendado para tool calling y contextos de 3K.
- Despliegue: `mlx` / `mlx-vlm==0.8.6` con `serve_ajax.py` y `--adapter-path ajax-adapter --draft-kind mtp --draft-block-size 3`. No es compatible con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX.
- Latencia y throughput: 27,9 tok/s (K=0) y 48,3-51,7 tok/s (MTP3) en decodificación; prefill de 383-392 tok/s. Carga en frío de 3,13 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL think / PPL combinada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax-9B-MLX-4bit-GPTQ (este) | 9B | No disponible | 0,0057 / 7,090 | Apache-2.0 | Hugging Face, MLX |
| pewdsiepie/Ajax-9B-MLX-4bit | 9B | No disponible | 0,0149 / 7,393 | Apache-2.0 | Hugging Face, MLX |
| lazzyfair/Ajax-9B-MLX-4bit-GPTQ-Merged | 9B | No disponible | 0,0060 / 7,086 | Apache-2.0 | Hugging Face, MLX |
| pewdsiepie/Ajax-9B-GPTQ-Int4 | 9B | No disponible | GAIA 52,2 frente a 54,7 BF16 | Apache-2.0 | Hugging Face, NVIDIA |

El compañero fusionado ofrece más velocidad (+30 % con K=0 y +13,5 % con MTP) y menor pico de memoria (-403 MB), a cambio de un archivo único de mayor tamaño (7,89 GB) y peor KL en Tok0.

## Limitaciones y advertencias

- Sin evaluación directa en GAIA, BrowseComp ni WideSearch: las métricas de agente de esta compilación son de teacher forcing y pruebas reservadas, no de ejecución completa del arnés.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni tasas de alucinación; el riesgo de alucinación en trivia cerrada se midió en 24/24 pero no cubre dominios abiertos.
- Idiomas soportados no disponibles: no hay garantía de rendimiento fuera de los idiomas presentes en la calibración.
- Longitud de contexto máxima no declarada; solo se verificó recuperación hasta 4K tokens.
- Dependencia estricta de MLX y `mlx-vlm==0.8.6`, más las piezas no cuantizadas (`ajax-adapter`, `mtp.safetensors`, `router/`): no es portable a GPUs NVIDIA ni a servidores CUDA sin reconvertir.
- El pico de RAM de ~10,5 GB puede provocar swap en equipos con 16 GB de memoria unificada si se usa contexto largo o tool calling extenso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado: conviene validar el despliegue antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lazzyfair/Ajax-9B-MLX-4bit-GPTQ
- Compañero fusionado: https://huggingface.co/lazzyfair/Ajax-9B-MLX-4bit-GPTQ-Merged
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Cuantización MLX de referencia: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-4bit
- Cuantización GPTQ-Int4 para NVIDIA: https://huggingface.co/pewdsiepie/Ajax-9B-GPTQ-Int4
- Arquitectura original: https://huggingface.co/Qwen/Qwen3.5-9B
