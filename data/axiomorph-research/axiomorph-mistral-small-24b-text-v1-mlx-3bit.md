# axiomorph-research/Axiomorph-Mistral-Small-24B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Mistral-Small-24B-Text-v1-MLX-3bit es una cuantizacion en 3 bits del modelo mistralai/Mistral-Small-24B-Instruct-2501, empaquetada por axiomorph-research en formato MLX para su ejecucion en Apple Silicon a traves de mlx-lm. Reduce el checkpoint original de 43,92 GiB en bfloat16 a 10,01 GiB (4,39 veces menor), lo que permite desplegar un modelo de 24.000 millones de parametros en Macs con 16 GB o mas de memoria unificada.

El empaquetado es un paquete MLX estandar con tres shards de safetensors, tokenizador, plantilla de chat y fichero SHA256SUMS, sin codigo Python personalizado (trust_remote_code=False). Segun el autor, conserva el 98,35 % del rendimiento del modelo en precision completa, con una media macro de 75,59 % frente al 76,86 % del bfloat16 en seis benchmarks publicos.

Es relevante para desarrolladores que quieren ejecutar localmente un modelo conversacional de 24B con capacidades de codigo y matematicas en hardware de consumo de Apple, sin GPU dedicada y sin paso de conversion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Mistral-Small-24B-Instruct-2501); no se detallan mas rasgos en la informacion disponible |
| Parametros totales | 24.000 millones (modelo base Mistral-Small-24B); cuantizado a 3 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del empaquetado |
| Tipos de cuantizacion | 3 bits (MLX); KV cache con --kv-bits 4 recomendado en sistemas de 16 GB |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, italiano, chino, japones y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tres shards) para MLX; tamano del repo 10,8 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 3 bits del checkpoint mistralai/Mistral-Small-24B-Instruct-2501, que emplea una arquitectura transformer de 24.000 millones de parametros. El autor no describe en la model card detalles del preentrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO, mas alla de heredar las caracteristicas del modelo base.

La innovacion principal del empaquetado es la cuantizacion a 3 bits en formato MLX, que reduce el peso de 43,92 GiB a 10,01 GiB manteniendo el 98,35 % de la media macro del bfloat16 en seis benchmarks. Segun el autor, el paquete esta disenado para sistemas Apple Silicon con 16 GB o mas de memoria unificada mediante mlx-lm y requiere mlx >= 0,33.0 y mlx-lm >= 0,32.2.

## Capacidades

- Generacion de texto conversacional, codigo y matematicas, segun las etiquetas del modelo y los benchmarks publicados.
- Soporte multilingue en nueve idiomas: ingles, frances, aleman, espanol, portugues, italiano, chino, japones y coreano.
- Plantilla de chat incluida (chat_template.jinja) para uso conversacional.
- Servidor local compatible con la API de OpenAI mediante mlx_lm.server.
- Inicio rapido con mlx_lm.generate y la API de Python de mlx-lm.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la model card del empaquetado.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar funciones y tests en Python desde la linea de comandos con mlx_lm.generate, o dentro de un IDE, aprovechando su puntuacion de 84,76 % en HumanEval.
- Chat conversacional offline: con la plantilla de chat y el servidor local OpenAI-compatible, se puede desplegar un asistente multilingue sin conexion para equipos con Macs de 16 GB o mas.
- Prototipado de aplicaciones basadas en LLM: el servidor mlx_lm.server expone una API compatible con OpenAI en el puerto 8080, util para probar flujos de desarrollo contra una API local.
- Estudio de cuantizacion en Apple Silicon: el paquete permite comparar el rendimiento del modelo en 3 bits frente al bfloat16 en los seis benchmarks publicados, sirviendo de referencia para investigacion sobre cuantizacion MLX.
- Tareas de matematicas y razonamiento de nivel escolar: su resultado de 83,70 % en GSM8K lo hace util para tutoria o resolucion automatizada de problemas paso a paso en local.
- Generacion de codigo en pipelines de desarrollo: con mlx-lm y la API de Python se puede integrar la generacion de codigo en scripts y herramientas de CI/CD locales en equipos Apple.
- Evaluacion multilingue: los nueve idiomas soportados permiten ejecutar pruebas de generacion y clasificacion en ingles, frances, aleman, espanol, portugues, italiano, chino, japones y coreano.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card del empaquetado:

| Benchmark | Metrica | Mistral-Small-24B bfloat16 (43,92 GiB) | Axiomorph MLX 3bit (10,01 GiB) |
|---|---|---|---|
| ARC-Challenge (1.172) | Accuracy | 66,38 % | 61,95 % |
| MMLU (14.042) | Accuracy | 78,83 % | 76,29 % |
| HellaSwag (10.042) | Accuracy | 83,00 % | 80,27 % |
| HumanEval (164) | pass@1 | 80,49 % | 84,76 % |
| MBPP sanitizado (257) | pass@1 | 69,65 % | 66,54 % |
| GSM8K (1.319) | Exact Match | 82,79 % | 83,70 % |
| Media macro de 6 benchmarks | Mean | 76,86 % | 75,59 % |

## Requisitos de hardware

- Memoria unificada: 16 GB o mas en Apple Silicon, segun el autor; en sistemas de 16 GB se recomienda --kv-bits 4 y contextos modestos; 24 GB o mas recomendados para contextos largos y multitarea pesada.
- Tamano de los pesos: 10,01 GiB en el checkpoint de 3 bits, frente a 43,92 GiB en bfloat16.
- GPU: disenado especificamente para Apple Silicon; no se indican requisitos ni rendimiento para GPU NVIDIA, AMD o CPU.
- Opciones de despliegue: mlx-lm (generacion, API de Python y servidor OpenAI-compatible); no se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la model card (el autor invita a compartir mediciones de velocidad reales).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Mistral-Small-24B-Text-v1-MLX-3bit | 24B en 3 bits | No disponible | 75,59 % | Apache-2.0 | Hugging Face, formato MLX |
| mistralai/Mistral-Small-24B-Instruct-2501 | 24B | No disponible en esta ficha | 76,86 % | Apache-2.0 | Hugging Face, bfloat16 |
| Otras cuantizaciones de Mistral-Small-24B (por ejemplo GGUF) | 24B cuantizado | No disponible | No disponible | Apache-2.0 | No disponible en la informacion proporcionada |

El modelo empaquetado pierde 1,27 puntos de media macro frente al bfloat16, pero mejora en HumanEval y GSM8K, a cambio de un tamano 4,39 veces menor.

## Limitaciones y advertencias

- Compromiso de precision: la cuantizacion a 3 bits reduce la exactitud en tareas de conocimiento y razonamiento, por ejemplo en ARC-Challenge (61,95 % frente a 66,38 %) y MBPP (66,54 % frente a 69,65 %).
- Memoria: en sistemas de 16 GB de memoria unificada hay que usar --kv-bits 4 y contextos cortos; el uso real de memoria y la velocidad varian con la longitud de contexto, la version de macOS, las aplicaciones en segundo plano y el hardware.
- Limitaciones heredadas: el modelo arrastra la cobertura de idiomas, la fecha de corte de conocimiento y las limitaciones generales de mistralai/Mistral-Small-24B-Instruct-2501.
- Riesgo de alucinacion y sesgos: no se documentan en la model card del empaquetado; deben asumirse los del modelo base.
- Licencia: Apache-2.0, que permite uso comercial, pero no se han verificado restricciones adicionales de terceros por parte del empaquetado.
- Dependencias: requiere mlx >= 0,33.0 y mlx-lm >= 0,32.2 en Apple Silicon; no esta previsto para GPU dedicadas ni CPU.
- Popularidad: el repo tenia 0 descargas y 0 likes en el momento de la consulta (creado el 28 de diciembre de 2026), por lo que existe poca evidencia comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Mistral-Small-24B-Text-v1-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Hub de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- X: https://x.com/Axiomorph_AI
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
- Contacto: evals@axiomorph-research.org y feedback@axiomorph-research.org
