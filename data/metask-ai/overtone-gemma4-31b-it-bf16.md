# metask-ai/OVERTONE-Gemma4-31B-it-BF16

## Resumen

OVERTONE-Gemma4-31B-it-BF16 es un cartucho de decodificación especulativa empaquetado (bundled, no fusionado en los pesos) para el modelo multimodal `google/gemma-4-31B-it` en precisión BF16, desarrollado por Metask Lab (metask-ai). No modifica los pesos base: ejecuta dos grafos sobre `W_base` congelado, un grafo `DraftAndPlan` con adaptadores LoRA/KV temporales activados que propone tokens borrador, y un grafo `VerifyAndCommit` con los adaptadores desactivados que verifica los árboles borrador con los pesos exactos del modelo base.

El modelo base es un transformer multimodal Gemma 4 de 31.273 millones de parámetros únicos (con torre de visión de 575,7 millones de parámetros y modelo de lenguaje de 30.697 millones), empaquetado en 2 shards BF16 que suman 58,25 GiB en disco. El cartucho OVERTONE añade 199,9 millones de parámetros en un fichero `overtone_cartridge.safetensors` de 381,37 MiB (407,15 MiB residentes con selectores y normas promovidos a FP32) y 0,0 GiB de KV cache persistente para el borrador.

Es relevante porque demuestra una aproximación a la decodificación especulativa con garantías teóricas de distribución idéntica al modelo base (TVD = 0,0 en aritmética exacta para T >= 0), manteniendo compatibilidad total con `transformers` estándar mediante `from_pretrained` sobre los pesos sin modificar. La licencia del modelo base es la Gemma 4 License de Google, pese a que el tag del Hub declara Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con atención híbrida sliding-window (SWA-1024) y global, más torre de visión; decodificación especulativa dual-graph (DraftAndPlan + VerifyAndCommit) |
| Parametros totales | 31.473.023.052 elementos únicos (31.273.088.876 del modelo base + 199.934.176 del cartucho) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K en el harness de evaluación D2 con KV acotado por SWA (50 capas SWA-1024 + 10 globales); el CLI standalone asigna KV uniforme de 60 capas hasta `max_seq_len` (escenarios cortos/medios) |
| Tipos de cuantizacion | No disponible (el release se distribuye exclusivamente en BF16, sin cuantización) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 en el tag del Hub; `license_link` apunta a Google Gemma 4 License (https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (index.json + 2 shards BF16) más `overtone_cartridge.safetensors` separado |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer multimodal con pipeline `image-text-to-text`. OVERTONE añade dos grafos que operan sobre los pesos base congelados. `DraftAndPlan` (adaptadores ON) lee 7 capas muestreadas (`L1, L12, L23, L35, L46, L53, L59`, implementadas como 6 forward hooks más `last_hidden_state` de la capa 59) y enruta tokens borrador temporales por adaptadores Top-6 LoRA/staging-KV en `L54–L59` (`q/o: r=160`, `gate/up/down: r=144`, `kv: r=16`; la capa 59 omite `v_lora_B` por `k_eq_v=true`), con 0,0 GiB de KV cache persistente. `VerifyAndCommit` (adaptadores OFF) verifica los árboles borrador con los pesos base exactos e inmutables, de ahí el TVD = 0,0 teórico.

El cartucho se compone de 170 tensores: `adapters.*` (60 tensores, 98.344.960 parámetros), `bridge.*` (78 tensores, 86.977.504), `kv_adapters.*` (17 tensores, 1.204.224) y `v2_selector.*` (15 tensores, 13.407.488). En tiempo de ejecución se promueven a FP32 15 selectores (13.407.488 parámetros, 51,1455 MiB) y 35 normas `bridge.*norm*.weight` (121.824 parámetros, 0,4647 MiB), junto a 120 tensores BF16 (186.404.864 parámetros, 355,5391 MiB). No se proporciona información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline `image-text-to-text`), heredando las capacidades del modelo base Gemma 4.
- Decodificación especulativa exacta frente al modelo base en aritmética exacta (TVD = 0,0 para T >= 0).
- Verificación estricta de pesos base mediante `--check-wbase-sha` en el CLI `overtone-gemma4`.
- Benchmark integrado con barrido de temperaturas y tamaños de lote (`overtone-gemma4 bench`) y modo comparativo contra autoregressive (`--with-ar`).
- Compatibilidad limpia con `transformers` estándar mediante `from_pretrained` (sin warnings de claves faltantes o inesperadas).
- Soporte de `endpoints_compatible` según los tags del Hub.
- Adaptación a procesamiento por lotes en serving (`B = 1..24` en la verificación de serving).
- No se documentan en la información disponible capacidades específicas de tool calling, agentes o modo thinking.

## Casos de uso

- Serving acelerado de Gemma 4 en producción: el cartucho permite ejecutar decodificación especulativa sobre los pesos base sin fusionarlos, manteniendo la distribución del verificador intacta; adecuado para endpoints de generación de texto e imagen-texto compatibles con `endpoints_compatible`.
- Verificación de reproducibilidad frente a autoregressive: el modo `bench --with-ar` permite medir deltas de precisión macro4 (`macro4_acc_delta`) frente a AR en los mismos prompts, útil en pipelines de validación de cambios de inferencia.
- Despliegue en entornos con requisitos de trazabilidad: `verify --check-wbase-sha` comprueba la integridad de los pesos base frente a modificaciones accidentales, aplicable en auditorías de modelos.
- Investigación en decodificación especulativa: la separación entre adaptadores borrador y verificación exacta facilita experimentos sobre estrategias de drafting sin contaminar los pesos base.
- Evaluaciones por lotes de modelos multimodales: el barrido `--temps 0.0,0.6,1.0 --batch-sizes 1,4,8,16,24` permite caracterizar el comportamiento del modelo en distintos regímenes de sampling y batching.
- Integración como componente de una cadena de herramientas existente: al cargar los shards con `from_pretrained` sin warnings, puede convivir con pipelines `transformers` ya desplegados que luego habilitan OVERTONE mediante el CLI/API `overtone-gemma4`.
- Reproducción de benchmarks: `benchmarks/reproduce.py` con `--with-ar-baseline` genera resultados JSON comparables para equipos de evaluación.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Exactitud de secuencia greedy vs. AR (D1) | 82,08% (197/240) | T=0, bs=1, N=240 |
| Exactitud de secuencia greedy vs. AR (val48) | 41,67% (20/48) | T=0, bs=1, N=48 |
| `macro4_acc_delta` vs. AR en los 4 benchmarks D1 (192 prompts) | +0,00 pp (114/192) | bs=1 |
| `macro4_acc_delta` vs. AR | +0,00 pp (112/192) | bs=16 |
| `macro4_acc_delta` vs. AR | −0,52 pp (113/192) | bs=4 |
| `macro4_acc_delta` vs. AR | −0,52 pp (112/192) | bs=8 |
| `macro4_acc_delta` vs. AR | −0,52 pp (114/192) | bs=24 |
| TVD teórico | 0,0 | T >= 0, aritmética exacta |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. En BF16 la salida no es bit-a-bit idéntica a AR porque `Q=1` GEMV y `Q>1` TensorCore GEMM rompen empates cercanos de forma distinta.

## Requisitos de hardware

- VRAM estimada para inferencia: >= 80 GiB HBM en BF16 (requisito mínimo indicado por el autor). Los shards BF16 del modelo base ocupan 58,25 GiB en disco; el cartucho ocupa 381,37 MiB en disco y 407,15 MiB residentes.
- GPU de referencia: NVIDIA H200 (141 GiB HBM3e, 139,80 GiB direccionables) para los benchmarks de referencia.
- GPU recomendadas: H200; requisito mínimo genérico >= 80 GiB HBM (equivalente a H100/A100 de 80 GiB en términos de memoria, aunque no se especifica su validación).
- No cabe en GPU de consumo (RTX 4090, etc.) en BF16; no hay release cuantizado.
- Opciones de despliegue: librería `transformers` estándar (carga de shards base), CLI/API `overtone-gemma4` (wheel v0.1.0 o instalación vía git). El release no incluye ni promete servidor SGLang ni HTTP.
- KV cache: el CLI standalone asigna KV uniforme de 60 capas hasta `max_seq_len`; el harness de evaluación D2 reporta 20,78 GiB/seq a 256K con KV acotado por SWA (50× SWA-1024 + 10× Global).
- Latencia y throughput: no disponibles (no hay cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especificidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OVERTONE-Gemma4-31B-it-BF16 | 31.473.023.052 únicos (base 31.273.088.876) | 256K con SWA (harness D2) | Decodificación especulativa exacta sobre Gemma 4 | Apache-2.0 (tag Hub) / Gemma 4 License (link) | Hugging Face metask-ai |
| google/gemma-4-31B-it | No disponible (base con 31.273.088.876 únicos) | No disponible | Modelo base multimodal autoregressive | Gemma 4 License | Hugging Face google |
| Gemma 4 31B cuantizado (GGUF) | No disponible | No disponible | Inferencia en menor precisión para hardware reducido | No disponible | No disponible |

No se dispone de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación heredado del modelo base; OVERTONE no lo mitiga y la verificación exacta solo garantiza la distribución frente a los pesos base, no la factualidad.
- En BF16 la salida no es bit-a-bit idéntica a autoregressive: la concordancia greedy es 82,08% en D1 y 41,67% en val48, con deltas de puntuación de hasta −0,52 pp en determinados tamaños de lote.
- La garantía TVD = 0,0 solo se sostiene en aritmética exacta; no se cumple en ejecución BF16.
- Conflicto de licencias: el tag del Hub declara Apache-2.0, pero el `license_link` apunta a Google Gemma 4 License. Conviene verificar las restricciones de uso comercial de la licencia de Gemma antes de producción.
- Requisito de hardware elevado (>= 80 GiB HBM en BF16); no hay variantes cuantizadas en este release.
- El CLI standalone asigna KV uniforme de 60 capas, no apto para contextos muy largos con memoria acotada; el dato de 20,78 GiB/seq a 256K proviene exclusivamente del harness D2.
- No se empaqueta servidor HTTP ni backend SGLang; no hay soporte documentado de tool calling, agentes ni modo thinking.
- Idiomas soportados no disponibles en los metadatos; composición del dataset de entrenamiento no disponible.
- La fusión de los adaptadores en los pesos base corrompería la distribución del verificador; debe mantenerse `overtone_cartridge.safetensors` separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metask-ai/OVERTONE-Gemma4-31B-it-BF16
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de código: https://github.com/metask-ai/overtone-gemma4
- Wheel v0.1.0: https://github.com/metask-ai/overtone-gemma4/releases/download/v0.1.0/overtone_gemma4-0.1.0-py3-none-any.whl
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
