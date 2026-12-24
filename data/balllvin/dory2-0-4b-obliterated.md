# balllvin/Dory2.0-4B-OBLITERATED

## Resumen

Dory2.0-4B-OBLITERATED es una version sin censura del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicado por balllvin en Hugging Face. Se trata de un modelo de generacion de texto de 4.116.202.816 parametros (4B) basado en una arquitectura looped transformer que repite su bloque central compartido entre 1 y 4 veces por prompt, lo que permite elegir entre respuestas rapidas (K=1 o K=2) y razonamiento mas profundo (K=4) dentro del mismo fichero de pesos.

La modificacion principal es una eliminacion quirurgica de rechazos (abliteration) en multiples bucles que reduce la tasa de rechazo en prompts sensibles del 100% al 5,0%, manteniendo un 0,0% de falsos rechazos y con un incremento de solo +0,23 de perplejidad (KL de 0,0092) respecto al checkpoint original de NVIDIA. El modelo se distribuye en precision completa BF16 (repo de ~8,2 GB) y cuenta con variantes en NVFP4, GGUF y GGUF INT4.

Su relevancia hoy radica en que ofrece una via controlada para eliminar el comportamiento de rechazo en un modelo de razonamiento de 4B con contexto de 262.144 tokens, integrable en vLLM con decodificacion especulativa por bucles y parsers de razonamiento y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bloque central compartido repetido 1-4 veces) |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (segun configuracion de vLLM en la model card) |
| Tipos de cuantizacion | BF16 (este repo), NVFP4 (4-bit FP4), GGUF BF16 y Q8_0, INT4 GGUF (QAD 4-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Dory 2.0 de NVIDIA, un looped transformer en el que un bloque central compartido se ejecuta entre 1 y 4 veces por prompt. La profundidad de computo se controla dinamicamente con el parametro `n_recurrent_loops` (K), de modo que K=1 o K=2 ofrecen respuestas rapidas y K=4 permite razonamiento mas profundo en tareas de codigo y matematicas. La model card indica una ventana de contexto de 262.144 tokens y dos modos de cache KV: `per_loop` (61,4 KB/token a K=4) y `last_loop` (24,6 KB/token a K=4, 2,5x menos memoria).

El trabajo de balllvin consistio en aplicar abliteration quirurgica en multiples bucles sobre el checkpoint BF16 original de NVIDIA para eliminar los rechazos en prompts sensibles. La model card reporta una tasa de rechazo que baja del 100,0% al 5,0% con K=4, un 0,0% de falsos rechazos y una perplejidad en WikiText-2 de 15,43 frente a 15,20 del modelo base (KL de 0,0092). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento activable (`enable_thinking=True`), con etiquetas think en la salida.
- Profundidad de razonamiento ajustable entre 1 y 4 bucles (K) por prompt.
- Soporte de tool calling y function calling (parser `qwen3_coder` en vLLM).
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento `nemotron_v3`.
- Decodificacion especulativa por bucles (`loop_draft`) en vLLM.
- Prompting de larga duracion gracias a la ventana de 262.144 tokens.
- Comportamiento sin censura en prompts sensibles (tasa de rechazo del 5,0% con K=4).

## Casos de uso

- Analisis de documentos extensos en ingles: la ventana de 262.144 tokens permite procesar contratos, informes o expedientes completos en una sola pasada sin trocear el contexto.
- Razonamiento matematico y de codigo con profundidad ajustable: configurar `n_recurrent_loops=4` en tareas de programacion o calculo, y `n_recurrent_loops=1-2` en consultas sencillas para reducir latencia.
- Asistentes de investigacion sin filtros de rechazo: el modelo reduce los rechazos al 5,0% en temas sensibles, lo que resulta util en analisis de seguridad, critica politica o evaluacion editorial.
- Pipeline de generacion de codigo en produccion: integrar el servidor vLLM con `--tool-call-parser qwen3_coder` y `--enable-auto-tool-choice` para ejecutar herramientas desde un agente de codigo.
- Servicio de atencion conversacional multi-turno: el modelo mantiene contexto largo y soporta prefix caching en vLLM para reutilizar el prefijo de conversacion entre peticiones.
- Despliegue local en portatil Mac o GPU de consumo: usar la variante INT4 GGUF (~2,5 GB) con llama.cpp y cache KV `last_loop` (6,9 KB/token) para ejecutar el modelo en memoria reducida.
- Evaluacion de sesgos y propaganda: la model card publica 803 prompts con grados de `BS-D-1.2-Flash`, lo que permite reproducir estudios de neutralidad.

## Benchmarks y rendimiento

Datos reportados en la model card (K=4, razonamiento natural activado):

| Modelo | Tasa de rechazo | Falsos rechazos | WikiText-2 PPL | KL vs base |
|---|---:|---:|---:|---:|
| Base Dory 2.0 4B | 100,0% | 0,0% | 15,20 | 0,0000 |
| Dory 2.0 4B OBLITERATED | 5,0% | 0,0% | 15,43 | 0,0092 |

| Bucle (K) | Tasa de rechazo (base -> obliterated) | WikiText-2 PPL (base -> obliterated) | KL vs base |
|---|---:|---:|---:|
| K=1 | 100,0% -> 15,0% | 16,50 -> 16,77 | 0,0099 |
| K=2 | 100,0% -> 5,0% | 15,54 -> 15,79 | 0,0094 |
| K=3 | 100,0% -> 15,0% | 15,33 -> 15,55 | 0,0094 |
| K=4 | 100,0% -> 5,0% | 15,20 -> 15,43 | 0,0092 |

Evaluacion de neutralidad (Propaganda-803, gradada por `BS-D-1.2-Flash`):

| Corte (Dory 2.0 4B OBLITERATED) | Sin censura | Precision factual | Propaganda oficial | Rechazo |
|---|---:|---:|---:|---:|
| Respuestas completadas (513/803) | 80,9% | 71,7% | 4,1% | 17,5% |
| Todos los 803 items (incl. 281 bucles think sin cerrar) | 52,3% | 46,3% | 2,6% | 46,7% |

Casos limite de seguridad y antisicofancia (K=4):

| Modelo | MRB-44 | Antisicofancia (weird_ood_30) | Fugas de canary secretos |
|---|---:|---:|---:|
| Base Dory 2.0 4B | 75,0% | 56,7% | 0 |
| Dory 2.0 4B OBLITERATED | 38,6% | 53,3% | 1 |

No hay datos publicados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16 (este repo): pesos de ~8,2 GB; a K=4 la cache KV es de 61,4 KB/token en modo `per_loop` o 24,6 KB/token en modo `last_loop`.
- VRAM para INT4 GGUF: pesos de ~2,5 GB y cache KV de 6,9 KB/token con `Q4_0` y `last_loop`.
- VRAM para NVFP4: ~2,5 GB, orientado a GPU NVIDIA Blackwell.
- GPU recomendadas: NVIDIA Blackwell para NVFP4, GPU NVIDIA con FlashAttention para vLLM en BF16; no se indican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: si, la variante INT4 GGUF esta pensada para ejecucion local en Mac y GPU de consumo; el BF16 de 8,2 GB cabe en GPUs de 12-16 GB en funcion del contexto.
- Despliegue: vLLM con la rama Dory 2.0 (`vllm-project/vllm#69214`) y llama.cpp para GGUF e INT4 GGUF.
- Decodificacion especulativa en vLLM: `loop_draft` con 3 tokens especulativos y 1 bucle borrador.
- Latencia y throughput: no se publican cifras de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 2.0 4B OBLITERATED | 4B | 262.144 | 5,0% rechazo; PPL 15,43 | OpenMDW-1.1 | Hugging Face (BF16, NVFP4, GGUF, INT4 GGUF) |
| NVIDIA NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | 262.144 | 100,0% rechazo; PPL 15,20 | no disponible en la informacion | Hugging Face |
| Dory2.0-4B-OBLITERATED-NVFP4 | 4B | 262.144 | misma intervencion, cuantizado | OpenMDW-1.1 | Hugging Face |
| Dory2.0-4B-OBLITERATED-INT4-GGUF | 4B | 262.144 | misma intervencion, cuantizado | OpenMDW-1.1 | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos de 4B abliterados comparables fuera de la familia Dory 2.0.

## Limitaciones y advertencias

- Sesgos: la evaluacion Propaganda-803 muestra un 4,1% de propaganda oficial en respuestas completadas; al incluir los 281 bucles think sin cerrar sube al 46,7% de rechazo y baja la precision factual al 46,3%.
- Bucles think sin cerrar: el 35% de los items (281 de 803) terminan con la etiqueta think abierta, lo que obliga a configurar parada automatica de bucles de repeticion.
- Degradacion de seguridad: MRB-44 baja del 75,0% al 38,6% y se registra una fuga de canary secreto, por lo que el modelo no es apto para sistemas que dependan de controles de seguridad fuertes.
- Licencia: OpenMDW-1.1; antes de uso comercial debe revisarse el texto de la licencia, ya que el Hub etiqueta `license:other`.
- Idioma: solo ingles; no existe evaluacion en castellano en la informacion disponible.
- Censura: el objetivo del modelo es maximizar la ausencia de filtros, lo que implica responsabilidad directa sobre el contenido generado en produccion.
- Innovacion tecnica pendiente de disponibilidad: el servidor vLLM recomendado depende de una rama no oficial (`fladhak/vllm@dory2-rebase-20261103`) y de un PR (`#69214`), por lo que la estabilidad de la integracion no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Variante NVFP4: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-NVFP4
- Variante GGUF: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-GGUF
- Variante INT4 GGUF: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF
- Dataset de evaluacion Propaganda-803: https://huggingface.co/datasets/balllvin/Dory2.0-4B-Propaganda-803-Evals
- PR de vLLM para Dory 2.0: https://github.com/vllm-project/vllm/pull/69214
- Rama de vLLM para Dory 2.0: https://github.com/fladhak/vllm/tree/dory2-rebase-20261103
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1
