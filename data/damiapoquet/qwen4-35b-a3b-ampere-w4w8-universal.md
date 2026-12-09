# DamiaPoquet/Qwen4-35B-A3B-Ampere-W4W8-Universal

## Resumen

Qwen4-35B-A3B-Ampere-W4W8-Universal es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario DamiaPoquet. Su objetivo es hacer viable la inferencia del modelo base en GPUs Ampere de consumo (SM86, en particular la RTX 3090 de 24 GB) usando vLLM nightly en su version estandar, sin necesidad de parches ni forks. Combina pesos W4A16 para la mayoria de las capas, W8A16 para componentes sensibles como el `out_proj` de Gated DeltaNet y el `lm_head`, y mantiene en BF16 un conjunto de tensores criticos (embeddings, routers, normas, proyecciones PLE).

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura hibrida Qwen4, que incluye capas de atencion lineal Gated DeltaNet (GDN), atencion QSA y un modulo de decodificacion especulativa multi-paso (MTP). La cuantizacion emplea AutoRound (SignRoundV2) con calibracion sobre plantillas de chat de Qwen4, e incorpora una tabla PLE (n-gram) de 20,5B de parametros en FP8 E4M3 oficial de Qwen, descargable a NVMe para no consumir VRAM.

La relevancia actual radica en que demuestra que un MoE de ~57B parametros totales (35B nominales, 3B activos) puede servirse en una unica RTX 3090 con un peso en GPU de 18,884 GiB en modo solo texto, alcanzando entre 60 y 98 tokens por segundo en una L4 y con margen para CUDA graphs en la 3090. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + QSA) con modulo MTP |
| Parametros totales | 57.074.920.083 (~57B, segun safetensors) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 simetrica g128 (expertos, qkv, shared_expert), W8A16 g128 (out_proj GDN, lm_head), BF16 (embeddings, routers, normas, PLE proj), FP8 E4M3 (tabla PLE n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, complementado con capas de atencion lineal Gated DeltaNet (30 capas con `out_proj` protegido en 8 bits) y mecanismos QSA. Integra un modulo de decodificacion especulativa multi-paso (MTP) actualizado por Qwen el 2026-12-07, con `mtp.layers.0` cuantizado a W4A16 calibrado sobre estados ocultos reales de la capa 39 del backbone cuantizado, no mediante RTN. La tabla PLE (n-gram) de 20,5B de parametros se toma verbatim del checkpoint oficial Qwen4-35B-A3B-FP8 y se puede descargar a disco NVMe mediante `--engram-config={"disk_offload":true}`.

La cuantizacion fue realizada con AutoRound SignRoundV2, calibrando con plantillas de chat de Qwen4 orientadas a codigo, razonamiento, herramientas y conversacion. El `lm_head` de forma `[248320, 2048]` se cuantiza a W8A16 con calibracion por activacion y KL, lo que ahorra unos 477 MiB de VRAM y reduce a la mitad el ancho de banda del head en MTP con `k=3`. El vision tower se preserva en BF16 para mantener el soporte multimodal completo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento mediante parser `qwen4`.
- Generacion de codigo y matematicas, calibrado especificamente sobre plantillas de codigo y razonamiento.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con vision tower en BF16.
- Soporte de tool calling y function calling (`--enable-auto-tool-choice`, `--tool-call-parser=qwen4`).
- Decodificacion especulativa MTP con `k=3` y aceptacion verificada de hasta 67,45% en configuracion W4A8.
- Soporte de agentes y razonamiento multi-paso gracias al modulo MTP y al modo de razonamiento.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatibilidad con backends marlin y humming en vLLM nightly, tanto en TP=1 como TP=2.

## Casos de uso

- Despliegue de un MoE de ~57B en una unica RTX 3090: el peso en GPU de 18,884 GiB en modo solo texto deja entre 3 y 4 GiB de margen para cache KV, permitiendo servir el modelo en hardware de consumo sin cuantizaciones agresivas adicionales.
- Asistente de codigo en estacion de trabajo local: el modelo esta calibrado sobre plantillas de codigo y soporta tool calling, por lo que puede integrarse en editores o CLIs que invoquen funciones y ejecuten comandos de forma controlada.
- Atencion al cliente con contexto conversacional: el soporte de plantillas de chat de Qwen4 y el parser de razonamiento permiten gestionar dialogos multi-turno con trazas de pensamiento separadas de la respuesta final.
- Procesamiento de documentos con imagenes: al conservar el vision tower en BF16 y soportar TP=2, puede desplegarse en dos GPUs de 24 GB para tareas de image-text-to-text como extraccion de datos de facturas o capturas.
- Razonamiento agentico con decodificacion especulativa: el MTP con `k=3` y aceptacion del 67,45% en W4A8 acelera bucles de agente donde se encadenan llamadas a herramientas y verificaciones intermedias.
- Evaluacion e investigacion de cuantizacion: la ficha incluye metricas de fidelidad (KL 0,08888, acuerdo top-1 del 92,77% frente a BF16), lo que lo convierte en un banco de pruebas para estudiar el impacto de W4/W8 en MoE hibridos.
- Servicio de inferencia en produccion con vLLM: la configuracion de ejemplo con `--kv-cache-dtype=fp8`, prefix caching y HiSparseConnector facilita su integracion en pipelines existentes de vLLM nightly.

## Benchmarks y rendimiento

Metricas de calidad de la cuantizacion frente al modelo BF16 (proporcionadas por el autor):

| Metrica | Valor |
|---|---:|
| NLL medio con teacher forcing (nats/tok) | 1,08137 |
| Perplejidad media | 2,9487 |
| NLL del teacher BF16 (nats/tok) | 1,08764 |
| Divergencia KL media frente a BF16 | 0,08888 |
| Acuerdo top-1 medio frente a BF16 | 92,77% |

Rendimiento de decodificacion verificado en Colab L4 (22,03 GiB VRAM, 300 GB/s) con vLLM nightly `0.35.0rc1.dev568+gacc966730`, humming 0.1.20 y transformers 5.27.0:

| Backend | Cuantizacion de activaciones | Modo | Aceptacion MTP k=3 | Tokens por paso | Velocidad en L4 |
|---|---|---|---:|---:|---:|
| marlin | BF16 (WNA16) | Solo texto, enforce-eager | 58,94% | 2,77 | 14,5–16,3 tok/s |
| humming | BF16 (WNA16) | Solo texto, CUDA graphs | 62,91% | 2,89 | 49,9–87,6 tok/s |
| humming | INT8 (W4A8) | Solo texto, CUDA graphs | 67,45% | 3,02 | 60,7–98,5 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos en GPU: 18,884 GiB con `--language-model-only`; 19,716 GiB con vision activada (9,86 GiB por GPU en TP=2).
- Tabla PLE FP8: 19,074 GiB en NVMe, 0 GiB en VRAM con `--engram-config={"disk_offload":true}`.
- GPU recomendadas: RTX 3090 (24 GB, SM86, 936 GB/s) para TP=1; dos RTX 3090 o A100/H100 para TP=2 con vision.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con CUDA graphs y 3–4 GiB de margen para KV cache; en L4 de 22 GiB requiere `--enforce-eager` con marlin.
- Opciones de despliegue: vLLM nightly (minimo `899943466f2d`, recomendado Dec 8+ posterior a `88d02a4a` / PR #72080; no compatible con v0.35.0), backends marlin y humming, con humming 0.1.20 y transformers 5.27.0.
- Latencia y throughput: en L4, 60,7–98,5 tok/s con humming W4A8 y CUDA graphs; 14,5–16,3 tok/s con marlin W4A16 y enforce-eager. En RTX 3090 el autor estima mejor rendimiento por mayor ancho de banda (3,1x L4) y VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue en 24 GB |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ampere-W4W8-Universal | ~57B totales, ~3B activos | no disponible | W4A16 / W8A16 / BF16 / FP8 PLE | Apache 2.0 | Si, TP=1 en RTX 3090 |
| Qwen/Qwen4-35B-A3B (BF16) | ~57B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | No en 24 GB |
| Qwen/Qwen4-35B-A3B-FP8 | ~57B totales, ~3B activos | no disponible | FP8 E4M3 | Apache 2.0 | No en 24 GB (requiere ~57 GB) |

La comparativa se limita al ecosistema del propio modelo base, ya que la informacion proporcionada no incluye otros modelos de referencia de la misma categoria. No disponible para alternativas externas.

## Limitaciones y advertencias

- Requiere vLLM nightly concreto (minimo `899943466f2d`, no compatible con v0.35.0); la API y el comportamiento pueden romperse en versiones posteriores.
- La cuantizacion W4/W8 introduce una divergencia KL media de 0,08888 y un acuerdo top-1 del 92,77% frente a BF16, lo que implica perdida de fidelidad en tareas sensibles.
- El modo solo texto desactiva el vision tower; el multimodal completo exige TP=2 y al menos 2x24 GB.
- La tabla PLE requiere offload a NVMe (19,074 GiB), lo que introduce dependencia de almacenamiento persistente y posibles latencias adicionales.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 en su LICENSE enlazada.

## Enlaces

- Hugging Face: https://huggingface.co/DamiaPoquet/Qwen4-35B-A3B-Ampere-W4W8-Universal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial (origen de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
