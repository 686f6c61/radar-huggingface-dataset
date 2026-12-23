# goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-4bit-MLX

## Resumen

`gemma-4-12b-it-PHOTON-16x-MACaQ-4bit-MLX` es una cuantización en 4 bits con el pipeline MACaQ (afín, group size 64) de un checkpoint derivado de `google/gemma-4-12b-it`, convertido a formato MLX para Apple Silicon. El autor, `goodmai`, lo publica como vista previa de la "Fase 7" de su proyecto Basalt, basado en una arquitectura jerárquica propia (`PHOTONForCausalLM`) con chunking recursivo 16x y destilación desde `google/gemma-4-31B-it`.

El checkpoint se encuentra en una fase temprana de entrenamiento (46 millones de tokens vistos, `val_ppl = 92.39`), con una destilación completa de 400 millones de tokens todavía en curso. El autor advierte explícitamente de que presenta repetición de chunks de 4 tokens en generación libre, por lo que su interés principal es la validación del loader nativo PHOTON, la medición de throughput en Apple Silicon y la escalera de memoria hasta 35K de contexto, no la calidad conversacional.

El modelo ocupa 8,40 GB en 3 shards (frente a 27,79 GB del checkpoint BF16 de origen) y está pensado para ejecutarse con `basalt serve` sobre chips Apple M-series.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer jerarquico PHOTON (`PHOTONForCausalLM`) con chunking recursivo 16x `[4, 4]` |
| Parametros totales | No disponible (el recuento del repo es de 12B nominales sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 35K medidos en la escalera de contexto (35.121 tokens reales) |
| Tipos de cuantizacion | MACaQ afín 4-bit (group size 64) en 382 capas lineales; embeddings, chunkers y `lm_head` en 6-bit afín; `Conv1d` 3D y normas en BF16 denso |
| Idiomas soportados | No disponible (la model card incluye prompts de prueba en ingles y ruso) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | MLX safetensors (3 shards, 8,40 GB) |

## Arquitectura y entrenamiento

La arquitectura es una variante jerárquica denominada PHOTON (`PHOTONForCausalLM`), implementada en el proyecto Basalt del autor, con chunking recursivo 16x de configuración `[4, 4]`. El modelo donante es `google/gemma-4-12b-it` y el profesor de destilación es `google/gemma-4-31B-it`. El checkpoint procede de `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` (commit `3a36228aae8b`, Fase 7, 46M tokens vistos, `val_ppl = 92.39`), con una destilación completa de 400M tokens todavía en curso en el momento de la publicación.

La cuantización se realizó con el pipeline nativo MACaQ de Basalt (`--no-pv`), calibrado con Hessian: 382 capas lineales cuantizadas a 4 bits afín con group size 64 (142.532.746 bit flips registrados), embeddings y chunkers en 6 bits afín, y `Conv1d` 3D más normas conservados en BF16 denso. La conversión tardó 12 minutos y 14 segundos en un M4 Pro de 24 GB. No se detallan datos sobre composición del dataset, RLHF/DPO ni innovaciones adicionales más allá del propio esquema de chunking jerárquico.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, tag `conversational`).
- Razonamiento, código y matemáticas: no hay evidencia publicada en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se documentan prompts de prueba en inglés y ruso.
- Capacidad especial: contexto largo medido hasta 35K tokens con gestión de memoria en Apple Silicon.
- Modo thinking: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Validación de throughput en Apple Silicon: el checkpoint sirve para medir velocidad de decodificación y prefill en chips M-series con `basalt serve`; en M4 Pro (24 GB) alcanza 131,4 tok/s en decodificación a temperatura 0 y 2.704 tok/s de prefill a 16K de contexto.
- Pruebas de escalera de memoria hasta 35K de contexto: permite verificar el comportamiento del loader PHOTON y el uso de VRAM (de 8,62 GB a 512 tokens hasta 10,06 GB a 32K) con prefijos únicos en frío.
- Integración con APIs locales: `basalt serve --rest` expone endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP, útil para probar clientes y agentes contra un modelo local en Mac.
- Benchmarking de cuantización MACaQ 4-bit: el checkpoint permite comparar la degradación de perplejidad (`val_ppl = 92.39`) frente al BF16 de origen y evaluar el impacto de los 142M de bit flips.
- Desarrollo de pipelines de destilación jerárquica: sirve como referencia para reproducir la conversión de un modelo Gemma 12B a un esquema PHOTON 16x con destilación desde un 31B.
- Pruebas de carga y SLO en local: la telemetría publicada (72,7% de utilización de ancho de banda de memoria, `itl_p50 = 6,19 ms`, `decode_tps = 110,1` de media) permite calibrar pruebas de serving con restricciones de memoria.

## Benchmarks y rendimiento

Datos medidos en Apple M4 Pro (24 GB, 273 GB/s) con `basalt serve` (`--no-model-probe`, kernels Metal nativos al 100%, 0 fallbacks, 0 estados no finitos):

| Metrica / Prompt | Prompt Tok | TTFT | Decode (tok/s) |
|---|---:|---:|---:|
| Carga en frio del modelo | — | 4,29 s | — |
| `en_t0.0` (T=0.0) | 27 | 0,157 s | 131,4 |
| `en_t0.7` (T=0.7) | 24 | 0,146 s | 113,2 |
| `ru_t0.7` (T=0.7) | 29 | 0,140 s | 117,9 |

Escalera de contexto vectorizada (512 → 35K, prefijos únicos en frío, `cached = 0`, `max_tokens = 64`, T = 0.0):

| Contexto objetivo | Prompt Tok reales | TTFT | Prefill | Decode | VRAM pico | Presion |
|---:|---:|---:|---:|---:|---:|---|
| 512 | 598 | 0,44 s | 1.364 tok/s | 121,4 tok/s | 8,62 GB | normal |
| 2K | 2.203 | 1,16 s | 1.902 tok/s | 120,6 tok/s | 9,07 GB | normal |
| 4K | 4.371 | 1,82 s | 2.402 tok/s | 117,8 tok/s | 9,33 GB | normal |
| 8K | 8.760 | 3,56 s | 2.459 tok/s | 113,5 tok/s | 9,35 GB | normal |
| 16K | 17.571 | 6,50 s | 2.704 tok/s | 98,9 tok/s | 9,47 GB | normal |
| 32K | 35.121 | 13,17 s | 2.666 tok/s | 95,6 tok/s | 10,06 GB | warning (0 evictions) |

Telemetria de serving SLO: `memory_bound`, 72,7% de utilización de ancho de banda de memoria (198,4 / 273 GB/s), `decode_tps = 110,1` de media, `itl_p50 = 6,19 ms`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8,40 GB de pesos en 3 shards; 8.629 MB de RAM declarados; pico medido de 8,62 GB a 512 tokens y 10,06 GB a 32K de contexto.
- GPU recomendadas: Apple Silicon con Metal; las mediciones publicadas son de un M4 Pro de 24 GB (273 GB/s).
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 16 GB de memoria unificada; no hay datos de ejecución en GPU NVIDIA/AMD.
- Opciones de despliegue: `basalt serve` (v0.20.0+, Swift 6.4 / MLX), con endpoints OpenAI, Anthropic y MCP (`--mcp`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,14–0,16 s en prompts cortos; 131,4 tok/s de decodificación a T=0; prefill de hasta 2.704 tok/s a 16K; decodificación de 95,6 tok/s a 32K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo, por lo que la comparación se limita a características estructurales y de despliegue:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| `goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-4bit-MLX` | 12B nominales (no verificado) | 35K medidos | MACaQ 4-bit afín (group 64) + 6-bit en embeddings | Gemma | MLX / Basalt en Apple Silicon |
| `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` (origen BF16) | 12B nominales | No disponible | BF16 (27,79 GB) | Gemma | MLX / Basalt |
| `google/gemma-4-12b-it` (modelo base) | 12B nominales | No disponible | Original sin cuantizar | Gemma | Ecosistema Gemma |
| `google/gemma-4-31B-it` (profesor) | 31B nominales | No disponible | Original sin cuantizar | Gemma | Ecosistema Gemma |

No hay datos de rendimiento comparativo (perplejidad, benchmarks de tarea) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Fase temprana de entrenamiento: 46M tokens vistos frente a los 400M previstos; `val_ppl = 92.39`, lo que indica calidad de modelado aún lejos de un modelo maduro.
- Repetición de chunks de 4 tokens en generación libre, advertida explícitamente por el autor; no es apto para producción conversacional.
- Sin benchmarks de calidad publicados (MMLU, HumanEval, GSM8K, etc.); no se puede evaluar su rendimiento en tareas reales.
- Idiomas soportados no documentados; solo hay pruebas en inglés y ruso.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google Gemma y a las políticas de uso aceptable asociadas.
- Dependencia de un runtime específico: requiere `basalt serve` v0.20.0+ en Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- El recuento de parámetros del repo no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir del identificador "12b".
- Riesgo de alucinación y de deriva en contextos largos no evaluado con métricas de calidad; la escalera de contexto solo mide memoria y velocidad, no exactitud.
- Presión de memoria en "warning" a 32K de contexto (10,06 GB pico), con 0 evictions registradas, pero sin margen amplio en máquinas de 16 GB.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-4bit-MLX
- Checkpoint BF16 de origen: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MLX
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Repositorio Basalt: https://github.com/goodmai/basalt
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
