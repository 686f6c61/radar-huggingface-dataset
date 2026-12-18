# flintglass/Gemma-4-E4B-PrismGitLabCI

## Resumen

Gemma-4-E4B-PrismGitLabCI es un adaptador LoRA PEFT desarrollado por el usuario flintglass sobre el modelo base `google/gemma-4-e4b-it`. Su proposito es especializar al modelo en la generacion de ficheros `.gitlab-ci.yml` validos frente al esquema JSON Draft-07 oficial de GitLab, con grafos aciclicos de dependencias `needs:` y verificacion de seguridad en la cadena de suministro. El adaptador se entrena sobre el corpus sintetico `flintglass/PrismGitLabCI-Hard-Corpus`, publicado bajo licencia Apache-2.0.

El modelo resuelve un problema muy concreto: los LLM generalistas producen pipelines de GitLab CI con errores de esquema, dependencias ciclicas o practicas inseguras. Segun la model card, el adaptador eleva el All-Pass@1 en el conjunto `hard_test` (n=500 pipelines, cuatro dominios empresariales disjuntos) del 49,80 % del modelo base al 100,00 %, con una reduccion del 52,0 % en tokens de salida (de 1111,1 a 533,3 de media).

Es relevante porque demuestra que un adaptador LoRA compacto (repo de 0,3 GB) puede superar a modelos frontera mucho mayores en una tarea vertical de infraestructura, y porque ofrece una version GGUF Q4_K_M independiente para inferencia local en Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma-4-E4B-IT) con adaptador LoRA PEFT |
| Parametros totales | 8B (E4B) segun la model card; el adaptador LoRA en si ocupa 0,3 GB |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repo hermano `flintglass/Gemma-4-E4B-PrismGitLabCI-GGUF`; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) montado sobre `google/gemma-4-e4b-it`, un transformer de 8B parametros. El adaptador se carga con la libreria `peft` y se fusiona con el modelo base para inferencia. El repositorio solo contiene los pesos del adaptador (0,3 GB), no el modelo completo.

El entrenamiento se realizo sobre `flintglass/PrismGitLabCI-Hard-Corpus`, un corpus sintetico 100 % Apache-2.0 de pipelines `.gitlab-ci.yml` validados contra el esquema JSON Draft-07 oficial de GitLab, con dominios de entrenamiento, validacion y test estrictamente disjuntos. La model card indica que las salidas estan verificadas en ejecucion ("execution-verified") y que el adaptador fue evaluado en 500 pipelines de cuatro dominios empresariales disjuntos. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de ficheros `.gitlab-ci.yml` conformes al esquema JSON Draft-07 oficial de GitLab.
- Construccion de grafos de dependencias `needs:` aciclicos (DAG) sin ciclos.
- Verificacion de seguridad en la cadena de suministro (supply-chain security) en pipelines CI/CD.
- Cumplimiento de reglas de higiene (hygiene) en la configuracion de pipelines.
- Reduccion del numero de tokens de salida respecto al modelo base (533,3 frente a 1111,1 de media), lo que implica respuestas mas concisas y directas.
- Capacidades generales heredadas del modelo base Gemma-4-E4B-IT (generacion de texto, razonamiento, codigo), aunque el adaptador esta especializado en GitLab CI.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Generacion automatica de pipelines en repositorios nuevos: el modelo produce un `.gitlab-ci.yml` valido contra el esquema oficial, evitando errores de sintaxis y de estructura que rompen el pipeline en el primer commit. Es adecuado porque su tasa de conformidad de esquema es del 100 % en el conjunto de test.
- Revision y correccion de pipelines existentes en merge requests: integrado en un job de lint o en un bot de revision, el modelo detecta dependencias ciclicas en `needs:` y propone una version corregida del fichero. Su capacidad para construir DAG aciclicos lo hace directamente aplicable.
- Endurecimiento de seguridad en la cadena de suministro: el modelo genera configuraciones con practicas seguras (imagenes fijadas, permisos minimos, variables protegidas) y puede auditar pipelines existentes. La model card reporta un 100 % en la metrica de seguridad.
- Estandarizacion de CI/CD en organizaciones con multiples equipos: al reducir los tokens de salida un 52 % y garantizar el esquema, sirve para generar plantillas consistentes en cuatro dominios empresariales distintos.
- Asistente local para equipos SRE y DevOps: la version GGUF Q4_K_M permite ejecutar el modelo en estaciones de trabajo sin enviar configuracion sensible de infraestructura a APIs externas, algo critico en entornos con requisitos de confidencialidad.
- Generacion de pipelines en pipelines de CI/CD (meta-automatizacion): el modelo puede integrarse en un job que genere o actualice la configuracion de CI de otros repositorios a partir de una descripcion en lenguaje natural.
- Formacion y documentacion interna: generar ejemplos de `.gitlab-ci.yml` correctos para guias de onboarding de desarrolladores, con la garantia de que pasan el esquema oficial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismGitLabCI hard_test` (n=500 pipelines, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Esquema oficial | Seguridad | Higiene | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismGitLabCI (8B, E4B) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 533,3 |
| DeepSeek-V3.2 (frontera) | 88,20 % | 89,40 % | 99,20 % | 99,00 % | 627,9 |
| Qwen3.6-35B-A3B (frontera) | 79,60 % | 82,20 % | 95,40 % | 100,00 % | 511,5 |
| GPT-OSS-120B (frontera) | 76,20 % | 83,60 % | 95,20 % | 93,80 % | 1287,9 |
| Qwen3.8-27B (frontera) | 76,00 % | 83,80 % | 89,60 % | 96,80 % | 471,9 |
| Gemma-4-31B-IT (frontera) | 53,20 % | 53,20 % | 99,20 % | 99,20 % | 491,3 |
| google/gemma-4-e4b-it (base) | 49,80 % | 49,80 % | 94,40 % | 94,40 % | 1111,1 |

La mejora principal es el All-Pass@1, que pasa del 49,80 % al 100,00 % (+50,20 puntos). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 8B parametros; en cuantizacion Q4_K_M (repo GGUF) el peso ronda los 4-5 GB, por lo que cabria en GPUs consumer de 8 GB o mas. En precision completa (bf16/fp16) se estimarian unos 16 GB de VRAM, aunque este dato no se detalla en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, GPUs consumer como RTX 4090 o RTX 3090 serian suficientes en cuantizacion; GPUs de datacenter (A100, H100) no serian necesarias.
- Cabe en GPU consumer: si, segun el tamano del modelo base (8B) y la disponibilidad de GGUF Q4_K_M; no se especifican modelos concretos de GPU en la documentacion.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el GGUF Q4_K_M del repo `flintglass/Gemma-4-E4B-PrismGitLabCI-GGUF`; carga del adaptador PEFT con `transformers` + `peft` en Python. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Gemma-4-E4B-PrismGitLabCI | 8B (E4B) | No disponible | 100,00 % | Apache-2.0 | Adaptador PEFT + GGUF Q4_K_M |
| google/gemma-4-e4b-it (base) | 8B (E4B) | No disponible | 49,80 % | No disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 88,20 % | No disponible en la informacion | No disponible en la informacion |
| Qwen3.6-35B-A3B | 35B (A3B) | No disponible | 79,60 % | No disponible en la informacion | No disponible en la informacion |
| GPT-OSS-120B | 120B | No disponible | 76,20 % | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a la tarea especifica de generacion de GitLab CI evaluada en el `hard_test` del autor. No hay datos de benchmarks generales para comparar en otras tareas.

## Limitaciones y advertencias

- El entrenamiento es 100 % sintetico: los pipelines del corpus son generados y validados contra el esquema, no extraidos de repositorios reales, por lo que puede haber patrones del mundo real no cubiertos.
- La model card recomienda validar con GitLab CI Lint antes de hacer merge; el 100 % de All-Pass@1 corresponde al conjunto de test del autor y no garantiza exito en produccion.
- El adaptador esta especializado en GitLab CI; fuera de esa tarea su comportamiento equivale al del modelo base y puede degradarse respecto a modelos generalistas.
- Idioma limitado al ingles segun la etiqueta del repositorio; no se garantiza buen rendimiento en castellano.
- Riesgo de alucinacion en nombres de jobs, imagenes o variables de GitLab no presentes en el corpus de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente (creado el 18 de diciembre de 2026) sin validacion independiente de la comunidad.
- No se dispone de informacion sobre sesgos, longitud de contexto ni requisitos de hardware detallados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGitLabCI
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGitLabCI-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
