# 1bit-MONSTER/gpt-oss-120b-GGUF

## Resumen

Este repositorio no contiene un modelo nuevo, sino una redistribucion (mirror) del GGUF cuantizado de `openai/gpt-oss-120b`, el modelo de mezcla de expertos (MoE) publicado por OpenAI bajo licencia Apache 2.0. En concreto, aloja los bytes de la cuantizacion Dynamic 2.0 `UD-Q4_K_XL` generada por Unsloth, sin reconvertir ni recuantizar, empaquetada en dos shards que suman aproximadamente 63 GiB. El autor, 1bit-MONSTER, lo rehostea para que sea consumible desde su propio motor de inferencia (1bit engine), que sigue la ruta GGUF de llama.cpp sobre hardware "HRX GPU".

El modelo subyacente es un transformer disperso con unos 116.829.156.672 parametros totales segun los safetensors del repositorio base, disenado por OpenAI para razonamiento, generacion de codigo y uso agéntico con tool calling. La relevancia de esta ficha esta en que permite ejecutar un modelo de escala ~117B en infraestructura propia mediante cuantizacion de 4 bits, a costa de ~63 GiB de memoria residente, lo que lo situa fuera del alcance de GPUs de consumo individuales pero dentro de estaciones de trabajo y nodos multi-GPU.

Para evaluar el modelo conviene tener presente que las capacidades, el contexto y el entrenamiento son los del `gpt-oss-120b` original; este repositorio solo aporta el formato de pesos y el empaquetado. Cualquier decision de produccion deberia contrastarse contra la model card de OpenAI y la de Unsloth, no contra este mirror.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 116.829.156.672 (~117B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0 de Unsloth), 4 bits; otras variantes no incluidas en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF, dividido en 2 shards (`-00001-of-00002`, `-00002-of-00002`) |
| Tamano del repositorio | ~63 GB (63 GiB segun la model card) |
| Modelo base | openai/gpt-oss-120b (via unsloth/gpt-oss-120b-GGUF, revision ff1a82da6ad466e32284fa3d2b86694db3204789) |
| Descargas / likes | 655 / 0 |
| Fecha de creacion / actualizacion | 2026-09-26 / 2026-12-02 |

## Arquitectura y entrenamiento

La arquitectura es la del `gpt-oss-120b` de OpenAI: un transformer con mezcla de expertos y ~117B parametros totales. La informacion disponible en este repositorio no detalla el numero de expertos, los parametros activos por token, la longitud de contexto nativa ni la composicion del dataset de entrenamiento; esos datos deben consultarse en la model card de `openai/gpt-oss-120b`. Tampoco se documenta aqui si hubo RLHF, DPO u otras fases de alineamiento.

La unica innovacion tecnica atribuible a este repositorio es el empaquetado: la cuantizacion Dynamic 2.0 de Unsloth (`UD-Q4_K_XL`) aplica precision variable por tensor, preservando en mayor medida las capas sensibles mientras comprime el resto, y el resultado se divide en dos shards que llama.cpp encadena automaticamente al apuntar al primero. El autor declara explicitamente que no ha cuantizado, convertido ni reescrito la model card de los bytes originales.

## Capacidades

Las capacidades funcionales corresponden al modelo base; este repositorio no anade ninguna. En la informacion disponible constan las siguientes, derivadas de los tags y la model card:

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y generacion de codigo: atribuibles al modelo base `gpt-oss-120b`, aunque no se detallan en este repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere despliegue mediante servidores de inferencia tipo API.
- Ejecucion en el motor propietario del autor (`1bit serve --device hrx`) y en la ruta GGUF de llama.cpp.
- Tool calling, modo de razonamiento explicito, multilingueismo y soporte de vision: no disponibles en la informacion proporcionada para este repositorio; deben verificarse en la model card de OpenAI.

## Casos de uso

- Despliegue autoalojado de un modelo de escala ~117B en 4 bits: con ~63 GiB de memoria residente, encaja en nodos con varias GPUs de 24-80 GB o en servidores con gran cantidad de RAM, permitiendo inferencia privada sin depender de APIs externas.
- Servicio conversacional con endpoints compatibles: el tag `endpoints_compatible` permite exponerlo tras un servidor HTTP y consumirlo desde aplicaciones existentes que ya hablan el formato de API de chat.
- Evaluacion comparativa de cuantizaciones: al ser un mirror fiel del `UD-Q4_K_XL` de Unsloth, sirve para medir la perdida de calidad frente al modelo en bf16 en tareas de razonamiento y codigo.
- Procesamiento por lotes offline: la ruta llama.cpp admite ejecucion en CPU/GPU mixta, adecuada para tareas de sintesis, clasificacion o extraccion sobre volumenes grandes donde la latencia no es critica.
- Reproducibilidad de experimentos: al fijar la revision `ff1a82da6ad466e32284fa3d2b86694db3204789`, se garantiza que los pesos evaluados son identicos a los de Unsloth en esa revision.
- Integracion en el ecosistema 1bit: el comando `1bit serve` con `--device hrx` esta pensado para el motor del autor, util si ya se opera esa infraestructura.
- Prototipado de agentes con tool calling: si se confirma esa capacidad en el modelo base, el contexto de trabajo es el de `gpt-oss-120b`; conviene validarla antes de disenar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Este repositorio no incluye mediciones de MMLU, HumanEval, GSM8K ni de perplejidad tras la cuantizacion `UD-Q4_K_XL`. Cualquier cifra de rendimiento debe tomarse de la documentacion de OpenAI (modelo base) o de Unsloth (impacto de la cuantizacion), no de este mirror.

## Requisitos de hardware

- Memoria: aproximadamente 63 GiB residentes para cargar los dos shards `UD-Q4_K_XL`; la model card indica que se necesita "una cantidad comparable de memoria residente".
- GPU de consumo: no cabe en una unica GPU de 24 GB (RTX 4090) ni de 32 GB; requeriria reparto entre varias GPUs o descarga parcial a RAM del sistema, con la penalizacion de latencia correspondiente.
- GPUs profesionales: un nodo con 2x A100 80 GB o 2x H100 80 GB deja margen suficiente para pesos y cache KV; 4x RTX 4090 24 GB (96 GB) tambien es viable si el motor soporta tensor parallelism o reparto por capas.
- CPU/RAM: la ruta llama.cpp permite ejecucion hibrida CPU+GPU; con 64 GB de RAM y sin GPU es posible tecnicamente, pero con throughput muy bajo.
- Opciones de despliegue: llama.cpp (formato nativo), el motor `1bit` del autor (`1bit serve -m ... --device hrx`) y, presumiblemente, cualquier servidor compatible con GGUF; vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. No se han publicado mediciones para esta cuantizacion en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/gpt-oss-120b-GGUF (este) | ~117B totales (MoE) | no disponible | GGUF UD-Q4_K_XL, 2 shards, ~63 GiB | Apache 2.0 | Hugging Face, 655 descargas |
| openai/gpt-oss-120b | ~117B totales (MoE) | no disponible | safetensors (bf16 y otros) | Apache 2.0 | Hugging Face, modelo oficial |
| unsloth/gpt-oss-120b-GGUF | ~117B totales (MoE) | no disponible | GGUF, multiples cuantizaciones (incluida UD-Q4_K_XL) | Apache 2.0 | Hugging Face, origen de estos bytes |

La diferencia practica entre los tres es el formato y el empaquetado, no el modelo: mismos pesos, misma licencia y, previsiblemente, mismo comportamiento. Este mirror anade el soporte del motor 1bit y la division en dos shards; Unsloth ofrece mas variedad de cuantizaciones; OpenAI es la referencia en precision completa.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de `gpt-oss-120b` (sesgos, alucinaciones, idiomas cubiertos) se hereda integra y no se documenta en este repositorio.
- La cuantizacion a 4 bits introduce degradacion respecto a bf16; su magnitud no esta medida en la informacion disponible.
- El repositorio no declara idiomas soportados ni longitud de contexto; no debe asumirse ninguno sin consultar la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de atribucion y las politicas de uso aceptable de OpenAI para el modelo base.
- El comando de ejecucion documentado depende de un motor propietario (`1bit serve`, dispositivo `hrx`); fuera de ese entorno hay que usar llama.cpp u otro runtime GGUF.
- El repositorio tiene 0 likes y 655 descargas, por lo que no cuenta con validacion de la comunidad; para produccion es mas prudente descargar directamente de `unsloth/gpt-oss-120b-GGUF` o de `openai/gpt-oss-120b`.
- Los tags de la model card no detallan tool calling, modo de razonamiento ni vision; verificar esas capacidades antes de disenar flujos agénticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gpt-oss-120b-GGUF
- Modelo base oficial: https://huggingface.co/openai/gpt-oss-120b
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/gpt-oss-120b-GGUF
- Revision exacta rehosteada: https://huggingface.co/unsloth/gpt-oss-120b-GGUF/tree/ff1a82da6ad466e32284fa3d2b86694db3204789
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Indice de familias del autor: https://huggingface.co/1bit-MONSTER#families
