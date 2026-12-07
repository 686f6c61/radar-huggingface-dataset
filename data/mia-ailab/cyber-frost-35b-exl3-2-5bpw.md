# Mia-AiLab/Cyber-Frost-35B-EXL3-2.5bpw

## Resumen

Cyber-Frost-35B-EXL3-2.5bpw es una cuantizacion de 2,50 bits por peso (bpw) en formato EXL3 del modelo Blackfrost-AI/Cyber-Frost-35B, un modelo derivado de Qwen/Qwen4-35B-A3B. La desarrolla Mia-AiLab, que aplica una calibracion orientada a cargas de trabajo de ciberseguridad y evalua la perdida de calidad frente a la referencia exacta en BF16. El modelo base es un transformer de tipo Mixture of Experts (MoE) con etiqueta de arquitectura qwen4_moe y una pipeline declarada de image-text-to-text, lo que indica capacidades multimodales de entrada imagen-texto.

El interes practico de esta variante es que reduce los pesos a aproximadamente 12,37 GiB en GPU, lo que permite ejecutar un modelo MoE de unos 27.630 millones de parametros totales en tarjetas de consumo de gama alta con 16 GB o mas, manteniendo una concordancia Top-1 del 93,99% frente al BF16 en el conjunto de evaluacion del autor. La cuantizacion se sirve con ExLlamaV3 y el runtime TensorFold, y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para despliegues conversacionales y de generacion de texto con requisitos de memoria ajustados, especialmente en dominios de ciberseguridad, matematicas, codigo y uso de herramientas, donde el autor reporta las mayores y menores perdidas de fidelidad respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (etiqueta qwen4_moe), derivado de Qwen4-35B-A3B |
| Parametros totales | 27.630.700.051 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,50 bpw (routed BPW 2,50); la serie incluye variantes de 2,0, 2,5, 2,67, 3,0, 3,5 y 4,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, servido con ExLlamaV3 / TensorFold) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Parte de Blackfrost-AI/Cyber-Frost-35B, que a su vez deriva de Qwen/Qwen4-35B-A3B, un MoE con etiqueta qwen4_moe. Mia-AiLab aplica cuantizacion EXL3 (ExLlamaV3) a 2,50 bpw calibrada con una carga de trabajo multi-dominio centrada en ciberseguridad, y evalua el resultado directamente contra el modelo en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica principal es la propia cuantizacion EXL3 a muy baja precision (2,50 bpw) con calibracion especifica de dominio, que reduce los pesos a unos 12,37 GiB en GPU. El autor reporta metricas de fidelidad frente a BF16 sobre 59.937 tokens de asistente reservados en cinco dominios (math, code, tools, chat y cyber), con una KL global de 0,03443 y una concordancia Top-1 del 93,99%.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational en la model card).
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), lo que implica capacidad multimodal de entrada.
- Razonamiento matematico, con evaluacion especifica en el dominio math (22.844 tokens, Top-1 del 95,88% frente a BF16).
- Generacion de codigo, evaluada en el dominio code (14.798 tokens, Top-1 del 92,53%).
- Uso de herramientas y function calling, con el mejor resultado de fidelidad de la evaluacion (dominio tools, Top-1 del 98,34%).
- Contenido y razonamiento de ciberseguridad, dominio para el que fue calibrada la cuantizacion (Top-1 del 89,99%).
- Naturaleza MoE: solo se activa un subconjunto de parametros por token, aunque el numero exacto de parametros activos no esta disponible.

## Casos de uso

- Asistente conversacional con memoria de contexto: el modelo mantiene dialogos multi-turno y su naturaleza MoE reduce el coste de inferencia por token, lo que lo hace adecuado para chatbots de atencion al usuario en entornos con GPU limitada.
- Analisis de codigo y generacion en pipelines: con Top-1 del 92,53% frente a BF16 en el dominio code, puede integrarse en revisiones automatizadas, generacion de parches o asistencia en IDE donde el presupuesto de VRAM es de 16 GB.
- Automatizacion con tool calling: su alta fidelidad en el dominio tools (98,34% Top-1) lo hace apto para agentes que invocan APIs, consultan bases de datos o encadenan pasos multi-step.
- Razonamiento matematico asistido: util en tutoria, verificacion de calculos y resolucion de problemas paso a paso, con una perdida de fidelidad baja en el dominio math.
- Tareas de ciberseguridad: analisis de logs, clasificacion de incidentes, redaccion de informes tecnicos o asistencia en respuesta a incidentes, aprovechando la calibracion especifica del dominio cyber.
- Procesamiento de documentos con imagenes: al aceptar entrada imagen-texto, puede extraer informacion de capturas, diagramas o documentacion escaneada en flujos de soporte tecnico.
- Despliegue en estaciones de trabajo con una sola GPU: con 12,37 GiB de pesos, cabe en tarjetas de 16 GB y permite prototipado local sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente al modelo en BF16, sobre 59.937 tokens de asistente reservados:

| Dominio | Tokens | PPL BF16 | PPL EXL3 | KL vs BF16 | Top-1 |
|---|---:|---:|---:|---:|---:|
| tools | 3.918 | 1,332 | 1,330 | 0,01097 | 98,34% |
| math | 22.844 | 1,566 | 1,567 | 0,02163 | 95,88% |
| code | 14.798 | 2,308 | 2,323 | 0,03850 | 92,53% |
| chat | 14.812 | 2,785 | 2,783 | 0,04375 | 92,36% |
| cyber | 3.565 | 5,454 | 5,555 | 0,08665 | 89,99% |
| Overall | 59.937 | 2,117 | 2,123 | 0,03443 | 93,99% |

Comparativa dentro de la serie EXL3 del mismo autor:

| Variante | BPW | VRAM GPU | KL asistente | Top-1 | KL cyber / Top-1 |
|---|---:|---:|---:|---:|---:|
| 2.0bpw | 2,00 | 10,46 GiB | 0,05549 | 92,41% | 0,12468 / 88,33% |
| 2.5bpw (esta) | 2,50 | 12,37 GiB | 0,03443 | 93,99% | 0,08665 / 89,99% |
| 16GB | 2,67 | 12,99 GiB | 0,02917 | 94,41% | 0,07566 / 90,91% |
| 3.0bpw | 3,00 | 14,71 GiB | 0,02063 | 95,45% | 0,05596 / 91,92% |
| 3.5bpw | 3,50 | 16,64 GiB | 0,01577 | 96,15% | 0,04691 / 92,96% |
| 24GB | 4,00 | 18,51 GiB | 0,01196 | 96,62% | 0,03388 / 93,88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 12,37 GiB solo para pesos; hay que sumar cache KV y overhead del runtime, por lo que se recomienda un margen de 2 a 4 GiB adicionales.
- GPU recomendadas: tarjetas con 16 GB o mas, como RTX 4080, RTX 4090, RTX 5080, A100, H100 o L40S. En 16 GB el margen es ajustado y depende de la longitud de contexto.
- Cabe en GPU de consumo: si, en modelos de 16 GB o superiores con cuantizacion EXL3.
- Opciones de despliegue: ExLlamaV3 con runtime TensorFold (formato nativo). No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / BPW | VRAM | Licencia |
|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-2.5bpw | 27,63 B totales (MoE) | no disponible | EXL3 2,50 bpw | 12,37 GiB | Apache 2.0 |
| Cyber-Frost-35B-EXL3-3.0bpw | 27,63 B totales (MoE) | no disponible | EXL3 3,00 bpw | 14,71 GiB | Apache 2.0 |
| Cyber-Frost-35B-EXL3-24GB | 27,63 B totales (MoE) | no disponible | EXL3 4,00 bpw | 18,51 GiB | Apache 2.0 |
| Blackfrost-AI/Cyber-Frost-35B | 27,63 B totales (MoE) | no disponible | BF16 | no disponible | no disponible |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,50 bpw introduce perdida de fidelidad: KL global de 0,03443 y Top-1 del 93,99%, con el dominio cyber como el mas afectado (KL 0,08665, Top-1 89,99%).
- El dominio cyber muestra una perplejidad BF16 notablemente alta (5,454), lo que sugiere datos dificiles o poco representados; la degradacion por cuantizacion es mayor en ese dominio.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de evaluacion de veracidad.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia y las condiciones del modelo base Blackfrost-AI/Cyber-Frost-35B y de Qwen4-35B-A3B; conviene verificarlas antes de produccion.
- El formato EXL3 requiere ExLlamaV3 o TensorFold; no se documenta compatibilidad con otros runtimes, lo que limita las opciones de despliegue.
- El margen de VRAM en GPU de 16 GB es estrecho (12,37 GiB de pesos), por lo que contextos largos o batches grandes pueden provocar OOM.
- No hay resultados de benchmarks estandar ni datos de parametros activos, contexto o idiomas, lo que dificulta una evaluacion completa frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.5bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Formato ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Variante 2.0bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.0bpw
- Variante 16GB: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-16GB
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.0bpw
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.5bpw
- Variante 24GB: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-24GB
- Perfil de Mia-AiLab: https://huggingface.co/Mia-AiLab
