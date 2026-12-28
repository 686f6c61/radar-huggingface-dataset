# IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF es una cuantizacion en formato GGUF de tipo NVFP4 del modelo Qwen4-35B-A3B, un modelo de lenguaje multimodal con arquitectura Mixture of Experts (MoE) desarrollado originalmente por Qwen y cuantizado por el usuario IcPick. La ficha corresponde a una variante concreta que combina cuantizacion NVFP4, una modificacion de "abliteration" orientada a eliminar rechazos en ingles y chino, un modo de razonamiento conciso (etiquetas think reducidas) y soporte para decodificacion especulativa mediante DFlash2 y MTP.

El modelo resuelve el problema de desplegar un MoE de gran tamano (56.376.752.001 parametros totales segun los metadatos del Hub, con 3B activos segun el nombre del modelo) en hardware de consumo o en una unica GPU de 32 GB, gracias a la cuantizacion NVFP4 y a un ajuste especifico de la memoria KV (KVMem) que permite alcanzar ventanas de contexto de hasta 1M tokens con offload a RAM del host. Es relevante ahora porque permite ejecutar razonamiento, tool calling y vision-language en local con llama.cpp sobre GPUs Blackwell, un escenario hasta hace poco reservado a clusters.

El repositorio ocupa 129,1 GB e incluye pesos en GGUF, un proyector multimodal (mmproj), y artefactos asociados para el motor KVMem y la decodificacion especulativa. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.376.752.001 (metadatos del Hub) |
| Parametros activos | 3B (segun la denominacion A3B del modelo) |
| Longitud de contexto | Hasta 1M tokens con KVMem y offload de KV a RAM del host |
| Tipos de cuantizacion | NVFP4 (GGUF); artefactos adicionales DFlash2-Q8 y proyector mmproj |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 39,67 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 56.376.752.001 parametros totales y aproximadamente 3B parametros activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad total almacenada. La variante aqui presentada es una cuantizacion NVFP4 (formato de punto flotante de 4 bits optimizado para GPUs NVIDIA Blackwell) realizada por IcPick sobre el checkpoint Qwen4-35B-A3B y los artefactos RadixArk/Qwen4-35B-A3B-NVFP4 y RadixArk/Qwen4-35B-A3B-Dflash2.

La model card menciona varias tecnicas aplicadas sobre el modelo base: "abliteration" de bajo KLD para ingles y chino (eliminacion de comportamientos de rechazo con minima divergencia de distribucion), un ajuste de "concise thinking" que reduce en un 85 % la longitud de las etiquetas think, decodificacion especulativa externa mediante DFlash2-Q8 y MTP integrado, soporte multimodal via mmproj y un ajuste de KVMem que permite contexto de 1M tokens con la cache KV descargada a RAM del host. No se dispone de detalles sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" conciso (etiquetas think reducidas en longitud).
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Capacidades vision-language (pipeline image-text-to-text, proyector mmproj incluido).
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa con DFlash2-Q8 y MTP para acelerar la generacion.
- Contexto largo de hasta 1M tokens con KVMem y offload de cache KV a RAM del host.
- Modo "uncensored" por abliteration (sin rechazos por politica de contenido en el modelo cuantizado).
- Compatible con endpoints y llama.cpp.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens gracias a KVMem, manteniendo historial extenso sin perder coherencia.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision, generacion de parches y llamadas a herramientas externas.
- Analisis de documentos e imagenes: con el proyector mmproj puede procesar capturas, diagramas o paginas escaneadas junto a texto, util en flujos de extraccion de informacion.
- Agentes autonomos locales: el razonamiento multi-paso y el tool calling permiten construir agentes que ejecutan tareas encadenadas en una unica GPU de 32 GB.
- Asistente de investigacion en contextos largos: lectura y sintesis de repositorios o corpus extensos aprovechando la ventana de 1M tokens.
- Despliegue en local con privacidad: al ejecutarse en llama.cpp sobre hardware consumer, permite procesar datos sensibles sin salida a la nube.
- Generacion acelerada con decodificacion especulativa: el uso de DFlash2-Q8 y MTP reduce la latencia en tareas de generacion larga, adecuado para interfaces interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal NVFP4 ocupa 39,67 GiB, por lo que requiere al menos 40 GB de VRAM para cargarse completo; con contexto de 1M tokens, el ajuste KVMem descarga la cache KV a RAM del host para mantenerse dentro de los 32 GB de una GPU Blackwell.
- GPU recomendadas: NVIDIA Blackwell de 32 GB (mencionada explicitamente en la model card) o superiores; en GPUs sin soporte NVFP4 la cuantizacion puede no ser eficiente o directamente no ejecutarse.
- Cabe en consumer GPU: no en GPUs de 24 GB o menos para el archivo completo; si cabe en GPUs Blackwell de 32 GB con KVMem.
- Opciones de despliegue: llama.cpp (libreria declarada), con soporte de endpoints; el motor KVMem y scripts estan en el repositorio GitHub del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF (este) | 56,4B totales / 3B activos | Hasta 1M con KVMem | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina salvaguardas de contenido; el modelo puede generar salidas no filtradas, lo que exige controles externos en produccion.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a modelos de razonamiento, agravado por el modo "concise thinking" que reduce la cadena de razonamiento visible.
- El contexto de 1M tokens depende de KVMem y offload a RAM del host; sin ese motor, la ventana efectiva sera mucho menor.
- La cuantizacion NVFP4 esta orientada a GPUs Blackwell; en otras arquitecturas puede no ser compatible o degradar el rendimiento.
- El tamano del archivo principal (39,67 GiB) impide su carga en GPUs consumer de 24 GB.
- La licencia Apache 2.0 se hereda del modelo base, pero la modificacion por abliteration puede tener implicaciones legales o de politica de uso en algunos entornos.
- No hay benchmarks publicados que permitan validar la calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF
- Repositorio relacionado en Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4-GGUF
- Motor KVMem y scripts: https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
