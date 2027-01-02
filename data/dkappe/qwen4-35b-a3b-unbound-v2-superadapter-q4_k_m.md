# dkappe/Qwen4-35B-A3B-Unbound-v2-SuperAdapter-Q4_K_M

## Resumen

Qwen4-35B-A3B-Unbound-v2-SuperAdapter-Q4_K_M es una build GGUF de dos shards del modelo Qwen4-35B-A3B-Unbound v2.0 de nokeepai, una variante afinada del Qwen/Qwen4-35B-A3B original, con un SuperAdapter LoRA fusionado en las proyecciones de atención completa. El adaptador combina cinco adaptadores de harness dedicados a agentes de programación (Pi, Hermes Agent, Codex CLI, OpenCode y OMP) en un único LoRA de rango 160 que se ha horneado sobre los tensores Q8_0 de atención. La build está orientada a inferencia local en llama.cpp y PolyStrata, con soporte multimodal mediante el proyector de visión `mmproj-BF16.gguf`. El modelo mantiene la arquitectura `qwen4exp` de MoE dispersa de 35B totales y ~3–4B activos, con un contexto nativo de 1.048.576 tokens y una capa MTP (multi-token prediction) integrada. No se han publicado benchmarks independientes para esta build; el autor la describe como una compatibilidad/smoke-tested, no como una release evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`: MoE dispersa multimodal con pila principal de 48 capas, capas de atención completa cada 4 (10 capas: 3, 7, 11, 15, 19, 23, 27, 31, 35, 39) y capas de atención lineal GDN; MTP nativo embebido |
| Parametros totales | 35B (metadatos del Hub: 56.376.690.560 pesos completos) |
| Parametros activos | ~3–4B |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 tokens en la receta smoke-test de PolyStrata/llama.cpp |
| Tipos de cuantizacion | Q4_K_M para los pesos; Q8_0 en las 40 proyecciones de atención fusionadas; Q5_0 para la tabla PLE; Q8_0 KV en la receta probada; Q8_0 PLE opcional compartido |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en 2 shards (`00001-of-00002`, `00002-of-00002`), con `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen4exp`, una MoE dispersa multimodal con 48 capas principales y 10 capas de atención completa intercaladas entre capas de atención lineal GDN (recurrente). Incluye un bloque MTP (multi-token prediction) embebido y una tabla PLE (per-layer token embedding) en el segundo shard. El modelo base `nokeepai/Qwen4-35B-A3B-Unbound` v2.0 es un fine-tune de `Qwen/Qwen4-35B-A3B`; el autor no detalla el dataset ni el número de tokens de ese entrenamiento.

La operación de merge se realizó con `merge-lora` de YellowRoseCx/gguf2strata a escala 1.0 sobre el shard 1: solo las 40 proyecciones Q8_0 de `q, k, v, o` en las 10 capas de atención completa se des-cuantizaron, recibieron el delta LoRA y se re-cuantizaron a Q8_0. Los 871 tensores restantes (expertos MoE, capas GDN, MTP, embeddings, referencia al tensor PLE y metadatos/plantilla de chat) se copiaron byte a byte. El SuperAdapter original es un LoRA F16 de rango 160 y `lora_alpha = 160`, resultado de combinar cinco adaptadores de rango 32 (Pi, Hermes Agent, Codex CLI, OpenCode, OMP) mediante un pipeline SWUDI-A + compress-then-merge. No se modificaron la torre de visión ni el bloque MTP.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo de razonamiento (`reasoning_effort`: `none`, `low`, `medium`, `high`, `xhigh`; el SuperAdapter se ensambló para `xhigh`).
- Generación de código y asistencia de programación en flujos agénticos con tool calling.
- Uso como agente multi-paso en harnesses de coding agents (Pi, Hermes Agent, Codex CLI, OpenCode, OMP), al estar fusionado el SuperAdapter correspondiente.
- Multimodal: entrada de imagen más texto mediante `mmproj-BF16.gguf` (en la receta de PolyStrata, la visión se ejecuta en CPU).
- Decodificación especulativa mediante el bloque MTP embebido (multi-token prediction).
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad de layout estándar `qwen4exp` en llama.cpp y PolyStrata, con tokenizer y plantilla de chat embebidos.

## Casos de uso

- Agentes de programación locales en CI/CLI: usar el modelo en Codex CLI, OpenCode o Pi para tareas de edición y refactor multi-paso, aprovechando que los adaptadores de estos harnesses están fusionados y que se recomienda `xhigh`.
- Autocompletado y revisión de código bajo demanda en máquinas de desarrollo: con Q4_K_M y ~3–4B activos, el modelo cabe en un RTX 4060 de 8 GB con 46 GB de RAM del sistema, lo que permite un asistente de código local sin dependencia de la API.
- Análisis de capturas e imágenes de UI para generar código o documentación: la pipeline `image-text-to-text` permite pasar capturas y solicitar explicaciones o scripts, con el proyector de visión BF16 y la ejecución en CPU en la receta probada.
- Atención al cliente o chat multi-turno en inglés y chino: la ventana nativa de 1.048.576 tokens y el modo de razonamiento configurable (`low` a `xhigh`) permiten ajustar latencia frente a profundidad en conversaciones largas.
- Investigación y evaluación de harness adapters: la build es útil para validar interacciones entre adaptadores de harness y el fine-tune Unbound v2.0 en tareas agénticas, comparando el comportamiento con y sin el SuperAdapter.
- Despliegue en entornos Linux con CUDA 13.0 y GPU de gama media: llama-server con `--ctx-size 262144 --jinja` permite servir el modelo con plantilla y tool calling estándar, integrable en pipelines internos.
- Procesamiento offline de documentos con tablas o figuras: el pipeline multimodal permite extraer información de imágenes y texto combinados sin salir del entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutaron benchmarks independientes y que la build es de compatibilidad/smoke-test, no evaluada frente a los adaptadores originales ni frente al fine-tune Unbound.

## Requisitos de hardware

- El repo pesa 38,2 GB: dos shards Q4_K_M de 23,2 GB + 14,1 GB y un `mmproj-BF16.gguf` de 0,9 GB.
- VRAM estimada para inferencia: el modelo completo en Q4_K_M requiere habitualmente entre 24 y 30 GB de VRAM si se carga entera en GPU; la receta probada con RTX 4060 de 8 GB usa offload masivo a RAM del sistema (46 GiB) con KV en Q8_0 y contexto 262.144, así que cabe en GPU de consumo muy parcialmente.
- GPU recomendadas: NVIDIA RTX 4060 8 GB con 46 GB de RAM (receta probada), A100/H100 para ejecución completa en GPU con contexto largo; RTX 4090 (24 GB) permitiría más capas en GPU pero no todo el modelo a contexto nativo.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj` y `--jinja`; el segundo shard se descubre automáticamente) y PolyStrata `v0.2.20-poly.20` (engine 0.1.66) con configuración `qwen4exp`, KV en Q8_0, MTP embebido, visión CPU y PLE Q8_0 compartido opcional (`--ple-gguf`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 SuperAdapter Q4_K_M (este) | 35B totales, ~3–4B activos | 1.048.576 nativos | Apache 2.0 | GGUF 2 shards en este repo | SuperAdapter LoRA fusionado en atención; sin benchmarks |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF v2.0 (base) | 35B totales, ~3–4B activos | 1.048.576 nativos | Apache 2.0 | GGUF en Hub | Fine-tune de Qwen4-35B-A3B; sin adaptadores de harness |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3–4B activos | 1.048.576 nativos | Apache 2.0 | Peso original en Hub | Modelo base original; sin arena de harness |

No se dispone de datos de rendimiento comparativo para estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sin benchmarks publicados: el propio autor indica que los adaptadores se entrenaron sobre `Qwen/Qwen4-35B-A3B` y se superpusieron sobre el fine-tune Unbound v2.0, sin evaluar la interacción entre ambos.
- Sesgos conocidos: no disponibles; el modelo solo declara inglés y chino como idiomas.
- Riesgo de alucinación: no cuantificado; el autor no publica tasas de veracidad ni evaluaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias del base model y de los adaptadores originales.
- El SuperAdapter fue ensamblado para `reasoning_effort: xhigh`; no está claro su comportamiento óptimo con otros niveles de esfuerzo.
- El modelo requiere dos ficheros de pesos y, para multimodal, el `mmproj` BF16 adicional; la ejecución en GPUs de 8 GB implica contexto reducido (262.144 en la receta probada) y uso intensivo de RAM del sistema.
- La receta de PolyStrata usa una tabla PLE Q8_0 opcional no incluida en el repo; sin ella, algunas configuraciones de PolyStrata no funcionarán como se describe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dkappe/Qwen4-35B-A3B-Unbound-v2-SuperAdapter-Q4_K_M
- Modelo base GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base Unbound v2.0: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SuperAdapter original: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Herramienta de merge: https://github.com/YellowRoseCx/gguf2strata (commit `9e193bc8577b71bc81cf890f01c22c57ff1e2840`)
