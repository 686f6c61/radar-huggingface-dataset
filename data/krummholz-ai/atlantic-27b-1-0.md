# krummholz-ai/Atlantic-27B-1.0

## Resumen

Atlantic 27B 1.0 es el modelo abierto insignia de Krummholz AI, un laboratorio con sede en Belfast, Maine. Se trata de un modelo multimodal (texto e imagen) de aproximadamente 27.000 millones de parametros que piensa antes de responder y que incorpora un kit de busqueda para contrastar informacion antes de especular. Los pesos se publican bajo licencia Apache 2.0, lo que permite ejecutarlos en hardware propio sin restricciones de uso comercial.

El modelo sustituye a Atlantic 27B v0.9 y a todas las ediciones anteriores de la familia, que quedan deprecadas pero no se eliminan de Hugging Face. Se distribuye principalmente en formato GGUF (con fichero de proyector de vision `mmproj`) y tambien en safetensors, con un total de 26.895.998.464 parametros en los pesos publicados (la model card declara 27.356.728.560 incluyendo vision). La longitud de contexto declarada en los metadatos GGUF es de 262.144 tokens, aunque el autor indica que en produccion lo ejecuta con `-c 32768`.

Su relevancia actual radica en la combinacion de tamano contenido (apto para una sola GPU de gama alta o varias consumer), licencia permisiva, capacidades multimodales y un rendimiento en matematicas y razonamiento que compite con modelos notablemente mayores, incluyendo un 82,5% en HMMT noviembre 2026, un conjunto de problemas celebrado despues de la fecha de corte de sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision con proyector `mmproj`); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (safetensors); 27.356.728.560 declarados en la model card (texto y vision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (metadatos GGUF); el autor opera con 32.768 |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M, usado en los benchmarks); safetensors en precision original |
| Idiomas soportados | Ingles declarado oficialmente; evaluado en MGSM en 11 idiomas (ingles, espanol, ruso, chino, aleman, thai, frances, japones, suajili, telugu, bengali) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (con `mmproj` para vision) |

## Arquitectura y entrenamiento

La informacion publicada no detalla la arquitectura interna mas alla de que se trata de un transformer multimodal con proyector de vision (`mmproj`) que acepta entradas de texto e imagen. El modelo deriva de un ajuste fino sobre Atlantic 27B v0.9, que a su vez es la base de la version 1.0. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares.

La innovacion mas destacable documentada es el modo de razonamiento (thinking) activado por defecto, junto con un kit de herramientas de busqueda propio de Krummholz que el modelo puede usar para verificar informacion antes de responder. El autor menciona una "release gate" de 832 preguntas en la que el modelo dio 751 respuestas correctas o abstenciones justificadas y cero respuestas incorrectas con exceso de confianza, lo que sugiere un entrenamiento orientado a la calibracion y la abstención. Tambien se realizo un escaneo de 2.793 ficheros de entrenamiento y evaluacion (10,9 millones de lineas) para verificar que HMMT noviembre 2026 no estaba contaminado.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto.
- Razonamiento matematico de competicion (HMMT, MATH-500, GSM8K) y aritmetica multilingue (MGSM).
- Comprension de imagenes mediante proyector de vision (`mmproj`), con pipeline image-text-to-text.
- Tool calling y uso de herramientas de busqueda integradas en el kit de Krummholz.
- Capacidad de abtencion justificada: el modelo puede declinar responder cuando no tiene certeza, segun la release gate del autor.
- Multilinguee en la practica: evaluado en 11 idiomas con MGSM, aunque la model card solo declara oficialmente ingles.
- Seguimiento de instrucciones formateadas (IFEval) y respuesta a preguntas de conocimiento general (MMLU-Pro).
- Compatible con endpoints estandar (tag `endpoints_compatible`) y con llama.cpp / llama-server.

## Casos de uso

- Razonamiento matematico asistido: resolucion de problemas de competicion y verificacion de calculos, aprovechando su 96,2% en MATH-500 y 82,5% en HMMT con thinking activado. Adecuado para tutoria y generacion de soluciones paso a paso.
- Analisis de documentos con imagenes: extraccion de datos de capturas, graficos o formularios escaneados combinando el proyector de vision con el contexto largo de hasta 262.144 tokens.
- Agentes con busqueda web: integracion del kit de herramientas de Krummholz para que el modelo consulte fuentes externas antes de responder, reduciendo alucinaciones en tareas de investigacion.
- Atencion al cliente multilinguee: conversaciones multi-turno con contexto largo y capacidad de responder en espanol, ruso, chino y otros idiomas evaluados en MGSM.
- Generacion y revision de codigo en pipelines: soporta tool calling y puede integrarse en flujos de CI/CD para revision de parches o generacion de tests, aunque su fuerte declarado son las matematicas y el razonamiento.
- Despliegue en hardware propio: al publicarse en GGUF y Apache 2.0, es apto para entornos con requisitos de soberania de datos, como analisis de documentos internos sin salida a la nube.
- Evaluacion de calibracion: su comportamiento de abtencion justificada lo hace util en sistemas donde una respuesta incorrecta con exceso de confianza es mas costosa que no responder.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el fichero Q4_K_M servido por `llama-server`, con las herramientas de Krummholz desactivadas salvo indicacion contraria.

| Benchmark | Resultado | Configuracion |
|---|---|---|
| HMMT noviembre 2026 | 82,5% (IC 95%: 73,0-90,5) | 63 problemas, 2 muestras; thinking on, tools off; temp 1.0, top_k 20, top_p 0.95; 32.768 tokens max. Conjunto held-out |
| MATH-500 | 96,2% (481/500) | thinking on; temp 1.0, top_k 20, top_p 0.95; 16.384 tokens; Math-Verify 0.9.0. Nivel 5: 91,0% |
| ARC-Challenge | 96,6% (1.132/1.172) | thinking off, greedy |
| GSM8K | 96,4% (1.272/1.319) | thinking off, greedy |
| MGSM (11 idiomas) | 90,3% (2.484/2.750) | thinking off, greedy. Ingles 97,6%, espanol 94,8%, ruso 94,4% |
| IFEval | 82,4% estricto prompt-level (446/541); 86,1% laxo; 88,0% estricto instruction-level | thinking off, greedy |
| MMLU-Pro (muestra de 980 preguntas) | 78,1% (765/980) | thinking off, greedy |

Comparativa publicada por el autor (cifras externas segun cada desarrollador, salvo marcas H de Stanford HELM y V de vals.ai):

| Modelo | MMLU-Pro | MATH-500 | GSM8K | IFEval | MGSM |
|---|---|---|---|---|---|
| Atlantic 27B 1.0 | 78,1 | 96,2 | 96,4 | 82,4 | 90,3 |
| Gemma 4 31B | 85,2 | - | - | - | - |
| Gemma 3 27B | 67,5 | 89,0 (a) | 95,9 | 90,4 | - |
| OLMo 3.1 32B Think | - | 96,2 (b) | - | 93,8 | - |
| Mistral Small 3.2 24B | 69,1 | 69,4 (a) | - | - | - |
| Phi-4-reasoning-plus (14B) | 76,0 | - | - | 84,9 | - |
| Nemotron 3 Nano 30B-A3B | 78,3 | - | - | - | - |
| gpt-oss-20b | 74,0 H | 94,2 V | - | 73,2 H | - |
| gpt-oss-120b | 79,5 H | 94,8 V | - | 83,6 H | - |
| Llama 3.3 70B | 68,9 | 77,0 (a) | - | 92,1 | 91,1 |

(a) MATH completo (5.000 problemas), no MATH-500. (b) La model card indica "MATH". Las cifras de Atlantic son ejecuciones propias sobre el GGUF Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, el fichero ronda los 16-18 GB, por lo que cabe en una GPU de 24 GB (RTX 3090, RTX 4090, A10G). En precision completa (safetensors) requeriria aproximadamente 54 GB en BF16, es decir, una A100 80 GB o dos GPU de 24-48 GB.
- El fichero de vision `mmproj` anade unos pocos cientos de MB adicionales.
- GPU recomendadas: RTX 4090 o 3090 para cuantizaciones Q4/Q5; A100 40/80 GB o H100 para BF16 y contextos largos.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizacion Q4_K_M y contexto moderado. Para contextos cercanos a 32.768 tokens conviene vigilar el uso de KV cache.
- Opciones de despliegue: llama.cpp / `llama-server` (usado por el autor en los benchmarks), Ollama, vLLM (previa conversion a safetensors), TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo indica que ejecuta con `-c 32768` y que los benchmarks se midieron sobre Q4_K_M en `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | MATH-500 | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Atlantic 27B 1.0 | ~27B | 262.144 (operado a 32.768) | 78,1 | 96,2 | 82,4 | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Gemma 3 27B | 27B | no disponible | 67,5 | 89,0 (MATH completo) | 90,4 | Gemma license | Hugging Face |
| OLMo 3.1 32B Think | 32B | no disponible | no disponible | 96,2 | 93,8 | no disponible | Hugging Face |
| Mistral Small 3.2 24B | 24B | no disponible | 69,1 | 69,4 (MATH completo) | no disponible | no disponible | Hugging Face |
| gpt-oss-120b | 120B | no disponible | 79,5 (HELM) | 94,8 (vals.ai) | 83,6 (HELM) | no disponible | Hugging Face |

Atlantic 27B 1.0 destaca por su MATH-500 empatado con OLMo 3.1 32B Think y por ser el unico de la tabla con licencia Apache 2.0 explicita y contexto declarado de 262.144 tokens. Su punto debil es IFEval, donde Gemma 3 27B, OLMo 3.1 32B Think, Phi-4-reasoning-plus, gpt-oss-120b y Llama 3.3 70B lo superan.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado mayoritariamente en ingles, es probable un sesgo linguistico y cultural hacia ese idioma.
- Riesgo de alucinacion: el autor afirma cero respuestas incorrectas con exceso de confianza en su release gate de 832 preguntas, pero esto es una metrica interna no verificable de forma independiente. Los resultados de SimpleQA sin herramientas se remiten a la seccion de limitaciones de la model card original, no incluida aqui.
- Contexto: aunque los metadatos GGUF declaran 262.144 tokens, el autor opera con 32.768; el rendimiento mas alla de esa ventana no esta validado.
- Idioma: la model card solo declara oficialmente ingles, pese a los buenos resultados en MGSM en 11 idiomas. Para produccion en espanol conviene validar empiricamente.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos del kit de herramientas de busqueda de Krummholz, que podria tener condiciones propias.
- Benchmarks: las cifras de Atlantic se midieron sobre Q4_K_M, no sobre pesos completos, y la comparativa mezcla fuentes y configuraciones distintas (marcas H y V), por lo que no es una comparacion head-to-head.
- Modelo muy reciente (diciembre de 2026) y con cero descargas y cero likes en Hugging Face en el momento de la consulta: escasa validacion comunitaria independiente.
- IFEval por debajo de competidores directos: puede requerir prompting cuidadoso para tareas de seguimiento estricto de instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/krummholz-ai/Atlantic-27B-1.0
- Notas de release: https://krummholz.ai/field-notes/atlantic-1-0/
- Model card en krummholz.ai: https://krummholz.ai/llms/model-cards/atlantic-1-0/
- Modelo hermano Atlantic Lite 4B 1.0: https://huggingface.co/krummholz-ai/Atlantic-Lite-4B-1.0
- Modelo base Atlantic 27B v0.9: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Gemma 3 technical report (referencia comparativa): https://arxiv.org/abs/2503.19786
- OLMo 3.1 32B Think: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Mistral Small 3.2 24B: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Phi-4-reasoning-plus: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Nemotron 3 Nano 30B-A3B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Gemma 4 model card: https://ai.google.dev/gemma/docs/core/model_card_4
