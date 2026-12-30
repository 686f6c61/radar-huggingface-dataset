# ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-GGUF es la conversión a formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, publicada por ggufvault. Se trata de un modelo de lenguaje de arquitectura MoE (12.149.923.072 parámetros totales y 2,5 mil millones activos según la nomenclatura del nombre) orientado a generación de texto con modo de razonamiento explícito (thinking) y capacitado para uso de herramientas. Su ventana de contexto alcanza los 131.072 tokens.

El problema que resuelve es doble: por un lado, ofrece un modelo de razonamiento y agentes de tamaño medio; por otro, esta publicación pone a disposición cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de centro de datos.

Es relevante ahora porque la línea Mellum2.1 de JetBrains incorpora mejoras notables frente a Mellum2 en tareas agénticas y de código (por ejemplo, SWE-bench Verified pasa de 2,0 a 47,0 según los datos del modelo base). Esta versión GGUF permite evaluar esas capacidades en local, con licencia Apache 2.0 y soporte de plantilla ChatML con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (MoE; 12,15B totales, 2,5B activos segun denominacion) |
| Parametros totales | 12.149.923.072 |
| Parametros activos | Aproximadamente 2,5B (indicado en el nombre del modelo; no disponible como metadato explicito) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants ponderados con iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo tambien etiquetado con libreria transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) implementado en la clase MellumForCausalLM, con 12,15 mil millones de parametros totales y unos 2,5 mil millones activos. La model card no detalla el numero de expertos, el regimen de enrutamiento ni la composicion del dataset de preentrenamiento, por lo que esos datos no estan disponibles. La ventana de contexto es de 128K tokens (131.072) y la plantilla de chat es ChatML ("Qwen / Thinking-Ready"), preparada para etiquetas think y para tool calling con bloques `<tool_call>` en JSON. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

La informacion disponible no documenta el volumen de tokens de entrenamiento, la presencia de RLHF/DPO ni innovaciones tecnicas concretas del modelo base. Si se detalla el proceso de cuantizacion: conversion estatica K-Quant con llama.cpp sobre un corpus de calibracion propio de ggufvault (GGUFVault v6 Hybrid: bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), pensado para cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. Ademas existe una version iQuant ponderada con iMatrix en el repositorio ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento explicito (etiquetas think) propio de la variante Thinking.
- Generacion y comprension de codigo, con resultados altos en HumanEval+, MBPP+ y LiveCodeBench v6 segun el modelo base.
- Razonamiento matematico avanzado (AIME 25/26, GSM-Plus).
- Tool calling / function calling con formato JSON en bloques `<tool_call>`.
- Uso en agentes y razonamiento multi-paso (SWE-bench, Terminal-Bench, SWE-bench Pro, BFCL v4, WorkBench, ToolHop).
- Seguimiento de instrucciones complejas (IFEval 90,6 en el modelo base).
- Capacidades de conocimiento general (MMLU-Redux, GPQA Diamond, MixEval-Hard).
- Contexto largo de hasta 131.072 tokens.
- Multilingue: solo ingles declarado.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de codigo en local: con 12,15B parametros totales y 2,5B activos, cabe en GPUs de consumo en cuantizaciones Q4_K_M o Q6_K, lo que permite autocompletado y generacion de funciones dentro de IDEs sin enviar codigo a la nube.
- Agentes de resolucion de incidencias de software: el modelo base obtiene 47,0 en SWE-bench Verified y 28,0 en SWE-bench Pro, por lo que es adecuado como motor de agentes que leen repositorios, editan archivos y ejecutan pruebas en un bucle controlado.
- Automatizacion de tareas de terminal: su rendimiento en Terminal-Bench 2.1 (17,4) lo hace util para agentes que operan en entornos de linea de comandos con herramientas restringidas.
- Integracion con herramientas y APIs: el tool calling en formato JSON y BFCL v4 (62,3) permiten construir pipelines que consulten bases de datos o servicios externos a traves de function calling.
- Atencion al cliente automatizada en ingles: la ventana de 131.072 tokens permite mantener conversaciones largas con historial extenso, documentacion de producto y trazas de herramientas dentro del mismo contexto.
- Analisis de documentacion tecnica y de codigo extensa: el contexto de 128K permite cargar ficheros completos o conjuntos de documentacion para preguntas y extraccion estructurada.
- Razonamiento matematico asistido: AIME 25/26 (83,3) y GSM-Plus (88,3) lo hacen apropiado para tutoria o verificacion de pasos, activando el modo thinking cuando se requiere una cadena de razonamiento.
- Evaluacion y prototipado de modelos: por su licencia Apache 2.0 y su distribucion en GGUF, es apto para pruebas internas de comparacion de cuantizaciones (Q4_K_M frente a Q8_0) en tareas propias.

## Benchmarks y rendimiento

Los resultados corresponden al modelo base (copiados de JetBrains/Mellum2.1-12B-A2.5B-Thinking) y no estan medidos sobre estas cuantizaciones GGUF concretas.

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (pass@1) | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ (pass@1) | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ (pass@1) | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 (exact match) | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus (exact match) | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified (resolved) | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 (resolved) | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro (resolved) | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 (accuracy) | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench (task completion) | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop (accuracy) | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval (accuracy) | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (menor es mejor) | 8,5 | 21,5 | 38,1 | 6,6 |

## Requisitos de hardware

- Repositorio de 34,9 GB en total, que incluye todas las variantes de cuantizacion publicadas (Q8_0, Q6_K, Q5_K_M, Q4_K_M); para inferencia solo se descarga un fichero.
- VRAM estimada para inferencia: alrededor de 13 GB en Q8_0, aproximadamente 10 GB en Q6_K y del orden de 7-8 GB en Q4_K_M (estimacion a partir del numero de parametros; no figura en la model card).
- GPU recomendadas: A100, H100 o L40S para maximizar throughput y contexto largo; RTX 4090 o L4 para Q6_K/Q8_0 en uso profesional.
- Compatibilidad con GPU de consumo: si, cabe en GPUs con 8-12 GB de VRAM en Q4_K_M o Q5_K_M; con 16-24 GB se puede usar Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos citados en la model card). El repositorio esta etiquetado como endpoints_compatible; no se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.
- Con texturas largas cercanas a 131.072 tokens, la memoria de estado KV se anade a la de pesos; conviene dimensionar en funcion de la longitud real de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado (modelo base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking | 12,15B totales / ~2,5B activos (MoE) | 131.072 | LiveCodeBench v6 82,0; SWE-bench Verified 47,0; IFEval 90,6 | Apache 2.0 | HF (base y GGUF de terceros) |
| Mellum2-12B-A2.5B-Thinking | 12B clase MoE | no disponible | LiveCodeBench v6 69,4; SWE-bench Verified 2,0; IFEval 79,5 | no disponible | HF |
| Gemma 4 (E4B) | no disponible | no disponible | LiveCodeBench v6 69,4; SWE-bench Verified 23,0; IFEval 90,8 | no disponible | no disponible |
| Qwen3.5 (9B) | 9B clase | no disponible | LiveCodeBench v6 75,4; SWE-bench Verified 50,0; IFEval 92,4 | no disponible | no disponible |

Los datos de los modelos comparados provienen de la tabla publicada en la model card del modelo base; no se dispone de informacion de licencia ni de formato GGUF para esos competidores en el material consultado.

## Limitaciones y advertencias

- Idiomas: solo ingles (`en`) declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- La variante Thinking puede generar cadenas de razonamiento largas antes de la respuesta, con mayor coste de tokens y latencia; conviene limitar la longitud de salida en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la model card reporta 8,5 en HarmBench, pero no hay datos de fiabilidad factual.
- Los benchmarks publicados corresponden al modelo base (BF16, presumiblemente), no a las cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M; la calidad real de cada fichero GGUF no esta medida en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base en JetBrains/Mellum2.1-12B-A2.5B-Thinking.
- La informacion no documenta sesgos conocidos, datos de entrenamiento ni politicas de seguridad del modelo original.
- Para tareas cercanas a los 131.072 tokens, la memoria KV puede superar los requisitos de pesos, especialmente en cuantizaciones altas.
- El repositorio no especifica version de llama.cpp minima ni parametros de muestreo recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Linaje base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Repositorio iQuant (iMatrix): https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking/resolve/main/mellum21_summary.png
