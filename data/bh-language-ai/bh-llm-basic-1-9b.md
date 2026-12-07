# BH-Language-AI/bh-llm-basic-1-9b

## Resumen

BH-LLM-Basic-1-9B es un modelo de lenguaje de 9.409.813.744 parámetros (9,4B) desarrollado por BH-Language-AI, un colectivo vinculado a Kolektiv d.o.o. y Gamatrade d.o.o., orientado específicamente a la llamada a funciones (function calling) y a flujos de agentes en bosnio, croata, serbio e inglés. Deriva del modelo base Qwen/Qwen3.5-9B mediante SFT denso en dialectos y una fase de DPO, y se distribuye como un merge completo en bf16 (safetensors) más una cuantización Q8_0 en GGUF pensada como opción de producción en CPU.

El modelo no es un chat generalista: su diseño está centrado en el bucle agente, con un formato de herramienta basado en XML con etiquetas tool_call. La model card reporta métricas de un arnés de evaluación propio (AgentMujo-Bench, 63 casos) con tool selection 0,912, task_success 0,952 y safety 1,0, aunque el propio autor advierte que las trazas y el conjunto exacto de 63 casos no están publicados, por lo que esas cifras no son reproducibles desde los ficheros del repositorio.

Su relevancia actual radica en cubrir un nicho poco atendido: agentes conversacionales con function calling de calidad en lenguas del espacio bosnio-croata-serbio, sobre una base Qwen3.5 con licencia Apache-2.0 y pesos abiertos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors completo) y Q8_0 GGUF (~9,5 GB por fichero) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only construido sobre Qwen/Qwen3.5-9B (commit c20223623), cuyos pesos base no se re-suben al repositorio. El proceso de adaptación consistió en SFT joint01→08 con datos densos en dialectos, ejecutado sobre clúster LUMI con GPUs MI250X, seguido de una fase de DPO. El adaptador resultante (joint08) se fusionó en el modelo base mediante peft.merge_and_unload, generando un safetensors completo sin PEFT. La congelación de joint08 se confirmó el 22 de noviembre de 2026, y los intentos posteriores (joint09 a joint15, con micro-deltas de DPO y SFT) fueron rechazados por pérdida de precisión en la llamada a herramientas.

La cuantización se realizó con llama.cpp en Q8_0, con ficheros de aproximadamente 9,5 GB. La innovación principal no es arquitectónica sino de formato y datos: el modelo usa un esquema de tool calling en XML con etiquetas tool_call, y el entrenamiento con SFT denso en dialectos alcanzó un techo que el autor documenta explícitamente. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en bosnio, croata, serbio e inglés.
- Llamada a funciones (function calling) con formato XML basado en etiquetas tool_call.
- Ejecución en bucles de agente multi-paso con selección de herramienta y verificación.
- Razonamiento matemático básico (GSM8K strict 0,845 reportado).
- Seguimiento de instrucciones (IFEval p-strict 0,730 reportado).
- Capacidades multilingües limitadas a los cuatro idiomas declarados (bs, hr, sr, en).
- No incluye perfil de razonamiento extendido (el "think profile" no forma parte del release).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Agentes de atención al cliente en bosnio, croata o serbio: el modelo puede gestionar conversaciones multi-turno y decidir cuándo invocar herramientas (consultas a bases de datos, gestión de tickets) gracias a su entrenamiento específico en tool calling.
- Automatización de back-office con function calling: integración en pipelines donde el modelo selecciona y parametriza APIs internas, con un paso de verificación obligatorio en el bucle para acciones críticas.
- Asistentes de agentes para mercados regionales de los Balcanes: despliegue de un agente conversacional que opere en la lengua local del usuario sin recurrir a traducción intermedia.
- Enrutamiento de intenciones y extracción de parámetros: uso del modelo como clasificador y extractor estructurado en un sistema mayor, aprovechando su precisión reportada en argument_accuracy (0,846).
- Despliegue en CPU o entornos sin GPU: la versión Q8_0 GGUF (~9,5 GB) permite ejecutar el modelo en servidores sin acelerador, pensada como opción de producción por defecto según el autor.
- Evaluación y prototipado de agentes: servir como modelo de referencia para comparar arneses de evaluación de agentes en lenguas eslavas del sur, dado que el autor publica métricas de bucle agente.
- Investigación en adaptación lingüística: estudiar el efecto de SFT denso en dialectos y DPO sobre una base Qwen3.5, con linaje documentado en el repositorio de entrenamiento.

## Benchmarks y rendimiento

Métricas del bucle agente (AgentMujo-Bench, 63 casos; el autor advierte que no son reproducibles desde ficheros publicados):

| Metrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (backup) |
|---|---|---|---|---|
| tool_selection (loop) | 0,8 | 1,0 | 0,912 | 0,667 |
| strict / task_success | — | — | 0,873 / 0,952 | — |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (loop) | 1,0 | 1,0 | 1,0 | 1,0 |

Métricas generales del merge v08 (arnés propio, 22-11-2026):

| Metrica | v08 (este model.safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

El autor reporta además un benchmark de GUI-grounding (ScreenSpot-Pro 1.355/1.581 = 85,71 %) asociado a su línea de computer-use, con DOI 10.5281/zenodo.24732632, aunque no se especifica si corresponde a este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda 24 GB o más.
- VRAM estimada para Q8_0 GGUF: aproximadamente 9,5 GB de pesos, ejecutable en CPU o en GPU con 12-16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para bf16 en producción; RTX 4090 (24 GB) es viable en bf16 con contexto moderado; GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti) para la versión Q8.
- Cabe en GPU de consumo: sí, la versión Q8_0 en GPUs de 12 GB o más, y bf16 en RTX 4090.
- Opciones de despliegue: vLLM (`--trust-remote-code`), TGI y transformers para bf16; llama.cpp para GGUF Q8_0. No se documenta soporte explícito de Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-9B | 9,4B | no disponible | Function calling y agentes en bs/hr/sr/en | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen3.5-9B (base) | ~9B | no disponible | Chat general multilingüe | Apache-2.0 | HF |
| BH-LLM-Basic-1-4B | ~4B | no disponible | Function calling, misma familia | Apache-2.0 | HF |
| BH-LLM-Basic-1-32B | ~32B | no disponible | Function calling, misma familia | Apache-2.0 | HF |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; las comparaciones internas de la familia aparecen en la sección de benchmarks.

## Limitaciones y advertencias

- Es un modelo de agente (tool calling en XML), no un chat generalista; su uso fuera de ese esquema puede degradar la calidad.
- El autor declara un nivel de confianza de 0,8 (frente a 0,9 del modelo 2B r6), por lo que el paso de verificación en el bucle es obligatorio para acciones críticas.
- El perfil de razonamiento extendido (think) no forma parte del release; el terminal es un fallback y el Policy Engine se describe como obligatorio.
- La puerta de seguridad en modo single-shot es 0,636; la métrica de seguridad 1,0 solo es válida en el bucle agente.
- Las métricas del AgentMujo-Bench (63 casos) no son reproducibles desde los ficheros publicados, según reconoce el propio autor.
- Riesgo de alucinación no cuantificado en la información disponible; el autor aplica una regla de "no fabricación" sobre sus propias cifras, pero no documenta tasas de alucinación del modelo.
- Cobertura lingüística limitada a bs, hr, sr e inglés; no se declara soporte de otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento.
- Los mirrors en GitCode, AtomGit y CSDN no se actualizan; solo el repositorio de Hugging Face es la versión oficial (incluye una corrección del tokenizer de 2026-12-05 que puede faltar en mirrors).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida citado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Modelo hermano 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Modelo hermano 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Modelo hermano 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Benchmark GUI-grounding (DOI): https://doi.org/10.5281/zenodo.24732632
- Repositorio cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas gama-mandate (DOI): https://doi.org/10.5281/zenodo.24732646
