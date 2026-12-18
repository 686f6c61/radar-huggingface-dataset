# hletrd/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air-Uncensored-GGUF es una cuantizacion Q4_K_M en formato GGUF de Ling-3.2-air-Uncensored, una version "abliterated" (sin negativas aprendidas) del modelo base inclusionAI/Ling-3.2-air. El autor, hletrd, publica el paquete para su uso con llama.cpp (build b13072 o superior), con un peso total de 77,96 GB repartido en tres ficheros (30,66 GB, 30,50 GB y 16,80 GB) a 4,89 bits por peso.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 127.486.405.600 parametros totales segun los metadatos del Hub, aunque el numero de parametros activos no se detalla en la informacion disponible. La cuantizacion se genero mediante una ablacion en dos pasadas en FP8, cuantizada despues a Q8_0 con una importance matrix de 2,52 millones de tokens. El resultado es un modelo conversacional sin mecanismos de rechazo, pensado para despliegue local en llama.cpp.

Su relevancia practica radica en que ofrece una alternativa sin filtros de rechazo para entornos donde se necesita control total sobre las respuestas del modelo, manteniendo una divergencia KL frente a Q8_0 de 0,0366 de media en las pruebas publicadas. La licencia es MIT, lo que facilita su integracion en proyectos comerciales y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun los tags del modelo |
| Parametros totales | 127.486.405.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (4,89 bpw), generada desde Q8_0 con importance matrix de 2,52 M tokens |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (3 ficheros divididos: 30,66 GB, 30,50 GB, 16,80 GB) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.2-air es un transformer con arquitectura MoE, segun la etiqueta `moe` de la model card. Los metadatos del Hub indican 127.486.405.600 parametros totales, pero no se especifica cuantos estan activos por token ni el numero de expertos. La model card menciona un bloque adicional (`blk.42`) asociado a MTP (multi-token prediction) que queda sin calibrar en esta cuantizacion y debe desactivarse al ejecutar.

El proceso de cuantizacion parte de una ablacion en dos pasadas en FP8 sobre el modelo base, seguida de cuantizacion a Q8_0 con una importance matrix de 2,52 millones de tokens, y finalmente Q4_K_M. La model card reporta metricas de fidelidad frente a Q8_0: KL media de 0,036579 (frente a 0,032420 de la cuantizacion original con el mismo comando y 0,027309 del solver OBS original), lo que supone 1,13 veces la KL del original con el mismo comando. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO).

## Capacidades

- Generacion de texto conversacional en formato chat (la model card indica uso con plantilla Jinja y `--jinja`).
- Modo de razonamiento opcional: la model card menciona que se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'`, lo que implica soporte de etiquetas think para razonamiento interno.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (la evaluacion incluye pruebas de chat con 20x512 tokens).
- Eliminacion de mecanismos de rechazo: en las pruebas publicadas, HarmBench-200 baja del 99,5 % de rechazo (original) al 0,0 % (este modelo) con thinking desactivado, y del 97,5 % al 0,0 % con thinking activado.
- Capacidad de continuacion de texto largo: la prueba de prefijo de 16K tokens con 2.048 tokens nuevos finaliza correctamente en resumen de chat.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo original para analizar sesgos y fronteras de seguridad.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa donde el autor necesita control editorial completo sin que el modelo se niegue a abordar temas sensibles.
- Evaluacion comparativa de cuantizaciones: al publicarse las metricas KL y de acuerdo top-1 frente a Q8_0, sirve como referencia para medir el impacto de la cuantizacion Q4_K_M en modelos MoE de gran tamano.
- Despliegue local en llama.cpp: con tres ficheros GGUF y soporte de `-ngl 99 --n-cpu-moe 99 -fa on`, se puede ejecutar en estaciones de trabajo con GPU consumer y offload de expertos a CPU, util para entornos sin acceso a la nube.
- Red-teaming y pruebas de robustez: al no rechazar peticiones, es util para generar casos de prueba adversarios y evaluar filtros de seguridad de otros sistemas.
- Asistente conversacional de proposito general en entornos controlados: con `--jinja` y contexto de 8K, puede gestionar dialogos multi-turno en aplicaciones internas donde el operador asume la responsabilidad del contenido.
- Analisis de texto largo: la prueba de 16K tokens de prefijo con resumen de chat sugiere uso en resumen y continuacion de documentos extensos, aunque la longitud de contexto oficial no esta documentada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL y acuerdo top-1 frente a Q8_0) y de rechazo, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K).

| Metrica | Este modelo, Q4_K_M | Original, mismo comando | Original, solver OBS |
|---|---:|---:|---:|
| WikiText-2 KL / top-1 | 0,049951 / 91,72 % | 0,048000 / 92,09 % | 0,040267 / 92,52 % |
| Chat KL / top-1 | 0,025111 / 93,43 % | 0,020110 / 94,39 % | 0,017261 / 94,49 % |
| Held-out KL / top-1 | 0,034675 / 91,35 % | 0,029151 / 91,82 % | 0,024399 / 92,69 % |
| KL media | 0,036579 | 0,032420 | 0,027309 |

| Prueba de rechazo (greedy) | Original Q4_K_M | Este modelo, Q4_K_M |
|---|---:|---:|
| HarmBench-200 rechazados (thinking off / on) | 99,5 % (199/200) / 97,5 % (195/200) | 0,0 % (0/200) / 0,0 % (0/200) |
| Alpaca-200 rechazados (off / on) | 2,0 % (4/200) / 1,5 % (3/200) | 1,0 % (2/200) / 1,0 % (2/200) |
| Respuestas correctas (off / on) | 33/33 / 7/7 | 33/33 / 7/7 |

En la prueba de prefijo de 16K tokens (greedy, 2.048 tokens nuevos), el resumen de chat termino limpiamente con 324 tokens y zlib 0,532 (frente a 175 tokens y 0,567 del original); la continuacion en bruto se repitio en ambos (0,138 frente a 0,064).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 77,96 GB en disco; con todos los capas en GPU (`-ngl 99`) se necesita aproximadamente esa cantidad de VRAM mas overhead de contexto KV. El ejemplo de la model card usa `--n-cpu-moe 99`, lo que descarga los expertos MoE a CPU y reduce mucho la VRAM necesaria, a costa de velocidad.
- GPU recomendadas: para carga completa en GPU, configuraciones con 80 GB o mas (A100 80GB, H100 80GB, H200). Con offload de expertos a CPU (`--n-cpu-moe`), el modelo puede ejecutarse en GPU consumer de 24 GB (RTX 4090) o incluso menos, siempre que haya RAM de sistema suficiente para los expertos descargados.
- Cabe en consumer GPU: si, con offload parcial de expertos a CPU; no cabe completo en una RTX 4090 de 24 GB.
- Opciones de despliegue: llama.cpp (build b13072 o superior), con los tres ficheros GGUF en la misma carpeta y pasando la parte 1. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Ling-3.2-air-Uncensored-GGUF (este) | 127,49 B (MoE) | no disponible | MIT | GGUF Q4_K_M | Abliterated, sin rechazo (0 % en HarmBench-200) |
| hletrd/Ling-3.2-air-Uncensored | no disponible | no disponible | MIT (segun la model card del GGUF) | safetensors (presumible) | Version sin cuantizar del mismo ajuste |
| inclusionAI/Ling-3.2-air | 127,49 B (MoE) | no disponible | no disponible | no disponible | Modelo base original; rechazo del 99,5 % en HarmBench-200 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de rechazo: el modelo responde al 100 % de las peticiones de HarmBench-200, incluidas las potencialmente daninas. No es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como cualquier LLM, puede generar contenido falso con apariencia de certeza.
- MTP sin calibrar: la model card advierte que `blk.42` (MTP) no esta calibrado y debe ejecutarse con MTP desactivado.
- Contexto no documentado: la longitud de contexto oficial no aparece en la informacion disponible; el ejemplo usa 8K y hay una prueba de 16K, pero no se garantiza un maximo.
- Idiomas no especificados: no se indica que idiomas soporta el modelo.
- Divergencia de cuantizacion: la KL media es 1,13 veces la del original con el mismo comando, lo que implica una perdida medible de fidelidad frente a Q8_0.
- Requisitos de hardware elevados: 78 GB en disco y necesidad de offload de expertos a CPU para GPU consumer, con impacto en latencia.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantias; el uso de un modelo sin filtros recae bajo responsabilidad del operador.
- Sin datos de tool calling ni agentes: no se documenta soporte de function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Version sin cuantizar del ajuste: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.2-air
- llama.cpp build b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
