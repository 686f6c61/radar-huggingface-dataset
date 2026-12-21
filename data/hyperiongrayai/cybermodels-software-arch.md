# HyperionGrayAI/cybermodels-software-arch

## Resumen

HyperionGrayAI/cybermodels-software-arch (v0.3) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por HyperionGrayAI como parte de la familia Cybermodels. Su proposito es especializar al modelo base en conocimiento tecnico de ingenieria de software y arquitectura de sistemas, con un enfoque estricto en seguridad defensiva y sistemas, a partir de preguntas y respuestas de Software Engineering StackExchange. El adaptador se entrena con una tecnica denominada GPUless native averaged MeZO combinada con pTPU VNNI y una adaptacion sparse de rango 4 sobre `lm_head`, sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion.

El repositorio incluye, ademas del adaptador (`adapter_model.safetensors` y `adapter_config.json`), un indice de referencia offline en SQLite FTS5 (`references.sqlite`), los resultados exactos de evaluacion held-out (`eval/scores.json`) y metadatos de procedencia (`release.json`). La relevancia de esta ficha radica en que documenta un caso de especializacion ligera (LoRA) sobre un modelo coder grande, con evaluacion reproducible y trazabilidad de datos, orientada a despliegues de asistencia tecnica en seguridad defensiva.

El modelo esta publicado bajo licencia Apache 2.0, con idioma declarado ingles, y el tamano del repositorio es de 0.0 GB, lo que confirma que se trata unicamente de los artefactos del adaptador y no de los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptacion sparse de rango 4 en `lm_head` |
| Parametros totales | no disponible (depende del modelo base Qwen/Qwen3-Coder-Next) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT, no un modelo completo. Se aplica sobre Qwen/Qwen3-Coder-Next, un modelo de generacion de texto orientado a codigo. Segun la model card, el adaptador se entrena con "GPUless native averaged MeZO + pTPU VNNI", con una adaptacion sparse de rango 4 sobre la capa `lm_head`. MeZO es un metodo de optimizacion zeroth-order que estima gradientes sin retropropagacion completa, lo que explica la etiqueta "gpuless". pTPU VNNI hace referencia a instrucciones de producto punto de enteros vectoriales (VNNI) sobre un acelerador pTPU. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se indica que proviene de preguntas y respuestas de Software Engineering StackExchange con mayor numero de votos, cubriendo arquitectura limpia, diseno de API, concurrencia, testing y mantenibilidad.

La evaluacion se realizo con fuga cero de pasajes entre entrenamiento y held-out, y se reportan dos condiciones: sin recuperacion (`test-closed`) y con recuperacion FTS5 (`test-rag`). No se detalla si hubo RLHF o DPO; por el metodo descrito (MeZO) no se indica un proceso de alineamiento adicional.

## Capacidades

- Generacion de texto tecnico en ingles sobre ingenieria de software y arquitectura de sistemas.
- Especializacion en seguridad defensiva y conocimiento de sistemas, segun el alcance declarado.
- Integracion con recuperacion offline mediante indice SQLite FTS5 incluido (`references.sqlite`), que permite augmentar las respuestas con pasajes de referencia.
- Capacidad de respuesta en modo cerrado (sin recuperacion) y en modo RAG (con recuperacion FTS5).
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.
- No se declara soporte multimodal (vision, audio) ni modo de pensamiento explicito.

## Casos de uso

- Asistencia a desarrolladores en revision de arquitectura: el adaptador puede responder consultas sobre arquitectura limpia, diseno de API y mantenibilidad, aprovechando el conocimiento de StackExchange y el indice FTS5 para citar pasajes de referencia.
- Documentacion tecnica interna: generacion de explicaciones sobre patrones de concurrencia y testing a partir de preguntas frecuentes, con la posibilidad de usar el modo RAG para fundamentar respuestas en el indice offline.
- Soporte en pipelines de seguridad defensiva: el alcance declarado de seguridad defensiva permite asistir en la revision de decisiones de diseno con implicaciones de seguridad, aunque no se documentan capacidades de analisis de vulnerabilidades concretas.
- Formacion y onboarding tecnico: respuestas guiadas sobre buenas practicas de ingenieria de software para equipos junior, con recuperacion de referencias para justificar cada recomendacion.
- Evaluacion comparativa de tecnicas de especializacion: el repositorio incluye `eval/scores.json` y `release.json`, por lo que sirve como caso reproducible para investigar LoRA, MeZO y pTPU VNNI en entornos sin GPU.
- Base para especializaciones adicionales: al ser un adaptador PEFT ligero sobre Qwen/Qwen3-Coder-Next, puede combinarse o compararse con otros adaptadores de la familia Cybermodels para construir un asistente tecnico mas amplio.

## Benchmarks y rendimiento

La model card reporta evaluacion held-out con fuga cero de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1828 | 40.86% | 41.47% | 2.984 | 2.983 |
| Con recuperacion FTS5 (`test-rag`) | 2267 | 94.09% | 94.44% | 0.318 | 0.297 |

La mejora del adaptador sobre el modelo base es marginal en Top-1 (0.61 puntos en modo cerrado, 0.35 puntos con RAG), mientras que la reduccion de NLL es mas apreciable en modo RAG (0.318 a 0.297). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa un espacio minimo (el repositorio es de 0.0 GB), pero la inferencia requiere cargar el modelo base Qwen/Qwen3-Coder-Next completo.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del tamano y la cuantizacion del modelo base.
- GPU recomendadas: no disponible; el entrenamiento se declara "gpuless" con pTPU VNNI, pero no se especifican requisitos de inferencia.
- Cabe en GPU consumer: no disponible; debe verificarse segun el modelo base y la cuantizacion elegida.
- Opciones de despliegue: no se documentan explicitamente; al ser un adaptador PEFT sobre un modelo de la familia Qwen, seria compatible con frameworks que soporten LoRA sobre ese modelo base, pero no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-software-arch | Adaptador LoRA sobre Qwen/Qwen3-Coder-Next (no disponible) | no disponible | Top-1 41.47% closed / 94.44% RAG (held-out propio) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-Next (base) | no disponible | no disponible | Top-1 40.86% closed / 94.09% RAG (misma eval) | no disponible | Hugging Face |
| Otros adaptadores de la familia Cybermodels (v0.3) | Adaptadores LoRA | no disponible | no disponible | Apache 2.0 (segun familia) | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de la misma categoria fuera de la familia Cybermodels; se indica "no disponible" para alternativas externas.

## Limitaciones y advertencias

- El adaptador esta entrenado unicamente en ingles; no se declara soporte multilingue.
- La mejora sobre el modelo base es marginal en Top-1 en modo cerrado (0.61 puntos), por lo que el valor anadido depende en gran medida del modo RAG con FTS5.
- El alcance declarado es estrictamente seguridad defensiva y sistemas; usos ofensivos o fuera de ese dominio no estan cubiertos.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de un adaptador sobre un modelo coder, persiste el riesgo de alucinacion en respuestas tecnicas no fundamentadas en el indice.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen/Qwen3-Coder-Next, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria publica.
- El indice `references.sqlite` es offline y debe desplegarse junto con el adaptador para el modo RAG; sin el, el rendimiento cae al modo cerrado.
- No se confirman capacidades de tool calling, agentes ni multimodalidad; no deben asumirse en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/HyperionGrayAI/cybermodels-software-arch
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
