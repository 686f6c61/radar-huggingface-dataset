# BH-Language-AI/bh-llm-1-7b

## Resumen

BH-LLM-Basic-1-9B v2.0 es un modelo de lenguaje especializado en function calling y flujos de agente, derivado por fine-tuning del modelo base Qwen/Qwen3.5-9B (licencia Apache-2.0). Lo desarrolla el colectivo BH-Language-AI (vinculado a Kolektiv d.o.o. y Gamatrade d.o.o.) con el objetivo de cubrir bosnio, croata y serbio (bs/hr/sr) junto con ingles en tareas de seleccion y ejecucion de herramientas. El repositorio publica el merge completo en bf16 del adaptador joint08 sobre el modelo base, ademas de una cuantizacion Q8_0 en GGUF pensada como opcion de produccion para CPU.

El modelo tiene 9.409.813.744 parametros reales (segun los safetensors) y un tamano de repositorio de 37,9 GB, que incluye el peso completo en bf16 (18,8 GB), el GGUF Q8 (unos 9,5 GB) y una copia de respaldo Q8 gold06. La model card lo presenta explicitamente como un modelo de agente con formato de llamada a herramienta en XML (`<tool_call>`), no como un chatbot de proposito general. Su interes actual radica en que aborda un nicho poco cubierto, el de los idiomas del espacio bosnio-croata-serbio con soporte de tool calling, y publica metricas de un arnes de evaluacion propio (AgentMujo-Bench) con la advertencia de que parte de ellas no son reproducibles desde los ficheros publicados.

La relevancia practica esta en su posicionamiento como modelo de 9B con requisitos de hardware moderados y licencia permisiva, lo que permite desplegarlo en produccion con vLLM o llama.cpp sin restricciones comerciales. La contrapartida es que su rendimiento esta optimizado para el bucle de agente y no para conversacion general, y que el autor reconoce limitaciones de calibracion (confianza 0,8) y la ausencia del perfil de razonamiento extendido en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B); no se detalla en la model card |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (peso completo), Q8_0 (GGUF, ~9,5 GB por fichero) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en el commit `c20223623` y se obtiene mediante SFT sobre un adaptador (joint01 a joint08) seguido de una fase de DPO. El entrenamiento se realizo en el superordenador LUMI con aceleradores MI250X, con un conjunto de datos denso en dialectos del espacio bosnio-croata-serbio. El merge final se aplica con `peft.merge_and_unload` directamente sobre el modelo base, generando un safetensors completo sin PEFT. La cuantizacion a Q8_0 se realiza con llama.cpp y el autor confirma el congelado de joint08 el 22 de noviembre de 2026.

La innovacion tecnica principal no esta en la arquitectura (que hereda la del modelo base) sino en el formato de interaccion: llamadas a herramienta en XML mediante `<tool_call>`, con un perfil de prompt de produccion por defecto. El autor senala que el SFT denso en dialectos alcanzo un techo y que el formato funciona incluso con el prompt por defecto. Los intentos posteriores (joint09 a joint15, con micro-deltas de DPO y SFT) fueron rechazados por no mantener la precision en la seleccion de herramientas, lo que indica una convergencia delicada en esta tarea.

## Capacidades

- Generacion de texto en bosnio, croata, serbio e ingles.
- Function calling con formato XML `<tool_call>`, orientado a la seleccion y ejecucion de herramientas en bucles de agente.
- Razonamiento multi-paso dentro de un bucle de agente con verificacion intermedia.
- Soporte de agentes para tareas de automatizacion con herramientas externas.
- Capacidades multilingues limitadas a los cuatro idiomas declarados (bs, hr, sr, en).
- Razonamiento matematico basico (GSM8K estricto 0,845 en la evaluacion v08).
- Seguimiento de instrucciones (IFEval p-strict 0,730 en v08).
- No incluye vision, audio ni perfil de razonamiento extendido en esta version.

## Casos de uso

- Atencion al cliente en bosnio, croata y serbio: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas de consulta de pedidos o estado de cuenta, aprovechando su entrenamiento en dialectos y su formato de tool calling estable.
- Automatizacion de back-office con agentes: integrado en un bucle con verificacion obligatoria, permite encadenar acciones como consultar bases de datos, generar documentos o actualizar registros, con una tasa declarada de exito de tarea de 0,952 en el arnes del autor.
- Asistentes de soporte tecnico interno: el modelo selecciona la herramienta adecuada (busqueda en knowledge base, escalado a ticket) con una precision de seleccion de herramienta de 0,912 en el bucle de evaluacion.
- Procesamiento de formularios y extraccion de datos estructurados: mediante function calling puede mapear texto libre a esquemas JSON definidos por herramientas, util en pipelines de digitalizacion en idiomas del espacio BCS.
- Despliegue en CPU o entornos sin GPU: la version Q8_0 GGUF de unos 9,5 GB permite ejecutar el modelo en servidores sin acelerador, adecuado para picos de carga o entornos de desarrollo.
- Generacion de codigo asistida en ingles: con un 96,7 % en el golden set ingles y soporte de tool calling, puede integrarse en pipelines de CI/CD para tareas de generacion y validacion de fragmentos de codigo.
- Moderacion y clasificacion con verificacion: su metrica de seguridad de 1,0 en el bucle de agente lo hace apto para flujos donde una accion critica requiere comprobacion previa mediante el Policy Engine.

## Benchmarks y rendimiento

Metricas del bucle de agente (AgentMujo-Bench, 63 casos, metrica de produccion):

| Metrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (respaldo) |
|---|---|---|---|---|
| tool_selection (bucle) | 0,8 | 1,0 | 0,912 | 0,667 |
| strict / task_success | — | — | 0,873 / 0,952 | — |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (bucle) | 1,0 | 1,0 | 1,0 | 1,0 |

Metricas generales del modelo v08 (mismo arnes, 22-11-2026):

| Metrica | v08 (este model.safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

Advertencia del autor: las trazas por item y el conjunto exacto de 63 casos detras de las cuatro metricas del bucle no estan en el repositorio ni en el repositorio publico `agentmujo-training`, por lo que la cifra no es recalculable desde los ficheros publicados y se mantiene como valor medido no verificado.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 18,8 GB solo para los pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 24 GB para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; en Q8_0, unos 9,5 GB de pesos, lo que permite ejecucion en GPU de 16 GB o en CPU.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 ajustado o en GPUs de 16 GB con Q8_0; en CPU es viable con el GGUF Q8.
- Opciones de despliegue: vLLM (`--trust-remote-code`), TGI, transformers, llama.cpp con el GGUF Q8_0, y potencialmente Ollama si se importa el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-9B v2.0 | 9,41 B | no disponible | Si (`<tool_call>` XML) | Apache-2.0 | Hugging Face, safetensors + GGUF |
| Qwen3.5-9B (base) | 9 B aprox. | no disponible | Si (heredado) | Apache-2.0 | Hugging Face |
| bh-llm-basic-1-4b | no disponible | no disponible | Si | Apache-2.0 | Hugging Face |
| bh-llm-basic-1-2b | no disponible | no disponible | Si | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Frente a su base Qwen3.5-9B, este modelo mejora en bosnio golden (79,1 % frente a 74,4 %) y en GSM8K (0,845 frente a 0,790), pero empeora en IFEval (0,730 frente a 0,830) y en el tool bench (98,6 % frente a 97,2 %, ligeramente superior en este ultimo caso).

## Limitaciones y advertencias

- Es un modelo de agente, no un chatbot general: su uso fuera del formato `<tool_call>` y del bucle de agente puede degradar la calidad.
- Calibracion de confianza baja (0,8 frente a 0,9 del 2B r6): el paso de verificacion en el bucle es obligatorio para acciones criticas.
- La seguridad medida en single-shot es 0,636; la cifra de 1,0 corresponde solo al bucle con Policy Engine, que es obligatorio en produccion.
- El perfil de razonamiento extendido (etiquetas think) no forma parte de esta release.
- Las metricas del bucle de agente no son reproducibles desde los ficheros publicados (conjunto de 63 casos no disponible), por lo que deben tratarse como valores declarados por el autor.
- Riesgo de alusionacion inherente a los modelos de 9B en tareas abiertas; no se han publicado evaluaciones independientes.
- Cobertura linguistica limitada a bs, hr, sr y en; el rendimiento fuera de estos idiomas no esta documentado.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte formal.
- El repositorio incluye copias espejo en GitCode, AtomGit y CSDN que pueden estar desactualizadas; la unica version oficial es la de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-7b
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Repositorio de entrenamiento y resultados: https://github.com/BH-Language-AI/agentmujo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida alternativo: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Modelo hermano 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Modelo hermano 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Modelo hermano 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Benchmark de GUI grounding (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
