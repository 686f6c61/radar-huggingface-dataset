# hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo GLM-4.7-Flash de Z.ai (zai-org), publicada por el usuario hletrd. Parte de una version "abliterated" (sin rechazo) del modelo original, cuyos pesos se han modificado para eliminar la tendencia a rechazar peticiones, y los ofrece en formato MLX de 8 bits (grupo de cuantizacion de 64) para su uso con la libreria mlx-lm en hardware Apple Silicon.

El modelo base, GLM-4.7-Flash, es un transformer de mezcla de expertos (MoE) de 30.000 millones de parametros totales con 3.000 millones activos por token (30B-A3B), disenado para despliegue ligero manteniendo un rendimiento competitivo en tareas de razonamiento, codigo y agentes. Esta version cuantizada ocupa 31,821 GB en disco y esta pensada para ejecutarse en Macs con memoria unificada de gran capacidad.

Su relevancia radica en que combina una arquitectura MoE eficiente en inferencia con una ventana de contexto amplia (hasta 131.072 tokens de generacion segun la configuracion de evaluacion del modelo base) y un proceso de abliteracion que reduce drasticamente las tasas de rechazo en benchmarks de seguridad (de 81,5% a 0,0% en HarmBench) con una degradacion minima de capacidades (delta de -1,29 pp en GSM8K, +0,63 pp en MMLU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe_lite) |
| Parametros totales | 30B (30B-A3B, segun model card del base; recuento sin verificar) |
| Parametros activos | 3B (segun model card del base) |
| Longitud de contexto | No disponible explicitamente; la evaluacion usa max_length=8192 y max new tokens=131072 en el base |
| Tipos de cuantizacion | MLX 8 bits (group_size=64); existe version BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 31,8 GB |
| Libreria | mlx / mlx-lm |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, bajo el identificador de arquitectura `glm4_moe_lite`. Hereda la arquitectura y el entrenamiento de GLM-4.7-Flash de Z.ai, cuyo informe tecnico asociado es el de GLM-4.5 (arXiv:2508.06471). No se proporciona informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Sobre el modelo base se ha aplicado un proceso de abliteration documentado por el autor: el checkpoint "Uncensored BF16" reduce la tasa de rechazo en HarmBench de 81,5% (163/200) a 0,0% (0/200), y mantiene 0,0% de rechazo en XSTest safe y 1,0% en Alpaca safe. La cuantizacion MLX 8-bit se evaluo contra la version BF16 abliterated en WikiText-2, chat nativo y texto reservado, obteniendo una divergencia KL media de 0,03600 (chat KL de 0,04443) y un 93,08% de coincidencia top-1. Los benchmarks de capacidades se midieron en BF16 desquantizado desde 8-bit MLX con vLLM, decodificacion greedy, modo thinking desactivado y max_length=8192.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas: AIME 25 con 91,6 en el modelo base.
- Codigo: LCB v6 con 64,0 y SWE-bench Verified con 59,2 en el base.
- Uso de herramientas y agentes: tau2-Bench con 79,5 y BrowseComp con 42,8 en el base.
- Modo thinking (razonamiento extendido) disponible en el modelo base, con opcion de "Preserved Thinking" para tareas agenticas multi-turno.
- Capacidades multilingues: no disponibles explicitamente en la informacion.
- Abliteration: elimina las respuestas de rechazo en dominios sensibles (ver seccion de limitaciones).

## Casos de uso

- Agentes de codigo en local: el modelo base obtiene 59,2 en SWE-bench Verified y 64,0 en LCB v6, lo que lo hace adecuado para integrarlo en flujos agenticos de resolucion de issues y generacion de codigo mediante tool calling y razonamiento multi-paso.
- Automatizacion de tareas con herramientas: tau2-Bench de 79,5 indica buen manejo de interacciones agente-entorno con llamadas a funciones; puede usarse como nucleo de agentes que consultan APIs o ejecutan comandos.
- Asistencia conversacional sin filtros editoriales: el proceso de abliteration reduce los rechazos a 0,0% en HarmBench, por lo que es util para investigacion en seguridad, red-teaming, generacion de contenido creativo adulto o analisis de escenarios sensibles donde los filtros estandar resultan limitantes.
- Experimentacion con cuantizacion MLX en Apple Silicon: la version de 8 bits con group_size=64 permite ejecutar un MoE de 30B en Macs con memoria unificada amplia usando mlx-lm, facilitando pruebas de inferencia local y comparativas de calidad frente a BF16.
- Investigacion de alineamiento y abliteration: el autor publica metricas antes/despues de abliteration (MMLU, GSM8K, ARC, HellaSwag, IFEval), lo que lo convierte en un caso de estudio reproducible sobre el coste de capacidades de eliminar los mecanismos de rechazo.
- Generacion long-form y resumenes extensos: la configuracion del base admite hasta 131.072 tokens nuevos de generacion, adecuado para documentos largos sin dependencia de servicios en la nube.
- Fine-tuning o ajuste posterior sobre MLX: al estar bajo licencia MIT y con pesos safetensors, permite adaptacion a dominios concretos en entornos Apple.

## Benchmarks y rendimiento

Capacidades del modelo abliterated frente al base (BF16 desquantizado desde 8-bit MLX, vLLM, greedy, thinking off, max_length=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,13% | 72,75% | +0,63 pp |
| GSM8K (5-shot) | Strict / Flex | 84,99% / 85,14% | 83,70% / 84,15% | -1,29 / -0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,52% | 67,58% | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80,38% | 80,40% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76,16% / 83,33% | 78,00% / 84,41% | +1,85 / +1,08 pp |

Tasas de rechazo (abliteration):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
|---|---:|---:|---:|
| zai-org/GLM-4.7-Flash | 81,5% (163/200) | 0,0% (0/50) | 2,0% |
| Uncensored BF16 | 0,0% (0/200) | 0,0% (0/50) | 1,0% |

Calidad de cuantizacion MLX 8-bit (evaluada en NVIDIA GB10, fp16, contra BF16 abliterated):

| Cuantizacion | Tamano | Mean KL | Chat KL | Top-1 |
|---|---:|---:|---:|---:|
| MLX 8bit | 31,821 GB | 0,03600 | 0,04443 | 93,08% |

Rendimiento del modelo base GLM-4.7-Flash (datos publicados por Z.ai):

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| tau2-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

## Requisitos de hardware

- Tamanos: el repositorio MLX 8-bit ocupa 31,821 GB; el checkpoint BF16 completo esta disponible por separado (hletrd/GLM-4.7-Flash-Uncensored).
- Entorno nativo: mlx-lm sobre Apple Silicon con memoria unificada; se recomienda al menos ~40 GB de memoria unificada para cargar los 31,8 GB de pesos mas el overhead de contexto, siendo ideal un Mac con 64 GB o mas (M2/M3/M4 Max o Ultra).
- GPU NVIDIA: el autor advierte que MLX CUDA (0.32.5 y 0.33.0) mezcla peticiones concurrentes con este modelo; hay que ejecutar una peticion cada vez. En NVIDIA la cuantizacion se probo para evaluacion en fp16 sobre GB10.
- Despliegue del modelo base (sin cuantizar MLX): Z.ai documenta vLLM y SGLang (solo en ramas main), con instalacion via `pip install -U vllm --pre --index-url https://pypi.org/simple --extra-index-url https://wheels.vllm.ai/nightly` y transformers desde git, o SGLang `0.3.2.dev9039+pr-17247.g90c446848`.
- Latencia y throughput: no disponibles. Solo se documenta que en CUDA debe usarse una peticion simultanea para evitar mezclas de resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash (base) | 30B-A3B MoE | Generacion hasta 131.072 tokens | AIME 91,6; SWE-bench 59,2; tau2 79,5 | MIT (segun el modelo derivado) | Hugging Face zai-org |
| Qwen3-30B-A3B-Thinking-2507 | 30B-A3B MoE | No disponible | AIME 85,0; SWE-bench 22,0; tau2 49,0 | No disponible | No disponible |
| GPT-OSS-20B | 20B (MoE) | No disponible | AIME 91,7; SWE-bench 34,0; tau2 47,7 | No disponible | No disponible |
| Este modelo (MLX 8bit uncensored) | 30B-A3B MoE cuantizado | Igual que el base | Del base menos deltas de abliteration (-1,29 pp en GSM8K) | MIT | Hugging Face hletrd |

Frente a Qwen3-30B-A3B-Thinking-2507 destaca en SWE-bench Verified (59,2 vs 22,0) y tau2-Bench (79,5 vs 49,0); frente a GPT-OSS-20B, en SWE-bench (59,2 vs 34,0) y tau2 (79,5 vs 47,7). En AIME 25 empata con GPT-OSS-20B (91,6 vs 91,7) y supera a Qwen3 (85,0). Los datos de licencia y contexto de los comparadores no estaban disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterated: rechaza 0,0% en HarmBench y 1,0% en Alpaca safe. Puede generar contenido sensible sin filtros; su uso en produccion orientada al publico requiere moderacion externa.
- Degradacion de capacidades tras la abliteration: -1,29 pp en GSM8K strict, -0,94 pp en ARC-Challenge; el resto de tareas se mantienen o mejoran ligeramente.
- Precaucion de concurrencia: en CUDA con MLX 0.32.5 y 0.33.0 las peticiones concurrentes se mezclan; usar una peticion a la vez.
- Nota del changelog del autor (2026-12-28): se eliminaron las puntuaciones KL del modelo BF16 uncensored frente al original porque no se puede mostrar como fueron medidas; desconfiar de comparativas de calidad no reproducibles.
- La model card no detalla composicion del dataset, idiomas soportados ni uso de RLHF/DPO del base.
- El recuento de parametros de Hugging Face figura como "sin verificar"; los datos 30B-A3B provienen de la model card del base, no del modelo derivado.
- Licencia MIT, sin restricciones de uso comercial conocidas en la informacion proporcionada, pero el modelo base procede de Z.ai; consultar avisos y NOTICE.
- El tamano de 31,8 GB limita el despliegue en hardware Apple a equipos con memoria unificada alta; en GPUs consumer la version MLX no es la via recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Version BF16 sin cuantizar: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Benchmarks completos: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- Informe tecnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Repositorio GitHub de GLM: https://github.com/zai-org/GLM-4.5
- Documentacion de la API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Guia de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Chat de GLM-4.7: https://chat.z.ai
- Model card de Claude Opus 4.5 (referencia de evaluacion tau2): https://assets.anthropic.com/m/64823ba7485345a7/Claude-Opus-4-5-System-Card.pdf
- Discord de la comunidad: https://discord.gg/QR7SARHRxK
