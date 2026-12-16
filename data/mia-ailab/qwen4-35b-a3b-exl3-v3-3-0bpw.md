# Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.0bpw

## Resumen

Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por Mia-AiLab. Se trata de una build de 3,0 bits por peso (bpw) disenada para reducir el consumo de VRAM manteniendo la fidelidad respecto al modelo original en BF16. El modelo base es un MoE multimodal con capacidad de procesamiento image-text-to-text, y esta cuantizacion conserva las capacidades de vision, decodificacion especulativa MTP y una tabla Engram cuantizada en RAM de host.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B parametros totales con un peso de texto en GPU de solo 13,90 GiB, lo que lo hace viable en GPUs de consumo de 16-24 GB. Segun la evaluacion del autor sobre 123 conversaciones held-out de 4K tokens, la cuantizacion alcanza un KL de 0,02274 nats frente a BF16 (un 17,1% mejor que la version EXL3 v2 previa) y un 95,48% de acuerdo Top-1, con un PPL de 1,9890 frente a 1,9880 del BF16.

El repositorio ocupa 27,3 GB en total (incluyendo Engram, MTP y vision) y esta publicado bajo licencia Apache 2.0, con soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 35B (segun nombre del modelo); metadatos Hub: 8.326.367.728 parametros de pesos completos |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion cubre hasta 4.096 tokens con QSA disperso mas alla de 2.051 |
| Tipos de cuantizacion | EXL3 3,0 bpw (3.08 bpw promedio); serie completa: 4,0 / 3,5 / 3,0 / 2,5 / 2,0 bpw |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos por token, segun la nomenclatura del propio modelo. Esta cuantizacion EXL3 v3 no reentrena el modelo, sino que aplica cuantizacion de pesos a 3,0 bits por peso mediante el formato EXL3 de ExLlamaV3. La build incluye tres componentes adicionales empaquetados: soporte completo de vision, decodificacion especulativa MTP (Multi-Token Prediction) y una tabla Engram cuantizada en RAM de host de aproximadamente 9,8 GiB (frente a unos 40 GiB en BF16).

La evaluacion del autor se realizo con teacher-forcing sobre vocabulario completo (248.320 tokens) en 123 conversaciones held-out de 4K tokens (255.894 tokens totales, 128.946 tokens de asistente puntuados en 11 dominios, mas 43.409 tokens de contexto largo disperso mas alla de la posicion 2.051 con stride=4 y sin solapamiento de calibracion). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Capacidad multimodal image-text-to-text (vision integrada en la cuantizacion).
- Tool calling y function calling, con evaluacion especifica en llamadas simples y paralelas (Top-1 de 98,15% y 98,13% respectivamente).
- Razonamiento multi-paso con herramientas (dominio Multi-Step Tools evaluado con 93,71% Top-1).
- Agentic coding (96,84% Top-1 en el dominio evaluado).
- Generacion y edicion de codigo (94,89% y 97,09% Top-1 respectivamente).
- Matematicas (96,41% Top-1).
- Decodificacion especulativa MTP para acelerar la inferencia.
- Tabla Engram cuantizada en RAM de host para reducir huella de memoria.
- Capacidad de abstenerse de usar herramientas (Tool Abstention, 93,48% Top-1).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con fidelidad de posicion alta incluso mas alla de 2.000 tokens (KL de 0,01601 en contexto largo disperso), lo que permite mantener historiales extensos sin degradacion significativa.
- Generacion de codigo en produccion: con un acuerdo Top-1 del 94,89% en generacion de codigo y soporte de tool calling, puede integrarse en pipelines de CI/CD para sugerencias, revisiones y parches automaticos.
- Agentes de codificacion multi-paso: el dominio Agentic Coding alcanza un 96,84% de Top-1, adecuado para tareas que requieren secuencias de edicion y verificacion.
- Asistentes con vision: al conservar la capacidad image-text-to-text, sirve para descripcion de imagenes, extraccion de informacion de capturas o documentos y respuesta a preguntas visuales.
- Automatizacion de llamadas a herramientas en paralelo: el dominio Parallel Tool Calls obtiene un 98,13% de Top-1, util para orquestacion de APIs y flujos con multiples funciones.
- Razonamiento matematico asistido: con un 96,41% de Top-1 en matematicas, es viable para tutoria, resolucion de problemas paso a paso y verificacion de calculos.
- Despliegue en GPU de consumo: con 13,90 GiB de pesos de texto en GPU, puede ejecutarse en tarjetas de 16-24 GB para prototipado, investigacion y entornos de desarrollo local.
- Servidores de inferencia con TabbyAPI: compatible con ExLlamaV3 v1.7.1+ y TabbyAPI, adecuado para exponer el modelo como API compatible con OpenAI en entornos controlados.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K). En su lugar, proporciona una evaluacion de fidelidad de cuantizacion frente al modelo BF16 en 123 conversaciones held-out de 4K tokens:

| Metrica | EXL3 v3 (Default) | EXL3 v3 (FP16 Kernels) | EXL3 v2 previa |
|---|---:|---:|---:|
| KL global vs BF16 (nats) | 0,02274 (-17,1% vs v2) | 0,02244 | 0,02743 |
| Acuerdo Top-1 global | 95,48% | 95,53% | 95,13% |
| PPL cuantizado (BF16: 1,9880) | 1,9890 (+0,05%) | 1,9904 (+0,12%) | No disponible |
| KL contexto largo disperso (>2.051) | 0,01601 (95,93% Top-1) | 0,01627 (95,97% Top-1) | No disponible |
| Pesos de texto en GPU / tamano total | 13,90 GiB / 25,43 GiB (3,08 bpw medio) | 13,90 GiB / 25,43 GiB | No disponible |

Resultados por dominio (3,0 bpw, kernel por defecto):

| Dominio | Tokens puntuados | KL | Top-1 |
|---|---:|---:|---:|
| Parallel Tool Calls | 6.109 | 0,00850 | 98,13% |
| Single Tool Calls | 5.719 | 0,01583 | 98,15% |
| Mathematics | 26.820 | 0,01833 | 96,41% |
| Code Editing | 13.420 | 0,01997 | 97,09% |
| Code Generation | 23.425 | 0,02289 | 94,89% |
| General Chat | 13.472 | 0,02308 | 94,38% |
| Multi-Step Tools | 9.423 | 0,02341 | 93,71% |
| Short Chat | 6.803 | 0,02700 | 95,33% |
| Tool Abstention | 8.586 | 0,03175 | 93,48% |
| Agentic Coding | 5.035 | 0,03224 | 96,84% |
| Multi-Turn Chat | 10.134 | 0,03391 | 93,42% |

Serie completa EXL3 v3 (frontera de Pareto de 5 niveles):

| Nivel | VRAM de texto en GPU | Tamano total | KL por defecto | Top-1 |
|---|---:|---:|---:|---:|
| 4,0 bpw (24GB) | 17,65 GiB | 29,18 GiB | 0,01375 | 96,65% |
| 3,5 bpw | 15,78 GiB | 27,31 GiB | 0,01751 | 96,09% |
| 3,0 bpw (este repo) | 13,90 GiB | 25,43 GiB | 0,02274 | 95,48% |
| 2,5 bpw (16GB) | 12,03 GiB | 23,56 GiB | 0,03576 | 94,49% |
| 2,0 bpw (12GB) | 10,15 GiB | 21,68 GiB | 0,06111 | 92,73% |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,90 GiB de pesos de texto en GPU, mas overhead de cache KV y activaciones. El tamano total del repositorio es de 25,43 GiB (incluyendo Engram, MTP y vision), aunque parte se ubica en RAM de host.
- RAM de host: aproximadamente 9,8 GiB para la tabla Engram cuantizada (frente a unos 40 GiB en BF16).
- GPU recomendadas: tarjetas con 16-24 GB de VRAM para esta build de 3,0 bpw; la serie incluye variantes de 4,0 bpw para 24 GB, 2,5 bpw para 16 GB y 2,0 bpw para 12 GB.
- GPU de consumo: si cabe en GPUs de 16 GB (variante 2,5 bpw) y 24 GB (variante 4,0 bpw); esta build de 3,0 bpw encaja en 16-24 GB con margen para cache KV.
- Opciones de despliegue: ExLlamaV3 v1.7.1+ y TabbyAPI. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card menciona soporte de decodificacion especulativa MTP, que reduce la latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v3-3.0bpw (este) | 35B totales / 3B activos | Hasta 4K evaluado | Apache 2.0 | Hugging Face (Mia-AiLab) |
| Qwen4-35B-A3B (BF16 base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-EXL3-v3-3.5bpw | 35B totales / 3B activos | Hasta 4K evaluado | Apache 2.0 | Hugging Face (Mia-AiLab) |
| Qwen4-35B-A3B-EXL3-v3-2.5bpw | 35B totales / 3B activos | Hasta 4K evaluado | Apache 2.0 | Hugging Face (Mia-AiLab) |

Frente al modelo base en BF16, esta cuantizacion reduce el peso de texto en GPU a 13,90 GiB con un KL de 0,02274 nats y un 95,48% de acuerdo Top-1. Frente a la variante de 3,5 bpw del mismo autor, sacrifica algo de fidelidad (KL 0,01751 frente a 0,02274) a cambio de 1,88 GiB menos de VRAM de texto. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; el rendimiento en otros idiomas no esta documentado.
- La evaluacion se limita a conversaciones de hasta 4.096 tokens; el comportamiento mas alla de esa longitud no esta verificado.
- La cuantizacion a 3,0 bpw introduce una degradacion medible: KL de 0,02274 nats y Top-1 de 95,48% frente al BF16, con mayor deriva en dominios como Multi-Turn Chat (KL 0,03391) y Agentic Coding (KL 0,03224).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion independiente.
- La compatibilidad esta restringida a ExLlamaV3 v1.7.1+ y TabbyAPI; no se indica soporte para otros motores de inferencia.
- No se dispone de informacion sobre sesgos del modelo base, riesgo de alucinacion ni datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes empaquetados (Engram, MTP, vision) deben verificarse contra sus propias condiciones.
- El modelo base Qwen4-35B-A3B tiene 35B parametros totales con 3B activos; el rendimiento real depende de la implementacion MoE del motor de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Variante 4,0 bpw (24GB): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB
- Variante 3,5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.5bpw
- Variante 2,5 bpw (16GB): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-16GB
- Variante 2,0 bpw (12GB): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-12GB
