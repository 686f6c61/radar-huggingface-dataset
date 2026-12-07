# Mia-AiLab/Cyber-Frost-35B-EXL3-3.0bpw

## Resumen

Cyber-Frost-35B-EXL3-3.0bpw es una cuantizacion de 3 bits por peso (3.00 bpw) en formato EXL3 del modelo Blackfrost-AI/Cyber-Frost-35B, un derivado afinado del modelo base Qwen/Qwen4-35B-A3B. La desarrolla Mia-AiLab, centrada en cuantizacion de alta fidelidad y evaluacion frente al modelo original en BF16. El objetivo es ofrecer una version del modelo que quepa en GPUs de consumo de gama alta (14.71 GiB de pesos residentes en GPU) conservando un 95.45% de acuerdo Top-1 con la referencia BF16.

El modelo es de arquitectura tipo MoE (etiqueta qwen4_moe) con 28.670.887.443 parametros totales segun los safetensors del repositorio, aunque el nombre comercial lo denomine 35B. Mantiene las capacidades multimodales del pipeline image-text-to-text y esta orientado a cargas de trabajo conversacionales con enfasis en ciberseguridad, matematicas, codigo y uso de herramientas. La calibracion del proceso de cuantizacion se hizo con una carga de trabajo multi-dominio centrada en ciberseguridad.

Su relevancia actual radica en el equilibrio entre tamano y fidelidad: a 3.00 bpw logra un KL de 0.02063 frente a BF16 en 59.937 tokens de evaluacion, lo que lo convierte en una opcion practica para desplegar un modelo de este tamano en una sola GPU consumer de 24 GB, algo que el modelo en BF16 no permite. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe); derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | 28.670.887.443 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3.00 bpw (existe la serie completa: 2.0, 2.5, 2.67, 3.0, 3.5 y 4.0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Blackfrost-AI/Cyber-Frost-35B parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). Esta ficha corresponde exclusivamente al proceso de cuantizacion: Mia-AiLab aplica cuantizacion EXL3 (ExLlamaV3, desarrollada por turboderp) a 3.00 bits por peso, con calibracion sobre una carga de trabajo multi-dominio centrada en ciberseguridad. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre si hubo RLHF o DPO en su alineamiento.

La innovacion tecnica destacable es la propia cuantizacion EXL3 y su evaluacion rigurosa: se comparan las distribuciones del modelo cuantizado frente a BF16 mediante divergencia KL y acuerdo Top-1 sobre 59.937 tokens retenidos en cinco dominios (math, code, tools, chat, cyber). El resultado global es un KL de 0.02063 y un Top-1 del 95.45%, con el peor caso en el dominio cyber (KL 0.05596, Top-1 91.92%). El runtime de servicio indicado es TensorFold / ExLlamaV3.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico (dominio math evaluado con 22.844 tokens).
- Generacion de codigo (dominio code evaluado con 14.798 tokens).
- Uso de herramientas y function calling (dominio tools con el mejor acuerdo Top-1, 99.00%).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text heredado del modelo base).
- Especializacion en ciberseguridad (dominio cyber, calibrado especificamente).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en produccion: con 14.71 GiB de pesos residentes cabe en una GPU de 24 GB, lo que permite servir un modelo MoE de este tamano en una sola tarjeta consumer con contexto conversacional multi-turno.
- Analisis de seguridad y triaje de alertas: el modelo esta calibrado y evaluado en el dominio cyber, por lo que es adecuado para tareas de interpretacion de logs, explicacion de vulnerabilidades y asistencia a analistas SOC.
- Generacion de codigo en pipelines de CI/CD: el dominio code mantiene un 94.38% de acuerdo Top-1 con BF16, suficiente para autocompletado, revision de parches y generacion de tests dentro de herramientas de desarrollo.
- Automatizacion con tool calling: el dominio tools alcanza un 99.00% de acuerdo Top-1, lo que lo hace idoneo para agentes que invocan APIs, consultan bases de datos o ejecutan funciones estructuradas.
- Asistencia matematica y razonamiento cuantitativo: con 96.73% de acuerdo Top-1 en math, sirve para resolucion de problemas, verificacion de calculos y explicacion paso a paso.
- Procesamiento de documentos con imagen: al heredar el pipeline image-text-to-text, puede extraer y razonar sobre contenido visual en flujos de digitalizacion documental.
- Despliegue en estaciones de trabajo con una sola GPU: al reducir el modelo a 14.71 GiB, permite entornos de desarrollo local sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente a BF16 sobre 59.937 tokens retenidos:

| Dominio | Tokens | PPL BF16 | PPL EXL3 | KL vs BF16 | Acuerdo Top-1 |
|---|---:|---:|---:|---:|---:|
| tools | 3.918 | 1.339 | 1.328 | 0.01003 | 99.00% |
| math | 22.844 | 1.567 | 1.565 | 0.01379 | 96.73% |
| chat | 14.812 | 2.787 | 2.785 | 0.02118 | 94.45% |
| code | 14.798 | 2.307 | 2.290 | 0.02494 | 94.38% |
| cyber | 3.565 | 5.460 | 5.440 | 0.05596 | 91.92% |
| Overall | 59.937 | 2.119 | 2.112 | 0.02063 | 95.45% |

Comparativa dentro de la serie EXL3 del mismo autor:

| Variante | BPW | VRAM GPU | KL asistente | Top-1 | Cyber KL / Top-1 |
|---|---:|---:|---:|---:|---:|
| EXL3-2.0bpw | 2.00 | 10.46 GiB | 0.05549 | 92.41% | 0.12468 / 88.33% |
| EXL3-2.5bpw | 2.50 | 12.37 GiB | 0.03443 | 93.99% | 0.08665 / 89.99% |
| EXL3-16GB | 2.67 | 12.99 GiB | 0.02917 | 94.41% | 0.07566 / 90.91% |
| EXL3-3.0bpw | 3.00 | 14.71 GiB | 0.02063 | 95.45% | 0.05596 / 91.92% |
| EXL3-3.5bpw | 3.50 | 16.64 GiB | 0.01577 | 96.15% | 0.04691 / 92.96% |
| EXL3-24GB | 4.00 | 18.51 GiB | 0.01196 | 96.62% | 0.03388 / 93.88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14.71 GiB solo para pesos; hay que anadir el coste de cache KV y overhead del runtime.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) con margen para contexto; en tarjetas de 16 GB no cabe esta variante (habria que usar la de 2.67 bpw o inferior).
- Opciones de despliegue: ExLlamaV3 y TensorFold (runtime indicado por el autor). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-3.0bpw | 28,67 B (MoE) | no disponible | Apache 2.0 | EXL3 safetensors | 14.71 GiB, Top-1 95.45% vs BF16 |
| Cyber-Frost-35B-EXL3-3.5bpw | 28,67 B (MoE) | no disponible | Apache 2.0 | EXL3 safetensors | 16.64 GiB, Top-1 96.15% |
| Cyber-Frost-35B-EXL3-24GB | 28,67 B (MoE) | no disponible | Apache 2.0 | EXL3 safetensors | 18.51 GiB, Top-1 96.62% |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | 28,67 B (MoE) | no disponible | Apache 2.0 | safetensors BF16 | Referencia de calidad, requiere mucha mas VRAM |

Comparativa con alternativas de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: el acuerdo Top-1 global es del 95.45%, y en el dominio cyber baja al 91.92%, por lo que tareas sensibles de seguridad pueden requerir la variante de mayor bpw.
- El dominio cyber presenta la mayor divergencia (KL 0.05596 frente a 0.01003 en tools); si la precision es critica, considerar 3.5 bpw o 4.0 bpw.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera del ingles sin datos.
- Longitud de contexto: no disponible; planificar el despliegue sin asumir una ventana concreta.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Blackfrost-AI/Cyber-Frost-35B y de Qwen4-35B-A3B.
- El modelo esta calibrado con datos de ciberseguridad; el rendimiento en otros dominios puede diferir del reportado.
- Requiere el runtime ExLlamaV3/TensorFold; no hay evidencia de soporte en otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.0bpw
- Modelo base (cuantizado): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Formato de cuantizacion ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Variante 2.0 bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.0bpw
- Variante 2.5 bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.5bpw
- Variante 16GB (2.67 bpw): https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-16GB
- Variante 3.5 bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.5bpw
- Variante 24GB (4.0 bpw): https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-24GB
- Perfil del autor: https://huggingface.co/Mia-AiLab
