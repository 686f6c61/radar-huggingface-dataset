# Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB

## Resumen

Qwen4-35B-A3B-EXL3-v2-24GB es una cuantizacion EXL3 v2 del modelo base Qwen/Qwen4-35B-A3B, publicada por Mia-AiLab. Se trata de un build de 4.0 bits por peso (bpw) disenado especificamente para caber en GPUs de 24 GB de VRAM, manteniendo una fidelidad cercana al BF16 original. El modelo base es un MoE (mixture of experts) de la familia Qwen4 con 35B parametros nominales y 3B activos por token, orientado a generacion de texto, razonamiento, codigo y uso agentico con tool calling.

La relevancia de esta publicacion radica en su empaquetado: reduce el checkpoint a 29.18 GiB en disco (17.65 GiB de pesos de texto en GPU mas 9.84 GiB de tabla Engram cuantizada en RAM host), lo que permite ejecutar un modelo de 35B en una unica GPU de consumo profesional como la RTX PRO 6000 o, potencialmente, una RTX 4090. Incorpora ademas la torre de vision en BF16 (0.83 GiB) y la cabeza MTP (multi-token prediction) para decodificacion especulativa, con una tasa de aceptacion del 61% y un throughput de 356.3 tok/s en decodificacion de un solo usuario.

El modelo se distribuye bajo licencia Apache 2.0 y requiere ExLlamaV3 v1.7.1 o superior (o TabbyAPI construido sobre esa version). La cuantizacion reporta una divergencia KL de 0.0148 y un 96.40% de acuerdo Top-1 frente al BF16 de referencia sobre 128.266 tokens evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con vision tower y MTP head |
| Parametros totales | 10.339.633.648 (segun safetensors del repo cuantizado; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 v2 a 4.0 bpw (existen builds de 2.0 bpw y 2.5 bpw en la misma serie) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 v2), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token. Esta cuantizacion EXL3 v2 preserva la estructura completa del modelo, incluyendo la torre de vision en BF16 (0.83 GiB) y una cabeza MTP (multi-token prediction) cuantizada de 0.42 GiB que habilita decodificacion especulativa. La tabla Engram, un componente propio de la arquitectura Qwen4, se cuantiza a 9.84 GiB frente a los 40.96 GiB en BF16, una reduccion de 4.2x.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion EXL3 v2 de MiaAI Lab, que combina cuantizacion de pesos con evaluacion teacher-forced de divergencia KL sobre vocabulario completo, y la integracion de decodificacion especulativa via MTP con una tasa de aceptacion del 61%.

## Capacidades

- Generacion de texto general y conversacional multi-turno.
- Razonamiento y matematicas (evaluado en el dominio Mathematics con KL 0.0133 y Top-1 96.56%).
- Generacion y edicion de codigo (Code Generation KL 0.0177, Code Editing KL 0.0180).
- Tool calling en modalidades single, paralela, multi-step y no-call.
- Razonamiento agentico multi-paso y agentic coding.
- Capacidades multimodales mediante torre de vision en BF16 incluida en el paquete.
- Decodificacion especulativa con cabeza MTP (356.3 tok/s, 61% de aceptacion).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multi-turno en produccion: el modelo mantiene coherencia en conversaciones largas (KL 0.0127 en Multi-Turn Chat) y soporta decodificacion agregada de 8 usuarios a 960.6 tok/s, adecuado para servicios con concurrencia moderada en una sola GPU de 24 GB.
- Agente de codigo en pipelines CI/CD: con soporte de tool calling multi-step y agentic coding, puede integrarse en flujos de revision, edicion y generacion de parches, con 95.09% de Top-1 en generacion de codigo frente a BF16.
- Automatizacion de atencion al cliente: el bajo delta de perplejidad en General Chat (+0.07%) y Short Chat (+0.18%) permite desplegar respuestas de calidad casi identica al modelo completo en una GPU de consumo profesional.
- Procesamiento de documentos con vision: la torre de vision en BF16 incluida permite tareas de comprension de imagenes y documentos escaneados sin cargar un modelo multimodal separado.
- Servidor de inferencia self-hosted con TabbyAPI: el checkpoint esta empaquetado para ExLlamaV3 v1.7.1+ y TabbyAPI, lo que facilita el despliegue como API compatible con OpenAI en infraestructura propia.
- Evaluacion y prototipado de agentes: la cabeza MTP y la decodificacion especulativa reducen la latencia en bucles agenticos donde se generan muchas llamadas cortas a herramientas.
- Fine-tuning o destilacion sobre el modelo cuantizado: al estar bajo Apache 2.0, puede usarse como base para experimentos que requieran un modelo de 35B ejecutable en hardware asequible.

## Benchmarks y rendimiento

Resultados de fidelidad frente a BF16 (evaluacion teacher-forced, 128.266 tokens):

| Dominio | Tokens | PPL BF16 | PPL EXL3 v2 | Delta PPL | KL vs BF16 | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Tools (Parallel) | 8.614 | 1.340 | 1.343 | +0.20% | 0.0082 | 98.93% |
| Tools (Single) | 6.661 | 1.391 | 1.399 | +0.55% | 0.0090 | 98.48% |
| General Chat | 20.332 | 2.880 | 2.881 | +0.07% | 0.0101 | 96.42% |
| Multi-Turn Chat | 19.797 | 2.793 | 2.804 | +0.41% | 0.0127 | 96.19% |
| Short Chat | 12.344 | 2.958 | 2.963 | +0.18% | 0.0128 | 95.80% |
| Mathematics | 13.723 | 1.684 | 1.693 | +0.51% | 0.0133 | 96.56% |
| Code Generation | 11.770 | 2.432 | 2.465 | +1.38% | 0.0177 | 95.09% |
| Code Editing | 11.082 | 1.841 | 1.850 | +0.47% | 0.0180 | 97.10% |
| Tools (Multi-Step) | 12.265 | 2.417 | 2.423 | +0.24% | 0.0185 | 95.89% |
| Tools (No-Call) | 8.390 | 2.792 | 2.798 | +0.21% | 0.0194 | 95.07% |
| Agentic Coding | 3.288 | 2.413 | 2.338 | -3.10% | 0.0517 | 96.05% |
| **Overall** | **128.266** | **2.297** | **2.304** | **+0.31%** | **0.0148** | **96.40%** |

Throughput medido en 1x RTX PRO 6000 (ExLlamaV3 v1.7.1, tiempo de carga 37.2 s):

| Carga de trabajo | Throughput |
|---|---:|
| Decodificacion 1 usuario (plain) | 236.2 tok/s |
| Decodificacion 1 usuario (MTP especulativa) | 356.3 tok/s (61% aceptacion) |
| Decodificacion agregada 4 usuarios | 621.6 tok/s (155.4 tok/s/usuario) |
| Decodificacion agregada 8 usuarios | 960.6 tok/s (120.1 tok/s/usuario) |
| Prefill prompt 2K | 18.857 tok/s |
| Prefill prompt 8K | 21.606 tok/s |

## Requisitos de hardware

- VRAM: 17.65 GiB de pesos de texto en GPU mas KV cache; encaja en GPUs de 24 GB.
- RAM del sistema: 16 GB o mas recomendados; la tabla Engram cuantizada de 9.84 GiB se mapea en memoria automaticamente por ExLlamaV3.
- GPU recomendadas: RTX PRO 6000 (medida de referencia), RTX 4090 y cualquier GPU con 24 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 24 GB de VRAM.
- Despliegue: ExLlamaV3 v1.7.1+ o TabbyAPI construido sobre ExLlamaV3 v1.7.1+. No se mencionan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 236.2 tok/s en decodificacion de un usuario (356.3 tok/s con MTP), 960.6 tok/s agregados con 8 usuarios, prefill de 18.857 a 21.606 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v2-24GB (este) | 35B totales / 3B activos | no disponible | EXL3 v2, 4.0 bpw | Apache 2.0 | 17.65 GiB GPU, KL 0.0148, 96.40% Top-1 |
| Qwen4-35B-A3B-EXL3-v2-16GB | 35B totales / 3B activos | no disponible | EXL3 v2, 2.5 bpw | Apache 2.0 | 12.03 GiB GPU, KL 0.0417, 93.85% Top-1 |
| Qwen4-35B-A3B-EXL3-v2-12GB | 35B totales / 3B activos | no disponible | EXL3 v2, 2.0 bpw | Apache 2.0 | 10.15 GiB GPU, KL 0.0716, 91.75% Top-1 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Referencia de fidelidad, sin cuantizar |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL 0.0148 y delta de perplejidad +0.31% frente a BF16; el dominio Agentic Coding es el mas afectado (KL 0.0517) y Code Generation el de mayor delta de perplejidad (+1.38%).
- Requiere ExLlamaV3 v1.7.1 o superior; no es compatible con otros motores de inferencia como vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- La tabla Engram cuantizada en RAM host puede introducir latencia adicional si el sistema no dispone de suficiente memoria o el mapeo en memoria no es eficiente.
- Sesgos conocidos del modelo base: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; debe evaluarse en el dominio de despliegue.
- Idiomas soportados: no disponible; verificar cobertura multilingue antes de usar en produccion fuera del ingles.
- Longitud de contexto: no disponible; planificar el uso de KV cache en funcion del contexto real necesario.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que deben verificarse en su model card original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 16 GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-16GB
- Build de 12 GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-12GB
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil de MiaAI Lab: https://huggingface.co/Mia-AiLab
- Perfil de turboderp: https://github.com/turboderp
