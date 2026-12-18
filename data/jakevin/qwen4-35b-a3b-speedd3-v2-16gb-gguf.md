# Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF

## Resumen

Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF es una cuantización GGUF de tercera generación del modelo Qwen4-35B-A3B (arquitectura MoE con 35B parámetros totales y 3B activos), publicada por el usuario Jakevin a partir de la conversión de Unsloth. El objetivo declarado es comprimir el modelo completo, incluidos los 256 expertos MoE y la tabla PLE de 20B parámetros, por debajo de los 16 GB para que pueda ejecutarse en GPUs de consumo y en Apple Silicon mediante `llama.cpp` estándar.

La ficha incluye además herramientas auxiliares en Python puro (`tw_filter/`): un bloqueo de chino tradicional con `logit_bias` sobre 27.835 tokens simplificados, un solucionador adaptativo de tres engranajes para preguntas tipo test (MMLU) y decodificación especulativa nativa con MTP (`blk.40`). El autor reporta mejoras medibles sobre MMLU-570 (de 75,09% a 88,95%) y un aumento de velocidad de decodificación de 51,24 a 62,0 tok/s en Apple M4 Pro.

El modelo está orientado a despliegue local con presupuesto de memoria ajustado, conservando visión (proyector BF16 de 0,90 GB), tool calling y modo de razonamiento con etiquetas think. La licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (multi-token prediction) y tabla PLE (20B parámetros) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiquetado comercial como 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible (ejemplos de uso con `-c 8192`) |
| Tipos de cuantizacion | GGUF mixta: IQ3_XXS (8 capas), IQ2_S (16 capas), IQ2_XS (16 capas), Q1_0 para la tabla PLE; imatrix multi-dominio (EN + ZH + Code) |
| Idiomas soportados | Inglés, chino (simplificado y tradicional con `--tw-lock`); resto no disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (2 shards: 12,86 GB + 2,88 GB; total 15,74 GB) + `mmproj-BF16.gguf` (0,90 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 256 expertos por capa con enrutamiento disperso que activa aproximadamente 3B parámetros por token. La cuantización Speed-D3 v2 asigna precisiones distintas por capa según un análisis empírico de sensibilidad KL (D3): `IQ3_XXS` en 8 capas críticas, `IQ2_S` en 16 capas y `IQ2_XS` en las 16 restantes, todo con una importance matrix multi-dominio (inglés, chino y código). No se elimina ningún experto.

Una innovación destacable es la preservación de la tabla PLE (20B parámetros) en cuantización `Q1_0` (2,88 GB), lo que según el autor no degrada el conocimiento del modelo. También se conserva la cabeza MTP en `blk.40`, que permite decodificación especulativa nativa con `llama.cpp` (`--spec-type draft-mtp`), con una tasa de aceptación reportada del 78,73%. No hay información sobre el entrenamiento original de Qwen4-35B-A3B (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino (simplificado y tradicional).
- Razonamiento con modo think (etiquetas think) y CoT conciso.
- Resolución de preguntas de opción múltiple mediante el solucionador de tres engranajes (`--auto-gear`).
- Soporte de visión mediante el proyector `mmproj-BF16.gguf`.
- Tool calling y function calling, compatible con la API de OpenAI expuesta por `llama-server` (`http://127.0.0.1:8081/v1`).
- Decodificación especulativa nativa con MTP y gating por confianza (`--spec-draft-n-max 5 --spec-draft-p-min 0.70`).
- Bloqueo de chino tradicional (`--tw-lock`) con 27.835 máscaras de `logit_bias` y fuga nula de simplificado reportada.
- Capacidad de razonamiento multi-paso con la variante "Uncensored" incluida en el lanzador.

## Casos de uso

- Despliegue local en equipos con 16 GB de VRAM o memoria unificada: el modelo cabe completo (15,74 GB) en `llama.cpp` con `-ngl 99`, lo que permite ejecutar un MoE de 35B en GPUs de consumo como RTX 4080/4090 o Mac con 16-24 GB.
- Asistente conversacional con tool calling: `llama-server` expone una API compatible con OpenAI, de modo que el modelo puede integrarse en pipelines existentes que usen function calling sin cambios en el cliente.
- Evaluación académica y benchmarking de opción múltiple: el solucionador de tres engranajes (`--auto-gear`) eleva el rendimiento en MMLU-570 del 75,09% al 88,95% en modelos por debajo de 16 GB, útil para experimentos de evaluación reproducibles.
- Procesamiento de documentos con imágenes: el proyector BF16 de 0,90 GB permite tareas de visión (descripción de imágenes, OCR asistido) junto con el backbone cuantizado.
- Generación de código en entornos con recursos limitados: la imatrix incluye dominio de código, lo que mantiene calidad aceptable en tareas de programación sin necesitar GPUs de datacenter.
- Atención en chino tradicional (Taiwán): el bloqueo `--tw-lock` garantiza salida en tradicional con 0,00% de fuga de simplificado, adecuado para productos dirigidos a ese mercado.
- Inferencia de baja latencia en Apple Silicon: con MTP y gating por confianza se alcanzan 62,0 tok/s en M4 Pro, suficiente para aplicaciones interactivas en local.

## Benchmarks y rendimiento

Mediciones del autor en Apple M4 Pro, `llama.cpp` b12973, `-ngl 99`:

| Metrica | Valor |
|---|---|
| WikiText-2 EN (PPL, ctx 512) | 8,4498 |
| Held-out ZH (PPL, ctx 512) | 10,9989 |
| Prefill (`llama-bench -p 512`) | 608,73 tok/s |
| Decode (`llama-bench -n 128`) | 51,24 tok/s |
| Decode `llama-server` sin MTP | 51,35 tok/s |
| Decode `llama-server` con MTP n=1 | 57,51 tok/s (1,12x, aceptación 78,73%) |
| Decode con gating por confianza (n=5, p>=0,70) | 62,0 tok/s (Original) / 62,1 tok/s (Uncensored) |

MMLU-570 con solucionador de tres engranajes:

| Etapa | Estrategia | MMLU-570 | STEM | Hard-8 STEM | Tiempo/Q |
|---|---|---|---|---|---|
| Baseline | Argmax 1 token A/B/C/D | 75,09% | 72,22% | 57,50% | 0,37 s |
| Gear 1 | + permutación cíclica 4-vías | 81,23% | 78,33% | 65,00% | 0,68 s |
| Gear 2 | + CoT corto con gating | 87,72% | 89,44% | 85,00% | 2,51 s |
| Gear 3 | + árbitro think profundo | 88,95% | 91,67% | 93,75% | 3,29 s |

## Requisitos de hardware

- VRAM mínima: ~15,74 GB para los dos shards GGUF; ~16,64 GB si se añade el proyector de visión.
- GPU recomendadas: RTX 4080/4090 (16-24 GB), RTX 3090, A6000, H100; Apple Silicon con 16-32 GB de memoria unificada (medido en M4 Pro).
- Cabe en GPU de consumo: sí, en RTX 4080/4090 y modelos con 16 GB o más, siempre que el contexto no supere los 8K tokens con margen de KV cache.
- Despliegue: `llama.cpp` (b12973 o superior), `llama-server`, y lanzador `npx qwen4-gguf` (Node.js >= 18, sin dependencias Python). No se menciona soporte en vLLM, Ollama ni TGI.
- Throughput estimado: 51-62 tok/s en Apple M4 Pro; no hay datos para GPUs NVIDIA.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la información disponible. El autor compara únicamente las variantes GGUF v2 y MLX v2 del mismo modelo (78,60% → 87,02% en MMLU-570 con MLX v2 bajo el solucionador de tres engranajes). No hay información sobre alternativas de la misma categoría (MoE de ~35B con 3B activos) en los datos proporcionados.

## Limitaciones y advertencias

- La cuantización agresiva (IQ2/IQ3 con Q1_0 en PLE) puede degradar tareas fuera de los dominios cubiertos por la imatrix (EN/ZH/Code).
- El rendimiento reportado (88,95% en MMLU-570) depende de un solucionador externo de tres engranajes con permutación cíclica y CoT; sin él, la precisión base es 75,09%.
- La licencia no está declarada, por lo que el uso comercial no puede confirmarse sin consultar el modelo base (`unsloth/Qwen4-35B-A3B-GGUF`) y la licencia original de Qwen4.
- El modelo base es un cuantizado de terceros; no se documenta la procedencia exacta de los pesos originales ni el entrenamiento de Qwen4-35B-A3B.
- La variante "Uncensored" puede generar contenido sin filtros de seguridad; no se detallan sus riesgos.
- El soporte de idiomas distinto de inglés y chino no está verificado.
- La decodificación especulativa MTP requiere `llama.cpp` b12973 o superior; versiones anteriores no la aprovechan.
- Riesgo de alucinación estándar en modelos cuantizados de baja precisión; no hay evaluación de factualidad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Lanzador npm: https://www.npmjs.com/package/qwen4-gguf
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
