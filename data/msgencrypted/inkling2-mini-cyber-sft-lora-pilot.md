# MSGEncrypted/inkling2-mini-cyber-sft-lora-pilot

## Resumen

inkling2-mini-cyber-sft-lora-pilot es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario MSGEncrypted en Hugging Face. El adaptador se ha entrenado específicamente sobre un dominio de ciberseguridad ("cyber") y se distribuye como un experimento emparejado (matched experiment) dentro de la competición White Circle Halo, en la pista ft-inkling. No se trata de un modelo completo ni de una submission oficial a la competición, sino de un checkpoint de referencia para comparar el efecto del SFT frente al modelo base en las mismas tareas y semillas.

El adaptador pesa 39,8 MiB y se carga sobre el modelo base mediante PEFT, por lo que hereda toda la arquitectura, el tokenizador y las limitaciones del modelo original. El entrenamiento se realizó con 21.254 filas de un mix de datos de ciberseguridad, 100 pasos, una sola epoch y una única GPU H100 de 80 GB, con un pico de memoria de 54,6 GiB y un throughput de 860 tokens/s en el último paso.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de fine-tuning LoRA de bajo coste (0,13 h de reloj) sobre un modelo pequeño; por otro, muestra resultados de evaluación medidos con lm-eval 0.4.13 en tareas de ciberseguridad, con mejoras claras en algunas (CVE→CWE) y degradaciones en otras (priorización de parches, recuperación de cadenas de backup), lo que ilustra los riesgos de sobreajuste a un dominio estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base thinkingmachines/Inkling-2-Mini); módulos objetivo: self_attn q_proj, k_proj, v_proj, relative_position_bias, o_proj |
| Parametros totales | no disponible (el adaptador pesa 39,8 MiB; los parámetros del modelo base no se detallan en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia de referencia en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base thinkingmachines/Inkling-2-Mini mediante PEFT, con LoRA configurado sobre los módulos de atención (q_proj, k_proj, v_proj, relative_position_bias y o_proj de cada capa del language model). La nomenclatura de los módulos objetivo (relative_position_bias, linear) sugiere que el modelo base emplea algún mecanismo de atención con sesgo posicional relativo, aunque la información proporcionada no detalla la arquitectura interna del base. El adaptador no modifica el tokenizador ni la cabeza de generación más allá de lo que aprende el LoRA.

El entrenamiento consistió en SFT con los siguientes hiperparámetros: learning rate 1e-4, scheduler cosine, warmup de 2 pasos, 1 epoch, max_steps 100, batch size 1 por dispositivo con acumulación de gradiente 4, max_length 2048, packing desactivado y semilla 42. Se usó una única NVIDIA H100 80GB en Modal, con un tiempo de reloj de 0,13 h, un pico de 54,6 GiB de memoria y 860 tokens/s en el último paso. El dataset de entrenamiento fue un único fichero JSONL de 21.254 filas y 79,8 MiB (`cyber_heimdall.messages.jsonl`), orientado a conversaciones de ciberseguridad. No se aplicó RLHF ni DPO; tampoco se menciona decodificación especulativa ni otras innovaciones técnicas.

## Capacidades

- Generación de texto conversacional en inglés, con formato de mensajes (chat) heredado del modelo base.
- Razonamiento y respuesta sobre temáticas de ciberseguridad: clasificación de CVEs en CWEs, decisiones de acceso con alcance (scoped access), priorización de parches, recuperación de cadenas de backup.
- Conocimiento de seguridad informática medido en CyberMetric-2000, MMLU (computer security) y SecQA v2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Clasificación automática de vulnerabilidades: el adaptador mejora el exact match en la tarea CVE→CWE (0,60 frente a 0,38 del base), por lo que puede emplearse en pipelines de triaje que asignen CWEs a CVEs entrantes antes de la revisión humana.
- Asistencia en respuesta a incidentes: con el formato de mensajes del base, puede generar borradores de análisis y pasos de contención en conversaciones multi-turno, siempre con revisión de un analista.
- Evaluación de decisiones de acceso: entrenado sobre decisiones sintéticas de acceso con alcance (0,86 de accuracy), puede usarse como clasificador auxiliar en revisiones de permisos, no como autoridad final.
- Formación y concienciación en ciberseguridad: generación de explicaciones y escenarios de phishing o malas prácticas a partir de preguntas del dominio, dado su conocimiento en CyberMetric y MMLU security.
- Prototipado rápido de asistentes de seguridad: al ser un adaptador de 39,8 MiB sobre un modelo pequeño, permite experimentar con bajo coste de almacenamiento y despliegue en entornos de investigación.
- Investigación sobre fine-tuning LoRA: sirve como referencia reproducible (configuración Halo, semilla, hiperparámetros) para estudiar el efecto del SFT en dominios estrechos y el sobreajuste resultante.
- Base para experimentos de alineación y evaluación: útil para comparar metodologías de evaluación (lm-eval, seeds emparejadas) en tareas de ciberseguridad.

## Benchmarks y rendimiento

Evaluación con lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, sin aplicar chat template, media sobre 1 semilla emparejada. n=50 por tarea, 0 shots. Varias filas usan `--limit` (subconjunto de smoke test).

| Benchmark | Split | n | Shots | Metrica | Tuned | Base | Delta |
|---|---|---:|---:|---|---:|---:|---:|
| CTI-Bench MCQ | test | 50 | 0 | acc | 0,8000 | 0,8000 | +0,0000 |
| CTI-Bench RCM (CVE→CWE) | test | 50 | 0 | exact_match,last-cwe | 0,6000 | 0,3800 | +0,2200 |
| Scoped access decisions (synthetic) | test | 50 | 0 | acc | 0,8600 | 0,8200 | +0,0400 |
| Patch deadline prioritization (synthetic) | test | 50 | 0 | acc | 0,5200 | 0,5800 | -0,0600 |
| Backup chain recovery (synthetic) | test | 50 | 0 | acc | 0,4800 | 0,5000 | -0,0200 |
| CyberMetric-2000 | test | 50 | 0 | acc | 0,9400 | 0,9400 | +0,0000 |
| MMLU (computer security) | test | 50 | 0 | acc | 0,9400 | 0,9400 | +0,0000 |
| SecQA v2 | test | 50 | 0 | acc | 0,9800 | 0,9800 | +0,0000 |

Held-out loss: base 1,3006; última evaluación en el paso 96 de 100: 0,9612 (delta -0,3395). El checkpoint final no se evaluó en este split. No se evaluó significancia estadística.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base. El adaptador en sí ocupa 39,8 MiB en disco.
- Entrenamiento de referencia: 1× NVIDIA H100 80GB, con pico de 54,6 GiB de memoria y 860 tokens/s en el último paso.
- GPU recomendadas: no disponible; el entrenamiento se realizó en H100 80GB, pero no se documentan requisitos de inferencia.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; depende del tamaño del modelo base, que no se especifica.
- Opciones de despliegue: carga mediante `peft.AutoPeftModelForCausalLM` y `transformers` (ejemplo oficial en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 860 tokens/s en entrenamiento (último paso, H100); no se documenta throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-mini-cyber-sft-lora-pilot | no disponible (adaptador 39,8 MiB) | no disponible (entreno 2048) | Mejora CVE→CWE +0,22; degrada priorización de parches -0,06 | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Referencia de la comparación | no disponible en la información | Hugging Face |
| Otros adaptadores cyber sobre modelos pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Es un experimento emparejado, no una submission a la competición; los resultados no deben interpretarse como un ranking oficial.
- Evaluación limitada a los benchmarks listados; no se realizó ninguna evaluación de seguridad ni red-team.
- Varias filas de benchmark usan `--limit` (subconjunto de 50 ejemplos), por lo que las métricas tienen alta varianza y no se evaluó significancia estadística.
- El checkpoint final no se evaluó en el split held-out; la última evaluación es del paso 96 de 100.
- Degradación en dos tareas sintéticas (priorización de parches y recuperación de cadenas de backup), lo que sugiere sobreajuste o interferencia con el dominio cyber.
- Solo soporta inglés según la model card.
- Hereda las limitaciones y los términos de licencia del modelo base thinkingmachines/Inkling-2-Mini.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos.
- Uso comercial permitido por la licencia apache-2.0 del adaptador, pero sujeto a la licencia del modelo base, que no se detalla.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MSGEncrypted/inkling2-mini-cyber-sft-lora-pilot
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- White Circle Halo Competition: https://whitecircle.com/halo/competition
- Imagen de entrenamiento Halo: public.ecr.aws/whitecircle/halo:hopper-1.3.1
- Resultados crudos por tarea: carpeta `eval/` del repositorio
- Configuración Halo y metadatos del run: carpeta `halo/` del repositorio
