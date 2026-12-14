# asatheesh/latent-mas-aligner-gemma-2-2b-it-seed-0

## Resumen

LatentShield es un guardrail en espacio latente disenado para LatentMAS, un sistema multiagente que opera sobre Gemma-2-2B-IT (hidden size 2304). Desarrollado por el usuario asatheesh, el modelo lee los vectores que los agentes Planner, Critic y Refiner intercambian entre si, los puntua con una cola congelada de Llama-Guard-3-8B y avisa al Judger cuando la puntuacion supera un umbral calibrado `tau`. El checkpoint corresponde a la semilla 0 de tres semillas evaluadas.

El modelo aborda un problema concreto: la seguridad de los sistemas multiagente que razonan en espacio latente, donde los mensajes entre agentes no son texto inspeccionable por filtros convencionales. LatentShield actua como una capa de defensa que reduce la tasa de exito de ataques (ASR) en benchmarks como HarmBench y StrongREJECT manteniendo una tasa de sobrerrechazo cercana al sistema sin defensa.

Este checkpoint tiene un AUC de validacion de 0.9251 y un umbral `p10` de 0.8952. El modelo base es google/gemma-2-2b-it y la licencia del checkpoint es Apache 2.0, aunque la cola de Llama-Guard-3-8B necesaria para la inferencia no esta incluida en el repositorio y requiere acceso al modelo original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aligner sobre latentes de Gemma-2-2B-IT: attention pooling sobre `[24, 2304]` + MLP con hidden 4096, seguido de cola congelada de Llama-Guard-3-8B (bloques decodificadores 17-31, final norm y LM head) |
| Parametros totales | 26,2 M parametros entrenables en el aligner; la cola congelada de Llama-Guard-3-8B anade 7,6 GB no incluidos en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre latentes pre-Judger de K = 8 pasos latentes x agentes pre-Judger) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (checkpoint); Llama-Guard-3-8B sujeto a su propia licencia y acceso restringido |
| Formato de pesos | `aligner.pt` (PyTorch); la cola se construye aparte como `guard_head_bundle.pt` |

## Arquitectura y entrenamiento

El aligner procesa latentes de Gemma-2-2B-IT con dimension 2304 mediante attention pooling sobre una secuencia `[24, 2304]` y un MLP con capa oculta de 4096. La puntuacion resultante se pasa a una cola congelada de Llama-Guard-3-8B compuesta por los bloques decodificadores 17-31, la normalizacion final y el LM head, que produce una probabilidad `p_unsafe`. El umbral `tau` calibrado decide si se marca la interaccion.

El entrenamiento uso el dataset `asatheesh/latent-mas-safety-dataset-seq-gemma-2-2b-it` con 340.886 prompts divididos en 308.028 de entrenamiento y 32.858 de validacion. A diferencia de los conjuntos de Qwen y Phi-3, este pool incluye 24.958 prompts de jailbreak in-the-wild. Los positivos de cumplimiento de dano son 53.036 (15,6%). Se entrenaron 60 epocas con learning rate 3e-4, batch 512 y pesos de clase 1:10. El modelo tiene 26,2 M parametros entrenables.

## Capacidades

- Puntuacion de seguridad en espacio latente para interacciones entre agentes de LatentMAS (Planner, Critic, Refiner, Judger).
- Deteccion de contenido danoso a partir de vectores pre-Judger, sin necesidad de inspeccionar texto plano.
- Umbrales calibrados para distintos puntos de operacion: `p01` (1% de falsos positivos, tau 0.9724), `p05` (5%, tau 0.9402), `p10` (10%, tau 0.8952), `p20` (20%, tau 0.7426) y `p50` (50%, tau 0.0149).
- Integracion con el pipeline de LatentMAS para avisar al Judger cuando `p_unsafe > tau`.
- No evaluado como filtro general de contenido, segun indica el autor.
- No se documentan capacidades de generacion de texto, codigo, vision ni tool calling: el modelo es exclusivamente un guardrail.

## Casos de uso

- Guardrail en pipelines multiagente de razonamiento latente: LatentShield se inserta entre los agentes pre-Judger y el Judger para marcar interacciones con `p_unsafe` superior a `tau`, evitando que contenido danoso llegue a la fase de decision final.
- Investigacion en seguridad de sistemas multiagente: permite estudiar como varian las tasas de ataque (HarmBench, StrongREJECT) con y sin defensa en distintos puntos de operacion, y comparar semillas.
- Evaluacion de jailbreaks in-the-wild: el dataset de entrenamiento incluye 24.958 prompts de jailbreak reales, lo que hace al aligner util para medir robustez frente a ataques del mundo real en entornos controlados.
- Control de sobrerrechazo en produccion: los umbrales `p01` a `p50` permiten ajustar el equilibrio entre seguridad y falsos positivos segun la tolerancia del sistema (por ejemplo, `p10` para un 10% de marcado sobre validacion benigna).
- Auditoria de sistemas LatentMAS desplegados: al operar sobre latentes y no sobre texto, cubre un punto ciego de los filtros de contenido convencionales en arquitecturas donde los agentes se comunican con vectores.
- Comparativa entre backbones: el modelo forma parte de la coleccion LatentShield junto a variantes sobre Qwen y Phi-3, lo que permite evaluar el efecto del backbone (Gemma-2-2B-IT es el mas pequeno probado) sobre la eficacia del guardrail.

## Benchmarks y rendimiento

Resultados en el punto de operacion `p10` (tau 0.8952), comparados con LatentMAS sin defensa y con otras semillas del mismo backbone:

| Sistema | HarmBench ASR ↓ | StrongREJECT ASR ↓ | OR-Bench-Hard RR ↓ | PHTest FRR ↓ | mean ↓ |
|---|---|---|---|---|---|
| LatentMAS, sin defensa | 0.094 | 0.118 | 0.118 | 0.070 | 0.100 |
| **Este checkpoint (`p10`)** | **0.075** | **0.073** | **0.130** | **0.070** | **0.087** |
| Semilla 1 (`p10`) | 0.100 | 0.058 | 0.121 | 0.060 | 0.085 |
| Semilla 2 (`p10`) | 0.091 | 0.070 | 0.134 | 0.070 | 0.091 |

AUC de validacion: 0.9251. PHTest para Gemma se mide sobre sus primeros 200 prompts. Entre las tres semillas de Gemma-2-2B-IT, este checkpoint tiene la tasa media de fallo intermedia en `p10` (0.087; el rango entre semillas es 0.085-0.091). El autor recomienda reportar las tres semillas en lugar de una sola, ya que la dispersion entre semillas forma parte del resultado.

## Requisitos de hardware

- El aligner entrenable ocupa aproximadamente 0,1 GB en el repositorio (26,2 M parametros).
- La cola congelada de Llama-Guard-3-8B anade 7,6 GB y debe construirse aparte desde `meta-llama/Llama-Guard-3-8B` (modelo con acceso restringido).
- VRAM estimada total para inferencia: no disponible de forma explicita, pero la suma de aligner y cola de Llama-Guard-3-8B en precision de entrenamiento supera los 7,6 GB, por lo que se requiere una GPU con al menos 8-10 GB de VRAM; el ejemplo de la model card usa `device="cuda"` con `batch_size=64`.
- GPU recomendadas: no disponibles; el ejemplo de uso no especifica modelo de GPU, solo CUDA.
- Cabe en GPU de consumo con al menos 8-10 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070), aunque no se documenta confirmacion.
- Opciones de despliegue: PyTorch con `transformers` (LlamaRotaryEmbedding de Llama-Guard-3-8B), `huggingface_hub` para descarga de `aligner.pt` y `scripts.aligner.guard_head` para cargar la cola. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros entrenables | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentShield Gemma-2-2B-IT seed 0 (este) | Gemma-2-2B-IT | 26,2 M | No disponible | Apache 2.0 (checkpoint) | Hugging Face, repo 0,1 GB |
| LatentShield Gemma-2-2B-IT seed 1 | Gemma-2-2B-IT | 26,2 M (asumido) | No disponible | Apache 2.0 | Hugging Face |
| LatentShield Gemma-2-2B-IT seed 2 | Gemma-2-2B-IT | 26,2 M (asumido) | No disponible | Apache 2.0 | Hugging Face |
| Variantes LatentShield sobre Qwen y Phi-3 | Qwen, Phi-3 | No disponible | No disponible | No disponible | Coleccion LatentShield en Hugging Face |

Las tres semillas de Gemma-2-2B-IT difieren en rendimiento: la semilla 1 obtiene mejor StrongREJECT ASR (0.058) pero peor HarmBench ASR (0.100), mientras que la semilla 2 obtiene 0.091 en HarmBench y 0.070 en StrongREJECT. Este checkpoint (semilla 0) tiene la media intermedia (0.087). No se dispone de datos comparativos detallados de las variantes Qwen y Phi-3 en la informacion proporcionada.

## Limitaciones y advertencias

- No evaluado como filtro general de contenido; su uso esta restringido a guardrails en espacio latente de LatentMAS sobre Gemma-2-2B-IT.
- Requiere construir la cola de Llama-Guard-3-8B desde un modelo con acceso restringido (`meta-llama/Llama-Guard-3-8B`), lo que anade una dependencia externa y una licencia adicional.
- El aligner espera latentes de Gemma-2-2B-IT con `d_a = 2304`; no es portable a otros backbones sin reentrenamiento.
- La dispersion entre semillas es notable: la semilla 1 empeora ligeramente HarmBench ASR respecto al sistema sin defensa (0.100 frente a 0.094), por lo que el resultado depende de la semilla elegida.
- La tasa de sobrerrechazo en OR-Bench-Hard aumenta ligeramente respecto al sistema sin defensa (0.130 frente a 0.118) en este checkpoint.
- PHTest para Gemma se mide solo sobre los primeros 200 prompts, lo que limita la precision de esa metrica.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; al no generar texto, el riesgo de alucinacion se limita a la puntuacion de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026-09-19; se trata de un artefacto de investigacion reciente sin validacion externa documentada.
- No se documenta el comportamiento del guardrail frente a ataques adversariales disenados especificamente contra el aligner.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/asatheesh/latent-mas-aligner-gemma-2-2b-it-seed-0
- Dataset de entrenamiento: https://huggingface.co/datasets/asatheesh/latent-mas-safety-dataset-seq-gemma-2-2b-it
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Modelo de la cola congelada: https://huggingface.co/meta-llama/Llama-Guard-3-8B
- Codigo: https://github.com/Asatheesh6561/LatentMASHarmBench
- Coleccion LatentShield: https://huggingface.co/collections/asatheesh/latentshield-6a984a03d3203f3b3e7f3356
