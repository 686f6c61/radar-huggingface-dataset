# expedient-ai/CTRL-0.6B

## Resumen

CTRL-0.6B es un modelo de generacion de texto especializado en soporte empresarial con recuperacion aumentada (RAG), desarrollado por expedient-ai. Se construye como un fine-tuning QLoRA sobre Qwen3-0.6B, con cerca de 596 millones de parametros, y su proposito es responder preguntas de atencion al cliente fundamentando las respuestas en pasajes recuperados de una base de conocimiento revisada de 939 pasajes. Su relevancia radica en que demuestra que un modelo de menos de 600 millones de parametros puede alcanzar una fidelidad numerica alta cuando recibe contexto recuperado, y que puede ejecutarse integramente en el navegador con un GGUF Q4_K_M de 378 MB.

El modelo forma parteES de una familia mas amplia: existe una version mayor, CTRL-2B, con una compuerta de abstencion calibrada, mientras que esta version de 0.6B depende unicamente de una instruccion en el prompt para abstenerse. La model card documenta de forma exhaustiva el origen de cada metrica mediante ficheros de linaje y mediciones con hashes.

La propuesta encaja en escenarios de despliegue en el borde (edge) y de privacidad: al ejecutarse en el cliente, no requiere enviar consultas a un servidor. El modelo no es un asistente generalista, sino una pieza de un pipeline de soporte con recuperacion, y su evaluacion se centra en la recuperacion de cifras y datos exactos mas que en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tuning QLoRA sobre Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 378 MB); adaptador LoRA en safetensors; NF4 double-quant durante el entrenamiento |
| Idiomas soportados | no disponible en la model card (el corpus y las herramientas de recuperacion son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), GGUF (Q4_K_M para navegador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y se adapta mediante QLoRA con rango 16 y alpha 32, learning rate 2e-4 con decaimiento coseno, batch efectivo de 16 y 4 epocas, lo que supone 211 pasos de entrenamiento (unos 14 minutos en una RTX 4050 Laptop de 6 GB). Se usa cuantizacion NF4 con doble cuantizacion y computo en bf16. La supervision es solo sobre turnos del asistente, en formato Qwen ChatML con un bloque think vacio, es decir, el modelo no genera razonamiento explicito.

El corpus de entrenamiento consta de 939 filas de pregunta-respuesta: 257 revisadas por el equipo y 682 promovidas mediante verificacion automatica de paginas fuente. La recuperacion del demo usa embeddings precalculados con BAAI/bge-small-en-v1.5 (pooling CLS, normalizacion L2), de modo que el navegador solo ejecuta un producto escalar. La model card documenta tambien dos estudios de inyeccion de conocimiento: un sidecar de memoria condicional tipo Engram (arXiv:2601.07372), que no alcanzo el umbral de mejora fijado y degradaba capacidades generales, y un reentrenamiento IAR (arXiv:2608.20281).

## Capacidades

- Generacion de texto conversacional orientada a soporte, con respuestas fundamentadas en pasajes recuperados.
- Recuperacion de cifras y datos exactos cuando recibe contexto: 96,2% de recall y 100% de precision en el conjunto de 26 preguntas con pasajes recuperados.
- Abstencion mediante instruccion en el prompt del sistema (sin compuerta calibrada en esta version).
- Ejecucion en navegador mediante llama.cpp WASM (wllama 2.3.1) con el GGUF Q4_K_M.
- Integracion con un pipeline de recuperacion basado en bge-small-en-v1.5 y un indice de 939 pasajes.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente en el navegador: el modelo se ejecuta en la pestana del usuario con el GGUF de 378 MB, de modo que las consultas no salen del dispositivo; adecuado para entornos con requisitos de privacidad o sin backend.
- Preguntas frecuentes con datos exactos: en escenarios donde la respuesta correcta depende de cifras (precios, plazos, numeros de referencia), el modelo con pasajes recuperados recupera el 96,2% de las cifras de referencia, lo que lo hace apto para respuestas factuales acotadas.
- Asistente de soporte de primer nivel: con el pipeline de recuperacion sobre la base de 939 pasajes, puede resolver consultas cubiertas por el corpus sin escalar a un humano.
- Demo y prototipado rapido: su tamano permite iterar en una GPU de consumo (RTX 4050 de 6 GB) y desplegar una demo web sin infraestructura dedicada.
- Filtrado y derivacion con abstencion: mediante la instruccion ABSTAIN del prompt, puede declinar responder cuando la pregunta queda fuera del corpus, aunque sin garantia calibrada.
- Despliegue en entornos con recursos limitados: cualquier build de llama.cpp ejecuta el GGUF, lo que permite integrarlo en dispositivos de borde o en aplicaciones de escritorio.

## Benchmarks y rendimiento

| Prueba | Recall | Precision |
|---|---|---|
| Qwen3-0.6B base, closed-book (26 preguntas) | 0,692 | no disponible |
| CTRL-0.6B, closed-book (26 preguntas) | 0,692 | 0,846 |
| Qwen3-0.6B base, closed-book (94 preguntas) | 0,713 | 0,776 |
| CTRL-0.6B, closed-book (94 preguntas) | 0,713 | 0,776 |
| CTRL-0.6B, open-book con pasajes (26 preguntas) | 0,962 | 1,000 |

Otras metricas documentadas: hit@3 de recuperacion de 26/26 (rango medio del gold 0,0) y 94/94 sobre el indice completo de 939 pasajes; tasa de acierto en una sonda de 40 items de 0,775; perplejidad en WikiText-2 de 26,92; tasa de numeros inventados fuera de dominio de 0,278. La decodificacion fue greedy. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador: GGUF Q4_K_M de 378 MB, ejecutable con llama.cpp WASM (wllama 2.3.1).
- Inferencia en GPU: el modelo completo en bf16 ocupa aproximadamente 1,2 GB de VRAM; en Q4_K_M, unos 0,4 GB.
- Entrenamiento: QLoRA completado en unos 14 minutos en una RTX 4050 Laptop de 6 GB.
- Cabe en cualquier GPU de consumo moderna e incluso en CPU; no requiere A100 ni H100.
- Opciones de despliegue: llama.cpp, wllama (navegador), y cualquier runtime compatible con GGUF; el adaptador PEFT puede cargarse con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| CTRL-0.6B | 596 M | no disponible | Soporte RAG, navegador | Apache 2.0 |
| CTRL-2B | no disponible | no disponible | Soporte RAG con compuerta de abstencion calibrada (umbral Lens 0,74) | no disponible |
| Qwen3-0.6B | 0,6 B | no disponible | Modelo base generalista | no disponible |

CTRL-2B supera a esta version en el conjunto de 26 preguntas closed-book (recall 0,772 y precision 0,865 frente a 0,692 y 0,846) y anade una compuerta de abstencion calibrada. Qwen3-0.6B es el modelo base, con el mismo recall closed-book que CTRL-0.6B pero sin la adaptacion al dominio de soporte.

## Limitaciones y advertencias

- El modelo no supera a su base en closed-book: la mejora depende de recibir pasajes recuperados; sin recuperacion, el recall es identico al de Qwen3-0.6B.
- La abstencion es solo por instruccion en el prompt; no hay compuerta de confianza calibrada para esta version, y el umbral documentado para CTRL-2B no es transferible.
- Tasa de numeros inventados fuera de dominio de 0,278, lo que indica riesgo de alucinacion factual fuera del corpus.
- El corpus y las herramientas de recuperacion estan en ingles; no se documentan idiomas soportados.
- El estudio de memoria condicional Engram mostro degradacion de capacidades generales y corrupcion de conocimiento previo en variantes agresivas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y su uso en produccion exige validacion propia del pipeline de recuperacion.
- No dispone de tool calling ni de razonamiento multi-paso documentados; no es adecuado como agente generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-0.6B
- Demo en navegador: https://huggingface.co/spaces/expedient-ai/ctrl-0.6b-demo
- GGUF Q4_K_M: https://huggingface.co/expedient-ai/CTRL-0.6B/resolve/main/ctrl-06b-v1-q4_k_m.gguf
- CTRL-2B: https://huggingface.co/expedient-ai/CTRL-2B
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Fichero de linaje: https://huggingface.co/expedient-ai/CTRL-0.6B/blob/main/LINEAGE.json
- Mediciones: https://huggingface.co/expedient-ai/CTRL-0.6B/blob/main/MEASUREMENTS.md
- Estudio Engram: https://huggingface.co/expedient-ai/CTRL-0.6B/blob/main/ENGRAM.md
- Paper Engram (arXiv:2601.07372): https://arxiv.org/abs/2601.07372
- Paper IAR (arXiv:2608.20281): https://arxiv.org/abs/2608.20281
