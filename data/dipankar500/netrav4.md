# dipankar500/NetraV4

## Resumen

NetraV4 es un modelo vision-language de 4.437.815.808 parametros (aproximadamente 4,4B) especializado en el dominio medico, desarrollado por el usuario dipankar500 y publicado en Hugging Face bajo licencia Apache-2.0. Se construye como un fine-tuning de Qwen/Qwen3-VL-4B-Instruct, al que se anade ajuste de dominio medico y entrenamiento con aprendizaje por refuerzo sobre tareas de razonamiento clinico. El modelo procesa imagenes medicas (radiologia, patologia, fotografias clinicas y figuras de publicaciones) junto con texto, y esta disenado para responder preguntas visuales de tipo medico y cuestiones de estilo examen.

La propuesta diferencial es el razonamiento explicito paso a paso antes de emitir la respuesta: el modelo genera su cadena de razonamiento dentro de etiquetas think y entrega la conclusion final dentro de etiquetas answer. Segun la model card, supera a modelos abiertos publicados de menos de 15B parametros en la mayoria de benchmarks reportados, incluidos HealthGPT-14B (3,5 veces mas grande), Lingshu-7B y MedGemma-4B, y en algunos conjuntos supera cifras publicadas de GPT-4.1 y Claude Sonnet 4.

Es relevante ahora porque demuestra que un modelo de apenas 4,4B, derivado de una base generalista Apache-2.0, puede alcanzar competitividad en VQA medica y razonamiento tipo examen mediante RL sobre datos medicos publicos, con un coste de despliegue muy inferior al de los modelos frontera. No obstante, el propio autor lo declara explicitamente como modelo de investigacion y no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (derivada de Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.437.815.808 (aproximadamente 4,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con vLLM) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

NetraV4 parte de Qwen3-VL-4B-Instruct, un transformer multimodal que combina un encoder visual con un decodificador de lenguaje. Sobre esa base se aplica un ajuste de dominio medico y un entrenamiento con aprendizaje por refuerzo orientado a tareas de razonamiento medico, segun indica la model card. El modelo conserva el pipeline image-text-to-text de la familia original y se carga mediante AutoModelForImageTextToText y AutoProcessor de transformers.

Los datos de entrenamiento provienen de conjuntos publicos de VQA medica y de razonamiento medico. El autor afirma que los splits oficiales de test de todos los benchmarks reportados se mantuvieron fuera del entrenamiento y que se comprobo la ausencia de solapamiento de texto e imagen entre las preguntas de evaluacion y los datos de entrenamiento. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del algoritmo de RL empleado (por ejemplo, tipo de reward model o variante de PPO/DPO). La innovacion principal declarada es el formato de razonamiento estructurado con etiquetas think y answer, que separa la cadena de razonamiento de la respuesta final y permite evaluar la respuesta de forma aislada.

## Capacidades

- Generacion de texto y razonamiento paso a paso antes de responder, con separacion explicita entre razonamiento y respuesta final.
- Comprension de imagenes medicas: radiologia, patologia, fotografias clinicas y figuras de articulos.
- Respuesta a preguntas visuales de tipo medico (VQA medica) en formato abierto y de opcion multiple.
- Razonamiento tipo examen medico, incluyendo preguntas de opcion multiple con formato A/B/C/D.
- Procesamiento conjunto de imagen y texto en conversaciones de un solo turno y multi-turno mediante plantilla de chat.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.
- Compatibilidad con vLLM ademas de transformers para despliegue en produccion.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking nativo mas alla del formato de etiquetas descrito.

## Casos de uso

- Investigacion en VQA medica: el modelo sirve como linea base reproducible de 4,4B para experimentos academicos sobre razonamiento visual en dominios clinicos, con licencia Apache-2.0 que facilita la comparacion publica.
- Asistencia a la lectura de imagenes radiologicas en entornos de investigacion: dado un estudio y una pregunta cerrada ("hay derrame pleural?"), el modelo genera razonamiento y una respuesta estructurada que un investigador puede auditar.
- Soporte a la formacion medica: generacion de explicaciones razonadas para preguntas de estilo examen (MedQA, MedMCQA) con el razonamiento visible, util para materiales docentes revisados por profesionales.
- Extraccion de informacion de figuras de publicaciones: interpretacion de graficos y tablas de articulos biomedicos para tareas de resumen o indexacion, aprovechando la entrada image-text-to-text.
- Prototipado de asistentes clinicos de bajo coste: al caber en una GPU consumer, permite iterar rapidamente sobre prompts y flujos de razonamiento antes de escalar a modelos mayores.
- Evaluacion comparativa de modelos medicos: su formato de respuesta con etiquetas answer facilita el calculo automatico de metricas de exactitud y recall de tokens en pipelines de evaluacion.
- Filtrado y triaje de imagenes clinicas en investigacion retrospectiva: clasificacion preliminar de estudios con preguntas cerradas, siempre con revision humana obligatoria.

## Benchmarks y rendimiento

Resultados de exactitud (%) reportados en la model card. NetraV4 se evaluo con decodificacion greedy, hasta 4096 tokens nuevos y su propio formato de prompt; las columnas de otros modelos son resultados publicados con sus propios ajustes, por lo que la comparacion es indicativa y no un head-to-head con identico setup.

| Benchmark | NetraV4 (4B) | GPT-4.1 | Claude Sonnet 4 | GPT-5 | Lingshu-7B | MedGemma-4B | HealthGPT-14B |
|---|---|---|---|---|---|---|---|
| MedXpertQA-MM | 26,5 | 45,2 | 43,3 | 71,2 | 26,7 | 22,3 | 24,7 |
| GMAI-MMBench | 54,0 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| VQA-RAD (closed) | 74,3 | 65,0 | 67,6 | 70,9 | 67,9 | 72,5 | 65,0 |
| SLAKE (closed) | 76,2 | 72,2 | 70,6 | no disponible | 83,1 | 76,4 | 66,1 |
| PMC-VQA | 57,9 | 55,2 | 54,4 | no disponible | 56,3 | 49,9 | 56,4 |
| MMMU-Med | 64,1 | 75,2 | 74,6 | no disponible | 54,0 | 43,7 | 49,6 |
| MedQA (4 opciones) | 76,8 | 89,1 | 92,1 | 95,8 | 63,3 | 64,4 | 66,2 |
| MedMCQA | 63,5 | 77,7 | 79,3 | no disponible | 55,9 | 55,7 | 63,4 |
| PubMedQA | 77,6 | 75,6 | 78,6 | no disponible | 76,6 | 73,4 | 68,0 |
| MMLU-Med | 83,8 | 89,6 | 91,3 | 96,1 | 74,5 | 70,0 | 80,2 |
| MedXpertQA-Text | 17,3 | 30,9 | 33,6 | 55,9 | 16,5 | 14,2 | 11,3 |

Notas de la model card: GMAI-MMBench se midio en el split de validacion (las respuestas de test no son publicas) frente a la cifra publicada de GPT-4o en test (54,0). Las cifras de VQA-RAD y SLAKE (closed) corresponden solo a preguntas de si/no, mientras que las cifras publicadas de Lingshu combinan preguntas cerradas y abiertas. En preguntas abiertas (VQA-RAD open 39,2; SLAKE open 51,4) la metrica es recall medio de tokens de la respuesta de referencia dentro de la etiqueta answer, no comparable con exactitud publicada. Fuentes de los resultados publicados: Wang et al. 2025 (arXiv:2508.08224) para GPT-5; leaderboard MedQA de Vals AI para Gemini 3 Pro; informe tecnico de Lingshu (arXiv:2506.07044); informe tecnico de MedGemma (arXiv:2507.05201); GMAI-MMBench (NeurIPS 2024) para GPT-4o.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB solo para pesos (4,44B parametros), mas overhead de activaciones y cache KV; en la practica se recomienda disponer de 12-16 GB para secuencias cortas y de 24 GB o mas para contextos largos y generacion de hasta 4096 tokens nuevos.
- Cuantizacion: la informacion disponible no detalla variantes GGUF ni AWQ/GPTQ publicadas; el repositorio solo contiene safetensors. Una cuantizacion a 8 bits reduciria los pesos a unos 4,5 GB y a 4 bits a unos 2,5 GB, aunque dichas conversiones no estan verificadas en la informacion proporcionada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 sin cuantizar. En GPUs consumer de 16 GB (RTX 4080, RTX 4070 Ti Super) es probable que quepa con secuencias moderadas; en 8-12 GB seria necesario cuantizar.
- Despliegue: transformers (AutoModelForImageTextToText + AutoProcessor) y vLLM, ambos mencionados por el autor. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo genera hasta 4096 tokens nuevos por respuesta, lo que implica una latencia notable en modo razonamiento largo, especialmente en GPUs consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA | VQA-RAD (closed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NetraV4 | 4,4B | no disponible | 76,8 | 74,3 | Apache-2.0 | Hugging Face (dipankar500/NetraV4) |
| MedGemma-4B | 4B (aprox.) | no disponible | 64,4 | 72,5 | no disponible en la informacion | Hugging Face (Google) |
| Lingshu-7B | 7B | no disponible | 63,3 | 67,9 | no disponible en la informacion | Hugging Face |
| HealthGPT-14B | 14B | no disponible | 66,2 | 65,0 | no disponible en la informacion | Hugging Face |

NetraV4 es el mas pequeno de los cuatro y obtiene el mejor MedQA y VQA-RAD (closed) de la tabla segun las cifras publicadas recogidas en su model card, aunque pierde frente a Lingshu-7B en SLAKE (closed) y frente a HealthGPT-14B en MMLU-Med. La comparacion debe tomarse con cautela porque los resultados de los competidores provienen de sus propios informes con prompts y ajustes distintos.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor lo declara modelo de investigacion y prohibe su uso para diagnostico, tratamiento o cualquier decision clinica sin revision de un profesional cualificado.
- Razonamiento clinico de nivel experto muy por debajo de los modelos frontera: 26,5 en MedXpertQA-MM y 17,3 en MedXpertQA-Text frente a 71,2 y 55,9 de GPT-5.
- Riesgo de alucinacion en contenido medico, agravado por el modo de razonamiento largo, que puede producir cadenas plausibles pero incorrectas.
- Idiomas: solo ingles segun la metadata; no se garantiza rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada; el autor menciona que algunas respuestas requieren razonamiento largo, lo que puede agotar el limite de 4096 tokens nuevos y truncar la respuesta.
- Sesgos: no se documentan analisis de sesgo demografico, de equipamiento ni de poblacion en la informacion disponible; los datasets medicos publicos suelen estar sesgados hacia poblaciones y modalidades concretas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la base Qwen3-VL-4B-Instruct arrastra sus propias condiciones; conviene verificar la licencia de la base antes de un despliegue comercial.
- Modelo con muy poca traccion (22 descargas, 0 likes en el momento de la consulta) y sin validacion independiente; los benchmarks son autoevaluados por el autor.
- Las comparaciones con modelos frontera usan cifras publicadas con setups distintos, por lo que no constituyen una evaluacion controlada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dipankar500/NetraV4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper GPT-5 en razonamiento medico multimodal (Wang et al. 2025): https://arxiv.org/abs/2508.08224
- Informe tecnico de Lingshu: https://arxiv.org/abs/2506.07044
- Informe tecnico de MedGemma: https://arxiv.org/abs/2507.05201
- GMAI-MMBench (NeurIPS 2024): no disponible enlace directo en la informacion proporcionada
- Leaderboard MedQA de Vals AI: no disponible enlace directo en la informacion proporcionada
