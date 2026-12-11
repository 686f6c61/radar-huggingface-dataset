# Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-12GB

## Resumen

Qwen4-35B-A3B-EXL3-v2-12GB es una cuantizacion EXL3 v2 de 2.0 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE). La publica Mia-AiLab como parte de una serie de builds cuantizados (12GB, 16GB y 24GB) destinados al motor ExLlamaV3 y a TabbyAPI. El objetivo es claro: hacer caber un MoE de gran tamano en una GPU de 12 GB de VRAM sin sacrificar de forma sustancial la fidelidad respecto al modelo en BF16.

La relevancia de esta build radica en su empaquetado. Los pesos de texto ocupan 10,15 GiB en GPU, mientras que la tabla Engram (la parte del MoE que no cabe en VRAM) se cuantiza a 9,84 GiB y se mapea en RAM del sistema, frente a los 40,96 GiB que ocuparia en BF16. El checkpoint completo suma 21,68 GiB en disco e incluye la torre de vision en BF16 (0,83 GiB) y la cabeza MTP de decodificacion especulativa cuantizada (0,42 GiB).

El autor reporta una divergencia KL global de 0,0716 y un 91,75% de acuerdo Top-1 frente al BF16 sobre 128.266 tokens de asistente en 215 conversaciones reservadas, con un delta de perplejidad de -0,15%. El rendimiento medido en una RTX PRO 6000 alcanza 242,1 tok/s en decodificacion de un usuario y 1.007,7 tok/s agregados con ocho usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con torre de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 6.313.101.808 segun safetensors del repo cuantizado (el nombre comercial indica 35B-A3B en el modelo base; no disponible el desglose exacto de parametros activos) |
| Parametros activos | No disponible (el nombre del modelo base sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 v2 a 2.0 bpw (pesos de texto); vision tower en BF16; MTP draft head cuantizada |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria `exllamav3` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts, tal y como indica el tag `qwen4_moe` y el sufijo A3B del nombre. Esta build concreta no reentrena el modelo: aplica la pipeline de cuantizacion EXL3 v2 de MiaAI Lab sobre los pesos en BF16. La innovacion tecnica principal es la cuantizacion de la tabla Engram del MoE a 2.0 bpw, que reduce su huella de 40,96 GiB en BF16 a 9,84 GiB y permite mapearla en RAM del host mientras los pesos de atencion y el resto de capas residen en GPU.

El checkpoint incluye ademas una torre de vision en BF16 (0,83 GiB) y una cabeza MTP (multi-token prediction) cuantizada de 0,42 GiB que habilita decodificacion especulativa en ExLlamaV3. La evaluacion de fidelidad se hizo con divergencia KL teacher-forced sobre vocabulario completo contra el modelo BF16, en 215 conversaciones reservadas y 128.266 tokens de asistente, desglosada por dominio (herramientas, codigo, matematicas, chat general, chat multi-turno y agentic coding). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con contexto largo (longitud exacta no disponible).
- Razonamiento y matematicas: el autor evalua dominios de Mathematics y Code Generation con perplejidad baja frente a BF16.
- Generacion y edicion de codigo, incluido agentic coding (el dominio con mayor mejora de perplejidad, -9,84%).
- Tool calling / function calling en modo single, parallel, multi-step y no-call.
- Capacidades de vision gracias a la torre de vision BF16 incluida en el checkpoint.
- Decodificacion especulativa mediante la cabeza MTP cuantizada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre GPU de 12 GB: el modelo cabe en tarjetas consumer de gama media-alta y permite autocompletado y edicion de codigo sin depender de la nube, con 242 tok/s de decodificacion en un solo usuario.
- Agente con tool calling en produccion: los dominios de herramientas muestran KL de 0,0193 (parallel) y 0,0258 (single), lo que lo hace adecuado para pipelines de function calling donde la fidelidad al BF16 importa.
- Atencion al cliente automatizada: soporta conversaciones multi-turno con contexto largo y la tabla Engram en RAM libera VRAM para cache KV, permitiendo sesiones concurrentes.
- Procesamiento de documentos con vision: la torre de vision incluida permite extraer informacion de imagenes y capturas en el mismo checkpoint, sin cargar un modelo aparte.
- Servidor de inferencia multi-usuario con TabbyAPI: 631 tok/s con 4 usuarios y 1.007 tok/s con 8 usuarios en una RTX PRO 6000, con prefill de 21.873 tok/s a 8K.
- Despliegue en estaciones de trabajo con 16 GB de RAM: el mapeo automatico de la tabla Engram en host-RAM permite ejecutar el modelo en equipos sin GPU de datacenter.
- Evaluacion e investigacion de cuantizacion: la serie 12GB/16GB/24GB permite estudiar el compromiso calidad-VRAM con metricas KL y Top-1 publicadas por dominio.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (evaluacion del autor, 128.266 tokens de asistente):

| Dominio | KL vs BF16 | Top-1 | Delta PPL |
|---|---:|---:|---:|
| Tools (Parallel) | 0,0193 | 97,83% | -0,26% |
| Tools (Single) | 0,0258 | 97,07% | -0,45% |
| Code Generation | 0,0514 | 91,83% | +1,53% |
| Mathematics | 0,0520 | 93,38% | +0,84% |
| Code Editing | 0,0662 | 94,60% | -1,46% |
| Tools (Multi-Step) | 0,0746 | 91,11% | -0,47% |
| General Chat | 0,0799 | 89,89% | -0,24% |
| Tools (No-Call) | 0,0886 | 88,78% | +1,91% |
| Multi-Turn Chat | 0,0930 | 89,64% | +0,08% |
| Agentic Coding | 0,1061 | 93,22% | -9,84% |
| Short Chat | 0,1070 | 88,84% | +0,01% |
| Overall | 0,0716 | 91,75% | -0,15% |

Rendimiento en 1x RTX PRO 6000 con ExLlamaV3 v1.7.1 (tiempo de carga 37,4 s):

| Carga | Rendimiento |
|---|---:|
| Decodificacion 1 usuario | 242,1 tok/s |
| Decodificacion agregada 4 usuarios | 631,1 tok/s |
| Decodificacion agregada 8 usuarios | 1.007,7 tok/s |
| Prefill 2K | 19.241 tok/s |
| Prefill 8K | 21.873 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 10,15 GiB de pesos de texto en GPU; encaja en GPUs de 12 GB con espacio para cache KV.
- RAM del sistema: 16 GB o mas recomendados; la tabla Engram de 9,84 GiB se mapea automaticamente en host-RAM.
- GPU recomendadas: RTX PRO 6000 (medida por el autor), GPUs consumer de 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090) y GPUs de datacenter (A100, H100) para mayor concurrencia.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas.
- Despliegue: ExLlamaV3 v1.7.1 o superior y TabbyAPI construido sobre ExLlamaV3 v1.7.1+. No compatible con vLLM, llama.cpp ni Ollama segun la informacion disponible.
- Latencia y throughput: 242,1 tok/s (1 usuario), 631,1 tok/s (4 usuarios), 1.007,7 tok/s (8 usuarios) en RTX PRO 6000; prefill de 19.241 tok/s a 2K y 21.873 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | bpw | Pesos GPU | Disco total | KL global | Top-1 | Decodificacion 1u/8u |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-EXL3-v2-12GB (este) | 2,0 | 10,15 GiB | 21,68 GiB | 0,0716 | 91,75% | 242 / 1.008 tok/s |
| Qwen4-35B-A3B-EXL3-v2-16GB | 2,5 | 12,03 GiB | 23,55 GiB | 0,0417 | 93,85% | 234 / 993 tok/s |
| Qwen4-35B-A3B-EXL3-v2-24GB | 4,0 | 17,65 GiB | 29,18 GiB | 0,0148 | 96,40% | 236 / 961 tok/s |

Las tres builds comparten modelo base y licencia Apache-2.0; la diferencia esta en el compromiso calidad-VRAM. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,0 bpw: la divergencia KL de 0,0716 y el 91,75% de Top-1 implican degradacion perceptible frente a BF16, especialmente en dominios como Short Chat (KL 0,1070) y Agentic Coding (KL 0,1061).
- El delta de perplejidad en Tools (No-Call) es +1,91%, el peor del desglose, por lo que el modelo puede fallar mas al decidir no invocar herramientas.
- Requiere ExLlamaV3 v1.7.1+ o TabbyAPI sobre esa version; no es portable a otros motores de inferencia sin reconversion.
- Necesita al menos 16 GB de RAM del sistema ademas de la VRAM, ya que la tabla Engram se mapea en host-RAM.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se recomienda evaluacion propia antes de produccion.
- Idiomas soportados: no disponible, lo que impide confirmar cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-12GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-16GB
- Build 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB
- Perfil del autor: https://huggingface.co/Mia-AiLab
- Motor ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil de turboderp: https://github.com/turboderp
