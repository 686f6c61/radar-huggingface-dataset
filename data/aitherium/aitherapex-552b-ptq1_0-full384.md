# Aitherium/AitherApex-552B-PTQ1_0-Full384

## Resumen

AitherApex-552B-PTQ1_0-Full384 es una compilacion cuantizada a 1 bit ternario del modelo DeepSeek-V4.1-Flash, un MoE de 552.000 millones de parametros con 384 expertos enrutados por capa y un pool Engram de aproximadamente 195 GiB almacenado en NVMe. Lo desarrolla Aitherium y se distribuye en formato GGUF propietario (tipo `150`, `PTQ1_0`/`LB2`) pensado para ejecutarse en hardware de escritorio Blackwell mediante pipeline parallelism repartido entre dos nodos.

La caracteristica diferencial es que no se ha podado ningun experto: los 384/384 se mantienen intactos en las 40 capas MoE, algo poco habitual en builds de este tamano. Para hacerlo viable, el autor separa el modelo en dos artefactos: uno de 89,705 GiB para un DGX Spark (GB10, 121 GiB) y otro de 30,612 GiB para una RTX 5090, comunicados por un salto TCP de 40 KiB en FP16 por token.

Requiere un runtime propio (`awzeal` + `awzeal-core`) porque llama.cpp estandar no puede cargar el tipo `TYPE_LB2_BIN` ni ejecutar el transporte PP de dos nodos. Es relevante para quienes quieran explorar inferencia de modelos masivos en hardware consumer/prosumer con cuantizacion extrema, aunque el ecosistema cerrado y la ausencia de benchmarks publicos limitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (DeepSeek-V4.1) con Engram NVMe; 40 capas MoE |
| Parametros totales | 552B (modelo base DeepSeek-V4.1-Flash) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (segun flag `--max-ctx 4096` en el quickstart) |
| Tipos de cuantizacion | PTQ1_0 / LB2 (1 bit ternario, GGUF type 150); capas protegidas en Q8_0 y BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (shards de maximo 12 GiB; Stage0 y Stage1) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del DeepSeek-V4.1-Flash, no un entrenamiento nuevo. La arquitectura subyacente es un MoE con 384 expertos enrutados por capa en 40 capas, mas capas Engram (L1 y L14) que actuan como tablas de embeddings leidas desde NVMe con un pool `pread()` de profundidad de cola 16, con una latencia reportada de 8,07 ms. La cuantizacion ternaria `PTQ1_0`/`LB2` se aplica a los pesos MoE, mientras que ciertas capas se mantienen en Q8_0 o BF16 como "protegidas".

La innovacion tecnica principal es la "Zero-Staging Sliding-Window Mesh Quantization", que permite dividir el modelo en dos etapas sin duplicar descargas del Engram. El pipeline parallelism (`dsv4_pp_step_fp16`) transmite unicamente el hidden state de 40 KiB en FP16 por token entre nodos, con una similitud coseno de 0,99999994 respecto a F32. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni procesos de RLHF/DPO, ya que corresponden al modelo base y no se detallan en la model card.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y conocimiento general heredados del modelo base DeepSeek-V4.1-Flash (no verificados de forma independiente en esta build).
- Ejecucion local soberana sin dependencia de la nube (coste declarado de 0,00 USD).
- Inferencia en pipeline de dos nodos con reparto de capas (L0-L29 en Stage 0, L30-L39 + lm_head en Stage 1).
- Servidor compatible con API OpenAI a traves de `awzeal-d`, con soporte de prefix-KV y scheduler.
- Capacidades de tool calling y agentes: no disponibles de forma explicita en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion extrema: permite estudiar el impacto de PTQ ternario a 1 bit sobre un MoE de 552B sin poda de expertos, comparando la calidad frente al modelo base en tareas controladas.
- Despliegue local de un modelo de gran escala en hardware prosumer: combinando un DGX Spark y una RTX 5090 se obtiene inferencia de un modelo de 552B con 120,3 GiB de huella GPU y 195 GiB en NVMe, sin coste de nube.
- Prototipado de agentes locales con API compatible OpenAI: el servidor `awzeal-d` expone endpoints estandar que permiten integrar el modelo en frameworks de agentes existentes sin reescribir el cliente.
- Procesamiento de documentos largos en ingles o chino: con contexto de 4096 tokens y soporte bilingue, adecuado para resumenes y extraccion en esos dos idiomas.
- Experimentacion con pipeline parallelism entre GPUs heterogeneas: el transporte de 40 KiB FP16 por token sirve como banco de pruebas para arquitecturas de inferencia distribuida en LAN.
- Generacion de texto offline en entornos aislados: al ser autocontenido y con licencia MIT, encaja en escenarios sin conectividad o con requisitos de soberania de datos.
- Benchmarking de kernels CUDA personalizados: los kernels `awzeal_deepseek_v4.cu` para Blackwell/Ada/Ampere permiten evaluar rendimiento de operaciones ternarias en `sm_120` y `sm_121`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de inferencia medidas en vivo:

| Metrica | Valor medido | Notas |
|---|---|---|
| Stage 0 (DGX Spark, L0-L29 + Engram NVMe) | 40,73-41,72 ms mediana | CUDA Graph B=1, QD=16 NVMe |
| Salto LAN 40 KiB FP16 + Stage 1 (RTX 5090) | 13,69 ms residente | batch=1 |
| Throughput | 18,37 tok/s | batch=1, Stage 1 residente en VRAM |
| Huella GPU activa | 120,305 GiB GPU + 195,2 GiB NVMe | 384/384 expertos intactos |
| Similitud vs F32 | coseno 0,99999994 | sobre hidden state |

## Requisitos de hardware

- VRAM estimada: 120,305 GiB de GPU en total, repartidos en 89,699 GiB (Stage 0) y 30,606 GiB (Stage 1), mas 195,2 GiB de NVMe para las tablas Engram.
- GPU recomendadas: NVIDIA DGX Spark GB10 (121 GiB, `sm_121`) para Stage 0 y NVIDIA GeForce RTX 5090 (32 GiB, `sm_120`) para Stage 1. Los kernels cubren tambien Ada y Ampere.
- No cabe en una unica GPU consumer: requiere obligatoriamente la configuracion de dos nodos descrita.
- Opciones de despliegue: `awzeal` + `awzeal-core` (runtime propio); llama.cpp estandar no es compatible con el tipo `TYPE_LB2_BIN`.
- Latencia y throughput: aproximadamente 18,37 tok/s en batch=1 con Stage 1 residente; el salto de red anade 13,69 ms por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherApex-552B-PTQ1_0-Full384 | 552B (MoE, 384 expertos) | 4096 | PTQ1_0 ternario 1 bit | MIT | GGUF, runtime awzeal |
| DeepSeek-V4.1-Flash (base) | 552B (MoE) | no disponible | BF16/FP8 (original) | no disponible | Hugging Face |
| AitherApex-552B-PTQ1_0-Pruned192 | 552B (MoE, 192 expertos podados) | no disponible | PTQ1_0 ternario 1 bit | MIT | GGUF, runtime awzeal |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime propietario `awzeal`: no funciona con llama.cpp, Ollama, vLLM ni TGI estandar, lo que limita la portabilidad y el soporte de la comunidad.
- Contexto limitado a 4096 tokens en la configuracion de ejemplo, muy por debajo de lo habitual en modelos de este tamano.
- Solo soporta ingles y chino; no hay cobertura declarada de castellano.
- La cuantizacion ternaria a 1 bit puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion no evaluado para esta build concreta; se desconoce el impacto del PTQ en la fidelidad factual.
- Requiere hardware muy especifico (DGX Spark + RTX 5090) y configuracion manual de dos nodos con red TCP, lo que complica el despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Variante Pruned192: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Pruned192
- Blog Zero-Staging Sliding-Window: https://blog.aitherium.com/blog/zero-staging-sliding-window-model-streaming-awzeal
- Blog Zero-Python 3-Plane Rust Core: https://blog.aitherium.com/blog/zero-python-3-plane-rust-core
- Runtime Hub: https://awzeal.a30.run/
- Repositorio awzeal: https://github.com/Aitherium/awzeal
- Repositorio awzeal-core: https://github.com/Aitherium/awzeal-core
- Repositorio awdk: https://github.com/Aitherium/awdk
- Plataforma Aitherium: https://aitherium.com
- Fleet en vivo: https://live.agentvs.ai
- OpenAW: https://www.openaw.org
- Instalacion del runtime: https://a30.sh/awzeal
