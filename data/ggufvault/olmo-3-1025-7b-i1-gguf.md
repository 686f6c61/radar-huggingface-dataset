# ggufvault/Olmo-3-1025-7B-i1-GGUF

## Resumen

Olmo-3-1025-7B-i1-GGUF es la version cuantizada en formato GGUF del modelo base allenai/Olmo-3-1025-7B, un modelo de lenguaje causal de 7.298 millones de parametros desarrollado por Allen Institute for AI (AI2). Esta publicacion corre a cargo del usuario ggufvault y emplea cuantizaciones no lineales del tipo IQ (IQ4_NL e IQ4_XS) generadas con llama.cpp e imatrix, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un LLM de ~7.3B en hardware de consumo con perdida minima de calidad, protegiendo tensores de salida y embeddings en Q8_0 mientras comprime el resto de capas. El modelo base se entrena sobre el dataset allenai/dolma3_mix-6T-1025, con arquitectura Olmo3ForCausalLM y una ventana de contexto de 65.536 tokens, lo que lo hace relevante para tareas de generacion de texto de contexto largo en ingles con licencia permisiva Apache 2.0.

Su relevancia practica radica en la combinacion de licencia abierta, tamano manejable (7.3B) y contexto amplio (64K), que permite ejecucion en una unica GPU consumer o incluso en CPU con cuantizacion agresiva. La ficha se centra en esta variante cuantizada; los datos de entrenamiento y benchmarks proceden del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal) |
| Parametros totales | 7.298.011.136 (7.30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con imatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M disponibles en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 9.4 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Olmo3ForCausalLM, un transformer causal denso de 7.30B parametros con ventana de 65.536 tokens. El entrenamiento del modelo base utiliza el corpus allenai/dolma3_mix-6T-1025, aunque el numero exacto de tokens procesados y la composicion detallada del dataset no estan disponibles en la informacion proporcionada. No se especifica en la informacion disponible si hubo etapas de RLHF o DPO.

Esta variante cuantizada fue generada con llama.cpp aplicando cuantizacion no lineal IQ con imatrix y proteccion de tensores de salida y embeddings en Q8_0 (perfil sota_protect). El corpus de calibracion es bartowski_v6 en su variante hybrid (chat, tool, code y CoT), compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este mix estratificado busca preservar calidad en conversacion multi-turno, function calling, matematicas con cadena de pensamiento y generacion de codigo.

## Capacidades

- Generacion de texto en ingles con razonamiento, matematicas y codigo (el modelo base refleja competencias en HumanEval, BigCodeBench, MBPP, MMLU STEM y tareas de QA).
- Contexto largo de hasta 65.536 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Cuantizacion optimizada para inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte en el ecosistema de llama.cpp para plantillas de chat y tool calling segun el formato del modelo base.
- Capacidad multilingue limitada: la informacion disponible indica unicamente ingles.
- No se documentan capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: con cuantizacion IQ4_XS (aproximadamente 4-5 GB), el modelo cabe en GPUs consumer de 8 GB y puede generar y completar codigo sin salir del entorno del desarrollador, gracias a la calibracion del mix que incluye python_code_instructions y gsm8k.
- Generacion de codigo en pipelines de desarrollo: el modelo base muestra resultados en HumanEval y BigCodeBench (referencia: HumanEval 40.4 y BigCodeBench 30.7 para OLMo 2-7B no es extrapolable; ver benchmarks), y su formato GGUF permite integracion en herramientas de autocompletado local via llama.cpp.
- Procesamiento de documentos largos en ingles: la ventana de 64K tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o articulos de hasta decenas de miles de palabras en un solo pase.
- Atencion al cliente automatizada en ingles: conversaciones multi-turno con contexto largo y despliegue en Ollama para entornos donde no se permite enviar datos a la nube.
- Investigacion academica reproducible: el modelo base usa datos abiertos (dolma3) y licencia Apache 2.0, lo que facilita la reproducibilidad de experimentos y la comparacion con otros modelos abiertos.
- Prototipado de agentes y function calling: la calibracion del corpus bartowski_v6 incluye tool calling y chat multi-turno, lo que mejora la estabilidad de plantillas de herramientas en llama.cpp aunque el soporte nativo depende del chat template del modelo base.
- Experimentos de cuantizacion comparativa: el repo ofrece IQ4_NL e IQ4_XS frente a los K-quants del repo paralelo, util para estudiar la degradacion por cuantizacion en tareas concretas.

## Benchmarks y rendimiento

Los benchmarks proceden del modelo base (allenai/Olmo-3-1025-7B) y son anteriores a la cuantizacion; no miden directamente esta variante IQ. Se presentan una seleccion representativa comparando con modelos abiertos de tamano similar (7-9B). Nota: la informacion disponible cita los nombres de los modelos comparadores pero no presenta la fila especifica de Olmo-3-1025-7B en la tabla extraida, por lo que se muestran los valores de los comparadores y se indica "no disponible" para el modelo objeto cuando corresponda.

| Modelo | HumanEval | MBPP | MMLU STEM | ARC MC | BBH | MMLU Pro MC |
|---|---|---|---|---|---|---|
| Marin-8B | 31.6 | 36.5 | 58.1 | 89.2 | 72.7 | 20.2 |
| Apertus-8B | 21.6 | 33.5 | 52.4 | 87.9 | 70.1 | 17.1 |
| OLMo 2-7B | 16.3 | 21.2 | 53.2 | 85.7 | 70.8 | 16.3 |
| Qwen3-8B | 71.7 | 66.2 | 76.7 | 95.4 | 74.1 | 47.7 |
| Nemotron MiniD 8B | 71.7 | 62.3 | 71.1 | 94.1 | 70.0 | 31.4 |
| Gemma-2-9B | 40.0 | 49.1 | 62.8 | 92.7 | 65.8 | 23.0 |
| Qwen-2.5-7B | 66.1 | 55.4 | 67.6 | 93.4 | 69.1 | 32.8 |
| Llama-3.1-8B | 40.4 | 12.1 | 55.7 | 86.4 | 54.7 (valor parcial) | 22.1 |
| Olmo-3-1025-7B (objeto) | no disponible en la tabla extraida | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye los valores directos de Olmo-3-1025-7B en la tabla, por lo que no se pueden reportar cifras propias sin inventarlas. Los valores de los comparadores sirven de referencia del rango esperado en modelos de 7-9B.

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_XS, aproximadamente 4-4.5 GB de pesos mas overhead de contexto; con IQ4_NL, alrededor de 4.5-5 GB. El repo pesa 9.4 GB en total por incluir varias variantes, no por una sola.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores para margen con contexto 64K; A100, H100 o L40S para servido concurrente.
- Cabe en GPU consumer: si, en GPUs de 8 GB con IQ4 y contexto moderado, y en 12-16 GB con mayor comodidad para contexto largo.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints (tags endpoints_compatible). No se indica soporte nativo de vLLM o TGI para GGUF en esta informacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; los IQ de 4 bits suelen ofrecer decenas de tokens por segundo en GPUs consumer, pero no hay cifras publicadas aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3-1025-7B-i1-GGUF | 7.30B | 65.536 | Apache 2.0 | GGUF (IQ4_NL/IQ4_XS) | Hugging Face, descargas 1.050 |
| OLMo 2-7B | ~7B | no disponible | Apache 2.0 (serie OLMo) | GGUF/safetensors | Hugging Face |
| Qwen-2.5-7B / Qwen3-8B | 7-8B | 32K/128K (segun version) | Apache 2.0 (Qwen2.5-7B) | Safetensors, GGUF | Hugging Face |
| Llama-3.1-8B | 8B | 128K | Llama 3.1 Community License | Safetensors, GGUF | Hugging Face |

La ventaja de esta variante es la combinacion de licencia Apache 2.0 pura con contexto de 64K y cuantizaciones IQ con imatrix y proteccion de tensores, algo no siempre disponible en modelos de pesos abiertos de tamano similar; su principal desventaja es el soporte solo en ingles y unos benchmarks de codigo inferiores a Qwen3-8B o Nemotron MiniD 8B.

## Limitaciones y advertencias

- Idioma: la informacion disponible declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado y puede degradarse notablemente.
- Alucinaciones: como todo LLM de 7B, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual y en contextos muy largos.
- Degradacion por cuantizacion: las IQ4 pueden perder precision frente al modelo base en tareas sensibles; no se han publicado benchmarks de esta variante concreta para cuantificar la perdida.
- Sesgos: no se documenta evaluacion de sesgos en la informacion proporcionada; los datasets web reutilizados en dolma suelen arrastrar sesgos conocidos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar atribuciones y notar que el modelo base pertenece a AI2 y la cuantizacion a ggufvault.
- Contexto: aunque la ventana nominal es de 65.536 tokens, el uso efectivo con VRAM limitada exige reducir el contexto KV cache; la calidad de recuperacion en contextos extremos no esta verificada.
- Repo comunitario: es una cuantizacion de terceros; para produccion conviene validar la calidad frente al modelo base allenai/Olmo-3-1025-7B en las tareas objetivo.

## Enlaces

- [ggufvault/Olmo-3-1025-7B-i1-GGUF (Hugging Face)](https://huggingface.co/ggufvault/Olmo-3-1025-7B-i1-GGUF)
- [allenai/Olmo-3-1025-7B (modelo base)](https://huggingface.co/allenai/Olmo-3-1025-7B)
- [ggufvault/Olmo-3-1025-7B-GGUF (K-quants)](https://huggingface.co/ggufvault/Olmo-3-1025-7B-GGUF)
- [llama.cpp (repo)](https://github.com/ggml-org/llama.cpp)
- [Dataset allenai/dolma3_mix-6T-1025](https://huggingface.co/datasets/allenai/dolma3_mix-6T-1025)
- [Perfil ggufvault en Hugging Face](https://huggingface.co/ggufvault)
