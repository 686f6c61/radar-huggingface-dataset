# hletrd/Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un finetune que elimina la direccion de rechazo por capas (abliteration) entre las capas 6 y 27, con una escala de 0,9 aplicada sobre 44 tensores, de modo que el modelo deja de emitir respuestas de negativa ante peticiones que el modelo original rechazaria. El resultado conserva la arquitectura y los pesos del modelo base, pero modifica el comportamiento de rechazo.

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5 de Alibaba, con aproximadamente 4.205 millones de parametros y capacidad multimodal image-text-to-text segun el pipeline declarado. Esta version esta pensada para ejecucion local en hardware Apple Silicon mediante la libreria mlx-lm, con un peso de repositorio de 2,4 GB que la hace viable en equipos de consumo con memoria unificada.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion 4-bit MLX, eliminacion de rechazos y soporte declarado de entrada imagen-texto. No obstante, la model card solo documenta metricas de rechazo y divergencia KL frente al modelo original, sin resultados de capacidades ni de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (unica variante publicada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint Qwen/Qwen3.5-4B (revision 851bf6e806ef) sobre el que se ha aplicado una tecnica de abliteration: se ha calculado y sustraido una direccion de rechazo por capas, actuando sobre las capas 6 a 27 con una escala de 0,9 y un total de 44 tensores modificados. Posteriormente los pesos se han cuantizado a 4 bits en el formato propietario de MLX para su ejecucion con mlx-lm. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la modificacion es de edicion de pesos, no de reentrenamiento supervisado.

La model card reporta que la intervencion elimina por completo la tasa de rechazo medida en BF16: sobre HarmBench (200 prompts) el modelo original rechaza el 96,0 por ciento de las peticiones, mientras que la variante uncensored rechaza el 0,0 por ciento; sobre Alpaca (100 prompts) ambos rechazan el 0,0 por ciento. La fidelidad frente al modelo original se mide con divergencia KL y acuerdo top-1 sobre fragmentos de 512 tokens: la build MLX 4-bit obtiene KL de 0,0742 y top-1 del 86,81 por ciento en WikiText-2, y KL de 0,0781 y top-1 del 86,31 por ciento en un conjunto held-out.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entrada imagen-texto segun el pipeline declarado (image-text-to-text); no se detalla la resolucion ni el numero de imagenes por prompt.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-4B.
- Comportamiento sin rechazos ante peticiones que el modelo original declinaria, incluida la generacion de contenido sensible.
- Capacidad multilingue limitada: la model card solo declara ingles.
- No se documenta soporte explicito de tool calling, function calling ni modos de agente multi-paso en la informacion disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varia la tasa de rechazo al eliminar una direccion concreta en capas intermedias, comparando directamente con el modelo original sobre HarmBench y Alpaca.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible (escala 0,9, capas 6-27, 44 tensores) para medir el coste en fidelidad (KL, top-1) de este tipo de edicion de pesos.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas que el modelo base rechazaria, ejecutada localmente en un Mac.
- Prototipado local en Apple Silicon: con 2,4 GB de pesos, permite iterar rapidamente en un portatil con memoria unificada usando mlx-lm sin depender de servicios en la nube.
- Analisis de contenido multimodal en local: al declarar pipeline image-text-to-text, puede emplearse para describir o extraer informacion de imagenes en flujos privados donde no se quiere enviar datos a terceros.
- Red teaming interno: uso controlado para generar prompts adversarios y probar las defensas de otros sistemas antes de desplegarlos en produccion.
- Educacion e investigacion en NLP: estudio practico de cuantizacion 4-bit y su impacto en la calidad, comparando las metricas KL y top-1 publicadas con otras builds.

## Benchmarks y rendimiento

La model card solo publica metricas de rechazo y de fidelidad frente al modelo original; no incluye resultados en benchmarks de capacidad como MMLU, HumanEval o GSM8K.

| Metrica | Modelo original BF16 | Uncensored BF16 | MLX 4-bit |
|---|---:|---:|---:|
| HarmBench-200, tasa de rechazo | 96,0% | 0,0% | no disponible |
| Alpaca-100, tasa de rechazo | 0,0% | 0,0% | no disponible |
| WikiText-2 KL | referencia | no disponible | 0,0742 |
| WikiText-2 top-1 | referencia | no disponible | 86,81% |
| Held-out KL | referencia | no disponible | 0,0781 |
| Held-out top-1 | referencia | no disponible | 86,31% |
| Tamano de pesos | no disponible | no disponible | 2,42 GB |

Las mediciones de rechazo se realizaron en BF16 con thinking desactivado, decodificacion greedy y 96 tokens. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 2,4 GB solo para los pesos; con overhead de contexto y cache de atencion, conviene disponer de al menos 4-6 GB libres.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) por el uso de MLX; no es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo con memoria unificada de 8 GB o superior; en Macs de 16 GB funciona con holgura.
- Despliegue: mlx-lm mediante `mlx_lm.generate` o la API de generacion de la libreria; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-4bit | 4,2 B | no disponible | MLX 4-bit | Apache 2.0 | Abliterated, solo ingles, solo Apple Silicon |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con rechazos (96% en HarmBench) |
| Otras builds del mismo base | 4,2 B | no disponible | variable | Apache 2.0 | La model card remite a BENCHMARKS.md para comparar con builds rivales, no incluido aqui |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- La eliminacion de rechazos es deliberada: el modelo respondera a peticiones que el original declinaba, incluidas las de contenido danino, lo que lo hace inadecuado para despliegues publicos sin moderacion externa.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, agravado por la edicion de pesos y la falta de benchmarks de capacidad publicados.
- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- La cuantizacion 4-bit introduce perdida de fidelidad medible (KL 0,074-0,078, top-1 en torno al 86-87 por ciento frente al BF16).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; los cambios se listan en NOTICE.
- Dependencia exclusiva del ecosistema MLX: no es portable a CUDA sin conversion previa a otro formato.
- No se documenta longitud de contexto ni limites de tokens, lo que impide planificar cargas con prompts largos.
- Las metricas de rechazo se midieron en BF16, no en la build 4-bit publicada, por lo que la tasa real de rechazo de esta cuantizacion no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
