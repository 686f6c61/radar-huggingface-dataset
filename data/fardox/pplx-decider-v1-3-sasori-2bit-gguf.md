# FardoX/pplx-decider-v1.3-Sasori-2bit-GGUF

## Resumen

pplx-decider-v1.3-Sasori-2bit-GGUF es una cuantizacion no oficial en 2 bits del modelo perplexity-ai/pplx-decider-v1.3, publicada por el usuario FardoX. El modelo base es un derivado de Perplexity AI construido sobre Qwen/Qwen3.8-27B (licencia Apache-2.0), con 26.895.998.464 parametros totales. Esta version comprime las 400 capas lineales del modelo de texto y el embedding de tokens mediante codificacion vectorial de 2 bits, y excluye la torre de vision del GGUF resultante.

La relevancia de esta publicacion es doble: por un lado, demuestra la viabilidad de llevar un modelo de ~27B a menos de 8,1 GB de pesos en formato GGUF con un esquema de cuantizacion agresivo (IQ2_XXS, 2,0625 bits por peso en las matrices cuantizadas, 2,50 bpw sobre el archivo completo); por otro, el propio autor documenta que el artefacto no supera su control de calidad interno, con una concordancia top-1 del 94,61% frente al modelo en bf16 sobre 17.509 decisiones. Se trata, por tanto, de un artefacto de investigacion, no de un modelo listo para produccion.

El modelo esta orientado a tareas de decision y enrutamiento (tags decider, decision-model, conversational), no a generacion de texto general. La informacion disponible no detalla la naturaleza exacta de la tarea de decision ni el formato de salida esperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.8-27B; 400 capas lineales y embedding de tokens sustituidos por codigos vectoriales de 2 bits |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa -c 4096) |
| Tipos de cuantizacion | IQ2_XXS (2,0625 bpw) en 401 pesos; readout Q8_0; resto BF16/F32; 2,50 bpw sobre el archivo completo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo pplx-decider-v1.3-rapido-IQ2XXS.gguf, 8.019.326.048 bytes); codigos en antes_kd/ y depois_kd/ |

## Arquitectura y entrenamiento

El modelo base es un transformer de ~27B parametros derivado de Qwen/Qwen3.8-27B. La intervencion de esta ficha no reentrena el modelo: sustituye las 400 capas lineales del modelo de texto y el embedding de tokens por codigos vectoriales cuantizados a 2 bits, generados mediante los scripts code/vq.py y code/kd.py incluidos en el repositorio. La torre de vision queda fuera del GGUF, de modo que esta version es exclusivamente de texto.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es el esquema de cuantizacion vectorial con un readout en Q8_0 y el resto de pesos en BF16/F32, que permite mantener el archivo por debajo de 8,1 GB. El autor senala como causa probable de la perdida de calidad la aproximacion del paso por columna s_col (media por bloque) y el readout en Q8_0, aunque indica que no se ha aislado.

## Capacidades

- Decision y enrutamiento: el modelo esta disenado como decider, es decir, para producir decisiones o clasificaciones sobre una entrada conversacional.
- Triage y enrutamiento de herramientas: segun la model card, estas capacidades se mantienen razonablemente (Tools de 0,90 a 0,84; ToolRet/BFCL en torno al 95-100% de concordancia).
- Conversacion: etiquetado como conversational, aunque no se detalla el formato de turnos.
- Conocimiento y razonamiento: presentes pero muy degradados en esta cuantizacion (MMLU-Pro 58% y GPQA 53% de concordancia con el bf16, con n = 43 por benchmark y alta incertidumbre).
- Tool calling / function calling: no se documenta de forma explicita; el tag Tools sugiere evaluacion en tareas de seleccion de herramientas, no necesariamente function calling nativo.
- Capacidades de agente multi-paso: no disponible.
- Multilingue: no disponible.
- Vision: el modelo base podria incluir torre de vision, pero esta se excluye del GGUF, por lo que esta version no procesa imagenes.
- Modo thinking: no disponible.

## Casos de uso

- Enrutamiento de consultas en un pipeline RAG: usar el modelo como clasificador que decide a que indice o coleccion dirigir una consulta, aprovechando que el triage se mantiene con alta concordancia (ToolRet/BFCL 95-100%) pese a la cuantizacion.
- Triage de tickets de soporte: asignar categoria o cola a partir del texto de la incidencia; la tarea es de clasificacion corta y tolera la perdida de conocimiento general del modelo.
- Seleccion de herramienta en un orquestador de agentes: dado un conjunto de funciones disponibles y una peticion, elegir la mas adecuada; el tag Tools y los resultados de ToolRet respaldan este uso, aunque conviene validar con datos propios.
- Investigacion sobre cuantizacion extrema: el repositorio incluye codigos, resultados de calidad y scripts de evaluacion, lo que permite reproducir el estudio de concordancia top-1 frente a bf16 en un entorno controlado.
- Despliegue en CPU con memoria limitada: con un pico de RSS de 8,2-8,4 GB y llama.cpp en CPU, puede ejecutarse en maquinas sin GPU para tareas por lotes no interactivas.
- Filtrado o preclasificacion offline: procesar grandes volumenes de decisiones en cola durante la noche, donde latencias de 1 a 3 minutos por decision son aceptables.
- Prototipado de sistemas de decision sin GPU: validar la logica de un enrutador antes de invertir en hardware o en el modelo completo en bf16.

## Benchmarks y rendimiento

Calidad frente al modelo original en bf16 (n = 17.509 decisiones, 1.778 grupos):

| Metrica | Resultado |
|---|---|
| Concordancia top-1 con bf16 | 94,61% (IC 95%: 93,85-95,22) |
| Concordancia top-1 sin ACOS | 91,8% |
| Macro media sobre 42 benchmarks | 84,4% |
| Tools | 0,90 a 0,84 |
| ToolRet / BFCL | aproximadamente 95-100% |
| MMLU-Pro (concordancia) | 58% (n = 43, ruidoso) |
| GPQA (concordancia) | 53% (n = 43, ruidoso) |

Control interno de CPU (primeras 200 decisiones de una muestra congelada):

| Metrica | Resultado |
|---|---|
| Concordancia top-1 | 195/200 = 97,5% (Wilson 95% CI: 94,3-98,9) |
| Concordancia top-1 (400 decisiones) | 391/400 = 97,75% (IC 95%: 95,8-98,8) |
| KL media | 0,0061 |

Velocidad de prefill en CPU (Xeon 2,2 GHz, 4 vCPU, llama.cpp, n = 5 por celda):

| Hilos | ~170 tokens p50 | ~500 tokens p50 |
|---|---|---|
| 2 | 67,8 s | 193,3 s |
| 4 | 58,3 s | 175,0 s |
| 8 (4 vCPU) | 64,0 s | 184,9 s |

Throughput de prefill aproximado: 2,9 tokens/s (llama-bench pp512, 4 hilos: 2,95 t/s). Una decision tarda entre 1 y 3 minutos en este hardware. No se midieron velocidad en GPU ni en portatil.

## Requisitos de hardware

- VRAM estimada: no aplica para la ejecucion documentada, que es en CPU; el archivo GGUF ocupa 8.019.326.048 bytes (~8,0 GB) y el pico de RSS medido es de 8,2-8,4 GB.
- GPU recomendadas: no disponibles; el autor no midio rendimiento en GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de ~8 GB, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp con el commit ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e y la conversion/endpoint pplx_decider; comando de referencia: llama-server -m pplx-decider-v1.3-rapido-IQ2XXS.gguf -t 4 -c 4096 -b 4096 -ub 4096 -np 1 --no-cache-prompt. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: prefill de ~2,9 tokens/s en el hardware de referencia; 1-3 minutos por decision, lo que descarta uso interactivo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| pplx-decider-v1.3-Sasori-2bit-GGUF | 26,9B | no disponible | IQ2_XXS + Q8_0 | Apache-2.0 | Concordancia top-1 94,61% con bf16; artefacto de investigacion |
| perplexity-ai/pplx-decider-v1.3 (bf16) | no disponible | no disponible | bf16 | Apache-2.0 | Referencia de calidad; requiere mucho mas espacio |
| Qwen/Qwen3.8-27B | ~27B | no disponible | multiples | Apache-2.0 | Modelo base del que deriva el decider |

No se dispone de datos de benchmarks comparativos con otros modelos de decision de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el artefacto no supera su propio control de calidad: la concordancia global es del 94,61%, por debajo del umbral del 95% fijado antes de la ejecucion.
- Perdida severa de conocimiento y razonamiento: MMLU-Pro y GPQA caen al 58% y 53% de concordancia respectivamente, con muestras pequenas (n = 43) y alta incertidumbre.
- Los 9 desacuerdos del control interno presentan margenes pequenos en la referencia (0 a 0,225), lo que sugiere sensibilidad en decisiones ajustadas.
- Causa probable no aislada: aproximacion del paso por columna s_col (media por bloque) y readout en Q8_0.
- Sin torre de vision: no procesa imagenes.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento multilingue.
- Sin mediciones en GPU ni en portatil; el rendimiento en esos entornos es desconocido.
- No es interactivo en CPU: 1-3 minutos por decision en el hardware de referencia.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantias y desaconseja implicitamente el uso en produccion al tratarse de un artefacto de investigacion.
- No afiliado ni respaldado por Perplexity ni por Qwen; el autor pide consultar NOTICE y LICENSE.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FardoX/pplx-decider-v1.3-Sasori-2bit-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Modelo origen del base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revision del modelo base citada: 9c2ebb27470d3dec2ad7ab727727e40d142c7213
- Commit de llama.cpp usado: ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos.
