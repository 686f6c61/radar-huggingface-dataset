# exa-quants/Mistral-Small-4-119B-2603-Mixed-4bit-MLX

## Resumen

Mistral-Small-4-119B-2603-Mixed-4bit-MLX es una cuantizacion de precision mixta (aproximadamente 4 bits por peso) del modelo mistralai/Mistral-Small-4-119B-2603, publicada por el usuario exa-quants. El modelo base es un LLM de Mistral AI de 119.401.298.944 parametros (unos 119,4 mil millones), orientado a generacion de texto, razonamiento, codigo y comprension de imagenes, con soporte multilingue amplio. Esta version concreta esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX y la herramienta mlx-vlm.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 120 mil millones de parametros en hardware de Apple con pesos de 4 bits, lo que reduce el peso del repositorio a 58,1 GB. Es una cuantizacion de tipo mixed precision, es decir, no todos los tensores usan el mismo numero de bits, lo que busca preservar la calidad del modelo original a la vez que se reduce el consumo de memoria.

El modelo base esta publicado bajo licencia Apache 2.0 y soporta 24 idiomas, entre ellos el castellano. No se dispone de informacion detallada sobre la arquitectura interna, la longitud de contexto o los datos de entrenamiento en la informacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como mistral3; la model card no detalla la arquitectura interna) |
| Parametros totales | 119.401.298.944 (unos 119,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits de precision mixta (aproximadamente 4 bpw), generada con mlx-vlm 0.6.13 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn (24 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La etiqueta del modelo base es mistral3 y la model card de esta cuantizacion lo describe como un modelo multimodal capaz de leer imagenes (seccion MULTI-MODAL INSTRUCTIONS), pero no se especifican detalles de atencion, tipo de transformer, mezcla de expertos ni otras innovaciones estructurales.

Respecto al entrenamiento, la model card no incluye datos sobre numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. Lo unico relevante desde el punto de vista tecnico es el proceso de cuantizacion: se trata de una cuantizacion de precision mixta a aproximadamente 4 bits por peso realizada con mlx-vlm 0.6.13, que genera pesos en formato MLX compatibles con Apple Silicon. El repositorio ocupa 58,1 GB, coherente con un modelo de 119,4 mil millones de parametros a unos 4 bits por peso.

## Capacidades

- Generacion de texto y razonamiento general, segun el system prompt incluido en la model card.
- Comprension de imagenes: el modelo puede leer imagenes, aunque no puede generarlas ni transcribir audio o video.
- Tool calling / function calling: el system prompt define instrucciones explicitas para el uso de herramientas cuando se requiere informacion actualizada o acciones externas.
- Razonamiento multi-paso y uso de agentes: el modelo esta disenado para decidir cuando invocar herramientas y cuando pedir aclaraciones al usuario.
- Capacidades multilingues en 24 idiomas, incluido el castellano, con instruccion de responder en el idioma del usuario.
- Atencion a fechas y resolucion de referencias temporales relativas (por ejemplo, "ayer").
- No dispone de busqueda web ni acceso a internet por si mismo; depende de herramientas externas.
- No soporta generacion de imagenes, audio ni video.

## Casos de uso

- Asistente conversacional multilingue: el modelo puede mantener conversaciones multi-turno en 24 idiomas y responder en el idioma del usuario, lo que lo hace adecuado para atencion al cliente en mercados internacionales.
- Analisis de documentos con imagenes: al poder leer imagenes, puede extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo de trabajo asistido por herramientas.
- Automatizacion con tool calling: integrado en un orquestador de agentes, puede decidir cuando consultar APIs externas para obtener datos actualizados y cuando responder con su conocimiento interno.
- Generacion y revision de codigo: el modelo base esta orientado a tareas de codigo y razonamiento; esta cuantizacion permite ejecutarlo localmente en un Mac para tareas de desarrollo sin enviar codigo a servicios externos.
- Prototipado local en Apple Silicon: gracias a MLX y a los 58,1 GB de pesos, equipos con memoria unificada suficiente pueden ejecutar el modelo sin GPU dedicada, util para experimentacion e investigacion.
- Asistente interno con datos sensibles: al ejecutarse en local, permite procesar informacion confidencial sin depender de infraestructura en la nube, siempre que el hardware disponible lo soporte.
- Resolucion de consultas con ambiguedad: el system prompt indica que el modelo pide aclaraciones cuando la peticion no es clara, lo que resulta util en formularios o sistemas de soporte guiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio de pesos ocupa 58,1 GB; se necesita memoria unificada suficiente para cargar los pesos mas el overhead de inferencia (KV cache y activaciones), por lo que se recomienda un Mac con 64 GB o mas de memoria unificada.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta optimizado para Apple Silicon mediante MLX. No se dispone de datos de rendimiento en A100, H100 o RTX 4090 para esta cuantizacion.
- Cabe en consumer GPU: no se dispone de informacion sobre versiones GGUF o CUDA; esta version concreta esta pensada para Apple Silicon.
- Opciones de despliegue: mlx-vlm (instalable con `uv tool install mlx-vlm`) y oMLX (https://omlx.ai). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-2603-Mixed-4bit-MLX (este) | 119,4 mil millones | no disponible | apache-2.0 | safetensors MLX 4-bit mixto | Hugging Face, 111 descargas |
| mistralai/Mistral-Small-4-119B-2603 (base) | 119,4 mil millones | no disponible | apache-2.0 | safetensors (precision original) | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | apache-2.0 (heredada) | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada para establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio system prompt del modelo instruye a no inventar informacion y a usar herramientas cuando no este seguro, lo que indica que el riesgo existe y debe mitigarse con verificacion externa.
- Conocimiento limitado en el tiempo: la base de conocimiento declarada se actualiza hasta el 1 de noviembre de 2024; informacion posterior requiere herramientas externas.
- Sin acceso a internet: el modelo no puede buscar en la web ni abrir URLs por si mismo.
- Limitaciones multimodales: solo lee imagenes; no genera imagenes ni procesa audio o video.
- Cuantizacion de 4 bits: la precision mixta a aproximadamente 4 bpw puede degradar ligeramente la calidad respecto al modelo original en tareas sensibles, aunque no se han publicado metricas que lo cuantifiquen.
- Dependencia de hardware Apple Silicon: esta version esta empaquetada para MLX y no es directamente utilizable en GPUs NVIDIA o en entornos CUDA sin conversion adicional.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y las obligaciones de atribucion.
- Sesgos: no se dispone de informacion sobre sesgos conocidos en la informacion proporcionada.
- Contexto: no se ha publicado la longitud de contexto soportada, lo que impide garantizar conversaciones de contexto largo.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/exa-quants/Mistral-Small-4-119B-2603-Mixed-4bit-MLX
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- oMLX: https://omlx.ai
- mlx-vlm (libreria de cuantizacion e inferencia): no se proporciona URL directa en la informacion disponible; se instala con `uv tool install mlx-vlm`.
