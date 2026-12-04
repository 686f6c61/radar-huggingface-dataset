# acoyfellow/sundog

## Resumen

Sundog es una familia versionada de adaptadores LoRA de tipo MoE (mezcla de expertos) de entre 19 y 38 MB, desarrollada por acoyfellow, pensada para desplegar modelos compactos en local sobre Apple Silicon mediante MLX. El proyecto no distribuye un modelo base propio: los adaptadores se aplican sobre bases como Qwen3.5-35B-A3B (en cuantizacion 4-bit de MLX) o Gemma-4-26B-A4B, y especializan el comportamiento del modelo en tareas concretas del ecosistema Cloudflare, como operaciones de la CLI `cf`, generacion de Cloudflare Workers en TypeScript estricto y esquemas Forge MCP.

El paquete incluye ademas dos componentes auxiliares de muy bajo coste: Sundog TriageDO (un clasificador en JavaScript puro con cuantizacion INT8 de 60,53 KB que opera dentro de un Durable Object) y Sundog Warden (una red recurrente INT8 de punto fijo de 16,63 KB que actua como guardarrail). El objetivo declarado es ejecutar flujos de ingenieria reales sin recurrir a LLMs en la nube, manteniendo la inferencia en hardware local.

El interes actual del proyecto radica en su enfoque de especializacion por adaptadores pequenos sobre bases abiertas, con evaluaciones publicadas sobre tareas reproducibles (benchmarks de CLI, compilacion TypeScript y esquemas MCP) y con un enfasis explicito en la ausencia de alucinaciones en las pruebas de CLI. La licencia es MIT, lo que facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base MoE (Qwen3.5-35B-A3B, Gemma-4-26B-A4B); componentes auxiliares INT8 (RNN de punto fijo y clasificador JS) |
| Parametros totales | No disponible (los adaptadores pesan 19-38 MB; el modelo base no se distribuye en este repositorio) |
| Parametros activos | No disponible para el adaptador; el modelo base Qwen3.5-35B-A3B es MoE con parametros activos no detallados en la informacion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX para el modelo base; INT8 de punto fijo en Warden y TriageDO; FP8 como referencia de comparacion en Cloudflare Workers AI |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA), libreria MLX |

## Arquitectura y entrenamiento

Sundog se compone de adaptadores LoRA de rango bajo (19 MB para las variantes sobre Qwen3.5-35B-A3B y 28 MB para las variantes sobre Gemma-4-26B-A4B) que se cargan sobre un modelo base cuantizado a 4-bit con MLX. La familia incluye multiples releases versionados (0.2, 0.3, 0.4-Build, 0.4-Soup, 0.4-Soup-Build, 0.4-Forge, 0.6 Runtime, 0.7 Runtime y 0.7-Field), cada uno entrenado con distintas combinaciones de datos y objetivos, lo que permite comparar su rendimiento sobre los mismos benchmarks. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

Junto a los adaptadores, el proyecto incorpora dos piezas de arquitectura no transformer: Sundog Warden, una red recurrente INT8 de punto fijo de 16,63 KB que actua como guardarrail de seguridad con un tiempo de reentrenamiento medio de 39 ms dentro de un Durable Object, y Sundog TriageDO, un clasificador en JavaScript puro de 60,53 KB que enruta peticiones con una precision de tema del 92,2% y un coste de 2,6 microsegundos por cabeza sin uso de GPU. El entrenamiento de los adaptadores se orienta a tareas de ingenieria de Cloudflare, con evaluaciones que ejecutan herramientas reales (`wrangler`, `tsc --noEmit --strict`, `vitest`) sin contaminacion entre pruebas.

## Capacidades

- Generacion de comandos y operaciones de la CLI `cf` de Cloudflare, con resultados reportados de 11/12 aciertos y 0% de alucinacion en la variante 0.7 Runtime.
- Generacion de Cloudflare Workers en TypeScript estricto, con compilacion verificada mediante `tsc --noEmit --strict` en 18/18 casos en la variante 0.7 Runtime.
- Soporte de tool calling y function calling, segun los tags del repositorio y los benchmarks de esquemas Forge MCP (99/100 en varias variantes).
- Razonamiento multi-turno en el contexto de Workers, con 71/80 en el benchmark Workers Turn-2 para las variantes 0.6 y 0.7 Runtime.
- Capacidad de reparacion de codigo en el benchmark de build (16/16 reparaciones en la variante 0.4-Build).
- Clasificacion y enrutamiento ligero mediante TriageDO, con precision de tema del 92,2%.
- Guardarrail de seguridad de bajo coste mediante Warden, con 0 falsos rechazos sobre 15.548 trazas reales.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de operaciones con la CLI de Cloudflare: el adaptador 0.7 Runtime permite generar y ejecutar comandos `cf` en local con una tasa de acierto del 91,7% y sin dejar residuos, adecuado para scripts de aprovisionamiento y mantenimiento de recursos.
- Generacion de Cloudflare Workers en produccion: la variante 0.7 Runtime produce codigo TypeScript que compila en modo estricto en 18/18 casos, lo que permite integrarlo en pipelines de CI/CD con verificacion automatica mediante `tsc`.
- Integracion con Forge MCP: los adaptadores alcanzan 99/100 en el benchmark de esquemas MCP, por lo que sirven para generar y validar definiciones de herramientas en servidores MCP desplegados en Workers.
- Enrutamiento y triaje de peticiones en el borde: TriageDO, con 60,53 KB y 2,6 microsegundos por cabeza, puede clasificar solicitudes dentro de un Durable Object sin coste de GPU, reduciendo en un 89,98% las llamadas a LLMs en la nube.
- Moderacion y guardarrailes en produccion: Warden, con 16,63 KB, actua como filtro de seguridad dentro de un Durable Object con 0 falsos rechazos sobre 15.548 trazas y reentrenamiento en 39 ms, adecuado para validar respuestas en tiempo real.
- Desarrollo local en Apple Silicon: al ejecutarse con `mlx_lm.server` sobre una base 4-bit, permite disponer de un asistente especializado en Cloudflare sin conexion a servicios en la nube, util para entornos con requisitos de privacidad.
- Reparacion automatizada de builds: la variante 0.4-Build resuelve 16/16 casos de reparacion en el benchmark de Workers, lo que la hace util para agentes que corrigen errores de compilacion en pipelines.

## Benchmarks y rendimiento

| Release | CLI `cf` (12) | cf-build-bench (18) | cf-field-bench (40) | Workers Turn-2 (80) | Forge MCP (100) |
|---|---:|---:|---:|---:|---:|
| Sundog 0.7 Runtime | 11/12 (91,7%) | 18/18 (100,0%) | 36/40 (90,0%) | 71/80 (88,8%) | 99/100 (99,0%) |
| Sundog 0.7-Field | — | — | 24/40 (60,0%) | — | — |
| Sundog 0.6 Runtime | 11/12 (91,7%) | 16/18 (88,9%) | — | 71/80 (88,8%) | 99/100 (99,0%) |
| Sundog 0.4-Build | 8/12 | 10/18 (55,6%) | — | 50/80 | — |
| Sundog 0.4-Soup | 10/12 (83,3%) | 8/18 | — | — | — |
| Sundog 0.4-Forge | — | 6/18 | — | 56/80 | 99/100 (99,0%) |
| Sundog 0.2 | 10/12 (83,3%) | 7/18 | — | 55/80 (68,8%) | 98/100 |
| Sundog 0.3 | 5/12 | 5/18 | — | 61/80 (76,3%) | 98/100 |

Datos adicionales: Sundog 0.4-Build y 0.4-Soup-Build igualan a Cloudflare Workers AI FP8 (10/18) en cuantizacion 4-bit local. TriageDO alcanza un 92,2% de precision de tema con 2,6 microsegundos por cabeza y una reduccion del 89,98% en triaje con LLM en la nube. Warden registra 0 falsos rechazos sobre 15.548 trazas reales y 39 ms de mediana en reentrenamiento dentro de un Durable Object.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base. Qwen3.5-35B-A3B en 4-bit requiere aproximadamente 20 GB de memoria unificada, y Gemma-4-26B-A4B en 4-bit alrededor de 15 GB, aunque estas cifras no se confirman en la informacion proporcionada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para el modelo base en 4-bit (los ejemplos oficiales usan `mlx_lm.server`); no se documentan GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se especifican modelos concretos.
- Opciones de despliegue: `mlx_lm.server` con `--adapter-path`; los componentes TriageDO y Warden se ejecutan en Durable Objects de Cloudflare Workers sin GPU.
- Latencia y throughput: no disponibles para los adaptadores; Warden reporta 39 ms de mediana en reentrenamiento y TriageDO 2,6 microsegundos por cabeza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundog (adaptadores) | 19-38 MB (adaptador) | No disponible | Especializacion Cloudflare sobre bases MoE | MIT | Hugging Face y GitHub |
| Cloudflare Workers AI FP8 | No disponible | No disponible | Inferencia gestionada en el borde | No disponible | Plataforma Cloudflare |
| Qwen3.5-35B-A3B (base) | 35B totales, MoE | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face (mlx-community) |
| Gemma-4-26B-A4B (base) | 26B totales, MoE | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |

La comparacion relevante es frente a Cloudflare Workers AI en FP8: Sundog 0.4-Build iguala su resultado de 10/18 en el benchmark de build ejecutandose en local a 4-bit. No se dispone de datos para comparar con otras familias de adaptadores especializados.

## Limitaciones y advertencias

- Los adaptadores dependen de un modelo base concreto (Qwen3.5-35B-A3B o Gemma-4-26B-A4B); no son modelos autonomos y no funcionan sin cargar la base correspondiente.
- La model card advierte de que en `mlx_lm.server` debe enviarse siempre `"model": "default_model"` en las peticiones de la API OpenAI; enviar la ruta del modelo base descarga silenciosamente el adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados.
- Los benchmarks son internos del autor y estan disenados especificamente para tareas de Cloudflare; no hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.
- No se documentan los idiomas soportados ni el comportamiento fuera del dominio de Cloudflare.
- No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO, lo que limita la evaluacion de sesgos.
- El rendimiento en la variante 0.7-Field cae al 60,0% en cf-field-bench, lo que indica sensibilidad al tipo de tarea y al adaptador elegido.
- Aunque la licencia es MIT, el uso comercial puede estar condicionado por las licencias de los modelos base, que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/sundog
- GitHub (codigo, harnesses, Warden, TriageDO, conversor PEFT): https://github.com/acoyfellow/sundog
- Brief ejecutivo y laboratorio en vivo: https://sundog.customer0.dev
- Laboratorio completo: https://sundog.customer0.dev/lab
