# flintglass/Gemma-4-E4B-PrismDocker-GGUF

## Resumen

Gemma-4-E4B-PrismDocker-GGUF es la version cuantizada en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismDocker, un ajuste fino orientado a tareas de Docker, Dockerfile y DevOps sobre una base Gemma-4-E4B. Lo publica el usuario flintglass dentro de un proyecto propio (PrismDocker) y esta pensado para ejecutarse con llama.cpp u Ollama, con una unica cuantizacion disponible en Q4_K_M (4,94 GB).

El modelo resuelve la generacion y correccion de artefactos de contenedores: Dockerfiles, comandos de Docker y configuraciones de despliegue, con enfasis en seguridad. Segun la model card, alcanza un 97,20% de All-Pass@1 en el corpus PrismDocker-Hard-Corpus, con un 99,40% en la metrica de seguridad, lo que supone +3,20 puntos frente al modelo base.

Los metadatos del Hub indican 7.463.013.674 parametros de pesos completos y un tamano de repositorio de 5,3 GB. El modelo esta liberado bajo licencia Apache-2.0 y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B; arquitectura concreta no detallada en la informacion) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada, 4,94 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada. El modelo es un ajuste fino de flintglass/Gemma-4-E4B-PrismDocker, que a su vez parte de una base Gemma-4-E4B. Los metadatos del Hub reflejan 7.463.013.674 parametros de pesos completos.

El ajuste se realizo sobre el dataset flintglass/PrismDocker-Hard-Corpus, un corpus orientado a Docker, Dockerfile y DevOps. La model card reporta un 97,20% de All-Pass@1 en ese corpus (+3,20 puntos respecto al base) y un 99,40% en la metrica de seguridad. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion GGUF se genero con llama.cpp en formato Q4_K_M.

## Capacidades

- Generacion de texto orientada a tareas de Docker, Dockerfile y DevOps.
- Generacion y correccion de Dockerfiles con enfasis en buenas practicas de seguridad (99,40% en la metrica de seguridad reportada).
- Soporte de conversacion multi-turno (tag conversational en el Hub).
- Compatibilidad con endpoints y despliegue via Ollama y llama.cpp.
- Capacidades de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponible en la informacion.

## Casos de uso

- Generacion de Dockerfiles en pipelines de desarrollo: el modelo produce Dockerfiles a partir de requisitos de proyecto, con un enfoque especifico en seguridad que reduce configuraciones inseguras (usuarios root, imagenes sin fijar, secretos en capas).
- Revision automatica de Dockerfiles en CI/CD: integrar el modelo en un paso de validacion que analice el Dockerfile de un repositorio y proponga correcciones antes del merge, aprovechando su entrenamiento en el corpus PrismDocker-Hard-Corpus.
- Asistente de DevOps en local: desplegar el GGUF Q4_K_M via Ollama en una estacion de trabajo para consultar comandos de Docker y resolver errores de build sin enviar codigo a servicios externos.
- Documentacion y explicacion de contenedores: generar explicaciones en ingles de Dockerfiles y comandos de Docker para equipos de desarrollo, dado que el modelo solo declara soporte en ingles.
- Migracion y modernizacion de configuraciones: reescribir Dockerfiles antiguos hacia practicas actuales (multi-stage builds, imagenes base minimas, fijado de versiones) con el modelo como asistente interactivo.
- Formacion interna en seguridad de contenedores: usar el modelo para generar ejemplos y ejercicios de Dockerfiles seguros e inseguros, apoyandose en su metrica de seguridad del 99,40% en el corpus de referencia.
- Prototipado rapido de entornos: generar un Dockerfile funcional para un stack concreto (por ejemplo, una aplicacion Python o Node) y ejecutarlo localmente con Docker para validar el resultado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparacion |
|---|---|---|
| All-Pass@1 (PrismDocker-Hard-Corpus) | 97,20% | +3,20 puntos frente al modelo base |
| Seguridad (PrismDocker-Hard-Corpus) | 99,40% | no disponible frente al base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores provienen de la model card y corresponden al corpus propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (4,94 GB de pesos) mas el overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; cabe en consumer GPU como RTX 3060 Ti, RTX 4060, RTX 4070 o superiores.
- Tambien es viable en CPU con llama.cpp, aunque con menor throughput.
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/Gemma-4-E4B-PrismDocker-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un ajuste fino especializado en Docker/DevOps sobre Gemma-4-E4B, por lo que la comparacion natural seria con el modelo base flintglass/Gemma-4-E4B-PrismDocker (del que mejora +3,20 puntos en All-Pass@1) y con otros modelos de codigo de tamano similar, para los que no hay datos disponibles en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismDocker-GGUF | 7,46B | no disponible | 97,20% All-Pass@1 (corpus propio) | Apache-2.0 | GGUF Q4_K_M |
| Gemma-4-E4B-PrismDocker (base) | no disponible | no disponible | 94,00% All-Pass@1 (corpus propio) | Apache-2.0 | Hugging Face |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo generativo de texto, puede producir comandos o configuraciones plausibles pero incorrectas; conviene validar los Dockerfiles generados antes de usarlos en produccion.
- Limitaciones de idioma: solo se declara soporte para ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: solo existe una cuantizacion (Q4_K_M), lo que limita el ajuste de precision frente a velocidad; no hay datos publicados de contexto maximo, latencia ni throughput; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que carece de validacion de la comunidad.
- El rendimiento reportado (97,20% All-Pass@1) se ha medido en el corpus propio del autor (PrismDocker-Hard-Corpus) y no en benchmarks independientes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDocker-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDocker
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
