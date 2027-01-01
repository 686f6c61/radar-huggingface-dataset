# delirious6423/Muse-Glimmer-1.5-30B-FITQ2-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-3.5bpw es un checkpoint cuantizado con el esquema FITQ 2.0 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por delirious6423 en Hugging Face. Su objetivo es comprimir un modelo de 30B (familia Muse-Glimmer 1.5) hasta 3,50 bits por peso (bpw) para que quepa en GPUs de 16 GB, manteniendo una fidelidad logit muy alta frente al profesor BF16 (KLD de respuesta de 0,0068 y perplejidad de 1,1295 frente a 1,1230 del BF16).

El repo ocupa 13,7 GB y los metadatos del Hub declaran 5.447.329.552 parámetros en el checkpoint; la model card describe el modelo base como un transformer de 30B con 13 capas globales y 39 capas de atención de ventana deslizante (SWA), además de un drafter DFlash-2 para decodificación especulativa. La cuantización combina códigos `fq3` a `fq5` por tensor, activaciones dinámicas `A8` en bloques de 128 y un `embed_tokens` de 1,35 GB que puede descargarse a CPU, lo que permite ejecutar el modelo en GPUs de 16 GB con contextos de hasta 200K tokens.

Su relevancia radica en que demuestra una cuantización de 3,5 bpw que supera en fidelidad a baselines NVFP4 de 4,5 bpw y reduce el requisito de VRAM de 55,59 GB (BF16) a unos 15,73 GB, con compatibilidad nativa TP=1 y TP=2 y verificación mediante `fitq verify`. La licencia Apache 2.0 facilita su uso en entornos de producción e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 13 capas globales y 39 capas de atención de ventana deslizante (SWA); cuantización FITQ 2.0 |
| Parametros totales | 5.447.329.552 (metadatos del Hub); modelo base etiquetado como 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 200K con KV en Q8 en GPU de 16 GB; 264K con KV asimétrico K=q8/V=q4; 378K con KV global-only Q4 |
| Tipos de cuantizacion | FITQ 2.0 a 3,50 bpw efectivos (`fq3`, `fq3p5`, `fq4`, `fq4p5`, `fq5`, `plain8`); activaciones A8 dinámicas en bloques de 128; KV cache Q8, asimétrico K=q8/V=q4 y global-only Q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, 13,72 GB de pesos / 13,75 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con una mezcla de 13 capas de atención global y 39 capas de atención de ventana deslizante (SWA), según los datos de la tarjeta del cuantizador. El checkpoint FITQ 2.0 (formato `v2`, `rot_in_max = 128`) asigna a cada tensor uno de seis códigos de cuantización: `fq3` (3,00 bpw, 68 tensores, 34,1% del peso), `fq3p5` (3,50 bpw, 88 tensores, 44,1%), `fq4` (4,00 bpw, 40 tensores, 2,2%), `fq4p5` (4,50 bpw, 192 tensores, 11,7%), `fq5` (5,00 bpw, 28 tensores, 2,9%) y `plain8` (8,00 bpw, 1 tensor, 5,1%), lo que da un promedio efectivo de 3,50 bpw.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO). La cuantización fue realizada con la herramienta FITQ (commit `d39814ecbb72ffe7cfaeb223f8dd32cb801e76e8`) y verificada con `fitq verify` = PASS. El repo incluye además un drafter DFlash-2 `fq4` (~1,54 GB estimados, aún en proceso de subida) para decodificación especulativa; el drafter upstream de referencia es `meta-models/Muse-Glimmer-1.5-30B-assistant` (5,54 GB en BF16).

## Capacidades

- Generación de texto y conversación (`pipeline_tag: text-generation`, tag `conversational`).
- Decodificación especulativa mediante drafter DFlash-2 (`dflash2`), con 4,986 tokens aceptados por paso frente a 4,851 del BF16 de referencia.
- Compatibilidad nativa con tensor parallelism TP=1 y TP=2.
- Ventana de contexto extensa: 200K tokens en 16 GB de VRAM con KV en Q8, ampliable a 264K o 378K con esquemas de KV más agresivos.
- Offload parcial de `embed_tokens` (1,35 GB) a RAM del sistema con impacto declarado de ~0% en velocidad de decodificación.
- Soporte para configuraciones multiagente ("swarm"): +0,53 GB por subagente de 64K con KV Q8, compartiendo pesos y drafter.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo con 16 GB de VRAM: el checkpoint cabe con el drafter y KV cache usando offload de `embed_tokens` a CPU, lo que permite ejecutar un modelo de 30B en tarjetas como RTX 4080 o 4090.
- Procesamiento de documentos largos: los 200K tokens de contexto (hasta 378K con KV Q4) permiten analizar contratos, informes o bases de código completas en una sola pasada.
- Servicio conversacional con historial extenso: la ventana ampliada y la fidelidad logit (KLD de respuesta 0,0068 frente a BF16) mantienen la calidad en conversaciones de múltiples turnos.
- Inferencia acelerada con decodificación especulativa: integrando el drafter DFlash-2 `fq4` se obtienen 4,986 tokens aceptados por paso, reduciendo la latencia en cargas interactivas.
- Sistemas multiagente ("swarm"): con solo +0,53 GB por subagente de 64K, se pueden servir varias instancias ligeras compartiendo los mismos pesos en una única GPU.
- Evaluación y benchmarking reproductible: la verificación con `fitq verify` y los hashes SHA-256 del manifiesto y los pesos permiten auditar el artefacto antes de desplegarlo en producción.
- Servidor en nodos multi-GPU: la compatibilidad nativa TP=2 facilita escalar a dos GPUs para contextos más largos o mayor concurrencia.

## Benchmarks y rendimiento

Evaluación frente a los logits del profesor BF16 `meta-models/Muse-Glimmer-1.5-30B` (`A8=416`, `A16_fallback=0`):

| Build | Core bpw | VRAM total | Gate 16 GB | Prefill KLD | Reply KLD | Reply PPL | HC Flips (p >= 0,90) | DFlash2 aceptados |
|---|---:|---:|:---:|---:|---:|---:|---:|---:|
| BF16 Reference | 16,00 | 55,59 GB | No | 0,0000 | 0,0000 | 1,1230 | 0,00% | 4,851 |
| FITQ 2.0 Profile A (este checkpoint) | 3,51 | 15,73 GB (+fq4 est.) | PASS | 0,0140 | 0,0068 | 1,1295 | 0,00% | 4,986 |
| Unsloth NVFP4 GGUF (W4A8 Q8_0) | 4,50 | 19,42 GB | No | 0,0192 | 0,0107 | 1,1315 | 0,00% | 4,958 |
| Meta QAD-NVFP4 (sin modificar) | 4,50 | 19,42 GB | No | 0,0279 | 0,0164 | 1,1410 | 0,07% | 5,000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: 13,72 GB de pesos en disco; 12,37 GB en GPU si se descarga `embed_tokens` (1,35 GB) a RAM del sistema, más ~1,54 GB del drafter DFlash-2 `fq4` estimado y 1,75 GB de overhead conservador de driver/runtime. Total estimado: 15,73 GB.
- GPU de 9,5 GB unificada: no cabe (requiere > 13,7 GB).
- GPU de 12 GB (12,88 GB binarios): no cabe (requiere > 12,4 GB de VRAM).
- GPU de 16 GB (17,18 GB binarios): cabe con contexto de 200K en KV Q8; ampliable a 264K (KV asimétrico K=q8/V=q4) o 378K (KV global-only Q4). Ejemplos: RTX 4080, RTX 4090, RTX A4000.
- GPU de centro de datos: A100, H100 y similares permiten ejecutar el modelo sin offload y con TP=2.
- Opciones de despliegue: la información disponible solo cita el formato FITQ y la verificación con `fitq verify`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato de rendimiento es la tasa de aceptación del drafter (4,986 tokens aceptados por paso) y el impacto declarado de ~0% en velocidad de decodificación al descargar `embed_tokens` a CPU.

## Comparativa con modelos similares

| Modelo | bpw | VRAM total | Contexto máx. | Reply KLD | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-3.5bpw (este) | 3,50 | 15,73 GB (+fq4 est.) | 378K (KV Q4 global) | 0,0068 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16) | 16,00 | 55,59 GB | No disponible | 0,0000 (referencia) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 | 4,50 | 19,42 GB | No disponible | 0,0164 | Apache 2.0 | Hugging Face |
| Unsloth NVFP4 GGUF (W4A8 Q8_0) | 4,50 | 19,42 GB | No disponible | 0,0107 | No disponible | Hugging Face |

La ventaja diferencial del checkpoint FITQ 2.0 es una menor distorsión (KLD) que ambos baselines NVFP4 con 1 bpw menos y un requisito de VRAM que le permite cumplir el umbral de 16 GB.

## Limitaciones y advertencias

- Este repo es únicamente el checkpoint cuantizado; no incluye la model card completa del modelo base ni información sobre datos de entrenamiento, idiomas o sesgos.
- El drafter DFlash-2 `fq4` está en proceso de subida y no está disponible en el repo; la decodificación especulativa requiere descargarlo aparte o usar el drafter BF16 upstream (5,54 GB).
- Los metadatos del Hub declaran 5.447.329.552 parámetros, lo que no concuerda con la nomenclatura de 30B del modelo base; conviene verificar el conteo real antes de dimensionar infraestructura.
- La cuantización a 3,5 bpw introduce distorsión (prefill KLD 0,0140, reply KLD 0,0068) que puede ser relevante en tareas sensibles a la fidelidad numérica.
- El offload de `embed_tokens` a RAM supone tráfico adicional por PCIe y requiere RAM del sistema suficiente; en plataformas con memoria unificada el modelo no cabe en 9,5 GB.
- El contexto máximo (378K) depende de un KV cache Q4 global-only, esquema que puede degradar la calidad en tareas de recuperación de largo alcance; no se aportan métricas de calidad específicas para esos modos.
- No hay datos de sesgos, tasas de alucinación ni comportamiento multilingüe.
- Aunque la licencia declarada es Apache 2.0, debe confirmarse que la licencia del modelo base permite la redistribución del derivado cuantizado en el contexto de uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delirious6423/Muse-Glimmer-1.5-30B-FITQ2-3.5bpw
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Herramienta FITQ: https://github.com/Morrowmake/fitq
