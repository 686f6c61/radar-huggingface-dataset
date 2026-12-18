# flintglass/PrismCompose-9B-GGUF

## Resumen

PrismCompose-9B-GGUF es la cuantizacion `Q4_K_M` en formato GGUF del modelo flintglass/PrismCompose-9B, un modelo de 9.000 millones de parametros (8.953.803.264 segun los metadatos del Hub) especializado en la generacion de stacks de Docker Compose, configuracion de contenedores, practicas de DevOps, SRE y endurecimiento de seguridad. Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio, sin necesidad de GPU dedicada de gran tamano.

El modelo deriva de un checkpoint base afinado sobre el corpus `flintglass/PrismCompose-Hard-Corpus` y esta marcado con la etiqueta `execution-verified`, lo que indica que sus salidas se evaluan mediante ejecucion real de los ficheros generados. Su propuesta de valor es cubrir una tarea muy concreta (composicion de infraestructura reproducible y segura) con un modelo pequeno que, segun la model card, iguala o supera a modelos fronterizos de mayor tamano en su benchmark interno `hard_test`.

La relevancia actual radica en que demuestra que un modelo de 9B cuantizado a 4 bits puede alcanzar un 100% de acierto en una tarea de dominio estrecho, con un coste de despliegue muy bajo y un formato directamente consumible por herramientas de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en safetensors segun los metadatos del Hub |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base `flintglass/PrismCompose-9B`: la model card no especifica si emplea atencion estandar, atencion lineal, mezcla de expertos u otra variante, ni el numero de capas, cabezas o dimension de embedding. Los metadatos del Hub confirman un total de 8.953.803.264 parametros y el tag `conversational`, lo que sugiere un ajuste orientado a instrucciones y dialogo.

El entrenamiento se realizo sobre el dataset `flintglass/PrismCompose-Hard-Corpus`, segun los metadatos. La model card no indica el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de RLHF, DPO o similares. La innovacion destacable es el enfoque `execution-verified`: las respuestas se validan ejecutando los ficheros de Compose generados, y el benchmark `hard_test` (n=500) mide el porcentaje de casos en los que toda la salida pasa las comprobaciones (All-Pass@1). La cuantizacion Q4_K_M se aplico sobre el modelo fusionado en BF16.

## Capacidades

- Generacion de ficheros `docker-compose.yml` y stacks multi-servicio (NGINX, FastAPI, PostgreSQL, Redis, entre otros).
- Configuracion de contenedores, redes, volumenes, healthchecks y politicas de reinicio.
- Practicas de DevOps y SRE: pipelines, observabilidad, gestion de secretos y despliegue.
- Endurecimiento de seguridad en configuraciones de contenedores (usuarios no root, limites de recursos, aislamiento de red).
- Generacion de texto conversacional en ingles (tag `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Generacion de stacks de desarrollo local: el modelo produce un `docker-compose.yml` completo con servicios, dependencias y variables de entorno, listo para `docker compose up`, gracias a su entrenamiento en el corpus de Compose.
- Revision de seguridad de configuraciones existentes: se le puede pedir que audite un Compose y proponga cambios de endurecimiento (usuario no root, `read_only`, `cap_drop`, limites de CPU y memoria), tarea cubierta por la dimension Security del benchmark.
- Plantillas de infraestructura para equipos SRE: generacion de configuraciones base reproducibles para entornos de staging o CI, reduciendo el tiempo de arranque de nuevos proyectos.
- Asistente integrado en pipelines de CI/CD: al ser un GGUF Q4_K_M de unos 5,7 GB, puede ejecutarse en runners con CPU o GPU modesta para validar o generar ficheros de despliegue antes de aplicarlos.
- Chat de soporte tecnico en ingles sobre Docker y Compose: el tag `conversational` y el formato permiten usarlo como asistente local en herramientas tipo Ollama para resolver dudas de configuracion.
- Generacion de entornos de pruebas efimeros: creacion de stacks con bases de datos y caches para tests de integracion, con politicas de recursos que evitan competir por CPU o memoria en la maquina de desarrollo.
- Prototipado de arquitecturas de microservicios: el modelo puede proponer topologias de servicios con redes separadas y dependencias declaradas, utiles como punto de partida antes de llevarlas a produccion.

## Benchmarks y rendimiento

La model card publica resultados del benchmark interno `PrismCompose hard_test` (n=500, BF16 fusionado antes de la cuantizacion Q4_K_M). La metrica All-Pass@1 exige que toda la salida pase las comprobaciones de esquema, seguridad y resiliencia operativa.

| Modelo | All-Pass@1 | Official Schema | Security | Ops Resilience | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCompose-9B (9B) | 100.00% | 100.00% | 100.00% | 100.00% | 948.0 |
| DeepSeek-V3.2 (Frontier) | 100.00% | 100.00% | 100.00% | 100.00% | 874.9 |
| Gemma-4-31B-IT (Frontier) | 99.60% | 99.60% | 99.60% | 99.60% | 914.9 |
| Qwen3.8-27B (Frontier) | 98.20% | 98.20% | 100.00% | 99.80% | 971.4 |
| Qwen3.6-35B-A3B (Frontier) | 97.80% | 99.00% | 99.00% | 99.80% | 952.6 |
| Qwen/Qwen3.5-9B (Base) | 85.40% | 99.60% | 99.80% | 100.00% | 1027.3 |
| GPT-OSS-120B (Frontier) | 77.40% | 85.60% | 92.40% | 82.00% | 1676.6 |

La model card indica que la cuantizacion Q4_K_M pasa de un 85,40% a un 100,00% de All-Pass@1 respecto a la referencia base Qwen/Qwen3.5-9B (+14,60 puntos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 5,7 GB, por lo que la cuantizacion Q4_K_M requiere aproximadamente 5,5-6,5 GB de VRAM o memoria unificada, mas el overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100, H100). Con 8 GB puede ejecutarse con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB como RTX 3060, RTX 4060 Ti o RTX 4070; tambien en Apple Silicon con memoria unificada de 16 GB o mas.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismCompose-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismCompose-9B-GGUF -hff PrismCompose-9B-Q4_K_M.gguf`), LM Studio, y servidores compatibles con la API de OpenAI mediante llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCompose-9B-GGUF | 9B | no disponible | 100.00% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | 85.40% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 99.60% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 98.20% | no disponible | no disponible |
| DeepSeek-V3.2 | fronterizo | no disponible | 100.00% | no disponible | no disponible |

La comparativa se limita al benchmark interno del autor; no hay datos publicados de MMLU, HumanEval u otros benchmarks estandar para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado solo en ingles y en un dominio tecnico concreto, su cobertura fuera de DevOps y Compose es limitada.
- Riesgo de alucinacion: aunque el benchmark interno reporta un 100% de All-Pass@1, se trata de una evaluacion propia del autor sobre su corpus; no hay validacion independiente y las configuraciones generadas deben revisarse antes de llevarlas a produccion.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta publicada, lo que impide planificar tareas con documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia del modelo base si se redistribuye.
- Caveats para produccion: la model card no detalla la arquitectura, los datos de entrenamiento ni el proceso de alineacion, lo que dificulta la auditoria; los resultados comparativos con modelos fronterizos provienen del propio autor y no de evaluaciones externas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al BF16; aunque el autor reporta 100% en su benchmark tras cuantizar, otros usos pueden degradarse.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismCompose-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCompose-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus
