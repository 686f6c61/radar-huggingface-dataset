# Mia-AiLab/Cyber-Frost-35B-EXL3-16GB

## Resumen

Cyber-Frost-35B-EXL3-16GB es una cuantizacion de 2,67 bits por peso (bpw) en formato EXL3 de la familia ExLlamaV3, publicada por Mia-AiLab sobre el modelo Blackfrost-AI/Cyber-Frost-35B, que a su vez deriva del Qwen/Qwen4-35B-A3B. El objetivo es ofrecer una version de 13 GiB residente en GPU que quepa en tarjetas de 16 GB y mantenga una fidelidad alta respecto al modelo BF16 original, con calibracion orientada a cargas de trabajo de ciberseguridad y evaluacion directa contra la referencia sin cuantizar.

El modelo es de tipo MoE (mixture of experts) con 27.966.244.371 parametros totales segun los pesos safetensors publicados, etiquetado como qwen4_moe, y con pipeline image-text-to-text, lo que indica soporte multimodal de entrada imagen y texto. La relevancia actual reside en que permite desplegar un MoE de casi 28.000 millones de parametros en GPUs consumer de gama alta con una perdida de fidelidad medida (KL de 0,02917 y acuerdo top-1 del 94,41% sobre 59.937 tokens de asistente).

La ficha tecnica del autor reporta seis variantes de cuantizacion entre 2,0 y 4,0 bpw, con esta version intermedia (2,67 bpw) como el punto de equilibrio entre VRAM ocupada (12,99 GiB) y calidad. La licencia es Apache 2.0 y el formato de pesos es safetensors con cuantizacion EXL3, servido mediante ExLlamaV3 o TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 27.966.244.371 (segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,67 bpw (esta variante); la serie cubre 2,0, 2,5, 2,67, 3,0, 3,5 y 4,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3 (ExLlamaV3) |
| VRAM residente en GPU | 12,99 GiB |
| Tamano del repo | 56,0 GB |
| Pipeline | image-text-to-text |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B |
| Modelo original | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), segun la etiqueta qwen4_moe y la nomenclatura A3B del modelo original Qwen/Qwen4-35B-A3B, que sugiere aproximadamente 3.000 millones de parametros activos por token, aunque el dato exacto de parametros activos no se proporciona en la informacion disponible. El modelo base Blackfrost-AI/Cyber-Frost-35B es una variante "derisked" (des-riskada) orientada a ciberseguridad, y esta version aplica una cuantizacion post-entrenamiento EXL3 de 2,67 bpw calibrada con una carga de trabajo multi-dominio centrada en ciberseguridad.

No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el propio esquema de cuantizacion EXL3 de ExLlamaV3, que combina cuantizacion de pesos con calibracion especifica por dominio y una evaluacion de fidelidad contra BF16 medida en KL divergence y acuerdo top-1 por dominio (math, code, tools, chat y cyber). El runtime de servicio es TensorFold / ExLlamaV3.

## Capacidades

- Generacion de texto conversacional multi-turno, con evaluacion especifica en el dominio chat (14.812 tokens de asistente evaluados).
- Razonamiento matematico, con el mejor resultado de fidelidad de la serie tras tools (KL 0,01916, top-1 96,06%).
- Generacion de codigo, con KL 0,03533 y top-1 92,89% frente a BF16.
- Uso de herramientas y function calling, con la mayor fidelidad de la evaluacion (KL 0,01056, top-1 98,49%).
- Conocimiento especializado en ciberseguridad, dominio para el que fue calibrada la cuantizacion (KL 0,07566, top-1 90,91%).
- Entrada multimodal imagen-texto, segun el pipeline image-text-to-text declarado.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de alertas de seguridad: el modelo puede procesar triajes de alertas SIEM y resumir cadenas de ataque, aprovechando su calibracion especifica en el dominio cyber y su fidelidad medida en ese dominio (top-1 90,91% frente a BF16).
- Asistente de respuesta a incidentes: con capacidad conversacional multi-turno y contexto de herramientas, puede integrarse en flujos de playbooks donde el analista consulta y refina hipotesis sobre un incidente.
- Generacion y revision de codigo en pipelines de CI/CD: el alto acuerdo top-1 en el dominio code (92,89%) permite usarlo para sugerencias de parches, tests unitarios o revisiones automatizadas con riesgo controlado de degradacion por cuantizacion.
- Automatizacion de atencion al cliente tecnica: su rendimiento en chat y en tools lo hace adecuado para agentes que consultan APIs internas mediante function calling y mantienen conversaciones multi-turno.
- Extraccion y clasificacion de documentos con componente visual: al ser image-text-to-text, puede procesar capturas, diagramas de red o interfaces para tareas de documentacion y auditoria.
- Razonamiento matematico asistido en entornos de analisis: calculo de metricas, normalizacion de puntuaciones de riesgo o verificacion de expresiones, con la segunda mejor fidelidad de la evaluacion.
- Despliegue en estaciones de trabajo con GPU de 16 GB: al ocupar 12,99 GiB, permite inferencia local de un MoE de casi 28.000 millones de parametros en hardware de gama alta consumer.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta metricas de fidelidad de la cuantizacion frente a BF16 sobre 59.937 tokens de asistente retenidos:

| Dominio | Tokens | PPL BF16 | PPL EXL3 | KL vs BF16 | Top-1 |
|---|---:|---:|---:|---:|---:|
| tools | 3.918 | 1,332 | 1,330 | 0,01056 | 98,49% |
| math | 22.844 | 1,566 | 1,567 | 0,01916 | 96,06% |
| chat | 14.812 | 2,785 | 2,777 | 0,03216 | 93,16% |
| code | 14.798 | 2,308 | 2,320 | 0,03533 | 92,89% |
| cyber | 3.565 | 5,454 | 5,503 | 0,07566 | 90,91% |
| Overall | 59.937 | 2,117 | 2,120 | 0,02917 | 94,41% |

Comparativa interna de la serie EXL3 del mismo autor:

| Variante | bpw | VRAM | KL asistente | Top-1 | KL cyber / Top-1 cyber |
|---|---:|---:|---:|---:|---:|
| 2.0bpw | 2,00 | 10,46 GiB | 0,05549 | 92,41% | 0,12468 / 88,33% |
| 2.5bpw | 2,50 | 12,37 GiB | 0,03443 | 93,99% | 0,08665 / 89,99% |
| 16GB (esta) | 2,67 | 12,99 GiB | 0,02917 | 94,41% | 0,07566 / 90,91% |
| 3.0bpw | 3,00 | 14,71 GiB | 0,02063 | 95,45% | 0,05596 / 91,92% |
| 3.5bpw | 3,50 | 16,64 GiB | 0,01577 | 96,15% | 0,04691 / 92,96% |
| 24GB | 4,00 | 18,51 GiB | 0,01196 | 96,62% | 0,03388 / 93,88% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 12,99 GiB de pesos residentes en GPU, mas overhead de contexto y cache KV; se recomienda una GPU de 16 GB o superior para margen operativo.
- GPUs recomendadas: RTX 4080, RTX 4090, RTX 5080, A4000 Ada, L4, A10G y A100/H100 para mayor throughput y contexto.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas de VRAM; en tarjetas de 12 GB no cabe con margen.
- Opciones de despliegue: ExLlamaV3 y TensorFold son los runtimes indicados por el autor para el formato EXL3; otros backends como vLLM, llama.cpp, Ollama o TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | Fidelidad vs BF16 | Licencia |
|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-16GB (esta) | 27.966.244.371 | no disponible | 12,99 GiB | KL 0,02917 / top-1 94,41% | Apache 2.0 |
| Cyber-Frost-35B-EXL3-3.0bpw | mismo base | no disponible | 14,71 GiB | KL 0,02063 / top-1 95,45% | Apache 2.0 |
| Cyber-Frost-35B-EXL3-24GB (4,0 bpw) | mismo base | no disponible | 18,51 GiB | KL 0,01196 / top-1 96,62% | Apache 2.0 |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | mismo base | no disponible | no disponible | referencia | Apache 2.0 |

No se dispone de datos de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,67 bpw introduce divergencia respecto a BF16, especialmente en el dominio cyber (KL 0,07566 y top-1 90,91%), el mas afectado de los cinco evaluados.
- El modelo hereda los sesgos del modelo base Blackfrost-AI/Cyber-Frost-35B y del Qwen4-35B-A3B; no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de tasa de alucinacion.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al del modelo original.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas sin verificacion previa.
- El modelo esta orientado y calibrado para ciberseguridad y lleva la etiqueta "derisked"; conviene revisar la model card del modelo base para conocer las restricciones de uso previstas por el autor original.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la compatibilidad de licencias en toda la cadena (Qwen4-35B-A3B, Cyber-Frost-35B y la cuantizacion).
- Con cero descargas y cero likes en el momento de la consulta, no hay evidencia de uso en produccion por terceros.
- El formato EXL3 limita la portabilidad: requiere runtimes especificos (ExLlamaV3 / TensorFold) y no es directamente compatible con backends que solo aceptan GGUF o safetensors sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-16GB
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Variante 2.0bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.0bpw
- Variante 2.5bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.5bpw
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.0bpw
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.5bpw
- Variante 24GB (4.0bpw): https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-24GB
- Perfil del autor: https://huggingface.co/Mia-AiLab
