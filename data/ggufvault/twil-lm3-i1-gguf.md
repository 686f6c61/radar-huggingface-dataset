# ggufvault/TwIL-LM3-i1-GGUF

## Resumen
TwIL-LM3-i1-GGUF es la version cuantizada en formato GGUF del modelo webAI-Official/TwIL-LM3, publicada por el usuario ggufvault. Se trata de una variante derivada de HuggingFaceTB/SmolLM3-3B (arquitectura SmolLM3ForCausalLM, 3,08B parametros) orientada a generacion de texto, razonamiento formal y soporte de tool calling, empaquetada en cuantizacion IQ4_XS con proteccion de tensores de embedding y salida en Q8_0.

El modelo resuelve el problema de desplegar un modelo de 3B con ventana de contexto de 64K y capacidades de razonamiento y llamadas a herramientas en entornos locales con hardware modesto, sin depender de APIs externas. Su relevancia radica en combinar un tamano reducido (3,08B parametros), contexto amplio (65.536 tokens) y un template de chat ChatML compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Los datos publicados son escasos: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, la licencia aparece como "other" sin texto especifico en la informacion disponible, y los unicos benchmarks presentes son los heredados del modelo base sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal) |
| Parametros totales | 3,08B (segun la model card; el recuento de parametros de la ficha de HF figura como no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_XS (iMatrix / i1-GGUF); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repositorio ggufvault/TwIL-LM3-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | other (texto de licencia no disponible en la informacion proporcionada) |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento
La arquitectura corresponde a SmolLM3ForCausalLM con 3,08B parametros y una ventana de contexto maxima de 65.536 tokens. El modelo base webAI-Official/TwIL-LM3 se construye sobre HuggingFaceTB/SmolLM3-3B. Los tags del repositorio indican el uso de LoRA, model merging, Wise-FT (fine-tuning por ponderacion), reinforcement learning con GRPO y calibracion por iMatrix, aunque la informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset de pre-entrenamiento.

La cuantizacion es no lineal de tipo IQ* con proteccion de los tensores de embedding y de salida en Q8_0, calibrada con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, cadena de pensamiento matematica y codigo: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). El modelo se distribuye con un template de chat ChatML (Qwen, "thinking-ready") integrado en la cabecera del GGUF, con soporte para modo razonamiento mediante `enable_thinking` y para llamadas a herramientas.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y logica formal, con modo de cadena de pensamiento activable que agrega etiquetas think.
- Tool calling / function calling mediante formato `<tool_call>` con JSON de argumentos, y plantilla Jinja2 con seccion `# Tools`.
- Capacidad de agentes y razonamiento multi-paso, evidenciada por los benchmarks logicbench, cosqa y bbh_logic del modelo base.
- Razonamiento matematico y aritmetico (gsm8k, svamp, gsm_symbolic, math500, rudas_ood).
- Comprension de lectura (drop) y sentido comun (csqa, strategyqa).
- Instrucciones verificables (ifeval) y evaluacion de coherencia contextual (musr).
- Multilingue: limitado a ingles (etiqueta `en`).
- No se documentan capacidades de vision, audio ni modalidad mixta.

## Casos de uso
- Asistente local conversacional en ingles: el modelo mantiene conversaciones multi-turno con 65.536 tokens de contexto, lo que permite incorporar documentacion o historial extenso sin ventana de descarte.
- Atencion al cliente automatizada con 64K de contexto: puede sostener hilos largos con documentos de politicas o historial de incidencias dentro del prompt. La ventana amplia es el factor diferencial frente a modelos 3B con 8K.
- Razonamiento logico en pipelines de datos: los resultados en logicbench (0,7167 frente a 0,6467 de SmolLM3-3B) y bbh_logic (0,6633) indican uso viable para tareas de deduccion sistematica sobre tablas de reglas.
- Generacion de codigo asistida con llamadas a herramientas: el soporte de `<tool_call>` y Jinja2 permite integrarlo en agentes que delegan ejecucion a herramientas externas, aunque no se publican resultados de HumanEval.
- Resolucion de problemas matematicos en grado escolar: gsm8k 0,8733, svamp 0,8500 y math500 0,6900 permiten aplicaciones en tutoria o verificacion aritmetica con post-proceso.
- Extraccion de respuestas sobre passage (comprension lectora tipo DROP): drop 0,7467, adecuado para QA extractivo sobre textos largos en ingles.
- Despliegue en entornos sin GPU: como GGUF IQ4_XS con tamano de repo de 1,8 GB, permite inferencia local en portatiles via llama.cpp, Ollama o LM Studio.
- Instrucciones con formato verificable: ifeval 0,6433, servicio para generacion de respuestas con restricciones explicitas (JSON, listas, formato estricto), aunque con limitaciones frente a modelos mayores.

## Benchmarks y rendimiento
Los resultados publicados corresponden al modelo base TwIL-LM3 sin cuantizar, copiados por el autor del repositorio GGUF desde webAI-Official/TwIL-LM3. No se han publicado resultados de benchmarks de la version cuantizada IQ4_XS.

| Dataset | TwIL-LM3 | SmolLM3-3B base | Llama-3.2-3B | LFM2-2.6B | Qwen3-8B | gpt-oss-120b |
|---|---:|---:|---:|---:|---:|---:|
| gsm8k | 0,8733 | 0,8833 | 0,8300 | 0,8767 | 0,9567 | 0,9767 |
| svamp | 0,8500 | 0,8567 | 0,8200 | 0,9000 | 0,9400 | 0,9400 |
| gsm_symbolic | 0,7567 | 0,7633 | 0,8067 | 0,9767 | 0,8133 | 0,8467 |
| arc_cot | 0,8467 | 0,8400 | 0,7967 | 0,8667 | 0,9633 | 0,9667 |
| logicbench | 0,7167 | 0,6467 | 0,5733 | 0,6267 | 0,8567 | 0,8533 |
| strategyqa | 0,6500 | 0,6333 | 0,6533 | 0,6433 | 0,7400 | 0,7867 |
| drop | 0,7467 | 0,7000 | 0,6733 | 0,6900 | 0,8833 | 0,8500 |
| csqa | 0,7367 | 0,7067 | 0,7500 | 0,7433 | 0,8633 | 0,8367 |
| musr | 0,4957 | 0,4997 | 0,4932 | 0,4867 | 0,6301 | 0,6852 |
| mmlu_redux | 0,6667 | 0,6633 | 0,6000 | 0,7133 | 0,8500 | 0,9467 |
| ifeval | 0,6433 | 0,6767 | 0,7167 | 0,7300 | 0,8400 | 0,7900 |
| rudas_ood | 0,0365 | 0,0209 | 0,0733 | 0,0017 | 0,0468 | 0,0000 |
| bbh_logic | 0,6633 | 0,6667 | 0,5333 | 0,5713 | 0,6367 | 0,9980 |
| math500 | 0,6900 | 0,7000 | 0,4233 | 0,7133 | 0,6100 | 0,8433 |
| media macro (10 CoT) | 0,7339 | 0,7193 | 0,6997 | 0,7523 | 0,8493 | 0,8689 |
| media macro (14) | 0,6694 | 0,6612 | 0,6245 | 0,6814 | 0,7591 | 0,8086 |
| tok/s | 15.880 | 15.564 | 16.160 | 25.230 | 9.420 | 3.374 |
| longitud media generada | 482 | 626 | 510 | ~796 | ~1.931 | 801 |
| ans/s | 32,9 | 24,9 | 31,7 | ~31,7 | 4,9 | 4,2 |

La tabla completa del modelo base incluye tambien LFM2.5-8B-A1B (macro CoT 0,7884; macro 14 0,7378), no reproducida aqui por brevedad. El rendimiento de tok/s se midio sobre el modelo base, no sobre la cuantizacion IQ4_XS.

## Requisitos de hardware
- VRAM estimada para la cuantizacion IQ4_XS: aproximadamente 2 a 2,5 GB de pesos en memoria (el repositorio completo ocupa 1,8 GB y contiene archivos GGUF multiples; el modelo en IQ4_XS ronda 1,7-1,9 GB). Con KV cache para 65.536 tokens la VRAM se incrementa notablemente; para contextos de 8K-16K cabe en 4-6 GB.
- GPU recomendadas: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090 para contexto largo; A100 o H100 sobredimensionadas para este tamano.
- Si cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM para contextos moderados; en CPU con 8 GB de RAM es viable via llama.cpp con velocidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos documentados en la model card), y tambien vLLM o TGI para la version safetensors del modelo base.
- Latencia y throughput: no se proporcionan mediciones para la version GGUF. Los tok/s de la tabla (15.880 para TwIL-LM3) corresponden al modelo base y a la metodologia del benchmark del autor, no son extrapolables a IQ4_XS en hardware consumer.
- Sampling recomendado por el autor: temperature 0,6 y top_p 0,95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro 14 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| TwIL-LM3 (base) | 3,08B | 65.536 | 0,6694 | other | HF webAI-Official/TwIL-LM3 |
| TwIL-LM3-i1-GGUF | 3,08B | 65.536 | no publicado para la cuantizacion | other | HF ggufvault/TwIL-LM3-i1-GGUF |
| SmolLM3-3B | 3,08B | 65.536 (modelo fuente) | 0,6612 | no disponible en esta ficha | HF HuggingFaceTB/SmolLM3-3B |
| Llama-3.2-3B | ~3,2B | no disponible en esta ficha | 0,6245 | no disponible en esta ficha | HF Meta-Llama |
| LFM2-2.6B | 2,6B | no disponible en esta ficha | 0,6814 | no disponible en esta ficha | HF LiquidAI |
| Qwen3-8B | 8B | no disponible en esta ficha | 0,7591 | no disponible en esta ficha | HF Qwen |

TwIL-LM3 supera a SmolLM3-3B y Llama-3.2-3B en la media macro de 14 datasets, empatando con LFM2-2.6B. La comparativa de cuantizaciones equivalentes IQ4_XS de estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Idioma: solo ingles (etiqueta `en`); no se garantiza calidad en castellano ni en otros idiomas.
- Licencia "other" sin texto especifico en la informacion disponible: el uso comercial debe verificarse directamente en la ficha del modelo base antes de emplearlo en produccion.
- Riesgo de alucinacion: como cualquier modelo de 3,08B, con resultados medios en musr (0,4957) y mmlu_redux (0,6667); no indicado para tareas de conocimiento factual de alta precision sin verificacion.
- Rendimiento bajo en out-of-distribution: rudas_ood 0,0365 frente a 0,0733 de Llama-3.2-3B.
- Rendimiento en instrucciones estrictas: ifeval 0,6433, inferior al de SmolLM3-3B (0,6767) y Qwen3-8B (0,8400).
- No hay mediciones de calidad del cuantizado IQ4_XS frente al modelo base; se asume degradacion tipica de cuantizacion de 4 bits, mayor en tareas de razonamiento.
- La ventana nominal es de 65.536 tokens, pero el uso efectivo con KV cache en hardware consumer puede requerir reducir el contexto.
- El modelo activa por defecto `enable_thinking = true`, lo que anade etiquetas think a las respuestas y consume tokens adicionales; hay que desactivarlo si se busca menor latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia empirica de la comunidad sobre su uso.
- El recuento de parametros de la ficha de HF esta marcado como no verificado; el tamano de los pesos no debe inferirse de esa cifra.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/TwIL-LM3-i1-GGUF
- Repositorio K-quants alternativo: https://huggingface.co/ggufvault/TwIL-LM3-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/webAI-Official/TwIL-LM3
- Modelo de origen: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Benchmarks del modelo base: https://huggingface.co/webAI-Official/TwIL-LM3/resolve/main/benchmarks.jpg
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion mencionados: https://huggingface.co/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
