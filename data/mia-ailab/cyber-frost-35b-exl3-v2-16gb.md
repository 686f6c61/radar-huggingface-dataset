# Mia-AiLab/Cyber-Frost-35B-EXL3-v2-16GB

## Resumen

Cyber-Frost-35B-EXL3-v2-16GB es una cuantizacion EXL3 v2 del modelo base Blackfrost-AI/Cyber-Frost-35B, publicada por Mia-AiLab. El modelo base esta etiquetado como `qwen4_moe`, es decir, una arquitectura Mixture of Experts derivada de la familia Qwen4, especializada en ciberseguridad. Esta version concreta es un checkpoint cuantizado a 2.5 bits por peso (bpw) disenado para caber en GPUs de 16 GB de VRAM, manteniendo la torre de vision en BF16 y una cabeza de borrador MTP cuantizada para decodificacion especulativa.

La relevancia de esta release radica en su equilibrio entre calidad y huella de memoria: segun la model card, alcanza una divergencia KL global de 0.0320 frente al BF16 de referencia (un 7,1 % mejor que su anterior build de 2.5 bpw) y un 94,14 % de acuerdo Top-1, con un checkpoint total de 23,57 GiB. El pipeline EXL3 v2 tambien reduce la tabla Engram cuantizada a 9,84 GiB (frente a 40,96 GiB en BF16), lo que permite ejecutar el modelo con 16 GB de RAM de sistema ademas de la VRAM.

El modelo esta pensado para inferencia de alta velocidad con ExLlamaV3 (v1.7.1 o superior) y TabbyAPI. En una RTX PRO 6000 alcanza 240 tok/s en decodificacion de un usuario y 1.032,8 tok/s agregados con 8 usuarios, con 21.495 tok/s de prefill en prompts de 8K. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con torre de vision BF16 y cabeza MTP |
| Parametros totales | 7.319.734.768 (dato de safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v2 a 2.5 bpw (pesos de texto); torre de vision en BF16; cabeza MTP cuantizada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 (tag `qwen4_moe`) afinado para ciberseguridad por Blackfrost-AI. Esta release no reentrena el modelo: aplica el pipeline de cuantizacion EXL3 v2 de MiaAI Lab sobre los pesos del base, manteniendo la torre de vision en BF16 (0,83 GiB) y anadiendo una cabeza de borrador MTP cuantizada (0,42 GiB) que habilita decodificacion especulativa en ExLlamaV3. La tabla Engram cuantizada ocupa 9,84 GiB y se mapea en RAM del host de forma automatica por el motor de inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO. La model card solo documenta el proceso de cuantizacion y la evaluacion de fidelidad frente al BF16.

## Capacidades

- Generacion de texto y conversacion general multi-turno.
- Razonamiento matematico (dominio evaluado con 22.844 tokens en el conjunto de validacion).
- Generacion de codigo (14.798 tokens evaluados, con 92,57 % de acuerdo Top-1 frente a BF16).
- Tool calling / function calling en modo single (98,06 % de acuerdo Top-1, el dominio con menor divergencia).
- Capacidades multimodales: incluye torre de vision BF16, por lo que el modelo base soporta entrada de imagenes.
- Especializacion en ciberseguridad: el modelo base esta afinado para tareas del dominio (analisis, asistencia tecnica de seguridad), aunque es el dominio con mayor divergencia de cuantizacion (KL 0.0818).
- Decodificacion especulativa mediante cabeza MTP incluida.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia en analisis de seguridad: el modelo base esta afinado para ciberseguridad, por lo que puede ayudar a interpretar alertas, explicar tecnicas de ataque y redactar informes tecnicos. Su tamano de 16 GB permite desplegarlo en estaciones de trabajo sin GPU de datacenter.
- Generacion de codigo en pipelines de desarrollo: con 92,57 % de acuerdo Top-1 en codigo frente a BF16 y soporte de tool calling, puede integrarse en asistentes de IDE o revision de parches.
- Automatizacion de soporte tecnico multi-turno: la ventana de contexto no esta documentada, pero el modelo mantiene buena fidelidad en chat general (KL 0.0386, Top-1 92,61 %), adecuado para conversaciones de atencion al cliente.
- Procesamiento de documentos con imagenes: la torre de vision BF16 incluida permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de triaje.
- Despliegue en laboratorio o entorno de investigacion con una sola GPU de 16 GB: util para experimentar con modelos MoE especializados sin infraestructura dedicada, gracias a los 12,03 GiB de pesos en GPU y los 9,84 GiB de tabla Engram en RAM.
- Servicio de inferencia de alta concurrencia con TabbyAPI: los 1.032,8 tok/s agregados con 8 usuarios en una RTX PRO 6000 permiten servir a varios clientes simultaneos en una unica GPU.
- Evaluacion comparativa de cuantizaciones: util como referencia para estudiar el impacto de EXL3 v2 a 2.5 bpw frente a BF16 en dominios especializados.

## Benchmarks y rendimiento

Fidelidad frente al BF16 de referencia (evaluacion teacher-forced sobre 59.937 tokens):

| Dominio | Tokens | PPL BF16 | PPL EXL3 v2 | Delta PPL | KL vs BF16 | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Tools (single) | 3.918 | 1,338 | 1,315 | -1,68 % | 0,0191 | 98,06 % |
| Mathematics | 22.844 | 1,567 | 1,569 | +0,12 % | 0,0200 | 96,03 % |
| Code generation | 14.798 | 2,300 | 2,317 | +0,74 % | 0,0353 | 92,57 % |
| General chat | 14.812 | 2,787 | 2,798 | +0,39 % | 0,0386 | 92,61 % |
| Cybersecurity | 3.565 | 5,449 | 5,591 | +2,62 % | 0,0818 | 90,60 % |
| **Global** | **59.937** | **2,117** | **2,125** | **+0,37 %** | **0,0320** | **94,14 %** |

Rendimiento en 1x RTX PRO 6000 (ExLlamaV3 v1.7.1, carga en 36,5 s):

| Carga | Throughput |
|---|---:|
| Decodificacion 1 usuario | 240,0 tok/s |
| Decodificacion 4 usuarios (agregado) | 631,2 tok/s (157,8 tok/s/usuario) |
| Decodificacion 8 usuarios (agregado) | 1.032,8 tok/s (129,1 tok/s/usuario) |
| Prefill prompt 2K | 18.435 tok/s |
| Prefill prompt 8K | 21.495 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 12,03 GiB de pesos de texto en GPU mas cache KV; encaja en GPUs de 16 GB.
- RAM del sistema: 16 GB o mas recomendados; la tabla Engram de 9,84 GiB se mapea en memoria del host.
- GPU recomendadas: RTX PRO 6000 (medida de referencia), RTX 4080/4090, RTX 5080/5090, A100 y H100 (con holgura sobrada).
- Cabe en GPU de consumo: si, en cualquier GPU con 16 GB o mas de VRAM (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, RTX 5080, RTX 5090).
- Motor de inferencia: ExLlamaV3 v1.7.1 o superior, o TabbyAPI construido sobre esa version. No es compatible con llama.cpp, Ollama ni vLLM en el formato EXL3.
- Latencia y throughput: 240 tok/s en decodificacion de un usuario y 21.495 tok/s de prefill en 8K sobre RTX PRO 6000; no se han publicado mediciones en GPUs de consumo.

## Comparativa con modelos similares

Comparativa dentro de la propia serie EXL3 v2 de Mia-AiLab:

| Modelo | Tasa | Pesos GPU | Disco total | KL global | Top-1 | Decodificacion 1u / 8u |
|---|---:|---:|---:|---:|---:|---:|
| Cyber-Frost-35B-EXL3-v2-12GB | 2,0 bpw | 10,15 GiB | 21,70 GiB | 0,0556 | 92,28 % | 240 / 1.070 tok/s |
| Cyber-Frost-35B-EXL3-v2-16GB (este) | 2,5 bpw | 12,03 GiB | 23,57 GiB | 0,0320 | 94,14 % | 240 / 1.033 tok/s |
| Cyber-Frost-35B-EXL3-v2-24GB | 4,0 bpw | 17,65 GiB | 29,20 GiB | 0,0118 | 96,55 % | 236 / 919 tok/s |

Frente al modelo base Blackfrost-AI/Cyber-Frost-35B en BF16, esta version ofrece un 0,37 % de incremento de perplejidad y 94,14 % de acuerdo Top-1 a cambio de una reduccion de huella de aproximadamente 31 GiB. No se dispone de comparacion con otros modelos de la misma categoria fuera de la serie.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce divergencia frente a BF16, especialmente en el dominio de ciberseguridad (KL 0,0818, Top-1 90,60 %, +2,62 % de perplejidad): no es recomendable para tareas de seguridad que exijan maxima fidelidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion puede agravarlo en dominios especializados.
- No se documenta la longitud de contexto soportada ni los idiomas cubiertos; verificar antes de usarlo en produccion multilingue o con contextos largos.
- Requiere ExLlamaV3 v1.7.1 o superior; no funciona con otros motores de inferencia, lo que limita las opciones de despliegue.
- Necesita 16 GB de RAM de sistema ademas de la VRAM para la tabla Engram; en equipos con poca RAM el rendimiento puede degradarse.
- El modelo base esta especializado en ciberseguridad; su comportamiento en tareas generales puede ser inferior al de modelos de proposito general del mismo tamano.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Blackfrost-AI/Cyber-Frost-35B por si anaden restricciones adicionales.
- No hay resultados de benchmarks estandar publicados, solo metricas de fidelidad frente a BF16; la evaluacion real en tareas downstream queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-16GB
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante 12GB: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-12GB
- Variante 24GB: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-24GB
- Organizacion Mia-AiLab: https://huggingface.co/Mia-AiLab
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil de turboderp: https://github.com/turboderp
