# mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF

## Resumen

Mangaba-Qwen3-Coder-30B-A3B-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, publicada por mangaba-ai dentro de su coleccion de modelos GGUF orientados a inferencia local con llama.cpp, LM Studio, Ollama y su propio Mangaba Gateway. El modelo base es de Qwen y esta especializado en generacion de codigo, con una arquitectura Mixture-of-Experts (MoE) de aproximadamente 30.532.122.624 parametros totales y unos 3.000 millones de parametros activos (de ahi la nomenclatura A3B). La cuantizacion ha sido derivada del trabajo del equipo Unsloth, segun se indica en la model card.

La relevancia de esta publicacion radica en que empaqueta un modelo de codigo de grado MoE de 30B en formato GGUF con calibracion imatrix, optimizado para ejecucion en CPU y Apple Silicon, y con etiquetado enfocado en portugues de Brasil y ingles. El modelo es apache-2.0, por lo que permite uso comercial siempre que se respeten las atribuciones de la licencia. A fecha de actualizacion (diciembre de 2026) acumula 454 descargas y no tiene likes, lo que indica una difusion pequena y reciente.

El contexto, los idiomas y el soporte de tool calling vienen heredados del modelo base; esta ficha recoge unicamente lo que la model card y los metadatos del Hub permiten verificar, marcando como no disponible cualquier dato que no aparezca explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) basada en el modelo base Qwen3-Coder-30B-A3B |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (con imatrix); niveles concretos no especificados en la model card |
| Idiomas soportados | Portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3-Coder-30B-A3B-Instruct |
| Tamano del repositorio | 17,7 GB |
| Pipeline | text-generation |
| Autor | mangaba-ai |

## Arquitectura y entrenamiento

La model card no describe la arquitectura mas alla de indicar que es una cuantizacion GGUF del modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct. Por la nomenclatura del modelo base se trata de una arquitectura MoE (Mixture-of-Experts) con 30.532.122.624 parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional de inferencia comparable al de un modelo denso de ~3B pese a almacenar 30B de pesos.

No se ofrece informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni detalles de alineacion (RLHF, DPO). La cuantizacion se ha realizado con metodologia imatrix y, segun la model card, se deriva del trabajo del equipo Unsloth con atribucion mantenida. No se documentan innovaciones tecnicas adicionales propias del autor (mangaba-ai) mas alla del empaquetado en GGUF y la curaduria del repositorio.

## Capacidades

- Generacion de texto y respuestas conversacionales (pipeline text-generation, tag "conversational").
- Generacion de codigo, heredada del modelo base Qwen3-Coder-30B-A3B-Instruct (especializacion en codigo).
- Soporte multilingue limitado a portugues (pt/pt-br) e ingles (en), segun los metadatos del repositorio.
- Ejecucion local en CPU y Apple Silicon mediante llama.cpp, LM Studio u Ollama.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Razonamiento y tool calling: no confirmados explicitamente en la model card del GGUF; se heredarian del modelo base, pero no estan documentados aqui.
- Capacidades de vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia a desarrolladores en local sin GPU: la cuantizacion GGUF con imatrix permite ejecutar un modelo de codigo de 30B (3B activos) en portatiles con CPU o Apple Silicon usando llama.cpp, util para entornos sin acceso a la nube.
- Generacion y autocompletado de codigo en editores y CLI: mediante `llama-cli -hf mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF` o integraciones con LM Studio y Ollama, se puede usar como backend local de asistencia a la programacion.
- Desarrollo de aplicaciones en portugues de Brasil: el etiquetado pt-br del repositorio lo hace adecuado para proyectos con documentacion, comentarios de codigo y chat tecnico en portugues.
- Prototipado de agentes y asistentes conversacionales offline: el tag "conversational" y el formato GGUF permiten desplegar asistentes en entornos air-gapped o con requisitos de soberania de datos (el autor es una iniciativa brasileña con enfoque on-premises).
- Evaluacion y benchmarking de cuantizaciones GGUF: util para исследователи que quieran comparar fidelidad de cuantizaciones imatrix de un MoE de 30B frente al modelo base en tareas de codigo.
- Despliegue en pipelines internos de empresas que requieren licencia permisiva: Apache-2.0 permite uso comercial sin restricciones de copyleft, integrable en herramientas internas de revision o generacion de codigo.
- Educacion y demos locales: el tamano de repo (17,7 GB) y el soporte de llama.cpp permiten demostraciones sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 17,7 GB, lo que da una referencia del espacio en disco para las cuantizaciones incluidas; la VRAM dependeria del nivel GGUF concreto (no listado) y de la longitud de contexto usada.
- GPU recomendadas: no disponibles en la model card. Al tratarse de un MoE de ~30B totales y ~3B activos, el coste de inferencia es relativamente bajo, pero la memoria necesaria viene marcada por los pesos totales.
- Cabe en GPU de consumo: el autor recomienda inferencia local en CPU/Apple Silicon y menciona llama.cpp, LM Studio y Ollama; no se indican modelos concretos de GPU de consumo (p. ej. RTX 4090) ni se confirma compatibilidad.
- Opciones de despliegue: llama.cpp (`llama-cli -hf mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF`), LM Studio, Ollama, Mangaba Gateway; tambien `hf download mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de rendimiento comparativos en la informacion disponible. A continuacion se comparan atributos verificables con alternativas conocidas por el modelo base:

| Modelo | Parametros | Formato | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Mangaba-Qwen3-Coder-30B-A3B-GGUF | 30.532.122.624 totales (~3B activos, MoE) | GGUF | Apache-2.0 | pt, en | Cuantizacion imatrix derivada de Unsloth |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B totales (~3B activos, MoE) | safetensors (modelo base) | Apache-2.0 | no disponible | Modelo original de Qwen; pesos completos |
| Otras cuantizaciones GGUF de Qwen3-Coder-30B-A3B (varios autores) | 30B totales (~3B activos, MoE) | GGUF | Apache-2.0 (heredada) | no disponible | No se dispone de datos concretos en la informacion dada |

La comparativa de rendimiento (benchmarks, calidad tras cuantizacion, contexto efectivo) no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al ser una cuantizacion de un modelo de Qwen, los sesgos del modelo base no estan evaluados en el repositorio.
- Riesgo de alucinacion: no se aporta evaluacion especifica; el modelo es de generacion de codigo y puede producir APIs, librerias o fragmentos inexistentes, como es habitual en modelos de codigo.
- Limitaciones de contexto: la longitud de contexto no se indica en la model card; depende del modelo base y de la configuracion en el motor de inferencia.
- Limitaciones de idioma: los metadatos solo declaran portugues e ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Cuantizacion: al ser un GGUF cuantizado, puede haber perdida de calidad respecto al modelo base en tareas exigentes; la model card no cuantifica esa perdida ni enumera los niveles de cuantizacion incluidos.
- Licencia: Apache-2.0 permite uso comercial, pero exige mantener atribuciones; la model card indica que la cuantizacion deriva del trabajo de Unsloth y que los pesos pertenecen a los autores de Qwen3-Coder.
- Propiedad intelectual: la model card declara que la cuantizacion y el card son propiedad intelectual de Mangaba AI, cuya titularidad esta temporalmente en nombre del fundador a la espera de constitucion de la empresa; esto puede afectar a la claridad legal para uso comercial.
- Reputacion del repositorio: 0 likes y 454 descargas; no hay evidencia de revision comunitaria ni de evaluaciones independientes.
- Soporte de herramientas (tool calling) y agentes: no confirmado en la model card del GGUF; debe verificarse antes de confiar en esas capacidades en produccion.

## Enlaces

- El repositorio en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF
- El modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- La coleccion de modelos GGUF de mangaba-ai: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Sitio web de Mangaba AI: https://www.mangaba.ia.br
- Perfil de la organizacion: https://huggingface.co/mangaba-ai
