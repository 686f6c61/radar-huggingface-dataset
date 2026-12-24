# 4ltena/kasumi-2-170M

## Resumen

`kasumi-2-170M` es el modelo de referencia de 169,9 M de parámetros de la arquitectura **Noesis v2**, desarrollada por **Altena Works** (usuario de Hugging Face `4ltena`). Se trata de un modelo de lenguaje estrictamente *attention-free* y *tokenizer-free*: opera directamente sobre bytes UTF-8 (vocabulario de 256 símbolos) y sustituye la atención por mezcladores recurrentes de estado constante, con un coste de memoria fijo independiente de la longitud de la secuencia (0 B de KV-cache).

Su relevancia radica en dos factores. Primero, propone una alternativa arquitectónica completa a los transformers con atención, combinando reglas delta con compuertas de lectura dual, transformadas de Walsh-Hadamard y Householder para el mezclado de secuencias, además de un MoE de núcleo grueso. Segundo, su coste de memoria es constante: el estado recurrente ocupa 671 KiB en FP8 (2,06 MiB en FP32) y el banco de memoria de largo alcance tiene un presupuesto fijo de 10,16 MiB, sin crecimiento con la longitud de la entrada.

El checkpoint publicado es únicamente de preentrenamiento, sin ajuste fino supervisado. Se entrenó con 20,5B de bytes UTF-8 (equivalentes a unos 5,54B de tokens BPE) y alcanza una pérdida de validación retenida de 0,84286 nats/byte (1,2160 bpb). El modelo soporta inglés y japonés, y la licencia es `nal-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Noesis v2: attention-free, tokenizer-free, byte-level UTF-8; topologia hourglass de 14 capas activas (C = 8), con mezcladores DeltaRule, WHT y Householder y MoE en el nucleo grueso |
| Parametros totales | 169,9 M (169.876.984 en FP32) |
| Parametros activos | 157,9 M en inferencia; 78,3 M activos por byte |
| Longitud de contexto | Evaluado hasta 16K bytes sin KV-cache; sin limite teorico por longitud (estado O(1)) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en safetensors FP32; el estado recurrente se describe en FP8 y FP32) |
| Idiomas soportados | Ingles, japones y multilingue |
| Licencia | nal-1.0 (categoria `other` en Hugging Face) |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Noesis v2 prescinde por completo de la atencion: no hay KV-cache (0 B) ni RoPE. La entrada se procesa a nivel de byte UTF-8 con un *stem* causal DWConv4 y un bigrama causal Unit-Octonion S⁷, y la salida usa un logit softcap de 30,0. La topologia es un *hourglass* de 14 capas activas con ancho C = 8: un stem convolucional causal, un nucleo grueso de 12 capas a C = 8 y dos capas de decodificacion fina. La dimension oculta es d = 768 con H = 12 cabezas (d_h = 64; H_fast = 8 y H_slow = 4).

Los mezcladores de secuencia combinan Ho-Kalman Dual-Read Gated DeltaRule (5 en el nucleo grueso y 1 en la decodificacion fina), Single-Read DeltaRule (4 en el nucleo grueso), WHT ortogonal H₆₄ y Double-Householder SO(8) (3 en el nucleo grueso y 1 en la decodificacion fina). El FFN del nucleo grueso es un MoE aux-loss-free con 1 experto compartido y 12 expertos enrutados con Top-2 (d_ff = 288). Un *bridge* de Zero-Lag Causal Chord (r = 128) y FiLM condicional fina (r = 128) conecta las etapas. La memoria de largo alcance la aporta un Tier-3 Latent MLI integrado en los pesos (B_s = 32, compuerta EMA causal de sorpresa segura para BOS, λ_rec = -4,60, banco jerarquico de 3 niveles con 8.192 ranuras fijas).

El entrenamiento se realizó sobre 20,5B de bytes UTF-8 crudos (≈ 5,54B tokens equivalentes a 3,7 bytes/token). El checkpoint publicado es un *weight soup* al 50/50 entre un checkpoint Eigen-SWA de 20,5B (calibracion) y uno Eigen-SWA de 20,0B. No se menciona RLHF, DPO ni SFT; es un checkpoint base con pérdida retenida de 0,84286 nats/byte y ganancia causal MLI de -0,00756 nats.

## Capacidades

- Generacion de texto a nivel de byte, sin tokenizador, con vocabulario de 256 simbolos UTF-8.
- Razonamiento estructural de varios pasos evaluado en suites como BBH, MMLU-CS, GSM8K, MBPP, Term-CLI, SWE-Lite y RAG.
- Generacion de codigo y tareas de tipo programacion (MBPP, SWE-Lite).
- Memoria de largo alcance sin KV-cache mediante el banco MLI jerarquico (evaluado en LongMemEval y LoCoMo-10 hasta 16K).
- Multilingue limitado a ingles y japones segun los datos declarados.
- Estado recurrente persistente O(1) apto para streaming y procesamiento continuo.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Streaming de texto con memoria constante: al mantener 671 KiB (FP8) o 2,06 MiB (FP32) de estado recurrente, el modelo puede procesar flujos continuos de longitud arbitraria sin que la memoria crezca, adecuado para ingesta de logs o transcripciones en tiempo real.
- Procesamiento de documentos largos en entornos con memoria acotada: el banco MLI de 10,16 MiB fijo permite cubrir ventanas de hasta 16K bytes (evaluado) en dispositivos con poca VRAM, donde un transformer equivalente consumiria KV-cache proporcional.
- Investigacion en arquitecturas sin atencion: sirve como modelo de referencia reproducible (SHA-256 publicado, informe tecnico PDF) para validar reglas delta, WHT y MoE aux-loss-free frente a transformers del mismo tamano.
- Prototipado multilingue ingles-japones: el entrenamiento byte-level evita artefactos de tokenizacion en japones y permite experimentar con traduccion o generacion en ambos idiomas.
- Sistemas embebidos o perifericos: los 170M de parametros y el estado O(1) facilitan despliegue en GPUs de consumo o CPUs, con memoria predecible independiente del contexto.
- Evaluacion de recuperacion de informacion y QA de contexto largo: los resultados en LongMemEval (hasta 58% raw en 16K) permiten usarlo como base para experimentos de RAG con memoria latente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 7 suites de razonamiento estructural (N = 200 por suite, NLL normalizada por longitud):

| Modelo | Parametros | Escala de entrenamiento | KV-Cache | BBH | MMLU-CS | GSM8K | MBPP | Term-CLI | SWE-Lite | RAG | Media (7) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| kasumi-2-170M (Raw) | 170M (78M act.) | 5,54B tok-eq | 0 B | 44,5% | 34,0% | 22,0% | 38,0% | 59,5% | 41,0% | 34,5% | 39,1% |
| kasumi-2-170M (PMI) | 170M (78M act.) | 5,54B tok-eq | 0 B | 47,0% | 23,5% | 31,0% | 79,5% | 80,0% | 72,0% | 29,5% | 51,8% |
| GPT-2-124M | 124M | 40B tok | O(L) | 37,5% | 33,0% | 25,0% | 30,0% | 53,5% | 34,0% | 39,5% | 36,1% |
| Cerebras-256M | 256M | 5,1B tok | O(L) | 37,5% | 34,5% | 23,5% | 34,5% | 61,5% | 35,0% | 37,0% | 37,6% |
| Mamba-130M | 130M | 300B tok | 0 B | 37,5% | 35,0% | 25,5% | 43,0% | 65,5% | 41,0% | 38,5% | 40,9% |
| SmolLM2-135M | 135M | 2T tok | O(L) | 40,0% | 33,5% | 31,5% | 44,0% | 67,0% | 38,0% | 34,0% | 41,1% |
| Gemma-3-270M | 268M | 6T tok | O(L) | 35,5% | 31,5% | 33,5% | 43,0% | 69,0% | 39,5% | 59,0% | 44,4% |
| Olmicro-275M | 275M | 623B tok | O(L) | 43,5% | 35,5% | 38,5% | 45,0% | 68,5% | 41,5% | 50,5% | 46,1% |
| OpenELM-270M | 272M | 1,8T tok | O(L) | 44,0% | 30,0% | 33,5% | 42,0% | 78,5% | 41,5% | 58,5% | 46,9% |

Memoria de contexto largo sin KV-cache:

| Protocolo de contexto | LongMemEval (Raw / PMI) | LoCoMo-10 (Raw / PMI) | Media (Raw / PMI) | Delta causal MLI @ 16K |
|---|---:|---:|---:|---:|
| 3,2K estandar (N = 100) | 54,0% / 28,0% | 6,0% / 24,0% | 30,0% / 26,0% | — |
| Barrido 2K (N = 50) | 54,0% / 24,0% | 10,0% / 16,0% | 32,0% / 20,0% | — |
| Barrido 4K (N = 50) | 60,0% / 22,0% | 4,0% / 14,0% | 32,0% / 18,0% | — |
| Barrido 8K (N = 50) | 58,0% / 30,0% | 6,0% / 18,0% | 32,0% / 24,0% | — |
| Barrido 16K (N = 50) | 58,0% / 30,0% | 8,0% / 18,0% | 33,0% / 24,0% | +4,0 / +2,0 pt (LME); +4,0 / +6,0 pt (LoCoMo) |

## Requisitos de hardware

- VRAM de pesos: alrededor de 0,7 GB en FP32 para los 169,9 M de parametros; no se detallan cuantizaciones alternativas en la informacion disponible.
- Estado persistente adicional: 671 KiB con matrices en FP8 o 2,06 MiB en FP32, mas 10,16 MiB de banco MLI de presupuesto fijo, sea cual sea la longitud de la secuencia.
- GPUs recomendadas: no se especifican en la informacion disponible.
- GPU de consumo: por el tamano (0,7 GB de pesos mas menos de 13 MiB de estado), cabe en cualquier GPU de consumo reciente tipo RTX 4090, RTX 3090 o incluso GPUs con 8 GB o menos; las cifras concretas no se han publicado.
- Despliegue: la model card indica libreria PyTorch y pesos safetensors; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / KV | Media 7 suites | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| kasumi-2-170M | 170M (78M act.) | 16K bytes evaluado, 0 B KV | 39,1% raw / 51,8% PMI | nal-1.0 | Hugging Face, safetensors |
| Mamba-130M | 130M | 0 B KV | 40,9% raw | Apache 2.0 (no confirmado en la informacion) | Hugging Face |
| SmolLM2-135M | 135M | O(L) | 41,1% raw | Apache 2.0 (no confirmado en la informacion) | Hugging Face |
| Olmicro-275M | 275M | O(L) | 46,1% raw | no disponible | Hugging Face |
| OpenELM-270M | 272M | O(L) | 46,9% raw | no disponible | Hugging Face |

## Limitaciones y advertencias

- Checkpoint base de preentrenamiento sin SFT ni instrucciones: no es un asistente alineado y generara continuaciones de texto.
- Licencia `nal-1.0` (categoria `other`): las condiciones de uso comercial no estan resueltas en la informacion disponible; hay que revisar el archivo LICENSE del repositorio.
- El rendimiento en razonamiento estructural (39,1% raw, 51,8% PMI) queda por debajo de modelos de tamano parecido como Olmicro-275M (46,1%) y OpenELM-270M (46,9%), y la puntuacion PMI de RAG (29,5%) o MMLU-CS (23,5%) es baja.
- Entrenamiento con solo 5,54B de tokens equivalentes: muy por debajo de los 300B a 6T de los modelos comparados, lo que sugiere mayor riesgo de alucinacion y menor cobertura factual.
- Idiomas declarados limitados a ingles y japones; no hay evidencia de calidad en castellano u otros idiomas.
- En LoCoMo-10 la puntuacion raw es muy baja (6,0% en 3,2K), con gran dispersion entre metricas raw y PMI.
- La evaluacion de contexto largo llega hasta 16K bytes y con N reducido (50-100), por lo que los resultados tienen alta varianza.
- No hay soporte documentado de tool calling ni de cuantizacion GGUF, lo que limita su integracion en pipelines de agentes y en despliegue con llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/kasumi-2-170M
- Checkpoint de pesos: https://huggingface.co/4ltena/kasumi-2-170M/blob/main/kasumi-2-170m.safetensors (SHA-256: a5e1f4cbb7894ef1b87ea7628558429021f507fe0e87410d428764c82650bbba)
- Informe tecnico (PDF): https://huggingface.co/4ltena/kasumi-2-170M/blob/main/Noesis_v2_Technical_Report.pdf
- Informe tecnico (Markdown): https://huggingface.co/4ltena/kasumi-2-170M/blob/main/Noesis_v2_Technical_Report.md
- Diagrama de arquitectura: https://huggingface.co/4ltena/kasumi-2-170M/blob/main/assets/fig_noesis_v2_architecture.svg
- Grafico comparativo de benchmarks: https://huggingface.co/4ltena/kasumi-2-170M/blob/main/assets/fig_kasumi2_170m_benchmark_comparison.svg
- Licencia: https://huggingface.co/4ltena/kasumi-2-170M/blob/main/LICENSE
