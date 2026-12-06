# JackHsieh/TRIP.round-1.thinker.Qwen3-4B.10M.statML-arxiv

## Resumen

TRIP.round-1.thinker.Qwen3-4B.10M.statML-arxiv es un ajuste por aprendizaje por refuerzo (RL) del modelo base Qwen3-4B de Alibaba, publicado por el usuario JackHsieh. No es un modelo conversacional al uso: ha sido entrenado como generador de "notas" o pensamientos (thought generation) que resumen de forma genérica el contenido que probablemente sigue a un fragmento de documento. El modelo se usa con el modo de razonamiento desactivado y produce una nota que luego se puntúa mediante un modelo recompensador congelado.

Forma parte de una cadena experimental denominada TRIP, en su primera ronda (round 1) sobre una ventana de 10 millones de tokens del corpus statML-arxiv (documentos de estadística y aprendizaje automático en arXiv). El objetivo del experimento es comprobar si el RL puede mejorar la calidad de notas predictivas medidas por la log-probabilidad del sufijo real bajo la nota generada. El checkpoint publicado corresponde al mejor paso de validación (paso 2176) de una cadena de entrenamiento de hasta 3072 pasos.

Se trata de un modelo de nicho, orientado a investigación sobre generación de pensamientos latentes y RL con recompensa congelada, no a producción general. La mejora sobre el modelo base es muy pequeña en términos absolutos (de -1,226794 a -1,225599 en la métrica de validación), lo que refleja la naturaleza exploratoria del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con RL (CISPO sobre RLOO) |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | Pesos publicados en fp32; servible en bf16 con vLLM; no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo con 65,9 GB, incluye checkpoint de entrenamiento verl) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4,02 mil millones de parametros. Sobre esos pesos se aplica un proceso de RL con el algoritmo CISPO (variante de policy optimization con clipping asimétrico) y estimacion de ventaja RLOO con 8 muestras por prompt y 64 prompts por paso. El entrenamiento usa temperatura 1 y top_p 1, parada por EOS y un limite de 2560 tokens nuevos. La recompensa es la log-probabilidad por token del sufijo real (el siguiente bloque de 8 tokens) condicionada a la nota generada y al prefijo del documento, menos una penalizacion lineal por longitud que va de 0 a 2048 tokens hasta 0,1 a 2560 tokens. El optimizador usa learning rate constante de 3e-7 sin termino KL.

Los datos de RL son 256 documentos del corpus statML-arxiv-iid-160M-20M que el modelo recompensador nunca vio durante su entrenamiento (particion train[2176:2432]), con todas las ventanas de stride 1, lo que da 2044 pasos por epoca. El recompensador es otro Qwen3-4B-Base con continued pre-training sobre la misma distribucion. El entrenamiento se ejecuto con FSDP sobre 8 GPU H100 de 80 GB en tres tramos con reanudacion completa de estado (pasos 0-1024, 1025-2048 y 2049-3072), y el mejor checkpoint fue el paso 2176. La validacion se hace sobre una rejilla de stride 32 de 72.960 prompts del test iid de 20M, con una muestra por prompt.

## Capacidades

- Generacion de notas predictivas: dado un prefijo de documento, produce un parrafo generico ("The text...") que anticipa el contenido siguiente, con el modo de razonamiento desactivado.
- Generacion de texto condicionada por plantilla: requiere la plantilla `prestar/general-paragraph-nothink-prefill.jinja`, que desactiva el thinking y prefija la respuesta con "The text".
- Razonamiento de un solo paso orientado a prediccion de sufijo: no esta entrenado para cadenas de razonamiento largas ni para modo thinking.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el corpus de entrenamiento es statML-arxiv, predominantemente en ingles).
- Capacidad especial: integracion con un modelo recompensador congelado que envuelve la nota con etiquetas de nota (`<|note|>` y `<|/note|>`) y una plantilla de etiquetas kv (`prestar/kv-tags-thought.jinja`).

## Casos de uso

- Investigacion sobre generacion de pensamientos latentes: sirve como checkpoint de referencia en la cadena TRIP para estudiar como evoluciona la calidad de notas predictivas a lo largo de rondas de RL; se usaria cargando los pesos fp32 y generando notas con la plantilla de prefill.
- Evaluacion de recompensas congeladas: permite reproducir el pipeline de puntuacion (recompensador Qwen3-4B-Base CPT sobre statML-arxiv) y medir la log-probabilidad del sufijo condicionada a la nota, util para validar tecnicas de RL con recompensa congelada.
- Estudio de algoritmos de RL (CISPO/RLOO): el checkpoint y su configuracion resuelta (`prestar/prestar_rl_config.resolved.yaml`) permiten reanudar o comparar variantes de entrenamiento sobre el mismo corpus y semillas.
- Generacion de resumenes predictivos en dominios cientificos: dado un fragmento de articulo de estadistica o ML, el modelo produce una nota generica sobre lo que viene despues, aprovechable como senal auxiliar en tareas de recuperacion o ranking de documentos.
- Preentrenamiento de predictores de sufijo: las notas generadas pueden usarse como contexto adicional para modelos que predicen continuaciones, en pipelines de investigacion sobre compresion o modelado de lenguaje.
- Reproduccion de experimentos de la cadena TRIP: el directorio `verl_checkpoint/global_step_2176/` contiene el estado completo (modelo y optimizador FSDP, scheduler, posicion del dataloader) para reanudar con `trainer.resume_mode=auto` y 8 rangos FSDP.
- Analisis de robustez del RL: la trayectoria de validacion publicada (48 puntos entre el paso 0 y 3072) permite estudiar la varianza del proceso y el ruido de revalidacion (alrededor de 1e-4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta la metrica de validacion propia del experimento (log-probabilidad media por token del sufijo, mayor es mejor):

| Paso | Sin penalizacion | Con penalizacion |
|---|---|---|
| 0 (Qwen3-4B base) | -1,226794 | -1,226908 |
| 1024 | -1,226155 | -1,226158 |
| 2048 | -1,225798 | -1,225803 |
| 2176 (checkpoint publicado) | -1,225599 | -1,225611 |
| 3072 (final) | -1,225893 | -1,225893 |

La mejora del paso 2176 frente al modelo base es de aproximadamente 0,0012 en la metrica sin penalizacion. El autor advierte que la revalidacion de los mismos pesos al reanudar mueve la metrica alrededor de 1e-4, por lo que diferencias menores entre checkpoints estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados son fp32 (aproximadamente 16 GB solo para pesos); en bf16 se reduce a unos 8 GB, y en cuantizaciones de 8 bits o 4 bits (no documentadas por el autor) cabria en GPUs consumer de 8-12 GB.
- GPU recomendadas: el autor entreno con 8 GPU H100 de 80 GB con FSDP; para inferencia en bf16 basta una GPU con 16-24 GB (A10G, L4, RTX 4090, RTX 3090).
- Cabe en GPU consumer: si, en bf16 en RTX 4090 o RTX 3090 (24 GB); en fp32 requeriria al menos 16 GB solo de pesos mas overhead.
- Opciones de despliegue: vLLM (el autor indica que puede servir los pesos en bf16), transformers con la plantilla `prestar/general-paragraph-nothink-prefill.jinja`; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento uso lotes de 64 prompts con 8 muestras por prompt y limite de 2560 tokens nuevos, lo que da una idea del regimen de generacion, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.round-1.thinker.Qwen3-4B.10M.statML-arxiv | 4,02 mil M | No disponible | No disponible | RL para generacion de notas sobre statML-arxiv | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02 mil M | No disponible en esta ficha | No disponible | Modelo conversacional general | Hugging Face |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.10M.statML-arxiv | 4,02 mil M | No disponible | No disponible | Recompensador congelado con CPT sobre statML-arxiv | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada; la unica comparacion cuantitativa es la metrica de validacion del propio experimento (paso 0 frente al paso 2176).

## Limitaciones y advertencias

- Modelo de investigacion: no es un asistente conversacional; su funcion es generar notas predictivas, no responder preguntas ni mantener dialogos.
- Mejora marginal: la diferencia frente al Qwen3-4B base en la metrica de validacion es de aproximadamente 0,0012 y esta parcialmente dentro del ruido de revalidacion (1e-4).
- Dominio restringido: entrenado y validado exclusivamente sobre statML-arxiv (estadistica y ML en arXiv); su comportamiento fuera de ese dominio no esta documentado.
- Plantilla obligatoria: usar la `chat_template.jinja` estandar de Qwen3 produce resultados distintos a los del entrenamiento; es necesario usar la plantilla de prefill con thinking desactivado.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene tratar el modelo como no apto para produccion hasta verificar la licencia.
- Idiomas no documentados: el corpus es predominantemente en ingles; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion: el modelo genera texto predictivo sobre contenido que no ha visto; puede producir notas plausibles pero incorrectas.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus de arXiv puede introducir sesgos de dominio academico y de estilo de escritura cientifica.
- Estado de entrenamiento: los pesos incluyen un checkpoint de entrenamiento verl (65,9 GB en total), no solo el modelo final; el uso de inferencia requiere separar los pesos del repositorio raiz.
- Sin garantias de produccion: no hay benchmarks estandar, ni evaluaciones de seguridad, ni documentacion de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.10M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Recompensador: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.10M.statML-arxiv
- Dataset de RL: JackHsieh/statML-arxiv-iid-160M-20M (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Proyecto W&B: `latent-thoughts/prestar-RL` (runs `c6r5e9mk`, `abnd4u4z`, `fahwue0v`; no se proporciona URL directa)
- Configuracion resuelta de RL: `prestar/prestar_rl_config.resolved.yaml` (dentro del repositorio del modelo)
- Plantillas: `prestar/general-paragraph-nothink-prefill.jinja` y `prestar/kv-tags-thought.jinja` (dentro del repositorio del modelo)
