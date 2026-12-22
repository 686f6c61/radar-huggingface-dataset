# ggufvault/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Qwen3-4B-Thinking-2507-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-4B-Thinking-2507, publicado por el usuario ggufvault a partir del modelo base Qwen/Qwen3-4B-Thinking-2507 de Alibaba Qwen. El modelo original es un transformer causal de 4.022 millones de parametros (4,02B) con una ventana de contexto de 262.144 tokens, disenado para tareas de razonamiento con modo "thinking" (etiquetas think) y con soporte de tool calling y agentes.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de razonamiento de 4B en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, usando cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido de chat, tool calling, codigo y chain-of-thought. La licencia Apache 2.0 facilita su uso comercial, y el modelo base muestra mejoras notables frente a la generacion anterior Qwen3-4B Thinking en benchmarks de razonamiento, codigo y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso de 4,02B parametros con atencion de contexto largo que alcanza 262.144 tokens. La variante "Thinking-2507" es una actualizacion del modelo Qwen3-4B Thinking orientada al razonamiento explicito mediante etiquetas think, con plantilla de chat ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`. Los parametros de muestreo por defecto del modelo base son temperature=0.6, top_p=0.95 y top_k=20.

La cuantizacion GGUF se ha realizado con llama.cpp mediante conversion estatica K-Quant. La calibracion usa el corpus "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, function/tool calling, matematicas con chain-of-thought y fragmentos de codigo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo de razonamiento explicito (etiquetas think).
- Razonamiento matematico y de logica compleja, con rendimiento destacado en AIME25, HMMT25 y GPQA en el modelo base.
- Generacion y evaluacion de codigo, con resultados en LiveCodeBench v6, CFEval y OJBench.
- Tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tools>`, con plantilla Jinja2 incluida en el GGUF.
- Soporte de agentes y razonamiento multi-paso (multi-step tool calling), evaluado en BFCL-v3 y TAU1/TAU2.
- Seguimiento de instrucciones (IFEval) y generacion creativa (Creative Writing v3, WritingBench).
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; el modelo es solo de texto.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de competicion (AIME, HMMT) con cadena de pensamiento visible, ejecutandose en un portatil con GPU de consumo mediante Q4_K_M, sin depender de APIs externas.
- Agentes de automatizacion con tool calling: gracias al soporte de `<tool_call>` y multi-step reasoning, puede orquestar llamadas a funciones en flujos de automatizacion (por ejemplo, consultas a bases de datos o APIs REST) dentro de pipelines locales con Ollama o llama.cpp.
- Analisis de documentos largos: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o codebases completos en una sola pasada.
- Asistente de programacion en IDE: integrado via LM Studio o Jan, puede generar y revisar codigo, explicar errores y proponer parches en un entorno de desarrollo sin enviar codigo a la nube.
- Atencion al cliente automatizada: con ChatML y tool calling, puede gestionar conversaciones multi-turno con contexto extenso y ejecutar acciones (consultar pedidos, abrir tickets) mediante function calling.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M calibrados con el mismo corpus, lo que permite medir el impacto de la cuantizacion en calidad y latencia antes de desplegar en produccion.
- Prototipado de investigacion en razonamiento: investigadores pueden reproducir experimentos de chain-of-thought y evaluar el efecto del modo thinking en tareas de matemáticas y logica con un modelo de 4B ejecutable en una sola GPU.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base Qwen/Qwen3-4B-Thinking-2507 antes de la cuantizacion, copiados de su model card. No se han publicado resultados de benchmarks especificos de los ficheros GGUF cuantizados en la informacion disponible.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parametros): aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M, mas overhead de contexto KV cache (que crece con la longitud de contexto; a 262K tokens puede requerir decenas de GB adicionales segun configuracion).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4_K_M/Q5_K_M; RTX 3060, RTX 4060, RTX 4070 o superiores para contexto largo; A100/H100 solo si se necesita contexto de 262K completo o alto throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090 y GPUs integradas con memoria unificada (Apple Silicon M-series con 16 GB o mas).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repo tambien es compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (GGUF, este repo) | 4,02B | 262.144 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Version cuantizada para local; benchmarks del base en tabla anterior |
| Qwen3-4B Thinking (generacion anterior) | 4,02B | No disponible | Apache 2.0 | Safetensors / GGUF | Peor rendimiento en AIME25 (65,6 vs 81,3), TAU1-Retail (33,9 vs 66,1) y Arena-Hard v2 (13,7 vs 34,9) |
| Qwen3-30B-A3B Thinking | 30B totales (MoE) | No disponible | Apache 2.0 | Safetensors / GGUF | Mayor calidad en conocimiento (MMLU-Pro 78,5 vs 74,0) pero requiere mucha mas VRAM |
| Modelos de 4B de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como todo modelo entrenado con datos web, puede reflejar sesgos de genero, raza o cultura.
- Riesgo de alucinacion: presente, especialmente en tareas de conocimiento factual (MMLU-Pro 74,0) y en contextos largos; el modo thinking no elimina las alucinaciones.
- Limitaciones de contexto o idioma: la ventana de 262.144 tokens es nominal; el rendimiento puede degradarse en posiciones muy lejanas del contexto y el KV cache a esa longitud exige mucha memoria. Los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base Qwen3 puede tener terminos adicionales que conviene revisar.
- Caveats para produccion: los benchmarks mostrados son del modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la calidad en tareas de razonamiento y codigo. El repositorio tiene pocas descargas (275) y 0 likes, por lo que la validacion comunitaria es limitada. La plantilla de chat requiere `--jinja` en llama.cpp para tool calling correcto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
