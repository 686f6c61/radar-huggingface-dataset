# flintglass/PrismGitLabCI-4B-GGUF

## Resumen

PrismGitLabCI-4B-GGUF es la cuantizacion `Q4_K_M` en formato GGUF del modelo flintglass/PrismGitLabCI-4B, un modelo de 4.205.751.296 parametros (aproximadamente 4B) especializado en la generacion y verificacion de pipelines de GitLab CI con enfasis en DevSecOps, SRE y seguridad. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, con soporte exclusivo para ingles.

El modelo resuelve un problema muy concreto: producir ficheros `.gitlab-ci.yml` que cumplan el esquema oficial, apliquen reglas de workflow, construyan DAGs de `needs` aciclicos, fijen imagenes por digest y protejan despliegues a produccion. Su relevancia radica en que, segun los datos publicados por el autor, un modelo de 4B cuantizado a Q4_K_M supera en su benchmark interno (`hard_test`, n=500) a modelos frontera mucho mayores como DeepSeek-V3.2, Qwen3.6-35B-A3B, GPT-OSS-120B, Qwen3.8-27B y Gemma-4-31B-IT.

La cuantizacion Q4_K_M reduce el repo a 2,7 GB, lo que permite inferencia local en Ollama, llama.cpp o LM Studio sin GPU de datacenter. El modelo base fue entrenado sobre el dataset flintglass/PrismGitLabCI-Hard-Corpus y la etiqueta `execution-verified` sugiere que el corpus se valido mediante ejecucion real de los pipelines generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors/BF16 segun la referencia a "BF16 merged before Q4_K_M" |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base (tipo de transformer, atencion, normalizacion, etc.) ni sobre el numero de tokens de entrenamiento. Lo que si se indica es que el modelo base flintglass/PrismGitLabCI-4B fue entrenado sobre el dataset flintglass/PrismGitLabCI-Hard-Corpus, un corpus orientado a tareas duras de GitLab CI.

La cuantizacion se realizo fusionando primero los pesos en BF16 y aplicando despues la cuantizacion `Q4_K_M`, lo que segun el autor preserva el rendimiento del modelo base: el benchmark interno `hard_test` (n=500) reporta un All-Pass@1 del 100,00% tanto para el modelo base como para la version Q4_K_M. La etiqueta `execution-verified` indica que la verificacion de los pipelines generados se hizo mediante ejecucion, no solo mediante comparacion textual. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de ficheros `.gitlab-ci.yml` conformes al esquema oficial de GitLab CI.
- Aplicacion de reglas de `workflow`, construccion de DAGs de `needs` aciclicos y fijado de imagenes por digest.
- Configuracion de despliegues a produccion con protecciones (entornos protegidos, reglas de rama, etc.).
- Enfoque DevSecOps: inclusion de analisis de seguridad, higiene de pipelines y buenas practicas SRE.
- Generacion de texto conversacional en ingles (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de pipelines de CI/CD desde cero: el modelo recibe una descripcion del proyecto (lenguaje, etapas, entornos) y devuelve un `.gitlab-ci.yml` con workflow, DAG de `needs`, imagenes fijadas por digest y despliegue protegido. Es adecuado porque su entrenamiento se centra exactamente en ese formato y su benchmark interno mide All-Pass@1 sobre el esquema oficial.
- Revision y endurecimiento de pipelines existentes: se le pasa un `.gitlab-ci.yml` actual y se le pide aplicar reglas de seguridad e higiene (imagenes sin pin, jobs sin `rules`, `needs` ciclicos). El modelo puede señalar y corregir esos defectos gracias a su especializacion en DevSecOps.
- Asistente local en el IDE o en la terminal: al ser un GGUF Q4_K_M de 2,7 GB, se ejecuta con Ollama o llama.cpp en un portatil de desarrollo, permitiendo sugerencias de CI sin enviar codigo a servicios externos.
- Integracion en pipelines de revision de merge requests: un job de GitLab puede invocar el modelo via llama.cpp o un endpoint compatible para validar que el `.gitlab-ci.yml` de una MR cumple el esquema y las politicas antes de fusionar.
- Formacion y onboarding de equipos SRE: el modelo puede explicar por que una configuracion de GitLab CI es insegura o incorrecta y proponer una version corregida, en un entorno local sin coste de API.
- Generacion de plantillas por tipo de proyecto: a partir de una descripcion breve (por ejemplo, "servicio Python con test, build de imagen y deploy a staging y produccion"), el modelo produce una plantilla reutilizable que los equipos pueden versionar en su repositorio.
- Validacion en entornos air-gapped: al no requerir conexion externa, encaja en organizaciones con requisitos de confidencialidad donde no se permite enviar configuraciones de infraestructura a APIs en la nube.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card sobre su benchmark interno `PrismGitLabCI hard_test` (n=500, BF16 fusionado antes de Q4_K_M):

| Modelo | All-Pass@1 | Official Schema | Security | Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismGitLabCI-4B (4B) | 100,00% | 100,00% | 100,00% | 100,00% | 482,2 |
| DeepSeek-V3.2 (Frontier) | 88,20% | 89,40% | 99,20% | 99,00% | 627,9 |
| Qwen3.6-35B-A3B (Frontier) | 79,60% | 82,20% | 95,40% | 100,00% | 511,5 |
| GPT-OSS-120B (Frontier) | 76,20% | 83,60% | 95,20% | 93,80% | 1287,9 |
| Qwen3.8-27B (Frontier) | 76,00% | 83,80% | 89,60% | 96,80% | 471,9 |
| Gemma-4-31B-IT (Frontier) | 53,20% | 53,20% | 99,20% | 99,20% | 491,3 |
| Qwen/Qwen3.5-4B (Base) | 0,20% | 8,00% | 46,00% | 92,00% | 399,3 |

El autor indica que el All-Pass@1 pasa de 0,20% a 100,00% (+99,80 puntos) respecto al modelo base de referencia Qwen/Qwen3.5-4B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden exclusivamente del benchmark interno del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 2,7 GB en disco; en inferencia se necesita ese peso mas la memoria de la ventana de contexto (no disponible la longitud exacta). Como referencia practica, entre 4 y 6 GB de VRAM permiten cargar el modelo con contexto moderado.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090). En GPU de datacenter (A100, H100) el modelo cabe sobradamente y queda limitado por el ancho de banda, no por memoria.
- Cabe en consumer GPU: si, en GPUs con 6 GB o mas de VRAM; tambien es viable en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismGitLabCI-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismGitLabCI-4B-GGUF -hff PrismGitLabCI-4B-Q4_K_M.gguf`), LM Studio. No se menciona soporte de vLLM ni TGI para el formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de una comparativa oficial con modelos de la misma categoria (modelos especializados en GitLab CI). Como referencia, la model card incluye la comparacion con modelos frontera de proposito general en su benchmark interno, resumida en la seccion de benchmarks. Frente a esos modelos, PrismGitLabCI-4B-GGUF ofrece:

| Aspecto | PrismGitLabCI-4B-GGUF | Modelos frontera (DeepSeek-V3.2, Qwen3.6-35B-A3B, GPT-OSS-120B, etc.) |
|---|---|---|
| Parametros | aproximadamente 4B | desde 27B hasta 120B |
| Contexto | no disponible | no disponible |
| All-Pass@1 (benchmark del autor) | 100,00% | 53,20% - 88,20% |
| Licencia | apache-2.0 | no disponible en la informacion proporcionada |
| Despliegue local en consumer GPU | si (Q4_K_M, 2,7 GB) | no en la mayoria de casos |

La comparativa debe interpretarse con cautela: se basa en el benchmark interno del autor y no en evaluaciones independientes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo de 4B, es esperable que pueda inventar claves o sintaxis de GitLab CI no validas, por lo que conviene validar los pipelines generados con el linter oficial de GitLab.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia.
- Caveats para produccion: los resultados del benchmark son del autor y no han sido verificados de forma independiente; el modelo esta especializado en GitLab CI y su rendimiento fuera de ese dominio no esta documentado; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario; la cuantizacion Q4_K_M introduce perdida de precision frente a BF16 aunque el autor reporte el mismo All-Pass@1 en su benchmark.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en flujos automatizados que requieran invocar herramientas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismGitLabCI-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGitLabCI-4B
- Dataset de entrenamiento: flintglass/PrismGitLabCI-Hard-Corpus (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
