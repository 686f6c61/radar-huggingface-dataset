# ndgold/Qwen4-35B-A3B-Basalt-Official-NVFP4

## Resumen

Qwen4-35B-A3B-Basalt-Official-NVFP4 es un empaquetado cuantizado en formato NVFP4 del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. El paquete ha sido publicado por el usuario ndgold como espejo publico del artefacto oficial de jesdga, y se distribuye como un unico fichero `.basalt` de 32,023 GiB (34.384.266.513 bytes) en formato Basalt v0.7.3 version 2.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4, desarrollada por Alibaba (Qwen Team), y esta orientado a tareas de generacion de texto, razonamiento y codigo con un coste de inferencia reducido gracias a su naturaleza MoE. La relevancia de esta publicacion radica en que ofrece una version cuantizada a 4 bits en punto flotante (NVFP4) que reduce drasticamente el peso en disco y la memoria necesaria frente a los pesos en precision completa, manteniendo presumiblemente una calidad cercana al original.

No obstante, la model card del repositorio es extremadamente escueta: no documenta la arquitectura interna, los datos de entrenamiento, la longitud de contexto, los idiomas soportados ni resultados de benchmarks. Toda la informacion tecnica detallada del modelo base debe consultarse en el repositorio oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el identificador del modelo; detalles internos no disponibles |
| Parametros totales | 35B (segun identificador `Qwen4-35B-A3B`) |
| Parametros activos | 3B (segun identificador `A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante, formato Basalt v0.7.3 version 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), fichero unico `Qwen4-35B-A3B-NVFP4.basalt` de 32,023 GiB |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base. Por el identificador `Qwen4-35B-A3B` se deduce que se trata de un Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que implica un enrutamiento disperso que activa solo una fraccion de los expertos en cada paso de inferencia. No se dispone de datos sobre numero de capas, dimension de atencion, numero de expertos, mecanismo de enrutamiento ni innovaciones como decodificacion especulativa o atencion lineal.

Tampoco hay informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF, DPO o RLVR. La model card del repositorio espejo unicamente documenta el proceso de empaquetado: la cuantizacion a NVFP4 en formato Basalt v0.7.3 version 2, con un fichero de 34.384.266.513 bytes y hash SHA-256 `09bc931b1a7b8e2544fcc2b9d8c567f72e778fd4b4cbad0d7c21f7a74e3d07c0`, copiado byte a byte del repositorio upstream `jesdga/Qwen4-35B-A3B-Basalt`.

## Capacidades

- Generacion de texto en lenguaje natural, segun la naturaleza del modelo base Qwen4-35B-A3B.
- Razonamiento y resolucion de problemas, presumiblemente con modo de razonamiento extendido si el modelo base lo soporta (no confirmado en la informacion disponible).
- Generacion de codigo y matematicas, capacidades tipicas de la familia Qwen, no verificadas en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Capacidad de vision, audio u otras modalidades: no disponible.
- Capacidad de ejecucion en hardware con soporte NVFP4 (GPU Blackwell o posteriores), implicita por el formato de cuantizacion.

## Casos de uso

- Inferencia de bajo coste en produccion: el formato NVFP4 reduce el peso a 32 GiB, permitiendo desplegar un modelo de 35B totales en GPUs con menos memoria que la requerida por pesos en BF16, manteniendo 3B parametros activos por token para baja latencia en escenarios de alto throughput.
- Asistentes de codigo en entornos con GPU Blackwell: el modelo puede integrarse en pipelines de generacion de codigo y revision automatica, aprovechando la aceleracion nativa de NVFP4 en hardware de ultima generacion.
- Servicio de chat multi-turno: al ser un MoE con 3B activos, el coste por token es bajo, adecuado para atender muchas conversaciones concurrentes en un servidor con una o dos GPUs.
- Procesamiento por lotes de documentos: la cuantizacion a 4 bits permite ejecutar tareas de resumen, extraccion y clasificacion sobre grandes volumenes de texto con un footprint de memoria reducido.
- Despliegue en nodos de inferencia con VRAM limitada: frente a la version BF16, el pack NVFP4 facilita ejecutar el modelo en GPUs de 48-80 GB sin necesidad de tensor parallelism agresivo.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir la degradacion de calidad de NVFP4 frente al modelo base en tareas de razonamiento y codigo.
- Base para fine-tuning con QLoRA: el formato cuantizado puede servir como punto de partida para adaptaciones ligeras si el runtime Basalt lo permite (no confirmado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32 GiB solo para los pesos en NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 40-48 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) o posteriores, que soportan NVFP4 de forma nativa; en arquitecturas anteriores el formato puede requerir emulacion o no ser compatible.
- Compatibilidad con GPU de consumo: no confirmada; las RTX 50xx con soporte NVFP4 podrian ejecutarlo, pero no hay datos en la informacion disponible.
- Opciones de despliegue: el formato Basalt v0.7.3 requiere un runtime compatible con Basalt; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-Official-NVFP4 | 35B totales / 3B activos | no disponible | Apache-2.0 | Basalt NVFP4 | Hugging Face (espejo) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en esta ficha | safetensors presumiblemente | Hugging Face (oficial) |
| jesdga/Qwen4-35B-A3B-Basalt (upstream) | 35B totales / 3B activos | no disponible | Apache-2.0 | Basalt NVFP4 | Hugging Face (upstream) |

No se dispone de informacion sobre modelos alternativos de la misma categoria (por ejemplo, otros MoE de ~30-40B con ~3B activos) en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma o contexto.
- El repositorio es un espejo no oficial: el autor del paquete es ndgold, no el equipo de Qwen; la responsabilidad sobre la integridad del artefacto recae en el hash SHA-256 publicado.
- El formato Basalt v0.7.3 es propietario o especifico de un runtime concreto; la portabilidad a otros motores de inferencia (vLLM, llama.cpp, TGI) no esta garantizada.
- NVFP4 requiere hardware con soporte nativo (Blackwell); en GPUs anteriores el rendimiento o la compatibilidad pueden verse degradados.
- La cuantizacion a 4 bits puede introducir perdida de calidad frente al modelo base en tareas sensibles a precision numerica, como matematicas o razonamiento de multiples pasos; no hay evaluaciones publicadas que lo cuantifiquen.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que deben verificarse en su repositorio oficial.
- No hay informacion sobre el pipeline de la tarea ni sobre los idiomas soportados, lo que dificulta su evaluacion previa al despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ndgold/Qwen4-35B-A3B-Basalt-Official-NVFP4
- Repositorio upstream del pack Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
