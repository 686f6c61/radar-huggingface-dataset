# flintglass/PrismGitLabCI-9B-GGUF

## Resumen

PrismGitLabCI-9B-GGUF es la cuantizacion Q4_K_M en formato GGUF del modelo flintglass/PrismGitLabCI-9B, un modelo de 9B parametros (8.953.803.264 pesos segun metadatos del Hub) especializado en la generacion y validacion de ficheros `.gitlab-ci.yml` para pipelines de CI/CD. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, con soporte exclusivo para ingles.

El modelo esta afinado especificamente sobre el corpus flintglass/PrismGitLabCI-Hard-Corpus y etiquetado como "execution-verified", es decir, orientado a producir configuraciones de GitLab CI que pasen validacion de esquema oficial, requisitos de seguridad y buenas practicas de higiene. La version GGUF esta pensada para inferencia local inmediata en Ollama, llama.cpp y LM Studio, con un unico fichero Q4_K_M y un tamano de repositorio de 5,7 GB.

Su relevancia radica en que, segun los datos publicados por el autor en la model card, obtiene un 100% de All-Pass@1 en el conjunto `hard_test` (n=500), frente a modelos frontera como DeepSeek-V3.2 (88,20%) o GPT-OSS-120B (76,20%), con un promedio de 468,2 tokens por respuesta. Estas cifras proceden exclusivamente de la evaluacion del propio autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 9B; arquitectura concreta no especificada en la informacion disponible) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repositorio GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors/BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base flintglass/PrismGitLabCI-9B en la informacion proporcionada. Los metadatos indican que es un modelo de aproximadamente 9B parametros afinado sobre el dataset flintglass/PrismGitLabCI-Hard-Corpus, con etiquetas que lo describen como "execution-verified" y orientado a dominios de GitLab CI, CI/CD, DevSecOps, DevOps, SRE y seguridad.

La model card indica que la cuantizacion Q4_K_M se genero a partir de la fusion BF16 del modelo base ("BF16 merged before Q4_K_M"), lo que sugiere que el modelo base fue fusionado antes de cuantizar. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El pipeline del modelo aparece como "no disponible" en los metadatos del Hub.

## Capacidades

- Generacion de ficheros `.gitlab-ci.yml` conformes al esquema oficial de GitLab CI.
- Generacion de pipelines con reglas de workflow, DAG de `needs` aciclico, imagenes fijadas por digest o version y despliegues a produccion protegidos (segun el ejemplo de uso de la model card).
- Enfoque en seguridad (DevSecOps) e higiene de configuracion, evaluado en las categorias "Official Schema", "Security" y "Hygiene" del benchmark del autor.
- Conversacional: el modelo esta etiquetado como "conversational" y compatible con endpoints.
- Soporte de inferencia local mediante llama.cpp, Ollama y LM Studio.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio, tool calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de pipelines de CI/CD en repositorios GitLab: el modelo produce `.gitlab-ci.yml` completos con reglas de workflow y DAG de `needs` sin ciclos, reduciendo el tiempo de escritura manual y los errores de esquema.
- Revision de seguridad de pipelines existentes: puede utilizarse para auditar configuraciones y detectar imagenes sin fijar, permisos excesivos o despliegues a produccion sin proteccion.
- Integracion en asistentes de desarrollo locales: al ejecutarse en Ollama o llama.cpp, permite autocompletar y validar configuracion de CI sin enviar codigo a servicios en la nube.
- Estandarizacion de plantillas corporativas: util para generar plantillas de CI coherentes con politicas internas de DevSecOps en equipos con muchos repositorios.
- Formacion y documentacion interna: generacion de ejemplos comentados de pipelines para guias de onboarding de desarrolladores.
- Validacion previa en pipelines de migracion: ayuda a convertir o reescribir configuraciones de CI legacy hacia patrones modernos de GitLab CI.
- Automatizacion de tareas SRE: generacion de jobs de despliegue, rollback y monitorizacion con buenas practicas de higiene.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (`PrismGitLabCI hard_test`, n=500, BF16 fusionado antes de Q4_K_M):

| Modelo | All-Pass@1 | Official Schema | Security | Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismGitLabCI-9B (9B) | 100,00% | 100,00% | 100,00% | 100,00% | 468,2 |
| DeepSeek-V3.2 (Frontier) | 88,20% | 89,40% | 99,20% | 99,00% | 627,9 |
| Qwen3.6-35B-A3B (Frontier) | 79,60% | 82,20% | 95,40% | 100,00% | 511,5 |
| GPT-OSS-120B (Frontier) | 76,20% | 83,60% | 95,20% | 93,80% | 1287,9 |
| Qwen3.8-27B (Frontier) | 76,00% | 83,80% | 89,60% | 96,80% | 471,9 |
| Gemma-4-31B-IT (Frontier) | 53,20% | 53,20% | 99,20% | 99,20% | 491,3 |
| Qwen/Qwen3.5-9B (Base) | 0,00% | 0,00% | 79,20% | 91,60% | 517,7 |

Advertencia: estos resultados proceden de la evaluacion del propio autor sobre su propio conjunto de test y no han sido verificados de forma independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB para el fichero Q4_K_M, mas overhead de contexto KV cache; en la practica, entre 6 y 8 GB de VRAM para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; cabe en RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en tarjetas de gama media con 8 GB o mas.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismGitLabCI-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), LM Studio. No se documentan despliegues con vLLM o TGI para esta cuantizacion GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGitLabCI-9B-GGUF | ~9B | no disponible | 100,00% (autor) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B | ~9B | no disponible | 0,00% (autor) | no disponible | HF |
| Qwen3.8-27B | 27B | no disponible | 76,00% (autor) | no disponible | HF |
| DeepSeek-V3.2 | frontera | no disponible | 88,20% (autor) | no disponible | HF |

La comparativa se limita al benchmark del autor; no hay datos de benchmarks estandar ni de contexto para establecer una comparacion mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado sobre un corpus especifico de GitLab CI, puede tener sesgos hacia los patrones de ese corpus.
- Riesgo de alucinacion: como todo LLM, puede generar claves o sintaxis inexistentes en `.gitlab-ci.yml`; se recomienda validar con el linter oficial de GitLab antes de aplicar.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que dificulta planificar tareas sobre ficheros muy grandes.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveats para produccion: los resultados de 100% All-Pass@1 son autoinformados por el autor y no verificados de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria. El pipeline del modelo figura como "no disponible" en el Hub. La cuantizacion Q4_K_M puede degradar ligeramente el rendimiento frente al BF16 original, aunque el autor reporta los resultados tras cuantizar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismGitLabCI-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGitLabCI-9B
- Dataset: flintglass/PrismGitLabCI-Hard-Corpus (referenciado en metadatos; no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
