# GrillingWithJorge/Qwen4-35B-A3B-oQ4e-fp16

## Resumen

Qwen4-35B-A3B-oQ4e-fp16 es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario GrillingWithJorge y publicada en Hugging Face. Se trata de una build especifica para Apple Silicon que emplea la libreria MLX y la herramienta de cuantizacion oMLX 0.8.5, con el objetivo de reducir el peso del modelo base y hacerlo ejecutable en Macs con chip M1 y M2, que carecen de soporte nativo para bfloat16.

El modelo base es un Mixture of Experts (MoE) de Qwen con 35 mil millones de parametros nominales y 3 mil millones de parametros activos por token, segun indica el propio nombre del modelo. La cuantizacion conserva la entrada de imagen (vision), de ahi que el pipeline sea image-text-to-text, y elimina las capas de prediccion multi-token (MTP) para simplificar el grafo de inferencia.

La relevancia de esta ficha radica en que es un ejemplo de distribucion comunitaria de un modelo grande en formato cuantizado para hardware de consumo, con licencia Apache 2.0 y pesos en safetensors. No obstante, conviene tener presente que se trata de una publicacion de un tercero, sin descargas ni validacion de la comunidad en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), segun el campo `qwen4_moe` y el nombre del modelo base |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre comercial indica 35B, discrepancia no aclarada en la model card |
| Parametros activos | 3B (indicado en el nombre "A3B" del modelo base); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con metodo oQ nivel 4 mejorado (`oQ4e`); dtype float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni detalla el proceso de entrenamiento. Por los metadatos se deduce que Qwen4-35B-A3B es un transformer con capas de mezcla de expertos (MoE), con aproximadamente 3 mil millones de parametros activos por token sobre un total nominal de 35 mil millones. El modelo base incluye capacidad de vision (entrada de imagen) y capas de prediccion multi-token (MTP), que esta cuantizacion elimina explicitamente (`preserve_mtp=False`).

El proceso de cuantizacion se realizo con `quantize_oq_streaming` de oMLX 0.8.5, con nivel oQ 4 mejorado, dtype float16 y reutilizacion de cache de imatrix (`imatrix_reuse_cache=True`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), ya que la cuantizacion conserva la torre de vision.
- Capacidad de mezcla de expertos con activacion dispersa, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano.
- Soporte de tool calling y function calling: no confirmado en la model card, aunque es habitual en la familia Qwen; debe verificarse en el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.
- Requiere ejecucion de codigo remoto (`trust_remote_code=True`) para cargar el modelo.

## Casos de uso

- Inferencia local en Macs con chip M1 o M2: la build en float16 esta pensada para estos chips, que no soportan bfloat16 de forma nativa, por lo que permite ejecutar un MoE de gran tamano en hardware Apple Silicon sin GPU dedicada.
- Prototipado de aplicaciones multimodales en local: al conservar la entrada de imagen, se puede usar para tareas de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos escaneados en un entorno de desarrollo sin conexion.
- Evaluacion de modelos Qwen4 en estaciones de trabajo Apple: util para investigadores que quieran comparar el comportamiento del modelo base frente a su version cuantizada antes de desplegar en servidores.
- Asistentes de escritorio offline: integrable en aplicaciones macOS que requieran privacidad de datos y no puedan enviar contenido a la nube, gracias a la ejecucion local con MLX.
- Generacion de codigo y asistencia tecnica en local: si el modelo base mantiene las capacidades de codigo de la familia Qwen, esta build permite usarlo en editores e IDEs sobre Apple Silicon.
- Docencia y experimentacion con cuantizacion: sirve como ejemplo practico de como aplicar oQ4e con oMLX y de las diferencias entre float16 y bfloat16 en funcion del chip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 35,6 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible, mas overhead del runtime. En la practica, se recomienda un Mac con 48 GB o 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M1 y M2 (objetivo declarado de esta build). En M3 o posteriores, la model card sugiere que una build en bfloat16 puede ser mejor opcion.
- Compatibilidad con GPU de consumo: no esta pensada para GPUs NVIDIA; el formato es MLX y no GGUF, por lo que no se puede cargar directamente en llama.cpp u Ollama.
- Opciones de despliegue: libreria MLX y tooling oMLX en macOS; requiere `trust_remote_code=True`. No se indica soporte para vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16 (esta ficha) | 55,96B totales (safetensors), 3B activos | no disponible | Apache 2.0 | safetensors MLX | Cuantizado 4 bits, vision incluida, MTP eliminado |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, con MTP y vision |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada |

## Limitaciones y advertencias

- Publicacion de un tercero: no es una build oficial de Qwen; no hay descargas ni likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Discrepancia en el numero de parametros: el nombre indica 35B pero los safetensors suman 55,96B; conviene verificar el modelo base antes de asumir capacidades o requisitos.
- Requiere ejecucion de codigo remoto (`trust_remote_code=True`), lo que implica riesgo de seguridad si no se audita el codigo del repositorio.
- Eliminacion de las capas MTP: puede afectar a la calidad de decodificacion especulativa o a la velocidad si el modelo base dependia de ellas.
- Cuantizacion de 4 bits: previsible perdida de precision frente al modelo base, especialmente en tareas de razonamiento matematico o codigo complejo; no se han publicado evaluaciones al respecto.
- Especifica para Apple Silicon: no es portable a CUDA ni a otros formatos sin conversion adicional.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue concreto.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos para esta build.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base, que deben consultarse en su repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ4e-fp16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oMLX: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
