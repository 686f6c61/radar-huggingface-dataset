# erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw

## Resumen

Qwen4-35B-A3B-EraLLM-3.3bpw es una cuantización de 3,3030 bits por peso (bpw) del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario erallm-dev dentro del proyecto EraLLM. El checkpoint ocupa 21,70 GiB en disco y emplea cuantización trellis-coded (trellis-w15) para comprimir el modelo base hasta un tamaño que cabe en una única GPU de consumo de 24 GB o en un Mac con 32 GB de memoria unificada, manteniendo una fidelidad superior a GGUF Q4_K_M según las métricas KL del autor.

El modelo es relevante porque demuestra que un MoE de 35B parámetros totales con aproximadamente 3B activos puede ejecutarse de forma nativa en hardware de consumo con un formato propietario (erallm) que soporta CUDA y Metal. No es un checkpoint estándar de `transformers`: requiere el runtime `erallm >= v0.1.5` (recomendado v0.2.0), lo que limita su integración a ese ecosistema.

La ficha se basa únicamente en la información pública de la model card; los datos del modelo base (arquitectura exacta, contexto, entrenamiento) no están detallados en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), cuantización trellis-w15; detalles del modelo base no disponibles |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nombre A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible (se mencionan pruebas a 4k tokens) |
| Tipos de cuantizacion | 3,3030 bpw (trellis-w15); variantes hermanas a 4,2 / 5,1 / 6,1 bpw |
| Idiomas soportados | Multilingüe (sin listado concreto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario erallm (shards Safetensors para pesos no-PLE + PLE separado); no compatible con `transformers` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo Qwen4-35B-A3B, un transformer MoE con aproximadamente 35B parámetros totales y ~3B activos por token. La técnica de compresión es trellis-coded quantization (trellis-w15), que alcanza 3,3030 bpw medidos y reduce el peso a 21,70 GiB (14,38 GiB de shards no-PLE en Safetensors + 7,30 GiB de PLE). El checkpoint v2 introduce una convención de normalización RMSNorm centrada en cero (`norm_convention = "zero_centred"`), lo que exige `erallm >= v0.1.5`.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF/DPO. El autor reporta métricas de fidelidad frente al profesor BF16/FP32: KL de 0,082364 en el conjunto Public 530k y 0,069777 en Chat 152i macro KL, con enrutamiento Hard Top-8. Estas cifras son mejores que GGUF Q4_K_M (-12,0% y -18,7% respectivamente) con 11,84 GiB menos de disco (13,04 GiB incluyendo MTP).

## Capacidades

- Generación de texto conversacional y multilingüe (pipeline text-generation).
- Razonamiento y matemáticas: el autor reporta una prueba piloto de GSM8K (n=100) en CUDA nativo.
- Seguimiento de instrucciones: prueba piloto IFEval (n=100).
- Soporte de enrutamiento MoE con Hard Top-8.
- Ejecución nativa en CUDA (RTX 4090) y Metal (Apple Silicon de 32 GB).
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`) mediante `erallm serve`.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en RTX 4090: el checkpoint cabe en 15,62 GiB de VRAM a 512 tokens (15,94 GiB a 4k), dejando margen para caché KV y permitiendo ejecutar un MoE de 35B en una GPU de consumo con 216 tok/s.
- Despliegue en Apple Silicon de 32 GB: el autor indica que esta variante es la adecuada para Macs de 32 GB (RSS pico observado ~23,1 GiB en v1), útil para prototipado local sin GPU dedicada.
- Servicio de chat compatible con OpenAI: `erallm serve` expone `/v1/chat/completions`, lo que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.
- Evaluación de cuantizaciones: investigadores que comparan fidelidad (KL) frente a GGUF Q4_K_M y ExLlamaV3 pueden usar esta variante como referencia de compresión agresiva.
- Generación de texto multilingüe en entornos con restricciones de memoria: al ocupar 21,70 GiB en disco y ~15,6 GiB de VRAM, es adecuado para estaciones de trabajo con 24 GB.
- Pipelines de CI/CD con pruebas de regresión de calidad: las métricas KL y las pruebas piloto GSM8K/IFEval permiten validar cambios de cuantización antes de desplegar.
- Investigación sobre cuantización trellis-coded: el formato y las variantes hermanas (4,2 / 5,1 / 6,1 bpw) sirven para estudiar el compromiso tamaño-fidelidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Public 530k KL (vs profesor BF16) | 0,082364 |
| Chat 152i macro KL | 0,069777 |
| Throughput RTX 4090 (Hard, 128 tokens generados) | 216,0 tok/s |
| VRAM pico RTX 4090 (512 tokens) | 15,62 GiB |
| VRAM pico RTX 4090 (4k tokens) | 15,94 GiB |
| Prefill RTX 4090 | 11,2k-12,6k tok/s (4,5x vs v0.1.5) |
| GSM8K (n=100, piloto) | puntuación no numérica en la información disponible |
| IFEval (n=100, piloto) | puntuación no numérica en la información disponible |

Comparación con GGUF Q4_K_M: -12,0% KL en Public 530k y -18,7% en Chat macro KL, con 11,84 GiB menos de disco (13,04 GiB incluyendo MTP). Frente a Unsloth UD-Q4_K_XL (33,75 GiB) y ExLlamaV3 4,17bpw (38,28 GiB), esta variante es menos fiel pero mucho más pequeña. La evaluación completa con EvalScope 1.15.1 está pendiente según el autor.

## Requisitos de hardware

- VRAM estimada: 15,62 GiB pico en RTX 4090 a 512 tokens; 15,94 GiB a 4k tokens.
- GPU recomendadas: RTX 4090 (24 GB) para CUDA; Apple Silicon de 32 GB para Metal (RSS pico ~23,1 GiB en v1; v2 sin re-benchmark).
- Consumer GPU: sí, cabe en RTX 4090 y en Macs de 32 GB. Los Macs de 24 GB son demasiado ajustados según el autor.
- Despliegue: runtime `erallm` (CUDA o Metal), servidor HTTP compatible con OpenAI. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 216,0 tok/s en RTX 4090 (Hard, 128 tokens, sin decodificación especulativa); prefill de 11,2k-12,6k tok/s.
- Requisito de versión: `erallm >= v0.1.5`; se recomienda v0.2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Disco | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| EraLLM 3.3bpw (este) | 35B MoE (~3B activos) | 21,70 GiB | no disponible | Apache-2.0 | erallm |
| EraLLM 4.2bpw | 35B MoE | 27,85 GiB | no disponible | Apache-2.0 | erallm |
| EraLLM 6.1bpw | 35B MoE | 40,33 GiB | no disponible | Apache-2.0 | erallm |
| GGUF Q4_K_M | 35B MoE | 33,54 GiB | no disponible | Apache-2.0 (base) | GGUF |
| Unsloth UD-Q4_K_XL | 35B MoE | 33,75 GiB | no disponible | Apache-2.0 (base) | GGUF |
| ExLlamaV3 4,17bpw | 35B MoE | 38,28 GiB | no disponible | Apache-2.0 (base) | ExLlamaV3 |

La ventaja de esta variante es el tamaño (21,70 GiB) con fidelidad KL superior a GGUF Q4_K_M; la desventaja es que requiere un runtime propietario y no se integra en el ecosistema estándar.

## Limitaciones y advertencias

- Requiere `erallm >= v0.1.5` por la convención RMSNorm centrada en cero; versiones anteriores no cargan el checkpoint.
- No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; solo se carga con `erallm`.
- La evaluación de precisión (GSM8K e IFEval) es una prueba piloto de 100 ítems, no un benchmark completo; la evaluación con EvalScope está pendiente.
- El rendimiento en Metal de la v2 no está re-benchmarkado; las cifras de RSS son de la v1.
- Compromiso tamaño-fidelidad: es menos fiel que variantes de 4,2 / 5,1 / 6,1 bpw, Unsloth UD-Q4_K_XL y ExLlamaV3 4,17bpw.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- Licencia Apache-2.0 del checkpoint; el uso comercial está permitido según la licencia, pero depende del runtime `erallm`.
- El modelo base Qwen4-35B-A3B no detalla contexto máximo ni composición de entrenamiento en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.2bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Variante 5.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw
- Variante 6.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Colección: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Web del proyecto: https://erallm.dev
- GitHub: https://github.com/erallm/erallm
- Releases: https://github.com/erallm/erallm/releases
- crates.io: https://crates.io/crates/erallm
- PyPI: https://pypi.org/project/erallm/
- ADR-0004: https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
