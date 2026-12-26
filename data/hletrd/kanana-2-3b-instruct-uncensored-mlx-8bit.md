# hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit

## Resumen
kanana-2-3b-instruct-Uncensored-MLX-8bit es una cuantizacion en 8 bits del modelo hletrd/kanana-2-3b-instruct-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del modelo Kanana 2 de 3B parametros, distribuida en formato MLX para ejecucion en `mlx-lm` sobre hardware Apple Silicon. Esta derivada de la familia Qwen3, aunque no se detalla la arquitectura exacta en la informacion disponible. El autor es hletrd, que publica la cuantizacion junto con otros niveles (6, 4 y 3 bits).

El modelo resuelve la necesidad de ejecutar localmente un asistente conversacional y de generacion de texto sin filtros de rechazo, en coreano e ingles, con un peso de repositorio de 3,38 GB, adecuado para equipos con memoria unificada limitada. La relevancia actual radica en que permite cuantizacion de alta fidelidad (KL medio de 0,002791 frente a la version BF16) manteniendo un 97% de precisio top-1 en tareas de WikiText-2 y chat, lo que acerca el rendimiento a la version sin cuantizar para uso en flujos de generacion de texto y conversacion.

La ficha se centra en la cuantizacion MLX 8-bit, pero conviene tener en cuenta que la licencia es la Kanana Open License Agreement, con posibles restricciones para uso comercial que deben revisarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3 (familia Kanana 2); no se detalla la configuracion interna |
| Parametros totales | 3B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no indicado si es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para este modelo; en la evaluacion comparativa del base se uso `max_len=8192` |
| Tipos de cuantizacion | MLX 8-bit, group_size=64, con `embed_tokens` atados mantenidos en 8 bits; el autor publica tambien variantes de 6, 4 y 3 bits |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (license_name: kanana-open-license-agreement, license: other) |
| Formato de pesos | MLX / safetensors (libreria `mlx`) |
| Tamaño de pesos | 3,38 GB (8-bit) |
| Tags | mlx, qwen3, kanana, abliterated, uncensored, text-generation, conversational |

## Arquitectura y entrenamiento
El modelo base hletrd/kanana-2-3b-instruct-Uncensored es una variante "abliterated" de un modelo de la familia Kanana 2 de 3B parametros, derivada de la arquitectura Qwen3. La model card no proporciona detalles sobre numero de capas, tipo de atencion (estandar o lineal), datos de entrenamiento, numero de tokens, composicion del dataset ni si se uso RLHF o DPO. Tampoco se documenta como se realizo el procedimiento de "abliteration" ni que parametros concretos se modificaron.

La cuantizacion se realiza con la libreria `mlx-lm` (version 0.32.2 citada en las mediciones) en formato MLX 8-bit con `group_size=64`, manteniendo los `embed_tokens` atados en 8 bits. La model card reporta la fidelidad frente a la version BF16 abliterated mediante divergencia KL y top-1 sobre WikiText-2 (KL 0,002843, top-1 97,29%), un conjunto de chat (KL 0,002554, top-1 97,65%) y un conjunto held-out (KL 0,002976, top-1 97,25%), con KL medio de 0,002791. Tambien indica que, en la version BF16 abliterated, la cuantizacion 4-bit reporta 0/200 de rechazos en HarmBench, 0/30 en coreano harmful, 0/200 en Alpaca y 0/30 en coreano benigno.

## Capacidades
- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modo conversacional sin rechazo (uncensored/abliterated): el autor mide 0/200 rechazos en HarmBench y 0/30 en coreano harmful en la version BF16.
- Razonamiento y matematicas basicas: evaluado con GSM8K y ARC-Challenge; no se indica soporte de modo "thinking" explicito para esta cuantizacion.
- Instrucciones: evaluado con IFEval (prompt strict 72,09%, inst strict 79,62% en la version uncensored).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card menciona "Quickstart with agents" solo como instruccion de arranque.
- Capacidades multilingues limitadas a coreano e ingles segun la metainformacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Asistente conversacional local en coreano e ingles: el modelo puede gestionar conversaciones multi-turno sin depender de la nube, ejecutandose con `mlx-lm` en un Mac con Apple Silicon; el formato 8-bit de 3,38 GB cabe en memoria unificada de 8 GB o mas.
- Generacion de texto creativo sin filtros de rechazo: util en escenarios de escritura donde la variante censurada del modelo original rechaza peticiones benignas o ambiguas; el autor reporta 0/30 rechazos en coreano benigno.
- Evaluacion de seguridad y red-teaming: al estar "abliterated", sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y medir alucinaciones o sesgos sin la capa de negativa, dentro de entornos controlados.
- Prototipado rapido de aplicaciones de texto en entornos Apple: con `mlx_lm.generate --model hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit` se puede arrancar un flujo de generacion sin infraestructura GPU dedicada, ideal para desarrolladores en macOS.
- Investigacion sobre cuantizacion y perdida de calidad: el modelo publica metricas KL y top-1 frente a BF16 y variantes de 6, 4 y 3 bits, por lo que sirve como caso de estudio para comparar el efecto de la cuantizacion en modelos de 3B.
- Traduccion y procesamiento de texto coreano-ingles: aunque no se documenta una tarea de traduccion especifica, el soporte bilingue coreano/ingles y la evaluacion en WikiText-2 y chat permiten usarlo en tareas de resumen o reescritura en esos idiomas.
- Generacion de respuestas para evaluacion automatizada: con IFEval y GSM8K medidos en la model card, puede integrarse en pipelines de evaluacion de instrucciones o de aritmetica basica, con la advertencia de que los resultados son limitados (GSM8K strict 7,28%).

## Benchmarks y rendimiento
La model card proporciona dos tipos de metricas: fidelidad de la cuantizacion frente a BF16 y capacidad frente al modelo base `kakaocorp/kanana-2-3b-instruct` (evaluado en BF16 con vLLM, plantilla `no_think`, decodificacion greedy, `max_len=8192`).

Fidelidad de la cuantizacion MLX (medida en `mlx-lm 0.32.2`):

| Build | Tamaño | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29%) | 0,002554 (97,65%) | 0,002976 (97,25%) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39%) | 0,004548 (96,95%) | 0,005358 (96,64%) | 0,004900 | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42%) | 0,037814 (91,08%) | 0,044185 (90,37%) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51%) | 0,159057 (82,30%) | 0,182691 (81,18%) | 0,164228 | 6/7 |

Capacidad frente al modelo base:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90% | 59,48% | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13% / 46,17% | 7,28% / 42,99% | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81% | 58,62% | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05% | 69,59% | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98% / 79,26% | 72,09% / 79,62% | +1,11 / +0,36 pp |

Nota: los datos de capacidad se midieron sobre la version BF16 uncensored, no directamente sobre la cuantizacion MLX 8-bit.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 3,38 GB, por lo que se requiere al menos esa cantidad de memoria unificada o VRAM mas el overhead de ejecucion. No se publica una cifra de pico de memoria en la model card.
- GPU recomendadas: el formato MLX requiere Apple Silicon (serie M). No es compatible directamente con CUDA/NVIDIA sin conversion a otro formato.
- Cabe en GPU consumer: si, en equipos Mac con memoria unificada de 8 GB o superior (el modelo ocupa 3,38 GB de pesos).
- Opciones de despliegue: `mlx-lm` es la libreria indicada; el ejemplo de inicio rapido es `mlx_lm.generate --model hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit --prompt "..."`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta version MLX. Las evaluaciones de capacidad se hicieron con vLLM sobre la version BF16.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo ni latencia en la informacion proporcionada.
- Alternativas de menor memoria: el autor ofrece las variantes MLX 6-bit (2,73 GB), 4-bit (1,95 GB) y 3-bit (1,60 GB); las de 4 y 3 bits estan marcadas como por debajo de 4,5 bpw y destinadas a entornos con memoria limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / fidelidad | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit | 3B | no disponible | KL medio 0,002791; MMLU 59,48% | Kanana Open License Agreement | Hugging Face, 127 descargas |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit | 3B | no disponible | KL medio 0,004900; 2,73 GB | Kanana Open License Agreement | Hugging Face |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit | 3B | no disponible | KL medio 0,039515; 1,95 GB | Kanana Open License Agreement | Hugging Face |
| kakaocorp/kanana-2-3b-instruct (base, BM16) | 3B | no disponible | MMLU 59,90%; ARC-Challenge 59,81% | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo autor y al modelo base de Kakao.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al ser un modelo "abliterated" sin mecanismos de rechazo, puede producir contenido sensible o inapropiado sin advertencia.
- Riesgo de alucinacion: no se mide explicitamente, pero los resultados de GSM8K (7,28% strict) indican una capacidad aritmetica limitada y un riesgo elevado de errores en tareas de matematicas o razonamiento complejo.
- Limitaciones de contexto: la longitud de contexto del modelo no se indica en la informacion de este repositorio; la evaluacion comparativa del base uso `max_len=8192`, por lo que no debe asumirse una ventana mayor sin verificacion.
- Limitaciones de idioma: solo coreano e ingles; no se garantiza rendimiento en castellano.
- Restricciones de licencia: la Kanana Open License Agreement es una licencia "other" con condiciones especificas que deben revisarse antes de cualquier uso comercial; no se detallan en la informacion proporcionada.
- Caveat de cuantizacion: las metricas de capacidad (MMLU, GSM8K, etc.) corresponden a la version BF16 y no a la cuantizacion MLX 8-bit; la fidelidad de la cuantizacion se mide con KL y top-1, no con benchmarks de tarea.
- Dependencia de plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a GPU NVIDIA/AMD sin conversion.
- Disponibilidad: el modelo tiene solo 127 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no ha sido verificado por la plataforma.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Modelo base (uncensored): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo base de Kakao: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit/blob/main/NOTICE
