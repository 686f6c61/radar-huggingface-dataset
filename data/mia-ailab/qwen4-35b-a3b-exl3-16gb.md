# Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB

## Resumen

Qwen4-35B-A3B-EXL3-16GB es una cuantización de 3 bits (2,67 bits por peso, bpw) del modelo Qwen4-35B-A3B, publicada por Mia-AiLab. El objetivo es claro: reducir un modelo MoE de gran tamano a unos 12,99 GiB de pesos residentes en GPU para que quepa con holgura en tarjetas de 16 GB de VRAM, dejando espacio para la cache KV. El formato empleado es EXL3, el esquema de cuantizacion de ExLlamaV3 desarrollado por turboderp, servido mediante el runtime TensorFold / ExLlamaV3.

El modelo base es un MoE (mezcla de expertos) con atencion multimodal, ya que la pipeline declarada es image-text-to-text. Segun los pesos reales en safetensors, el checkpoint cuantizado contiene 27.966.244.371 parametros, cifra que difiere del "35B" del nombre comercial (probablemente por el redondeo del nombre y por como ExLlamaV3 empaqueta los tensores). El modelo conserva la licencia Apache 2.0 del original.

Su relevancia practica esta en el equilibrio calidad/VRAM: con 2,67 bpw logra un KL de 0,03877 frente al BF16 y un 94,26 % de acuerdo Top-1 sobre 128.266 tokens de evaluacion, lo que lo situa como el punto dulce de la serie para GPUs de 16 GB. Para desarrolladores con hardware consumer, permite ejecutar un MoE multimodal de forma local con degradacion medida y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text); formato de cuantizacion EXL3 (ExLlamaV3) |
| Parametros totales | 27.966.244.371 (pesos safetensors del checkpoint cuantizado); nombre comercial: 35B-A3B |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,67 bpw (3 bits); la serie ofrece 2,0, 2,5, 3,0, 3,5 y 4,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, servido con ExLlamaV3 / TensorFold) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. La ficha no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se incluyen en la informacion disponible.

La innovacion tecnica de esta publicacion es la cuantizacion EXL3 a 2,67 bpw, que combina cuantizacion de pesos con un esquema de empaquetado propio de ExLlamaV3 y un runtime optimizado (TensorFold). El autor aporta una evaluacion de fidelidad frente al BF16 exacto en 11 dominios (herramientas, matematicas, chat, codigo, edicion de codigo, agentes), midiendo KL divergence y acuerdo Top-1 token a token, lo que permite cuantificar la perdida de calidad de forma granular en lugar de solo con benchmarks agregados.

## Capacidades

- Generacion de texto conversacional multi-turno (dominios chat, chat_multi, chat_short evaluados).
- Razonamiento matematico (dominio math con PPL 1,700 frente a 1,680 en BF16).
- Generacion y edicion de codigo (dominios code y code_edit).
- Tool calling y function calling, incluido paralelo (tools_parallel con 98,12 % de acuerdo Top-1) y multi-paso (tools_multistep).
- Razonamiento agentico multi-paso (dominio code_agentic).
- Deteccion de no-llamada de herramientas (tools_nocall), relevante para evitar invocaciones espurias.
- Entrada multimodal imagen-texto (pipeline image-text-to-text declarada).
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente conversacional local en GPU de 16 GB: el modelo cabe en 12,99 GiB dejando margen para cache KV, lo que permite desplegar un chatbot multi-turno en una RTX 4080/4090 o similar sin depender de la nube.
- Agente con tool calling en produccion: el 97,78 % de acuerdo Top-1 en el dominio tools y el 98,12 % en tools_parallel indican que la cuantizacion preserva bien la sintaxis de llamadas a funciones, adecuado para pipelines de automatizacion.
- Generacion de codigo en CI/CD: el dominio code mantiene 93,54 % de acuerdo Top-1, suficiente para autocompletado y generacion de parches donde se tolera una pequena degradacion a cambio de ejecucion local.
- Edicion de codigo asistida: code_edit alcanza 96,06 % de acuerdo, lo que lo hace util para refactorizaciones guiadas y aplicacion de diffs.
- Razonamiento matematico en entornos educativos o de analisis: el dominio math conserva PPL practicamente identica al BF16 (1,700 frente a 1,680), apto para resolucion de problemas paso a paso.
- Procesamiento de imagenes con texto (image-text-to-text): al ser multimodal, sirve para descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados en local.
- Despliegue en estaciones de trabajo con una sola GPU consumer: al no requerir multi-GPU, facilita prototipado e inferencia en equipos de desarrollo individuales.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente al BF16 del modelo base sobre 128.266 tokens de asistente retenidos:

| Dominio | Tokens | BF16 PPL | EXL3 PPL | KL vs BF16 | Top-1 |
|---|---:|---:|---:|---:|---:|
| tools_parallel | 8.614 | 1,339 | 1,334 | 0,01617 | 98,12 % |
| tools | 6.661 | 1,393 | 1,378 | 0,01643 | 97,78 % |
| math | 13.723 | 1,680 | 1,700 | 0,02922 | 95,12 % |
| chat | 20.332 | 2,880 | 2,861 | 0,03650 | 93,32 % |
| code | 11.770 | 2,449 | 2,472 | 0,03683 | 93,54 % |
| tools_multistep | 12.265 | 2,418 | 2,406 | 0,04205 | 93,99 % |
| chat_multi | 19.797 | 2,793 | 2,779 | 0,04392 | 93,16 % |
| code_edit | 11.082 | 1,857 | 1,845 | 0,04450 | 96,06 % |
| chat_short | 12.344 | 2,959 | 2,943 | 0,04623 | 92,60 % |
| tools_nocall | 8.390 | 2,793 | 2,784 | 0,04837 | 92,10 % |
| code_agentic | 3.288 | 2,413 | 2,288 | 0,08899 | 95,10 % |
| **Overall** | **128.266** | **2,300** | **2,291** | **0,03877** | **94,26 %** |

Comparativa dentro de la serie EXL3 del mismo modelo base:

| Variante | BPW | VRAM GPU | KL vs BF16 | Top-1 |
|---|---:|---:|---:|---:|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79 % |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66 % |
| **EXL3-16GB (esta)** | **2,67** | **12,99 GiB** | **0,03877** | **94,26 %** |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25 % |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97 % |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 12,99 GiB residentes en GPU; con cache KV y overhead del runtime, encaja en GPUs de 16 GB.
- GPUs recomendadas: RTX 4080/4090 (16-24 GB), RTX 5080/5090, A4000/A5000, L4, A10; en GPUs de 24 GB o mas se puede usar una variante de mayor bpw con mejor calidad.
- Cabe en GPU consumer: si, en cualquier tarjeta con 16 GB o mas de VRAM; no cabe en GPUs de 8-12 GB.
- Despliegue: exclusivamente mediante ExLlamaV3 / TensorFold (formato EXL3); no es compatible con llama.cpp, Ollama, vLLM ni TGI sin reconversion a otro formato.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-16GB | 27,97 B (checkpoint) | no disponible | KL 0,03877 / Top-1 94,26 % | Apache 2.0 | Hugging Face (EXL3) |
| Qwen4-35B-A3B-EXL3-3.0bpw | 27,97 B (checkpoint) | no disponible | KL 0,02743 / Top-1 95,25 % | Apache 2.0 | Hugging Face (EXL3) |
| Qwen4-35B-A3B-EXL3-24GB | 27,97 B (checkpoint) | no disponible | KL 0,01561 / Top-1 96,53 % | Apache 2.0 | Hugging Face (EXL3) |
| Qwen/Qwen4-35B-A3B (BF16) | 35 B (nominal) | no disponible | referencia | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, cuantizaciones GGUF de terceros o alternativas MoE comparables) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL global de 0,03877 y 5,74 % de desacuerdo Top-1 frente al BF16; el dominio code_agentic es el mas afectado (KL 0,08899).
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en dominios con mayor KL (chat_short, tools_nocall).
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento multilingue equivalente al BF16.
- Longitud de contexto no especificada; verificar en la model card del modelo base antes de usarlo con ventanas largas.
- Dependencia de un unico runtime (ExLlamaV3 / TensorFold); no hay soporte para llama.cpp, vLLM, TGI u Ollama, lo que limita el despliegue en infraestructura estandar de servidores.
- El nombre "35B-A3B" no coincide con los 27,97 B de parametros del checkpoint; conviene validar el conteo real de parametros activos antes de dimensionar hardware.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las condiciones del formato EXL3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante 2.5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante 3.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante 3.5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 24GB (4.0 bpw): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://huggingface.co/Mia-AiLab
