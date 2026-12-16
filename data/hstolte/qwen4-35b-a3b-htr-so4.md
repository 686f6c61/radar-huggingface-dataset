# hstolte/Qwen4-35B-A3B-HTR-SO4

## Resumen

Qwen4-35B-A3B-HTR-SO4 es un checkpoint cuantizado del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario hstolte. No es un modelo nuevo entrenado desde cero, sino una recalibración del modelo base pensada para ejecutarse en rutas de inferencia sin GPU: concretamente en NPU AMD XDNA2 (AIE2P) combinadas con CPU Zen 5 AVX-512 sobre plataformas Strix Halo. El autor empaqueta el modelo con un runtime propio (HTR-XDNA2-server) y un codec de cuantización denominado HTR-SO4.

La propuesta técnica combina un backbone cuantizado a 5 bits (SO4-K5.0) con expertos enrutados MoE a 3 bits (SO4-K3.0), embeddings por capa (PLE) en BF16 transmitidos desde NVMe y un borrador especulativo MTP nativo. El resultado declarado es de aproximadamente 16 GB de pesos residentes en RAM de host y 0 GB de VRAM de GPU, con un sidecar PLE de unos 41 GB en SSD. El repositorio ocupa 82 GB y se publica bajo licencia Apache 2.0.

Su relevancia radica en que demuestra una vía práctica de inferencia local de un MoE de 35B parámetros totales con 3B activos sin depender de GPU, algo inusual en el ecosistema y orientado a estaciones de trabajo con NPU y almacenamiento NVMe rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantizacion HTR-XDNA-SO4-K5bb-K3moe |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base); 256 expertos enrutados |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas a 16K, 32.6K y prefijos de 11K |
| Tipos de cuantizacion | SO4-K5.0 (5.000 BPW) en 164 matrices del backbone; SO4-K3.0 (3.000 BPW) en los 256 expertos MoE; tabla PLE en 4-bit lm4 (16 centroides Lloyd-Max), FP8G o BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario HTR (shards `.bin` y `.q4snap`), no es GGUF ni Transformers directo; sidecar PLE en BF16 (`ple_bf16_00..07.bin`) y tabla `ple_lm4` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con 256 expertos enrutados. Sobre ese base, el autor aplica una cuantizacion calibrada especifica: el backbone (164 matrices) se cuantiza a 5.000 bits por peso con el esquema SO4-K5.0 (parametros L=11, V=2, S_CB=32) y los expertos MoE a 3.000 bits por peso con SO4-K3.0 (L=11, V=4, S_CB=24). Los embeddings por capa (PLE) se mantienen sin cuantizar en BF16 como sidecar transmitido por NVMe, o bien en una tabla 4-bit `lm4` de 16 centroides Lloyd-Max que se incluye en el repo y se selecciona por defecto.

La innovacion principal no esta en el entrenamiento sino en el pipeline de ejecucion: el runtime HTR-XDNA2-server ejecuta el modelo sobre NPU AMD XDNA2 (AIE2P) de 32 nucleos y CPU Zen 5 AVX-512 de 16 nucleos, con decodificacion especulativa MTP nativa (hasta M=48 en verificacion con Deep-SAM), sampler full-vocab AVX-512, cache de prefijos persistente en NVMe (`.q4snap`) y cache LRU acotada de 2 GiB para filas PLE. No se documentan en la informacion disponible detalles del dataset de entrenamiento original ni de procesos de RLHF o DPO, ya que corresponden al modelo base Qwen4-35B-A3B y no se reproducen en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas multilingues.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa nativa mediante MTP (multi-token prediction) incluido en el checkpoint.
- Servidor compatible con la API de OpenAI, con cache de prefijos persistente en disco y soporte de concurrencia multi-stream (hasta 16 slots documentados).
- Soporte de contextos largos: se reportan pruebas a 16K, 32.6K y prefijos de 11K.
- Modo de ejecucion sin GPU (NPU + CPU), con 0 GB de VRAM asignada.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones Strix Halo sin GPU: el modelo se ejecuta integramente sobre NPU XDNA2 y CPU Zen 5, con 16 GB de pesos residentes en RAM de host, lo que permite desplegar un MoE de 35B en equipos sin tarjeta grafica dedicada.
- Servidor compatible con OpenAI para aplicaciones internas: el runtime expone un endpoint tipo OpenAI (`serve-qwen4-8102.sh`) con cache de prefijos, apto para integrarse en herramientas que ya consumen esa API sin cambios de codigo.
- Atencion al cliente multi-turno con contexto largo: la cache de prefijos persistente en NVMe (hasta 11K tokens con aciertos de 15,2 ms) reduce el coste de reanudar conversaciones largas tras reinicios del servidor.
- Procesamiento por lotes en CPU/NPU con alta concurrencia: el runtime soporta hasta 16 streams concurrentes con MTP multi-slot, alcanzando 192-222 tok/s en B=8 a B=16, adecuado para tareas de generacion masiva en entornos sin GPU.
- Evaluacion de tecnicas de cuantizacion extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de SO4-K5/K3 con sidecar PLE frente a BF16, con metricas publicadas de SQNR (20,13 dB) y paridad greedy (120/120).
- Prototipado de inferencia especulativa MTP: el borrador MTP nativo y los parametros Deep-SAM (M=48, 131K match-length) permiten experimentar con decodificacion especulativa en hardware NPU.
- Despliegue en entornos con restricciones de VRAM: al no asignar VRAM de GPU, el modelo es util en servidores donde la GPU esta reservada para otras cargas o no existe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de rendimiento del runtime:

| Metrica | Valor medido | Notas |
|---|---|---|
| Pesos activos residentes | 16,04 GB (14,94 GiB) | 15,67 GB tronco + 0,37 GB MTP; 0 GB VRAM |
| RAM de host viva (PSS) | 16,26 GiB cargada | Incluye MTP y cache PLE LRU de 2 GiB |
| Sidecar PLE BF16 | 40,96 GB (38,15 GiB) | 8 shards de 5,12 GB en NVMe |
| Tabla PLE lm4 4-bit | 9,54 GiB | 16 centroides Lloyd-Max; SQNR 20,13 dB, cos 0,995133 |
| Prefill caliente (4K/8K/16K) | 1.492,3 / 1.497,3 / 1.469,6 tok/s | 54 W sostenidos; 4K frio 1.802,2 tok/s |
| Decode B=1 / B=4 / B=8 | 91,6 / 139,7 (pico 148,7) / 192,1-198,1 (pico 203,4) tok/s | HTTP en vivo, T=0,7 |
| Decode B=12 / B=16 | 217,0 / 222,6 tok/s | B=16 greedy; 214,2 con T=0,7 |
| Cache de prefijos NVMe | 15,2 ms acierto exacto; 215,2 ms parcial | Snapshot `.q4snap` de 161 MiB a 11K |
| PHOTON v3 multi-hop | 3/3 (100%) a 32,6K | 3.323 tok/s en hop2, 2.956 tok/s en hop3 |

## Requisitos de hardware

- VRAM de GPU: 0 GB en la ruta de inferencia NPU + CPU.
- RAM de host: aproximadamente 16,26 GiB en carga (pesos residentes mas MTP y cache PLE).
- Almacenamiento: sidecar PLE BF16 de 40,96 GB en NVMe; descarga total del repo de 57 GB (o 82 GB segun el tamano reportado del repo en Hugging Face); la tabla PLE lm4 reduce el sidecar a 9,54 GiB.
- Hardware objetivo: NPU AMD XDNA2 (AIE2P) de 32 nucleos y CPU Zen 5 AVX-512 de 16 nucleos en plataformas Strix Halo. No se documenta soporte para GPU NVIDIA, AMD Radeon ni otras NPU.
- Despliegue: runtime propietario HTR-XDNA2-server con servidor compatible con OpenAI (`serve-qwen4-8102.sh`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill de 1.469-1.802 tok/s; decode de 91,6 tok/s en B=1 hasta 222,6 tok/s en B=16, con un consumo sostenido de 54 W (4,12 tok/s/W en B=16).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base Qwen4-35B-A3B ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-HTR-SO4 (este) | 35B totales, 3B activos (MoE) | No disponible (pruebas hasta 32,6K) | Apache 2.0 | Formato HTR propietario, runtime NPU/CPU |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos (MoE) | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| hstolte/Inkling-2-Mini-HTR-SO4 | No disponible | No disponible | No disponible | Formato HTR, checkpoint hermano |
| hstolte/LFM3-Omni-2B-HTR-SO4 | 2B (segun nombre) | No disponible | No disponible | Formato HTR, checkpoint hermano |

## Limitaciones y advertencias

- El checkpoint no es un GGUF ni un modelo Transformers directo: requiere el runtime HTR-XDNA2-server y el codec HTR, lo que limita su portabilidad fuera del ecosistema del autor.
- La ruta de inferencia sin GPU esta atada a hardware AMD XDNA2 y CPU Zen 5 AVX-512; no se documenta compatibilidad con otras arquitecturas.
- La calibracion y la evaluacion de calidad en BF16 son procesos separados de la ruta de servicio NPU + CPU, segun indica el propio autor.
- El sidecar PLE en BF16 ocupa 40,96 GB y depende de NVMe; sin almacenamiento rapido el rendimiento puede degradarse de forma no documentada.
- No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no es posible verificar la fidelidad del modelo cuantizado frente al base en tareas de razonamiento o codigo.
- La cuantizacion a 3 bits en los expertos MoE puede introducir degradacion en tareas sensibles; solo se reporta paridad greedy en 120/120 tokens y KL 0,000000 en una comprobacion de 3 prompts para la tabla PLE lm4.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero el runtime y el codec son proyectos separados en GitHub cuyo licenciamiento no se detalla en la informacion disponible.
- El repo tiene 82 GB y las descargas reportadas son 845 con 2 likes, lo que sugiere una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/Qwen4-35B-A3B-HTR-SO4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime y servidor OpenAI: https://github.com/HawgAuto/HTR-XDNA2-server-
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Documentacion XDNA_SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoints hermanos: https://huggingface.co/hstolte/Inkling-2-Mini-HTR-SO4, https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4, https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4, https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
