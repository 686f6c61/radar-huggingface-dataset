# HyperionGrayAI/cybermodels-linux-drivers

## Resumen

HyperionGrayAI/cybermodels-linux-drivers (v0.3) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, especializado en conocimiento tecnico de seguridad defensiva y mantenimiento de drivers de Linux (concretamente la version 6.12 del kernel). Lo desarrolla Hyperion Gray y forma parte de una familia de "cybermodels" orientados a tareas de ingenieria de sistemas y seguridad defensiva, no ofensiva.

El adaptador se ha entrenado con una tecnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", con adaptacion sparse de rango 4 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El alcance tematico declarado es estricto: gestion del ciclo de vida de recursos de drivers, propiedad de DMA, binding de dispositivos y gestion de energia en Linux 6.12.

Su relevancia actual radica en que demuestra un flujo de entrenamiento de bajo coste computacional (sin GPU) para especializacion vertical sobre un modelo de codigo grande, con evaluacion held-out documentada y un indice de referencia offline en SQLite FTS5 para recuperacion aumentada. El repositorio tiene un tamano de 0.0 GB y 32 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptacion sparse de rango 4 sobre `lm_head` |
| Parametros totales | No disponible (el adaptador LoRA es de rango 4; no se indica el numero de parametros del adaptador ni del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json`; indice SQLite FTS5 (`references.sqlite`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo PEFT (rango 4, sparse) aplicado sobre el modelo base Qwen/Qwen3-Coder-Next. La adaptacion se realiza sobre la capa `lm_head`. El entrenamiento se llevo a cabo con una tecnica propietaria descrita como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin memoria de gradiente (MeZO, Zero-Order Optimization) ejecutada sin GPU, con promedio nativo de iteraciones y uso de instrucciones VNNI sobre pTPU (processing tensor unit). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El autor destaca que no existe fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion held-out, y que el repositorio incluye un indice de referencia offline en SQLite FTS5 (`references.sqlite`) que permite recuperacion de pasajes para el modo RAG. Tambien se incluyen `eval/scores.json` con las puntuaciones exactas y `release.json` con la procedencia del release.

## Capacidades

- Generacion de texto tecnico sobre seguridad defensiva e ingenieria de sistemas.
- Conocimiento especializado en mantenimiento de drivers de Linux 6.12: ciclo de vida de recursos, propiedad de DMA, binding de dispositivos y gestion de energia.
- Soporte de recuperacion aumentada (RAG) mediante el indice FTS5 incluido en el repositorio.
- Capacidad de codigo heredada del modelo base Qwen/Qwen3-Coder-Next (no documentada de forma especifica en la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistencia en revision de codigo de drivers de Linux: el adaptador puede responder preguntas sobre gestion de recursos, liberacion de memoria y ciclo de vida de dispositivos en el kernel 6.12, usando el indice FTS5 para fundamentar las respuestas en pasajes de referencia.
- Analisis de bugs de DMA y propiedad de memoria: util para desarrolladores que revisan parches donde se comprueba quien libera los buffers DMA y cuando, un area propensa a errores en drivers.
- Documentacion tecnica y formacion interna: generacion de explicaciones sobre binding de dispositivos y gestion de energia para equipos de sistemas, con recuperacion de referencias verificables.
- Triaje de seguridad defensiva en infraestructura Linux: revision de configuraciones y codigo de drivers en busca de patrones de gestion de recursos incorrectos, sin uso ofensivo.
- Integracion en pipelines de analisis estatico asistido por LLM: el adaptador puede combinarse con herramientas de analisis para explicar hallazgos relacionados con drivers y subsistemas del kernel.
- Base para especializaciones adicionales: al ser un adaptador LoRA ligero sobre Qwen3-Coder-Next, puede servir como punto de partida para afinar sobre otros subsistemas del kernel manteniendo el mismo flujo de entrenamiento sin GPU.

## Benchmarks y rendimiento

El autor publica evaluacion held-out sin fuga de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 107 | 39.25% | 41.12% | 3.918 | 3.863 |
| Con recuperacion FTS5 (`test-rag`) | 267 | 65.92% | 65.92% | 2.405 | 2.336 |

La mejora del adaptador es marginal en Top-1 (de 39.25% a 41.12% en modo cerrado) y nula en Top-1 con recuperacion (65.92% en ambos), aunque la NLL mejora ligeramente en las dos condiciones (de 3.918 a 3.863 y de 2.405 a 2.336). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Qwen/Qwen3-Coder-Next, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-Coder-Next, se desplegaria cargando el modelo base con la libreria `peft` (o transformandolo a un formato compatible con vLLM, llama.cpp, Ollama o TGI, extremo no documentado). El autor menciona que el entrenamiento se hizo sin GPU ("GPUless"), pero no especifica el despliegue de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es una especializacion LoRA de rango 4 sobre Qwen/Qwen3-Coder-Next, y no se ofrecen metricas de otros adaptadores o modelos de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Alcance estrictamente limitado a seguridad defensiva y mantenimiento de drivers de Linux 6.12; fuera de ese dominio el comportamiento dependera del modelo base.
- Solo ingles declarado; no hay soporte multilingue documentado.
- La mejora sobre el modelo base en Top-1 es muy pequena (1.87 puntos en modo cerrado, 0 puntos con RAG), por lo que el valor anadido del adaptador es limitado y debe evaluarse en el caso de uso concreto.
- Riesgo de alucinacion no cuantificado; el autor mitiga con el indice FTS5 y evaluacion held-out, pero no se reportan tasas de error en produccion.
- La licencia Apache 2.0 del adaptador no exime de revisar la licencia del modelo base Qwen/Qwen3-Coder-Next para uso comercial.
- El entrenamiento sin GPU con MeZO y pTPU VNNI es una tecnica propietaria poco documentada; la reproducibilidad del proceso no esta garantizada.
- El repositorio tiene un tamano de 0.0 GB y 32 descargas, lo que sugiere un proyecto en fase temprana y con poca validacion externa.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-linux-drivers
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
