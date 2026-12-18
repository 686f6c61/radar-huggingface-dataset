# flintglass/Gemma-4-26B-A4B-PrismNginx-GGUF

## Resumen

Gemma-4-26B-A4B-PrismNginx-GGUF es la cuantizacion `Q4_K_M` en formato GGUF del modelo flintglass/Gemma-4-26B-A4B-PrismNginx, un ajuste fino (fine-tune) del modelo base google/gemma-4-26b-a4b-it orientado a la generacion de configuraciones de NGINX, tareas de DevOps, SRE y seguridad. Lo publica el usuario flintglass en Hugging Face y esta pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio. El modelo hereda la arquitectura MoE de Gemma 4 con 26B parametros totales y 4B activos, y anade un entrenamiento especifico sobre el corpus flintglass/PrismNginx-Hard-Corpus con verificacion de ejecucion.

La relevancia practica del modelo radica en su especializacion: segun los datos declarados por el autor, el ajuste eleva el All-Pass@1 en el conjunto PrismNginx hard_test (n=500) del 7,80% del modelo base al 98,00%, superando a modelos frontera como Qwen3.8-27B, Qwen3.6-35B-A3B, DeepSeek-V3.2, Gemma-4-31B-IT y GPT-OSS-120B en esa tarea concreta. La cuantizacion Q4_K_M reduce el peso del repositorio a 16,8 GB, lo que permite ejecutarlo en hardware de consumo con suficiente memoria.

El modelo se distribuye bajo licencia Apache-2.0 y esta declarado unicamente para ingles. Es una pieza muy vertical: no es un modelo generalista, sino un especialista en configuracion de NGINX y practicas de seguridad de proxies inversos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4, 26B-A4B) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 16,8 GB |
| Modelo base | flintglass/Gemma-4-26B-A4B-PrismNginx |
| Dataset de ajuste | flintglass/PrismNginx-Hard-Corpus |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Gemma 4 con 26B parametros totales y aproximadamente 4B activos por token, lo que equilibra calidad y coste de inferencia. Sobre esa base, el autor aplico un ajuste fino supervisado con el corpus flintglass/PrismNginx-Hard-Corpus, orientado a configuraciones de NGINX endurecidas y verificadas mediante ejecucion (execution-verified). Los resultados declarados en la model card se obtuvieron fusionando los pesos en BF16 antes de cuantizar a Q4_K_M.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia arquitectura MoE de Gemma 4 y el proceso de verificacion por ejecucion del corpus.

## Capacidades

- Generacion de configuraciones de NGINX, incluyendo proxies inversos, balanceo de carga, WebSocket y rate limiting.
- Tareas de DevOps y SRE: diagnostico y endurecimiento de configuraciones de servidor.
- Seguridad de proxies inversos: higiene de cabeceras de proxy, validacion de AST y comprobaciones de seguridad.
- Generacion de codigo y texto en ingles con soporte conversacional.
- Ejecucion local en Ollama, llama.cpp y LM Studio mediante GGUF.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de proxies inversos NGINX endurecidos: el modelo produce configuraciones completas con WebSocket y rate limiting, tarea para la que fue ajustado y en la que el autor reporta un 98% de All-Pass@1 en PrismNginx hard_test.
- Auditoria de configuraciones existentes: puede revisar ficheros `nginx.conf` y senalar problemas de seguridad o de higiene de cabeceras de proxy, gracias a su entrenamiento en seguridad y validacion de AST.
- Automatizacion de pipelines DevOps: integrable via Ollama o llama.cpp para generar y validar configuraciones en flujos de CI/CD antes de desplegar.
- Asistencia a equipos SRE: consultas conversacionales sobre buenas practicas de NGINX, balanceo de carga y limitacion de peticiones.
- Despliegue local en entornos aislados: al ser GGUF y Apache-2.0, puede ejecutarse en maquinas sin acceso a internet para tareas de infraestructura sensible.
- Prototipado rapido de configuraciones de proxy: generacion de borradores que luego se validan con `nginx -t` y pruebas de ejecucion.
- Formacion y documentacion tecnica: generacion de ejemplos y explicaciones sobre configuracion segura de NGINX en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto PrismNginx hard_test (n=500, BF16 fusionado antes de Q4_K_M):

| Modelo | All-Pass@1 | Valid AST | Security | Proxy Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismNginx (26B-A4B MoE, 4B activos) | 98,00% | 98,40% | 98,40% | 98,40% | 1137,4 |
| Qwen3.8-27B (Frontier) | 89,20% | 98,60% | 98,00% | 98,60% | 654,4 |
| Qwen3.6-35B-A3B (Frontier) | 73,60% | 100,00% | 78,80% | 100,00% | 723,1 |
| DeepSeek-V3.2 (Frontier) | 71,60% | 100,00% | 81,80% | 100,00% | 548,1 |
| Gemma-4-31B-IT (Frontier) | 67,40% | 98,20% | 98,00% | 79,40% | 1030,7 |
| GPT-OSS-120B (Frontier) | 39,20% | 53,60% | 51,60% | 51,20% | 1406,3 |
| google/gemma-4-26b-a4b-it (Base) | 7,80% | 86,80% | 86,00% | 9,40% | 1395,1 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas generales (MMLU, HumanEval, GSM8K u otras). Los datos anteriores son unicamente los reportados por el autor en su conjunto de evaluacion especifico.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 16,8 GB, por lo que se requiere al menos ~17-18 GB de VRAM o memoria unificada para cargar los pesos completos, mas margen para el contexto KV.
- GPU recomendadas: A100 40GB/80GB, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB) para cargar el Q4_K_M completo en VRAM.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB); en GPUs de 16 GB seria necesario reducir contexto o usar cuantizaciones mas agresivas no incluidas en este repositorio.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismNginx-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con ~4B parametros activos, el coste por token es menor que el de un denso de 26B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismNginx-GGUF | 26B totales / 4B activos | no disponible | 98,00% | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos | no disponible | 7,80% | no disponible | HF |
| Gemma-4-31B-IT | 31B | no disponible | 67,40% | no disponible | HF |
| Qwen3.8-27B | 27B | no disponible | 89,20% | no disponible | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 71,60% | no disponible | HF |

La comparativa se limita a los datos de la tarea especifica PrismNginx hard_test reportados por el autor; no hay datos de benchmarks generales para comparar en otras dimensiones.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para NGINX, DevOps y seguridad; su rendimiento en tareas generales no esta documentado y puede degradarse respecto al modelo base.
- Solo ingles: el modelo declara unicamente el idioma ingles, por lo que no se recomienda su uso en castellano u otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir configuraciones sintacticamente validas pero semanticamente incorrectas; se recomienda validar siempre con `nginx -t` y pruebas de ejecucion.
- Los benchmarks son autoinformados por el autor en su propio conjunto de evaluacion; no hay verificacion independiente.
- Longitud de contexto no documentada: no se puede planificar el uso con documentos largos sin comprobacion previa.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Gemma 4 conviene revisar las condiciones de la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.
- Solo se ofrece cuantizacion Q4_K_M; no hay variantes Q5, Q8 ni BF16 en este repositorio.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismNginx-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismNginx
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Modelo original de Google: google/gemma-4-26b-a4b-it (referenciado en la model card, sin URL directa proporcionada)
