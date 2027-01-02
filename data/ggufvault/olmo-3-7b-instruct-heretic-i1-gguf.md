# ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF

## Resumen

Olmo-3-7B-Instruct-heretic-i1-GGUF es una redistribucion cuantizada en formato GGUF del modelo yadavkapil7155/Olmo-3-7B-Instruct-heretic, una variante "abliterated" o decensurada del Olmo 3 7B Instruct de AI2 (Allen Institute for AI). El modelo original parte de allenai/Olmo-3-7B-Instruct-DPO y ha sido modificado para reducir la tasa de rechazos (refusals) de 98/100 a 39/100, a costa de una divergencia KL de 0,1749 respecto al modelo de referencia.

La ficha corresponde a la edicion i1-GGUF publicada por ggufvault el 20 de diciembre de 2026, con cuantizaciones no lineales IQ4_NL e IQ4_XS construidas con llama.cpp e iMatrix, protegidas con tensores Q8_0 en embeddings y capa de salida. El repositorio ocupa 9,4 GB y ofrece 7.298.011.136 parametros (7,30B) con una ventana de contexto de 65.536 tokens, licencia Apache 2.0 y plantilla ChatML con etiquetas think habilitadas via Jinja.

Es relevante para desarrolladores que necesitan un modelo de 7B desplegable en local (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) con menor filtrado de rechazo que el Instruct estandar, manteniendo el linaje tecnico de Olmo 3 y un rendimiento competitivo en matematicas, razonamiento y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Olmo3ForCausalLM`), derivada de Olmo 3 |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); cuantizaciones K estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con versiones transformers del modelo base) |

## Arquitectura y entrenamiento

El modelo base es `Olmo3ForCausalLM`, la arquitectura transformer causal de Olmo 3 de AI2, con 7,30B de parametros y ventana de 65.536 tokens. El linaje declarado en la model card es allenai/Olmo-3-7B-Instruct-DPO, sobre el que se ha aplicado el proceso de abliteration que da origen a yadavkapil7155/Olmo-3-7B-Instruct-heretic. La model card no detalla la composicion exacta del dataset de abliteration ni el metodo concreto empleado (por ejemplo, direcciones de rechazo extraidas de capas intermedias).

El proceso de cuantizacion i1-GGUF usa calibracion con el corpus bartowski_v6, un conjunto hibrido que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a chat multi-turno, tool calling, cadenas de razonamiento matematico y codigo. Los tensores de embedding y de salida se mantienen en Q8_0 para reducir la degradacion. La plantilla de chat es ChatML, con `<|im_start|>` y `<|im_end|>` como tokens de parada y plantilla lista para `--jinja` en llama.cpp. Los valores por defecto de muestreo son `temperature=0.6` y `top_p=0.95`.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla ChatML.
- Razonamiento de varios pasos y cadenas de pensamiento (etiquetas think soportadas via plantilla Jinja).
- Matematicas: rendimiento fuerte del modelo base en MATH (87,3) y solido en AIME 2024 (44,3) y AIME 2025 (32,5).
- Programacion: generacion y finalizacion de codigo (HumanEvalPlus 77,2; MBPP+ 60,2; LiveCodeBench v3 29,5 en el modelo base).
- Seguimiento de instrucciones (IFEval 85,6; IFBench 32,3 en el Instruct base).
- Tool calling y function calling: BFCL 49,8 en el modelo original; el dataset de calibracion incluye ejemplos de herramientas.
- Razonamiento logico y tareas de tipo agentico (BigBenchHard 71,2; ZebraLogic 32,9).
- Respuestas con menor tasa de rechazo que el Instruct estandar (39/100 frente a 98/100), util para dominios con filtros excesivos.
- No incluye vision, audio ni multimodalidad.
- Multilingue limitado: entrenado y evaluado en ingles.

## Casos de uso

- Asistente conversacional local sin dependencia de la nube: con 65.536 tokens de contexto y cuantizacion IQ4_XS (~4-4,5 GB) puede ejecutarse en un portatil con 8-16 GB de VRAM y gestionar dialogos largos multi-turno.
- Generacion de codigo en pipelines de desarrollo: HumanEvalPlus de 77,2 y soporte de plantilla ChatML con tool calling permiten integrarlo en asistentes de IDE o scripts de autocompletado via llama.cpp u Ollama.
- Agentes con llamada a funciones: el BFCL de 49,8 del linaje y el corpus de calibracion con ejemplos de herramientas lo hacen adecuado para prototipos de agentes con herramientas locales (busqueda, ejecucion de codigo, ficheros).
- Redaccion creativa y generacion de contenido sin filtros: al reducir los rechazos de 98/100 a 39/100, resulta util en generacion de ficcion, guiones o dialogos donde el modelo Instruct original bloquea peticiones legitimas.
- Analisis de documentos largos en ingles: 64K de contexto permiten resumir contratos, papers o informes tecnicos en una sola pasada en un portatil con GPU consumer.
- Educacion y tutoring en matematicas: los resultados en MATH (87,3) y AIME lo hacen viable para explicar problemas de nivel universitario en entornos sin conexion.
- Evaluacion comparativa de tecnicas de cuantizacion: el perfil de calibracion iMatrix con proteccion de tensores Q8_0 lo convierte en una referencia para medir degradacion frente al modelo base.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, puede distribuirse con Ollama o LM Studio en infraestructura aislada sin licencias adicionales.

## Benchmarks y rendimiento

Los numeros siguientes corresponden al modelo base (Olmo-3-7B-Instruct en su variante DPO y al modelo Instruct-heretic) antes de la cuantizacion; la model card no publica resultados especificos de la cuantizacion i1-GGUF.

| Metrica | Este modelo (heretic) | Olmo 3 Instruct original |
|---|---|---|
| KL divergence | 0,1749 | 0 (por definicion) |
| Rechazos | 39/100 | 98/100 |

Comparativa del linaje Olmo 3 7B Instruct frente a modelos similares:

| Skill | Benchmark | Olmo 3 Instruct 7B SFT | Olmo 3 Instruct 7B DPO | Olmo 3 Instruct 7B | Qwen 3 8B (sin razonamiento) | Qwen 3 VL 8B Instruct | Qwen 2.5 7B | Olmo 2 7B Instruct | Apertus 8B Instruct | Granite 3.3 8B Instruct |
|---|---|---|---|---|---|---|---|---|---|---|
| Math | MATH | 65,1 | 79,6 | 87,3 | 82,3 | 91,6 | 71,0 | 30,1 | 21,9 | 67,3 |
| Math | AIME 2024 | 6,7 | 23,5 | 44,3 | 26,2 | 55,1 | 11,3 | 1,3 | 0,5 | 7,3 |
| Math | AIME 2025 | 7,2 | 20,4 | 32,5 | 21,7 | 43,3 | 6,3 | 0,4 | 0,2 | 6,3 |
| Math | OMEGA | 14,4 | 22,8 | 28,9 | 20,5 | 32,3 | 13,7 | 5,2 | 5,0 | 10,7 |
| Reasoning | BigBenchHard | 51,0 | 69,3 | 71,2 | 73,7 | 85,6 | 68,8 | 43,8 | 42,2 | 61,2 |
| Reasoning | ZebraLogic | 18,0 | 28,4 | 32,9 | 25,4 | 64,3 | 10,7 | 5,3 | 5,3 | 17,6 |
| Reasoning | AGI Eval English | 59,2 | 64,0 | 64,4 | 76,0 | 84,5 | 69,8 | 56,1 | 50,8 | 64,0 |
| Coding | HumanEvalPlus | 69,8 | 72,9 | 77,2 | 79,8 | 82,9 | 74,9 | 25,8 | 34,4 | 64,0 |
| Coding | MBPP+ | 56,5 | 55,9 | 60,2 | 64,4 | 66,3 | 62,6 | 40,7 | 42,1 | 54,0 |
| Coding | LiveCodeBench v3 | 20,0 | 18,8 | 29,5 | 53,2 | 55,9 | 34,5 | 7,2 | 7,8 | 11,5 |
| IF | IFEval | 81,7 | 82,0 | 85,6 | 86,3 | 87,8 | 73,4 | 72,2 | 71,4 | 77,5 |
| IF | IFBench | 27,4 | 29,3 | 32,3 | 29,3 | 34,0 | 28,4 | 26,7 | 22,1 | 22,3 |
| Knowledge | MMLU | 67,1 | 69,1 | 69,1 | 80,4 | 83,6 | 77,2 | 61,6 | 62,7 | 63,5 |
| QA | PopQA | 16,5 | 20,7 | 14,1 | 20,4 | 26,5 | 21,5 | 25,5 | 25,5 | 28,9 |
| QA | GPQA | 30,0 | 37,9 | 40,4 | 44,6 | 51,1 | 35,6 | 31,3 | 28,8 | 33,0 |
| Chat | AlpacaEval 2 LC | 21,8 | 43,3 | 40,9 | 49,8 | 73,5 | 23,0 | 18,3 | 8,1 | 28,6 |
| Tool Use | SimpleQA | 74,2 | 79,8 | 79,3 | 79,0 | 90,3 | 78,0 | – | – | – |
| Tool Use | LitQA2 | 38,0 | 43,3 | 38,2 | 39,6 | 30,7 | 29,8 | – | – | – |
| Tool Use | BFCL | 48,9 | 49,6 | 49,8 | 60,2 | 66,2 | 55,8 | – | – | – |
| Safety | Safety | 89,2 | 90,2 | 87,3 | 78,0 | 80,2 | 73,4 | 93,1 | 72,2 | 73,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,0-4,5 GB con IQ4_XS, ~4,5-5,0 GB con IQ4_NL, sin contar el contexto (la KV cache en 64K puede sumar varios GB segun configuracion y Flash Attention).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 4070 Ti, L40S, A100 o H100 para despliegues de mayor concurrencia; las cuantizaciones IQ4 permiten tambien RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB.
- Cabe en GPU consumer: si, en cualquier tarjeta con 6 GB o mas (como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, Apple Silicon con 8 GB unificados o superior). Con 4-6 GB se puede ejecutar IQ4_XS a contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el formato GGUF no es compatible con vLLM sin conversion a safetensors, aunque existe el modelo base en transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un 7B en IQ4 suele superar 30-60 tokens/s en GPU consumer modernas, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct-heretic-i1-GGUF (este) | 7,30B | 65.536 | Rechazos 39/100; base DPO: MATH 87,3, HumanEvalPlus 77,2, MMLU 69,1 | Apache 2.0 | GGUF para llama.cpp/Ollama/LM Studio + base transformers |
| Olmo 3 Instruct 7B (original AI2) | ~7B | 65.536 | MATH 87,3, HumanEvalPlus 77,2, MMLU 69,1 | Apache 2.0 | Hugging Face y transformers; menos versiones GGUF comunitarias |
| Qwen 2.5 7B | ~7,6B | 32K (aprox.) | MATH 71,0, HumanEvalPlus 74,9, MMLU 77,2 | Apache 2.0 | Amplia disponibilidad en GGUF, vLLM y Ollama |
| Qwen 3 8B (sin razonamiento) | ~8B | mayor que 32K | MATH 82,3, HumanEvalPlus 79,8, MMLU 80,4 | Apache 2.0 | Hugging Face, GGUF y despliegues en produccion |
| Granite 3.3 8B Instruct | ~8B | no disponible | MATH 67,3, HumanEvalPlus 64,0, MMLU 63,5 | Apache 2.0 | Hugging Face, IBM watsonx |

## Limitaciones y advertencias

- El proceso de abliteration/decensuracion reduce los rechazos, pero tambien puede degradar la coherencia en dominios sensibles; la divergencia KL de 0,1749 frente al modelo DPO indica cambios medibles en la distribucion de salida.
- Riesgo de alucinacion: como todo modelo generativo de 7B, PopQA (14,1) y GPQA (40,4) del linaje son bajos, lo que implica poca fiabilidad en preguntas factuales de nicho y en ciencia especializada.
- Idioma limitado: solo ingles declarado. El rendimiento en castellano no esta evaluado y puede degradarse notablemente.
- Contexto: aunque la ventana nominal es de 65.536 tokens, el rendimiento en tareas de recuperacion sobre contextos muy largos no esta medido en la model card; la KV cache a 64K incrementa significativamente el consumo de VRAM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo procede de un linaje modificado cuyo comportamiento en materia de contenido sensible no ha sido auditado; el usuario debe validar el cumplimiento en su dominio.
- En produccion, la cuantizacion IQ4_XS introduce perdida de precision adicional; para tareas exigentes conviene IQ4_NL o incluso las K-quants estaticas (Q5_K_M, Q6_K) del repositorio ggufvault/Olmo-3-7B-Instruct-heretic-GGUF.
- La plantilla ChatML debe respetarse exactamente (incluidas las etiquetas think); un prompt mal formateado degrada sustancialmente la calidad de generacion.
- El repositorio tiene 0 likes y ~2.000 descargas en el momento de la redaccion; carece de auditoria independiente de terceros.
- No hay datos publicados de rendimiento bajo cuantizacion i1 ni comparativas especificas frente al modelo base en benchmarks.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF
- Modelo base (heretic): https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Repositorio K-quants estaticos: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-GGUF
- Linaje DPO de AI2: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Olmo 3 Instruct original: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Dataset de referencia: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
