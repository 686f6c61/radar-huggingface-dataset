# HyperionGrayAI/cybermodels-devops-cicd

## Resumen

HyperionGrayAI/cybermodels-devops-cicd (v0.4) es un adaptador LoRA de tipo PEFT publicado por Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next. Su objetivo es especializar al modelo base en conocimiento de seguridad defensiva y ingenieria de sistemas, concretamente en el dominio de DevOps, pipelines CI/CD e infraestructura automatizada, a partir de preguntas y respuestas mejor valoradas de StackExchange sobre CI/CD, Docker, Kubernetes, Terraform y observabilidad.

El adaptador se entreno con una metodologia denominada GPUless native averaged MeZO combinada con pTPU VNNI, descrita por el autor como una adaptacion de rango 4 sobre la matriz `lm_head` en formato disperso, sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. El autor declara que el ambito queda restringido a seguridad defensiva e ingenieria de sistemas.

Su relevancia actual es limitada pero concreta: se distribuye como adaptador ligero (repo de 0.0 GB, con `adapter_model.safetensors` y `adapter_config.json`) acompanado de un indice de referencia SQLite FTS5 offline (`references.sqlite`), lo que permite despliegues con recuperacion documental local. El modelo base, el tamano de parametros y la longitud de contexto no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 4 sobre la matriz `lm_head` del modelo base Qwen/Qwen3-Coder-Next; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 4; parametros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

Artefactos incluidos segun el autor: `adapter_model.safetensors`, `adapter_config.json`, indice SQLite FTS5 `references.sqlite`, `eval/scores.json` y `release.json` de procedencia.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4, con adaptacion dispersa aplicada sobre `lm_head`, sobre el modelo base Qwen/Qwen3-Coder-Next. No se especifica la arquitectura interna del modelo base (transformer, MoE, hibrida), ni su numero de parametros, ni si emplea mecanismos como decodificacion especulativa o atencion lineal.

El entrenamiento se realizo, segun la model card, con "GPUless native averaged MeZO + pTPU VNNI", una combinacion de optimizacion sin gradientes (MeZO) con promediado nativo y aceleracion VNNI, orientada a adaptacion de bajo rango en `lm_head`. El corpus de entrenamiento procede de preguntas y respuestas de StackExchange de DevOps con mayor numero de votos, cubriendo pipelines CI/CD, Docker, Kubernetes, Terraform y observabilidad, con el objetivo declarado de cero fuga de pasajes entre train y held-out. No se informan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF, DPO u otra fase de alineamiento.

Evaluacion held-out publicada por el autor (sin fuga de pasajes train/test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1564 | 47.89% | 47.76% | 2.814 | 2.799 |
| Con recuperacion FTS5 (`test-rag`) | 1956 | 93.00% | 93.15% | 0.369 | 0.358 |

## Capacidades

- Generacion de texto en ingles con foco en conocimiento de seguridad defensiva e ingenieria de sistemas.
- Especializacion declarada en DevOps, CI/CD e infraestructura automatizada: pipelines, Docker, Kubernetes, Terraform y observabilidad.
- Patron de uso orientado a RAG: el artefacto incluye un indice FTS5 (`references.sqlite`) y los resultados publicados muestran una mejora sustancial de precision al usar recuperacion (de ~47.8% a ~93.2% Top-1).
- Herencia de capacidades del modelo base Qwen/Qwen3-Coder-Next (generacion de codigo y tool calling, segun el modelo base), no documentadas en la model card del adaptador.
- Etiquetas think del modelo base: no documentadas en la model card del adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion del adaptador.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion del adaptador.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia en pipelines CI/CD: el adaptador aporta conocimiento de preguntas y respuestas de StackExchange sobre configuracion de pipelines, permitiendo responder dudas de construccion, despliegue y troubleshooting con recuperacion FTS5 local, que es la condicion con mejores resultados publicados (93.15% Top-1).
- Operativa de Kubernetes y Docker: consultas sobre configuracion de contenedores, manifiestos y operacion de clusters, apoyadas en el indice `references.sqlite` empaquetado junto al adaptador para evitar dependencia de red.
- Infraestructura como codigo con Terraform: generacion y revision de configuraciones de Terraform y explicaciones de patrones de automatizacion, aprovechando que el corpus cubre Terraform explicitamente.
- Observabilidad y diagnostico operativo: ayuda a interpretar configuraciones de monitorizacion y logging dentro de un asistente interno de ingenieria, con el indice FTS5 como fuente verificable.
- Base para asistentes internos de seguridad defensiva: el autor delimita el ambito a seguridad defensiva y sistemas, lo que encaja en herramientas de soporte a equipos que documentan procedimientos y aplican politicas.
- Prototipos de bajo coste de despliegue: al ser un LoRA sobre un modelo base de codigo y entrenarse con una metodologia sin GPU dedicada (MeZO, pTPU VNNI), es util para equipos que quieren especializar sin infraestructura de entrenamiento tradicional.
- Evaluacion de tecnicas de entrenamiento sin gradientes: el repositorio publica `eval/scores.json` y `release.json`, lo que sirve como referencia reproducible para comparar adaptacion LoRA frente al modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion held-out sin fuga de pasajes):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1564 | 47.89% | 47.76% | 2.814 | 2.799 |
| Con recuperacion FTS5 (`test-rag`) | 1956 | 93.00% | 93.15% | 0.369 | 0.358 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Los resultados muestran que, sin recuperacion, el adaptador es practicamente equivalente al modelo base (ligeramente inferior en Top-1 y ligeramente mejor en NLL), mientras que la ganancia se obtiene con el indice FTS5.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-Coder-Next, cuyos parametros no se detallan.
- El adaptador en si ocupa un repo de 0.0 GB (LoRA de rango 4 sobre `lm_head`), por lo que el requisito dominante es el del modelo base.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan guias para vLLM, llama.cpp, Ollama o TGI en la informacion disponible. El autor menciona un flujo de entrenamiento sin GPU (GPUless, pTPU VNNI) y un indice FTS5 offline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-devops-cicd | LoRA PEFT sobre Qwen3-Coder-Next | No disponible | No disponible | Top-1 47.76% sin RAG / 93.15% con FTS5 | Apache 2.0 | Hugging Face (24 descargas, 0 likes) |
| Qwen/Qwen3-Coder-Next (modelo base) | Modelo base | No disponible | No disponible | Top-1 47.89% sin RAG / 93.00% con FTS5 | No disponible en la informacion | Hugging Face |
| Alternativas LoRA de dominio DevOps | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone del modelo base como referencia directa; no hay datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Rendimiento sin recuperacion: en la condicion `test-closed` el adaptador no supera al modelo base en Top-1 (47.76% frente a 47.89%). Su valor practico depende del uso conjunto con el indice FTS5.
- Evaluacion limitada: los unicos datos son Top-1 y NLL sobre el conjunto held-out propio del autor (1564 y 1956 tokens); no hay benchmarks publicos independientes ni verificacion por terceros.
- Idioma: solo se declara ingles; el comportamiento en castellano no esta evaluado.
- Sesgos: no documentados; el corpus proviene de StackExchange, con los sesgos propios de la comunidad (preguntas y respuestas tecnicas de alta votacion, dominio predominantemente Linux/cloud).
- Alucinacion: riesgo no cuantificado; la mejora con RAG sugiere que el modelo sin fuente externa puede generar respuestas poco fiables en detalles de configuracion.
- Ambito restringido: el autor lo limita a seguridad defensiva y sistemas; no es un adaptador generalista y no hay datos sobre su comportamiento fuera de ese dominio.
- Contexto y tamanos: al no publicarse la longitud de contexto ni los parametros del base, es imposible dimensionar el despliegue solo con la model card.
- Adopcion muy baja (24 descargas, 0 likes) y version 0.4, lo que indica un proyecto en desarrollo temprano.
- Licencia Apache 2.0 para el adaptador; debe verificarse la compatibilidad con la licencia del modelo base Qwen/Qwen3-Coder-Next y de los datos de origen (StackExchange) antes de un uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-devops-cicd
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
