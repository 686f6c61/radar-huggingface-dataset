# flintglass/PrismGHA-4B-GGUF

## Resumen

PrismGHA-4B-GGUF es la distribucion en formato GGUF del modelo PrismGHA-4B, desarrollado por flintglass. Se trata de un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) especializado en la generacion y validacion de flujos de trabajo de GitHub Actions, YAML de CI/CD y tareas de DevOps. El modelo esta ajustado especificamente para su uso en pipelines automatizados, y su nombre (GHA) hace referencia a GitHub Actions.

La relevancia de este lanzamiento radica en dos factores: por un lado, ofrece una licencia Apache-2.0 sin restricciones para uso comercial, algo poco comun en modelos especializados; por otro lado, se distribuye en cuantizacion Q4_K_M (2,55 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp u Ollama. El autor reporta un rendimiento de 90,80% All-Pass@1 en el corpus PrismGHA-Hard-Corpus, con un 97,60% en la categoria de seguridad.

El modelo esta entrenado exclusivamente en ingles y su proposito declarado es la generacion de texto orientada a tareas de CI/CD, lo que lo convierte en una herramienta de nicho para equipos de plataforma e ingenieria de DevOps que necesitan asistencia automatizada en la escritura y revision de configuraciones de GitHub Actions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones). Se sabe que el modelo base es `flintglass/PrismGHA-4B` y que el ajuste se realizo sobre el dataset `flintglass/PrismGHA-Hard-Corpus`, un corpus orientado a tareas dificiles de GitHub Actions. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal del lanzamiento es la especializacion vertical: en lugar de un modelo generalista, el ajuste se centra en la generacion y validacion de YAML de GitHub Actions, con enfasis en la seguridad de los flujos de trabajo (el autor reporta un 97,60% en la categoria Security del corpus de evaluacion). La distribucion en GGUF con cuantizacion Q4_K_M reduce el peso a 2,55 GB, lo que facilita su despliegue en entornos de desarrollo y en runners de CI sin necesidad de GPU dedicada.

## Capacidades

- Generacion de texto especializada en YAML de GitHub Actions y configuraciones de CI/CD.
- Razonamiento sobre flujos de trabajo de DevOps: validacion de sintaxis, deteccion de patrones inseguros y generacion de pipelines.
- Capacidad conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de ejecucion local mediante llama.cpp y Ollama.
- Capacidades multilingues: limitadas al ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de workflows de GitHub Actions: el modelo puede producir archivos YAML completos para pipelines de build, test y despliegue a partir de una descripcion en lenguaje natural, aprovechando su ajuste especifico en el dominio.
- Revision de seguridad de pipelines: dado un YAML existente, el modelo puede identificar patrones inseguros (por ejemplo, uso de secrets en contextos no seguros o permisos excesivos), respaldado por el 97,60% reportado en la categoria Security del corpus de evaluacion.
- Asistencia en pull requests: integrado como bot en GitHub, puede comentar sugerencias sobre cambios en archivos `.github/workflows/*.yml` antes de la fusion.
- Migracion de configuraciones CI/CD: el modelo puede transformar workflows de otras plataformas (Jenkins, GitLab CI) a sintaxis de GitHub Actions, aunque la ausencia de datos sobre contexto maximo limita el tamano de los archivos que puede procesar de una vez.
- Documentacion automatica de pipelines: generar descripciones y diagramas textuales de lo que hace un workflow existente para facilitar su mantenimiento por parte de otros equipos.
- Formacion y onboarding: servir como asistente interactivo en un entorno Ollama local para que nuevos ingenieros aprendan la sintaxis de GitHub Actions sin depender de servicios en la nube.
- Validacion en pre-commit hooks: ejecutar el modelo localmente (2,55 GB, viable en CPU) para comprobar que los cambios en workflows cumplen las politicas del repositorio antes de hacer push.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| All-Pass@1 (PrismGHA-Hard-Corpus) | 90,80% | +30,80 puntos respecto al modelo base |
| Security (PrismGHA-Hard-Corpus) | 97,60% | Categoria de seguridad del mismo corpus |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen exclusivamente de la model card del autor y se refieren a un corpus propio, por lo que no son directamente comparables con evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3,5 GB con cuantizacion Q4_K_M (archivo de 2,55 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, A10, L4). En GPU de datacenter como A100 o H100 el modelo queda infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismGHA-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 4,2B en Q4_K_M, se espera una generacion fluida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PrismGHA-4B-GGUF | ~4,2B | no disponible | Apache-2.0 | GitHub Actions / CI-CD | GGUF en HF |
| Modelos generalistas de ~4B (p. ej. familia Llama 3.2 3B, Qwen2.5 3B) | 3-4B | 8K-128K segun modelo | Licencias variables (Llama Community, Apache-2.0 en Qwen) | Proposito general | Multiples formatos |
| Modelos especializados en codigo de ~3-7B (p. ej. CodeQwen, Qwen2.5-Coder) | 1,5-7B | 32K-128K | Apache-2.0 en varios | Codigo general | Multiples formatos |

No se dispone de datos de benchmarks comparativos directos entre PrismGHA-4B y estos modelos en el mismo corpus. La ventaja diferencial de PrismGHA-4B es su especializacion en GitHub Actions y su licencia Apache-2.0, mientras que su desventaja es la falta de documentacion sobre contexto y arquitectura, y un rendimiento en tareas generales presumiblemente inferior al de modelos generalistas del mismo tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado solo en ingles y en un dominio tecnico concreto, puede presentar sesgos hacia practicas especificas de GitHub Actions y no generalizar bien a otros sistemas CI/CD.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar sintaxis o claves de YAML inexistentes; se recomienda validar siempre la salida con un linter o el propio parser de GitHub Actions antes de aplicarla.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide saber si puede procesar workflows extensos en una sola pasada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; la ausencia de validacion por parte de la comunidad y de documentacion tecnica detallada (arquitectura, contexto, datos de entrenamiento) supone un riesgo si se integra en pipelines criticos sin evaluacion propia. Los benchmarks reportados provienen del propio autor sobre un corpus propio, sin verificacion independiente.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/flintglass/PrismGHA-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGHA-4B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
- Ejecucion con Ollama: `ollama run hf.co/flintglass/PrismGHA-4B-GGUF:Q4_K_M`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
