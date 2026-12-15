# joaoalvarenga/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo multimodal (image-text-to-text) desarrollado por DeepSeek AI, presentado como una version mejorada sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. Esta ficha describe la conversion a GGUF publicada por el usuario joaoalvarenga, pensada para ejecutar el modelo con llama.cpp en hardware local. El checkpoint original tiene 748.494.643.824 parametros (~748,5 mil millones) y el repositorio GGUF ocupa 699,8 GB repartidos en nueve shards.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de casi 750 mil millones de parametros fuera de infraestructura de datacenter, manteniendo los expertos enrutados en formato MXFP4 y ampliando a BF16 las tablas de embeddings Engram y los pesos lineales FP8. El modelo original declara un rendimiento global comparable a modelos open source varias veces mayores, aunque por debajo de los modelos propietarios lideres, segun los benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y tablas Engram; proyector de vision independiente |
| Parametros totales | 748.494.643.824 (~748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados; BF16 para embeddings Engram y pesos lineales FP8 expandidos; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 shards, ~698,85 GB) + mmproj BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE), segun se deduce del mantenimiento de los expertos enrutados en MXFP4 y de la mencion a "routed experts" en la model card. Incluye una tabla de embeddings Engram de 393,23 GB almacenada como un unico tensor en el shard 8, lo que constituye una innovacion estructural destacable respecto a arquitecturas convencionales. El checkpoint original contiene 1.043 tensores de texto y el proyector de vision 298 tensores.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py --outtype bf16 --use-temp-file` seguido de `llama-gguf-split --split-max-size 48G`, usando una revision concreta de llama.cpp. Los nombres, formas, tipos y longitudes de los 1.043 tensores de texto se verificaron contra el GGUF original. Esta release excluye el modulo de decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes mediante el proyector de vision BF16 (`--mmproj`).
- Uso de herramientas y llamadas a funciones en paralelo: la model card original destaca que el modelo usa parallel tool calling para reducir idas y vueltas y el tiempo de espera en tareas agente.
- Razonamiento matematico de nivel investigacion (evaluado en THU-ResearchMath).
- Capacidades de agente de codigo y de sistema operativo (Terminal-Bench, SWE-sweep, OSWorld).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de codigo autonomos: el modelo obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que es adecuado para tareas de edicion y resolucion de problemas en repositorios dentro de un harness tipo Claude Code.
- Automatizacion de tareas de escritorio y navegador: con 83,3 en OSWorld V2.1 (subset offline) puede operar interfaces graficas y flujos multi-paso, reduciendo el numero de rondas de llamadas a herramientas gracias al tool calling paralelo.
- Investigacion matematica asistida: THU-ResearchMath (65,7) indica utilidad para resolver problemas de nivel investigacion y verificar derivaciones, aunque por debajo de modelos propietarios.
- Analisis de documentos con imagenes: al soportar image-text-to-text, puede extraer informacion de capturas, diagramas y formularios combinando el proyector BF16 con el modelo de texto.
- Despliegue local en entornos con GPU de gran memoria: la conversion GGUF permite servir el modelo con llama-server en un cluster de GPUs, util para equipos que necesitan inferencia privada sin salida a internet.
- Evaluacion comparativa de cuantizaciones: al conservar MXFP4 en expertos y BF16 en el resto, sirve como referencia para medir el impacto de la cuantizacion en modelos MoE de gran escala.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (checkpoint original, no validados de forma independiente para la conversion GGUF):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3* | 74,9* | 80,0 | 79,6 | 75,5* | 87,2* |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Los benchmarks de agente de codigo se evaluaron con el harness de Claude Code. En OSWorld V2.1, las puntuaciones con asterisco corresponden al subset offline oficial de 82 tareas sin acceso a internet. THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matematicas de nivel investigacion. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio GGUF ocupa 699,8 GB, por lo que la inferencia completa requiere del orden de 700 GB o mas de memoria combinada (VRAM y RAM).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano, se necesitan multiples aceleradores de datacenter (tipo A100/H100/H200) o un sistema con gran cantidad de RAM y offload.
- GPU de consumo: no cabe en una RTX 4090 ni en GPUs consumer individuales; el shard 8 contiene un unico tensor de 393,23 GB, lo que impone un requisito de memoria y de sistema de ficheros importante.
- Despliegue: llama.cpp (build con soporte DeepSeek V4.1), llama-server con `--mmproj` para vision o sin el para texto; descarga con Hugging Face CLI (`hf download`).
- Latencia y throughput: no disponibles; la model card indica que la inferencia y los benchmarks no han sido validados independientemente para esta conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Terminal-Bench 4.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (esta ficha, GGUF) | ~748,5 mil millones | no disponible | 61,1 | MIT | Hugging Face (GGUF) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 39,2 | MIT (segun el modelo base) | Hugging Face |
| Minimax M4 | no disponible | no disponible | 56,6 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | 68,2 | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion GGUF no ha sido validada de forma independiente en inferencia ni en benchmarks; los resultados citados corresponden al checkpoint original.
- Se excluye el modulo de decodificacion especulativa, por lo que no se aprovecha esa aceleracion.
- El shard 8 contiene un tensor de 393,23 GB; el sistema de ficheros y la memoria deben soportar ese tamano.
- Requiere una build de llama.cpp con soporte especifico para DeepSeek V4.1.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue concreta.
- Licencia MIT: permite uso comercial, pero conviene verificar los terminos del checkpoint original y de los componentes de vision.
- El modelo original queda por debajo de los modelos propietarios lideres en los benchmarks publicados, especialmente en THU-ResearchMath y Terminal-Bench Science.

## Enlaces

- Repositorio GGUF: https://huggingface.co/joaoalvarenga/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint fuente (revision): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp usada: https://github.com/ggml-org/llama.cpp/tree/0980447e53de96698b19db261baba9a21d6a3707
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
