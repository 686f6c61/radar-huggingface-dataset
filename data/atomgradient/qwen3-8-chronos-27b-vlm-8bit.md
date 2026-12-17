# AtomGradient/Qwen3.8-Chronos-27B-VLM-8bit

## Resumen

Qwen3.8-Chronos-27B-VLM-8bit es un paquete de pesos en formato safetensors cuantizados a 8 bits publicado por AtomGradient, que adapta el modelo base mlx-community/Qwen3.8-27B-8bit para su uso con el framework Chronos (version v0.6.16) de aprendizaje continuo. El paquete incorpora dos "puentes" de manifold de roles firmados: uno de texto (`chronos_coupling.v9rk`, con firma `0x1c9 (VSP1)`) y otro visual (`chronos_coupling_vision.v9rk`, con `flags=25`), lo que habilita capacidades de vision-lenguaje (VLM) dentro del ecosistema Chronos.

El modelo esta orientado a despliegue on-device y a escenarios de memoria persistente y aprendizaje continuo: la API de Chronos permite almacenar recuerdos (`remember`) y consultarlos (`ask`) con estado de cognicion persistente en disco. La relevancia actual radica en que propone un flujo de trabajo alternativo al fine-tuning clasico para incorporar conocimiento de forma incremental en un VLM de 27B cuantizado a 8 bits, con licencia Apache-2.0.

El repositorio ocupa 29,5 GB y no registra descargas ni likes en el momento de la consulta. No se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; modelo base Qwen3.8 de 27B adaptado para Chronos) |
| Parametros totales | no disponible (el nombre indica 27B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atencion, numero de capas o dimensiones). Las etiquetas del repositorio indican `qwen3_5`, `qwen3.8`, `vlm` y `vision`, lo que sugiere una arquitectura multimodal derivada de la familia Qwen3.8 de 27B, pero no se detallan sus componentes.

El paquete se presenta como una adaptacion de `mlx-community/Qwen3.8-27B-8bit` para el framework Chronos v0.6.16. La innovacion tecnica declarada consiste en dos puentes de manifold de roles firmados: uno para texto (`chronos_coupling.v9rk`, firma `0x1c9 (VSP1)`) y otro para vision (`chronos_coupling_vision.v9rk`, `flags=25`). No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta si el proceso de adaptacion implica reentrenamiento de pesos o solo la incorporacion de los artefactos de acoplamiento de Chronos.

## Capacidades

- Generacion de texto y respuesta a preguntas en lenguaje natural mediante la API `ChronosBrain.ask`.
- Memoria persistente y aprendizaje continuo: la API `remember` almacena hechos en un directorio de estado (`state_dir`) que persiste entre sesiones.
- Capacidades de vision-lenguaje (VLM) habilitadas por el puente visual `chronos_coupling_vision.v9rk`.
- Recuperacion de informacion almacenada en la memoria de cognicion del framework Chronos.
- Despliegue on-device segun las etiquetas del repositorio.
- Soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente personal con memoria persistente: el modelo puede almacenar hechos del usuario con `brain.remember()` y recuperarlos en sesiones posteriores con `brain.ask()`, lo que resulta adecuado para aplicaciones donde la continuidad entre conversaciones es critica.
- Base de conocimiento local para equipos de desarrollo: permite registrar decisiones tecnicas (por ejemplo, puertos, configuraciones, credenciales de entorno) y consultarlas en lenguaje natural sin depender de servicios externos.
- Analisis de documentos e imagenes en local: gracias al puente visual, puede procesar entradas multimodales en un entorno on-device, util para entornos con requisitos de privacidad.
- Prototipado de agentes con estado: el framework Chronos separa el estado de cognicion (`state_dir`) de los pesos, lo que facilita versionar y auditar la memoria del agente de forma independiente.
- Investigacion en aprendizaje continuo: el paquete sirve como banco de pruebas para experimentar con actualizacion incremental de conocimiento sin reentrenar el modelo completo.
- Despliegue en estaciones de trabajo con GPU consumer: al estar cuantizado a 8 bits, el paquete de 29,5 GB puede cargarse en hardware con VRAM suficiente, evitando infraestructura de servidor dedicada.
- Integracion en pipelines de asistencia tecnica interna: el modelo puede responder consultas sobre documentacion y estado de proyectos almacenados en su memoria de cognicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un paquete de 29,5 GB en 8 bits requiere al menos ~30 GB de VRAM para cargar los pesos, mas overhead de activaciones y contexto (el recuento de parametros no esta verificado, por lo que esta cifra es solo una estimacion basada en el tamano del repositorio).
- GPU recomendadas: no disponible en la documentacion. Por tamano del paquete, serian necesarias GPU con 40 GB o mas de VRAM (A100 40GB/80GB, H100) o configuraciones multi-GPU consumer.
- GPU consumer: no cabe en GPU consumer de 24 GB (RTX 4090) sin tecnicas adicionales de offloading o cuantizacion mas agresiva, segun el tamano del repositorio.
- Opciones de despliegue: el autor documenta el uso de `chronos-learn` y `chronos-infer` (clase `ChronosBrain`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Chronos-27B-VLM-8bit | 27B (segun nombre, no verificado) | no disponible | 8 bits | Apache-2.0 | Adaptacion para Chronos con puentes de texto y vision |
| mlx-community/Qwen3.8-27B-8bit | 27B (segun nombre) | no disponible | 8 bits | no disponible en la ficha | Modelo base del que deriva este paquete |
| Otros VLM de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 27B proviene unicamente del nombre del repositorio.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad del modelo.
- No se documentan los idiomas soportados; no se puede asumir cobertura multilingue.
- La longitud de contexto es desconocida, lo que impide planificar cargas de trabajo con ventanas largas.
- El modelo depende del framework Chronos (`chronos-learn`, `chronos-infer`) y de sus artefactos de acoplamiento firmados; no es un paquete safetensors estandar cargable directamente con transformers, vLLM o llama.cpp.
- El repositorio no registra descargas ni likes, y la documentacion es minima; el soporte de la comunidad y la madurez del proyecto no estan contrastados.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `NOTICE.md` y `LICENSE-weights.txt` del repositorio para confirmar las atribuciones del modelo base.
- El despliegue on-device con 29,5 GB de pesos exige hardware de gama alta; no es viable en equipos consumer sin cuantizacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.8-Chronos-27B-VLM-8bit
- Modelo base: https://huggingface.co/mlx-community/Qwen3.8-27B-8bit
- Atribucion y licencia de pesos: https://huggingface.co/AtomGradient/Qwen3.8-Chronos-27B-VLM-8bit/blob/main/NOTICE.md y https://huggingface.co/AtomGradient/Qwen3.8-Chronos-27B-VLM-8bit/blob/main/LICENSE-weights.txt
