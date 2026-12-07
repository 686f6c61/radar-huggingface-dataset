# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ5h-fp16-mtp es una cuantizacion mixta del modelo multimodal Qwen4-35B-A3B desarrollado por Alibaba Qwen. La ha publicado el usuario independiente chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.5), orientada al ecosistema MLX de Apple Silicon. El modelo base es un Mixture of Experts (MoE) con arquitectura qwen4_moe que procesa imagen y texto (pipeline image-text-to-text) y que incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta variante radica en su esquema de cuantizacion mixta: combina capas en 5, 6 y 8 bits con capas en FP16, FP32 y U32, alcanzando un promedio efectivo de 22,083 bits por peso (excluyendo la tabla de embeddings N-gram) o 11,245 bits por peso para el checkpoint completo. El resultado es un repositorio de 42,7 GB (39,783 GiB) que permite ejecutar un modelo multimodal de 30.391 millones de parametros en equipos con memoria unificada de Apple, sin GPU dedicada.

El checkpoint declara licencia Apache 2.0 y esta pensado para inferencia local en MLX. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (transformer con mezcla de expertos) + vision encoder + cabeza MTP |
| Parametros totales | 30.390.942.355 (30,391B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit/group 64, 6-bit/group 64, 8-bit/group 128, 8-bit/group 64, FP16, FP32, U32, N-gram affine 5-bit/group 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

Desglose de almacenamiento declarado por el autor:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 8,605B | 24,960 GB / 23,245 GiB |
| Embedding N-gram | 20,480B | 15,360 GB / 14,305 GiB |
| Vision | 0,447B | 1,786 GB / 1,664 GiB |
| Cabeza MTP | 0,859B | 0,611 GB / 0,569 GiB |
| Total | 30,391B | 42,717 GB / 39,783 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con etiqueta qwen4_moe, a la que se anaden un encoder de vision (0,447B de pesos logicos) y una cabeza MTP (0,859B) que habilita decodificacion multi-token. La tabla de embeddings N-gram concentra la mayor parte de los parametros logicos (20,480B, el 67,39% del total) y se almacena en 5 bits con grupo 32, lo que explica que el promedio efectivo de bits por peso sea tan bajo pese a mantener capas criticas en mayor precision.

La cuantizacion se realizo con oQ (oMLX v0.8.5) en precision mixta: las capas sensibles se conservan en FP16 (0,527B), FP32 (0,447B) y U32 (5,276B), mientras que el resto se distribuye entre 5, 6 y 8 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. Tampoco hay detalles sobre la innovacion MTP mas alla de su presencia en el checkpoint.

## Capacidades

- Procesamiento multimodal imagen-texto: el pipeline declarado es image-text-to-text, con un encoder de vision dedicado.
- Generacion de texto y razonamiento: el modelo base es un LLM MoE de gran escala; las capacidades concretas no estan documentadas en la informacion disponible.
- Decodificacion especulativa mediante cabeza MTP, que puede acelerar la generacion al predecir varios tokens por paso.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio esta vacio.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 42,7 GB permiten cargar el modelo en Macs con memoria unificada alta (64 GB o mas), sin necesidad de GPU dedicada, para prototipado y experimentacion.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados combinando el encoder de vision con el LLM.
- Generacion de texto asistida por decodificacion especulativa: la cabeza MTP permite reducir la latencia en tareas de generacion larga, util en entornos interactivos locales.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de distribuir capas entre 5, 6, 8, 16 y 32 bits en un MoE multimodal.
- Desarrollo de asistentes multimodales offline: para escenarios con requisitos de privacidad donde no se puede enviar datos a la nube, el modelo puede ejecutarse en local.
- Evaluacion comparativa de formatos: util para comparar el rendimiento de MLX frente a GGUF o safetensors en el mismo modelo base.
- Fine-tuning o destilacion sobre el modelo cuantizado: no recomendado por la perdida de precision, pero posible como punto de partida para experimentos de adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 42,7 GB; para cargar el modelo completo en MLX se recomienda al menos 48-64 GB de memoria unificada, dejando margen para el contexto y los buffers de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada alta (M2 Ultra, M3 Max, M4 Max o superiores). No esta pensado para GPUs NVIDIA o AMD, ya que la libreria es MLX.
- Cabe en consumer GPU: si, en equipos Apple con 64 GB o mas de memoria unificada. En GPUs de consumo con 24 GB (RTX 4090) no cabe el checkpoint completo.
- Opciones de despliegue: MLX (libreria declarada), con soporte de Trust Remote Code obligatorio para el tokenizer y el chat rendering. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5h-fp16-mtp | 30,391B | no disponible | Apache 2.0 | safetensors MLX | Cuantizacion mixta, vision, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B (nominal) | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Alternativas MLX de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio, lo que implica riesgos de seguridad si no se audita antes de cargarlo.
- Cuantizacion agresiva: aunque el promedio efectivo es de 22,083 bits por peso (excluyendo embeddings), hay capas en 5 bits que pueden degradar la calidad frente al modelo base.
- Compatibilidad limitada: solo funciona con MLX; no hay pesos GGUF ni safetensors estandar para otros runtimes.
- Idiomas no declarados: no se puede garantizar un rendimiento multilingue adecuado.
- Sesgos y alucinaciones: no documentados en la informacion disponible, pero inherentes a cualquier LLM; el modelo base puede heredarlos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la cuantizacion en tareas concretas.
- Fecha del repositorio: creado el 2026-12-04, con muy pocas descargas (98) y cero likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5h-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
