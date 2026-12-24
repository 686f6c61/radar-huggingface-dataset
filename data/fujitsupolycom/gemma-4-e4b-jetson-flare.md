# FujitsuPolycom/Gemma-4-E4B-Jetson-Flare

## Resumen
Gemma-4-E4B-Jetson-Flare es un reempaquetado optimizado del modelo Gemma 4 E4B en su variante instruction-tuned y cuantizada con QAT (`google/gemma-4-E4B-it-qat-q4_0-unquantized`), publicado por FujitsuPolycom para ejecutarse con el runtime Hyperflare (`flare`) sobre NVIDIA Jetson Orin (arquitectura `ga10b` / SM87). El objetivo es claro: llevar un modelo multimodal (texto + vision) a un Jetson Orin Nano de 8 GB con una huella de VRAM fija de tan solo 3,09 GiB y capacidad de contexto de 51.2K a 61.4K tokens.

La técnica clave que lo hace viable es el offload de las Per-Layer Embeddings (PLE) de Gemma 4 a disco NVMe local en formato FP8 (`2.63 GiB` en disco, `0 B` de VRAM dedicada), combinado con pesos W4A16 cuantizados mediante QAT, un encoder de vision BF16 de 16 capas y decodificacion especulativa con MTP (multi-token prediction).

Su relevancia actual radica en que demuestra que modelos de la familia Gemma 4 con contexto largo y vision pueden correr en dispositivos edge con 8 GB de memoria compartida, sin swap y con latencias de decodificacion de 38-52 tok/s, lo que abre la puerta a despliegues multimodales en robótica, cámaras inteligentes y asistentes locales sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con encoder de vision de 16 capas BF16, Gemma 4 MoE con Per-Layer Embeddings (PLE) y Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | no disponible (nombre comercial "E4B"; la model card no detalla el conteo) |
| Parametros activos | no disponible |
| Longitud de contexto | 51.2K a 61.4K tokens segun el limite de memoria (`-400M` / `-200M` / `0.95`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits con QAT), PLE en FP8 `FP8_E4M3_GLOBAL`, encoder de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards propietarios del runtime Hyperflare `flare` (no son safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Gemma 4 E4B con QAT: pesos cuantizados a W4A16 mediante quantization-aware training, lo que conserva la calidad del modelo original en 4 bits. Sobre esa base, FujitsuPolycom aplica dos ajustes criticos para el despliegue edge: las Per-Layer Embeddings (2,63 GiB en FP8) se offloadan a disco NVMe y se recuperan mediante gathers sin ocupar VRAM, y el encoder de vision de 16 capas BF16 se mantiene en memoria para tareas multimodales (image-text-to-text).

Incorpora MTP (multi-token prediction) como draft assistant para decodificacion especulativa con aceptacion del 43,7% (`ga10b`) al 45,5% (`c2`). Los kernels son especificos para SM87: FlashAttention-2 en tensor cores HMMA (cabezas de dimension 256 y 512), FlashDecode con GQA split-KV, GEMM W4A16 con `cp.async` fusionado que elimina un buffer scratch de 24 MiB, y kernels BF16 fusionados (RMSNorm, RoPE, GELU-tanh, softcap). Los datos exactos de entrenamiento (tokens, dataset, RLHF/DPO) no estan disponibles en la model card.

## Capacidades
- Generacion de texto e instrucciones en formato chat (pipeline `image-text-to-text`).
- Comprension de imagenes: encoder de vision BF16 de 16 capas; validado con tareas OCR (4/4 en 4-Quad), test de vision y NIAH de 24,6K tokens.
- Razonamiento configurable mediante "thinking mode", desactivado por defecto; se activa con `chat_template_kwargs: {"enable_thinking": true}`.
- Contexto largo (hasta 61.4K tokens segun memoria disponible) apto para documentos extensos e historiales multi-turno.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Endpoints compatibles con la API OpenAI de `flare` (`/v1/chat/completions`) con nombre de modelo servido `Gemma-4-E4B`.
- Concurrencia dual (`branch c2`, `C=2`) con aislamiento verificado.
- No se documentan capacidades de audio (frontend deshabilitado por compatibilidad con `flare` upstream), tool calling ni function calling en la model card.

## Casos de uso
- Asistentes de vision en el edge: el modelo procesa images + texto en local sobre un Jetson Orin Nano 8 GB, util para inspeccion industrial, lectura de etiquetas o extraccion de datos de formularios sin enviar imagenes a la nube.
- Atencion al cliente local multi-turno: el contexto de 51-61K tokens permite mantener historiales largos de conversacion y documentacion de referencia embebida en un unico prompt en dispositivos autonomos.
- OCR y digitalizacion documental en dispositivos aislados: el encoder de vision BF16 mas el contexto largo permiten transcribir documentos y responder preguntas sobre su contenido (validado con 4/4 en 4-Quad OCR).
- Robótica y automocion embebida: latencias de 38-52 tok/s con 7.7 s de arranque hacen viable la generacion de instrucciones en tiempo real sobre el propio robot o vehiculo con aceleracion por NVMe.
- Analisis de documentos largos offline (hasta 61.4K tokens): summarizacion, Q&A sobre manuales o contratos en entornos sin conectividad, con el modelo entero corriendo en memoria del Jetson.
- Evaluacion de modelos multi-agente concurrente: el branch `c2` ofrece C=2 con 52.6 tok/s agregados, adecuado para servir dos sesiones simultaneas desde un mismo Jetson (por ejemplo, vision y texto en paralelo).
- Prototipado de aplicaciones edge multimodales sobre la API OpenAI de `flare`: integracion directa mediante `/v1/chat/completions` en pipelines de laboratorio o pruebas en campo.

## Benchmarks y rendimiento

Las cifras publicadas son de rendimiento de inferencia en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, NVMe local, `jetson-orin-slim`, `--memory-limit -400M`, PLE en disco, `cached_tokens=0`, `VmSwap=0 kB`). No se publican benchmarks de calidad tipo MMLU/HumanEval/GSM8K.

| Metrica | `ga10b` (C=1) | `c2` (C=2) |
|---|---|---|
| Arranque (`flare` stock) | 7.7–8.2 s | 7.7–8.2 s |
| VRAM fija / PLE en NVMe | 3.09 GiB / 2.63 GiB | 3.09 GiB / 2.63 GiB |
| KV vivo (`-400M` / `-200M` / `0.95`) | 51.2K / 57.3K / 61.4K | 53.2K / 56.3K / 60.4K |
| Prefill en frio (2.1K / 8.4K / 16.8K) | 821.1 / 769.9 / 669.6 tok/s | 820.1 / 769.0 / 668.1 tok/s |
| Decodificacion C=1 (T=1.0, `-400M`) | 38.4 tok/s (37.1 med, 46.4 pico) | 36.6 med (48.8 pico) |
| Decodificacion C=2 simultanea | — | 52.6 tok/s agg (26.1 + 26.9) |
| Aceptacion MTP | 43.7% | 45.5% |

Validaciones adicionales: `ga10b` paso 4/4 en 4-Quad OCR (1.08 s, 41.6 tok/s), `vision_test` (0.93 s, 55.7 tok/s) y NIAH de 24.6K (PASS, 588 tok/s de prefill); `c2` paso 4/4 OCR (1.11 s) y NIAH de 24.6K (PASS, 588 tok/s de prefill). Las mejoras de kernels `v2` reportan 3.1x–6.9x mas prefill en frio y 1.9x mas decode frente a `v1`.

## Requisitos de hardware
- VRAM: 3.09 GiB fijos en GPU mas 2.63 GiB de PLE en disco NVMe (0 B de VRAM dedicada a PLE).
- GPU objetivo: NVIDIA Jetson Orin Nano 8 GB (SM87 / `ga10b`) en modo Super 25W con `jetson-orin-slim` (7,940 MiB de MemTotal) recomendado; Jetson AGX Orin 32 GB o 64 GB funcionan con JetPack stock y admiten `--embedding-table-storage ram`.
- Almacenamiento: SSD NVMe local, obligatorio para los gathers de PLE. El repo pesa 6.1 GB (~5.56 GiB de descarga).
- Runtime: `flare` CLI stock v0.5.1+ (`651d2b764989` o posterior) con `--memory-limit -400M --embedding-table-storage disk --embedding-table-cache-size 0` tras vaciar las page caches de Linux.
- No cabe en GPU consumer x86 (RTX 4090, etc.): los kernels estan compilados para SM87 y el runtime `flare` esta orientado a Jetson. Para x86 se deberia usar el modelo base `google/gemma-4-E4B-it-qat-q4_0-unquantized` con un runtime generalista.
- Opciones de despliegue: `flare` (Hyperflare) en Jetson; no soporta vLLM, llama.cpp, Ollama ni TGI tal cual, porque los pesos no estan en formatos estandar.
- Latencia/throughput: 821 tok/s de prefill en frio (2.1K), 38.4 tok/s de decode C=1 (pico 46.4), 52.6 tok/s agregado con C=2. Arranque de 7.7–8.2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en edge | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Jetson-Flare | no disponible (E4B, W4A16) | 51.2K–61.4K | 38.4 tok/s decode C=1 en Orin Nano 8 GB | Apache 2.0 | Repo HF propio + `flare` |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible (E4B, Q4_0 QAT) | no disponible | No optimizado para SM87; requiere runtime generalista | Apache 2.0 | HF oficial |
| Modelos Jetson Orin Nano con vision (p. ej. variantes LLaVA/Qwen-VL en 4 bits) | 3B–7B | 4K–32K | Tipicamente menor contexto y sin offload PLE | Variable | Formatos GGUF / runtime llama.cpp |

La ventaja diferencial de esta ficha es el contexto de 50K+ tokens en 8 GB compartidos y la decodificacion especulativa con MTP; los modelos comparables con vision en Orin Nano suelen quedarse en 4K–32K de contexto y sin aceleracion especulativa.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Gemma 4 (sesgos de idioma y dominio no evaluables con la informacion disponible).
- Riesgo de alucinacion: habitual en modelos generativos; la validacion publicada (NIAH, OCR) es de contexto y vision, no de veracidad factual.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue mas alla del ingles sin evaluacion.
- Restriccion de licencia: Apache 2.0, uso comercial permitido, manteniendo los avisos de atribucion.
- Compatibilidad: los pesos son especificos de `flare` y SM87; no son portables a vLLM/llama.cpp/Ollama sin reconversion. Audio deshabilitado intencionalmente.
- Requisito fisico: NVMe local para PLE; sin NVMe el modelo no opera con esta configuracion. Requiere limpiar page caches del sistema (`drop_caches`) antes de arrancar para reproducir las cifras.
- Thinking mode: desactivado por defecto; si se activa, el consumo de tokens y latencia aumenta.
- Repo con 0 descargas y 0 likes en el momento de la consulta: soporte comunitario limitado.
- Rendimiento condicionado: las cifras son sobre Orin Nano Super 25W con `jetson-orin-slim`; otros perfiles de energia o JetPack pueden variar.

## Enlaces
- Hugging Face: https://huggingface.co/FujitsuPolycom/Gemma-4-E4B-Jetson-Flare
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- `jetson-orin-slim`: https://github.com/local-inference-lab/jetson-orin-slim
- Release de `flare` (arm64): https://github.com/NVIDIA/hyperflare-inference/releases/latest/download/flare-linux-arm64.tgz
