# huawei-csl/Qwen3.6-35B-A3B-MACaQ-R-GGUF

## Resumen

Qwen3.6-35B-A3B-MACaQ-R-GGUF es una cuantizacion nativa en formato GGUF del modelo Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) de 34.660.610.688 parametros totales del que se activa una fraccion por token (la nomenclatura "A3B" indica aproximadamente 3.000 millones de parametros activos). La publica la organizacion huawei-csl, autora del metodo MACaQ (Mixed-precision / activation-aware quantization, segun el paper arXiv:2611.10649), y el paquete concreto aplica la variante "R" de refinado sobre los pesos originales de Qwen.

El aporte principal no es un modelo nuevo sino una receta de cuantizacion a 4 bits que, con el mismo tamano de fichero que la cuantizacion de referencia (22,36 GB), reduce la divergencia KL frente a FP16 de 0,015731 a 0,013367, es decir, una perdida de calidad aproximadamente un 15 % menor. Es relevante porque permite desplegar un MoE de ~35.000 millones de parametros en una unica GPU de consumo o en servidores modestos usando llama.cpp, sin sacrificar tanta fidelidad como las cuantizaciones estandar.

El modelo base mantiene las capacidades conversacionales de la familia Qwen3 y se distribuye bajo licencia Apache 2.0, lo que facilita el uso comercial. El repositorio contiene un unico fichero GGUF (Q4_K_XL) y no incluye el bloque de prediccion MTP; el contexto maximo del modelo base no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (unica variante publicada, 22,36 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (nativo, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3.6-35B-A3B, por lo que hereda su arquitectura MoE: 34.660.610.688 parametros almacenados de los que solo se activa un subconjunto por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano. El artefacto publicado es solo de inferencia (pesos cuantizados); no se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, porque corresponden al modelo base y no se incluyen en esta ficha.

La innovacion tecnica esta en el proceso de cuantizacion: MACaQ, descrito en el paper arXiv:2611.10649 y en el repositorio github.com/huawei-csl/MACaQ, produce un GGUF "nativo" refinado (variante R) sin necesidad de convertirlo posteriormente con herramientas genericas. Segun la model card, frente a la cuantizacion Unsloth UD-Q4_K_XL con identico tamano de 22,36 GB, MACaQ-R Q4_K_XL obtiene una divergencia KL a FP16 de 0,013367 frente a 0,015731. El pack no incluye el bloque de prediccion MTP (multi-token prediction), por lo que no se aplica decodificacion especulativa con ese bloque.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: capacidad heredada del modelo base Qwen3.6, sin datos cuantificados en la informacion disponible.
- Generacion de codigo y soporte de tool calling / function calling: heredados del modelo base; no se documenta en el repo.
- Modo de razonamiento extendido ("thinking"): el modelo base Qwen3 lo emplea habitualmente mediante etiquetas think; no se confirma en la informacion proporcionada.
- Uso como servidor HTTP compatible con la API de chat mediante `llama serve`.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Capacidades multilingues: no disponibles en los metadatos.
- Vision o audio: no constan en el repo (pipeline text-generation, sin modulos multimodales).

## Casos de uso

- Despliegue local en una sola GPU de 24 GB: el fichero Q4_K_XL de 22,36 GB cabe en tarjetas como RTX 4090 o RTX 5090 si se deja margen para la cache KV, lo que permite ejecutar un MoE de 35 B sin servidor dedicado.
- Asistente de programacion en el IDE o CLI: el modelo base Qwen3.6 soporta generacion de codigo y tool calling, y llama.cpp ofrece una interfaz de servidor local que los plugins de IDE pueden consumir.
- Backend de chat multi-turno con API propia: `llama serve` expone un endpoint compatible con clientes OpenAI; adecuado para prototipos y entornos con requisitos de privacidad donde no se quiere enviar datos a terceros.
- Evaluacion comparativa de metodos de cuantizacion: con KL 0,013367 frente a FP16, sirve como referencia en estudios que midan el impacto de la cuantizacion en tareas de razonamiento y codigo.
- Procesamiento por lotes en CPU o entornos sin GPU: llama.cpp permite ejecutar el GGUF en CPU (con mayor latencia), lo que encaja en pipelines offline de resumen o clasificacion.
- Investigacion sobre MoE cuantizados: el par (modelo base, cuantizacion MACaQ-R) facilita reproducir el paper arXiv:2611.10649 en experimentos de calidad de cuantizacion.
- Servidores edge o on-premise con GPU de gama media: 22,36 GB encaja en A6000 (48 GB) o en dos GPUs de 16 GB con reparto de capas, para despliegues con datos sensibles.

## Benchmarks y rendimiento

| Metrica | Unsloth UD-Q4_K_XL | MACaQ-R Q4_K_XL |
|---|---|---|
| Tamano GGUF | 22,36 GB | 22,36 GB |
| Divergencia KL a FP16 (menor es mejor) | 0,015731 | 0,013367 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el fichero GGUF ocupa 22,36 GB; se recomienda al menos 24 GB de VRAM para cargar los pesos al completo junto con la cache KV y el contexto de generacion.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090 (32 GB), RTX A6000 (48 GB), A100 40/80 GB, H100; el modelo cabe en una sola tarjeta de 24 GB al limite.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o superiores; en tarjetas de 16 GB puede ejecutarse de forma parcial con reparto CPU-GPU (mayor latencia).
- Despliegue: llama.cpp (`llama cli`, `llama serve`); tambien deberia ser funcional en derivados compatibles con GGUF (Ollama, llama-cpp-python), si bien la model card solo documenta llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la GPU, del contexto y del numero de expertos activados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base, FP16) | 34,66 B MoE | no disponible | Apache 2.0 | Hugging Face | Mayor peso en disco y VRAM; calidad de referencia |
| MACaQ-R Q4_K_XL (este) | 34,66 B MoE, ~Q4 | no disponible | Apache 2.0 | Hugging Face (22,36 GB) | KL 0,013367 a FP16 |
| Unsloth UD-Q4_K_XL | 34,66 B MoE, ~Q4 | no disponible | Apache 2.0 | Hugging Face (22,36 GB) | KL 0,015731 a FP16 |

La model card solo compara con la cuantizacion de Unsloth; otros competidores de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia frente a FP16 (KL 0,013367); tareas sensibles a precision, como matematicas largas o generacion de codigo con API estricta, pueden degradarse respecto al modelo original.
- El pack no incluye el bloque de prediccion MTP, de modo que se pierde el beneficio de decodificacion especulativa que ofrece el modelo base.
- Se desconoce la longitud de contexto soportada y la lista de idiomas; conviene verificar la configuracion de `n_ctx` en llama.cpp antes de usarlo en produccion.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en esta ficha; al ser una cuantizacion de Qwen3.6, arrastra los sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de licencia y atribucion; el fichero LICENSE debe incluirse si se redistribuye.
- Solo se publica una variante (Q4_K_XL); no hay versiones Q5/Q6/Q8 para ajustar el compromiso calidad-tamano.
- La fecha de creacion del repo (noviembre de 2026) y su actualizacion reciente indican un artefacto joven; conviene validar el comportamiento en el dominio concreto antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huawei-csl/Qwen3.6-35B-A3B-MACaQ-R-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Guia MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/tree/main/llamacpp#macaq-r
