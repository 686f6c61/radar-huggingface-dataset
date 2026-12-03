# Honkware/Qwen3.8-Flash-Next-MATE-3b

## Resumen

Qwen3.8-Flash-Next-MATE-3b es una cuantización de 3 bits del modelo Qwen/Qwen3.8-Flash-Next-FP8, publicada por Honkware bajo el formato propietario MATE (CPTC-TQIR trellis). Se trata de un checkpoint MoE de 175,9 mil millones de parámetros totales con 6,3 mil millones activos por token, distribuidos en 512 expertos (top-10 más 1 compartido) y un módulo Engram de 51,2 mil millones de parámetros. El objetivo es hacer viable el despliegue de un modelo de esta escala en GPUs de 48-96 GB de VRAM, o incluso en tarjetas de 24-32 GB mediante offload en tres niveles (VRAM/RAM/NVMe).

La relevancia del modelo radica en su ratio de compresión: reduce el checkpoint FP8 original a 71,91 GB con 3,00 bits por peso, manteniendo la arquitectura híbrida del modelo base (MoE con atención Sparse-QSA y recurrencia GDN). Esto permite ejecutar un modelo de clase 175B en hardware de gama alta consumer o profesional de un solo nodo, algo que con el checkpoint FP8 sería inviable.

El modelo está pensado para generación de texto y conversación, con soporte de modo thinking y tool calling, y requiere la librería `mate-llm` para su carga. Está publicado bajo licencia Apache 2.0 y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención Sparse-QSA y recurrencia GDN (Gated DeltaNet) |
| Parametros totales | 175,9 B |
| Parametros activos | 6,3 B (top-10 de 512 expertos + 1 compartido + Engram de 51,2 B) |
| Longitud de contexto | 32.768 tokens (configuración de referencia en la model card) |
| Tipos de cuantizacion | 3-bit CPTC-TQIR trellis (3,00 bpw); variante mixed-45GB a 2,60 bpw |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MATE sharded (`mate-sharded-v1`), CPTC-TQIR + NGQ2 Engram |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next-FP8 emplea una arquitectura MoE con 512 expertos y enrutamiento top-10 más un experto compartido, combinada con atención Sparse-QSA (atención dispersa con compresión KV) y 36 capas con recurrencia GDN (Gated DeltaNet) que usan estado fijo en lugar de KV cache completo. Incorpora además un módulo Engram de 51,2 mil millones de parámetros con cuantización GateRQ/NGQ2, y tensores MTP (multi-token prediction) preservados para decodificación especulativa.

La cuantización aplicada por Honkware usa CPTC-TQIR trellis con optimización MSE en espacio de pesos y alineación analítica de escalas, con empaquetado específico por arquitectura para MoE y Engram (`mode="mse"`). El checkpoint resultante ocupa 71,91 GB y se distribuye en shards CPTC-TQIR más un fichero `engram.ngq2`. El runtime MATE incluye kernels CUDA nativos (`trellis_gemv_v3`, `r4kv`, `gdn`, `ngq2`) para Blackwell, Ada/Hopper y Ampere, con dispatch MoE sin copia PCIe (Ostinato) y rollback O(1) en la recurrencia GDN (ReplaySSM). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Modo thinking (etiquetas think) con parámetros de muestreo recomendados (temperatura 0,6, top-p 0,95, top-k 20) y modo no-thinking (`/no_think`) con temperatura 0,7, top-p 0,80, top-k 20.
- Tool calling / function calling: el servidor `mate serve` parsea nativamente las etiquetas tool_call.
- Razonamiento multi-paso y uso como agente, apoyado por el modo thinking y la ventana de 32K tokens.
- Decodificación especulativa mediante el drafter MTP nativo del modelo base.
- Compresión KV con R4KV (4 bits) que reduce el KV cache de 0,75 GB a 0,21 GB en contexto de 32K.
- Offload en tres niveles (VRAM/RAM/NVMe) para GPUs de 24-32 GB.
- Servidor compatible con APIs OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistencia conversacional de largo contexto: con 32K tokens de ventana y compresión KV R4KV, el modelo puede mantener conversaciones multi-turno extensas o procesar documentos largos sin agotar la VRAM.
- Generación de código en producción: el soporte nativo de tool calling y la API compatible con OpenAI permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Agentes autónomos multi-paso: el modo thinking y la decodificación especulativa MTP permiten cadenas de razonamiento con planificación y ejecución de acciones, con latencia reducida frente a decodificación autoregresiva pura.
- Atención al cliente automatizada en inglés y chino: el modelo cubre ambos idiomas y puede desplegarse en un solo nodo con 48-96 GB de VRAM, evitando infraestructura multi-GPU.
- Análisis y resumen de documentación técnica: la ventana de 32K y la atención Sparse-QSA permiten procesar manuales, papers o codebases extensos en una sola pasada.
- Despliegue en hardware consumer de gama alta: con offload en tres niveles, un RTX 4090 o RTX 5090 (24-32 GB) puede servir el modelo usando `mate fit` para planificar la distribución VRAM/RAM/NVMe.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de la cuantización trellis de 3 bits en modelos MoE de gran escala.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad sobre `wikitext-2-raw-v1:test` (seq_len=2048) comparando variantes MATE, pero los valores de PPL, KLD y Top-1 están vacíos ("-") tanto para la variante mixed-45GB como para la 3b. No se han publicado resultados de benchmarks en la información disponible.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| mixed-45GB | 2,60 | 67,69 GB | - | - | - |
| 3b (esta) | 3,00 | 71,91 GB | - | - | - |

## Requisitos de hardware

- VRAM mínima con contexto de 32K: 48-96 GB en GPU (pesos cuantizados 47,48 GB + KV 0,21-0,75 GB).
- VRAM con offload en tres niveles: 24-32 GB (L4, RTX 4090, RTX 5090) usando `mate fit qwen3.8-flash-next --ctx 32768 --vram-gb 24 --ram-gb 64`.
- GPUs recomendadas: NVIDIA Blackwell (sm_120a), Ada/Hopper (sm_89/sm_90) y Ampere (sm_80/sm_86) con kernels CUDA nativos; también CPU x86-64/ARM64 con AVX-512 VNNI, AVX2 o NEON mediante Mojo 1.2 / MAX 26.7.
- Cabe en GPU consumer: sí, en RTX 4090 o RTX 5090 (24-32 GB) solo con offload a RAM/NVMe; sin offload requiere 48 GB o más.
- Opciones de despliegue: `mate run` (CLI), `mate serve` (servidor compatible OpenAI/Anthropic), API Python con `mate.stream_quant` y `mate.hybrid_decode`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MATE-3b | 175,9 B totales / 6,3 B activos | 32K | 3-bit MATE (71,91 GB) | Apache 2.0 | Hugging Face, requiere `mate-llm` |
| Qwen3.8-Flash-Next-MATE-mixed-45GB | 175,9 B totales / 6,3 B activos | 32K | 2,60 bpw MATE (67,69 GB) | Apache 2.0 | Hugging Face, requiere `mate-llm` |
| Qwen/Qwen3.8-Flash-Next-FP8 (base) | 175,9 B totales / 6,3 B activos | no disponible | FP8 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documentan otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas de fidelidad.
- En modo thinking, el uso de decodificación greedy (temperatura 0,0) puede provocar bucles de repetición; la model card recomienda temperatura 0,6.
- Requiere la librería propietaria `mate-llm` y el formato MATE; no es compatible con runtimes estándar como llama.cpp, vLLM u Ollama.
- El offload a RAM/NVMe en GPUs de 24-32 GB introduce latencia adicional no cuantificada.
- No se han publicado métricas de calidad (PPL, KLD, Top-1) para esta cuantización, por lo que se desconoce la degradación respecto al base FP8.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-Flash-Next-FP8.
- El tamaño del repositorio (77,2 GB) implica requisitos de almacenamiento considerables y descargas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3.8-Flash-Next-MATE-3b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Variante mixed-45GB: https://huggingface.co/Honkware/Qwen3.8-Flash-Next-MATE-mixed-45GB
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Colección MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
