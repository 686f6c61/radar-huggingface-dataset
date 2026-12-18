# flintglass/PrismNginx-9B-GGUF

## Resumen

PrismNginx-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismNginx-9B, un modelo de lenguaje de ~8.950 millones de parametros especializado en configuracion de NGINX, tareas de DevOps, SRE y seguridad. Lo desarrolla el usuario flintglass y esta pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio, con una licencia permisiva Apache-2.0.

El modelo parte de una base Qwen3.5-9B y ha sido ajustado sobre el corpus propietario flintglass/PrismNginx-Hard-Corpus, orientado a generar configuraciones de NGINX que pasan validacion sintactica (AST), cumplen requisitos de seguridad y mantienen higiene de proxies. Segun la model card, alcanza un 100% de All-Pass@1 en el conjunto PrismNginx hard_test (n=500), frente al 97% de su base Qwen3.5-9B y resultados inferiores en modelos frontera mas grandes.

Su relevancia radica en que demuestra que un modelo de 9B ajustado de forma especifica puede superar a modelos de 27B-120B en una tarea tecnica acotada, y que la cuantizacion Q4_K_M no degrada el rendimiento verificado en dicha tarea. Es un caso de uso muy concreto (generacion de configuraciones NGINX endurecidas) para equipos de infraestructura que quieren ejecutar el modelo en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B, transformer decoder-only segun la nomenclatura del base) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 5,7 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; unicamente indica que deriva de flintglass/PrismNginx-9B, que a su vez se basa en Qwen3.5-9B. Por la nomenclatura y el tamano (~9B parametros densos, no MoE), se trata previsiblemente de un transformer decoder-only, aunque no se confirma en la informacion disponible.

El ajuste se realizo sobre el dataset flintglass/PrismNginx-Hard-Corpus, orientado a configuraciones NGINX con requisitos de seguridad y validacion ejecutable ("execution-verified" en los tags). La cuantizacion Q4_K_M se aplico tras fusionar el modelo en BF16, y la model card reporta que el rendimiento en el conjunto hard_test se mantiene o mejora tras la cuantizacion (de 97,00% a 100,00% en All-Pass@1). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT.

## Capacidades

- Generacion de configuraciones de NGINX, incluyendo reverse proxy, WebSocket y rate limiting.
- Tareas de DevOps y SRE: diagnostico y redaccion de configuraciones de infraestructura.
- Enfoque en seguridad: el modelo esta entrenado para producir configuraciones que superan comprobaciones de seguridad (100% en la metrica Security del hard_test).
- Validacion sintactica: genera configuraciones con AST valido (100% en Valid AST).
- Higiene de proxies: mantiene buenas practicas en cabeceras y reenvio de proxies (100% en Proxy Hygiene).
- Conversacional: tag "conversational" en el Hub, apto para interaccion multi-turno.
- Compatible con endpoints (tag "endpoints_compatible").
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de reverse proxies endurecidos: el modelo produce configuraciones NGINX con TLS, cabeceras de seguridad y rate limiting; es adecuado porque su entrenamiento se centra precisamente en configuraciones que pasan validacion AST y de seguridad.
- Automatizacion de infraestructura como codigo: integrable en pipelines que generan o revisan ficheros nginx.conf antes de desplegar, reduciendo errores de sintaxis y configuraciones inseguras.
- Asistente local para equipos SRE: al ejecutarse via Ollama o llama.cpp en local, permite consultar y redactar configuraciones sin enviar datos de infraestructura a APIs externas.
- Revision de configuraciones existentes: el modelo puede analizar bloques de configuracion y proponer versiones endurecidas, aprovechando su enfoque en seguridad y proxy hygiene.
- Formacion y documentacion tecnica: generacion de ejemplos y explicaciones de directivas NGINX para guias internas, con la ventaja de un modelo pequeno ejecutable en portatil.
- Prototipado rapido en entornos sin GPU: gracias a la cuantizacion Q4_K_M (repo de 5,7 GB), puede correr en CPU con llama.cpp para pruebas de configuracion en maquinas de desarrollo.
- Evaluacion comparativa de configuraciones: usar el modelo como generador de candidatos que luego se validan con nginx -t y analizadores de seguridad en un bucle automatizado.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre PrismNginx hard_test (n=500), con el modelo fusionado en BF16 antes de cuantizar a Q4_K_M:

| Modelo | All-Pass@1 | Valid AST | Security | Proxy Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismNginx-9B (9B) | 100,00% | 100,00% | 100,00% | 100,00% | 1077,8 |
| Qwen/Qwen3.5-9B (base) | 97,00% | 100,00% | 99,40% | 99,80% | 790,2 |
| Qwen3.8-27B (frontier) | 89,20% | 98,60% | 98,00% | 98,60% | 654,4 |
| Qwen3.6-35B-A3B (frontier) | 73,60% | 100,00% | 78,80% | 100,00% | 723,1 |
| DeepSeek-V3.2 (frontier) | 71,60% | 100,00% | 81,80% | 100,00% | 548,1 |
| Gemma-4-31B-IT (frontier) | 67,40% | 98,20% | 98,00% | 79,40% | 1030,7 |
| GPT-OSS-120B (frontier) | 39,20% | 53,60% | 51,60% | 51,20% | 1406,3 |

Nota: los benchmarks son especificos de la tarea NGINX del autor y no deben extrapolarse a capacidades generales de razonamiento o codigo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M ocupa 5,7 GB; con overhead de contexto y KV cache, se estima un uso de 6-8 GB de VRAM para contexto moderado (estimacion propia, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100). En GPUs de 24 GB o mas cabe con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU via llama.cpp, con mayor latencia.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismNginx-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), LM Studio; compatible con endpoints segun los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismNginx-9B-GGUF | ~8,95B | no disponible | 100,00% | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B | ~9B | no disponible | 97,00% | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | ~27B | no disponible | 89,20% | no disponible en la informacion | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 71,60% | no disponible en la informacion | no disponible |

La comparativa se limita a la metrica especifica del autor (NGINX hard_test); en capacidades generales, los modelos frontera de mayor tamano probablemente superan a PrismNginx-9B, pero no hay datos disponibles para confirmarlo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo esta entrenado exclusivamente en ingles y en un dominio tecnico muy acotado (NGINX/DevOps), lo que puede sesgar sus respuestas hacia ese dominio.
- Riesgo de alucinacion: como todo LLM, puede generar directivas NGINX inexistentes o combinaciones inseguras; el propio autor valida con AST y pruebas de seguridad, por lo que se recomienda validar siempre con `nginx -t` y analizadores antes de desplegar.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible. El uso fuera del dominio NGINX/DevOps no esta evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no hay restricciones adicionales conocidas.
- Caveats para produccion: los resultados del 100% provienen de un conjunto de evaluacion propio del autor (n=500) y no de benchmarks independientes; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una validacion comunitaria limitada. El promedio de tokens por respuesta (1077,8) es superior al de los modelos comparados, lo que implica respuestas mas largas y mayor coste de inferencia.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismNginx-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismNginx-9B
- Dataset: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
