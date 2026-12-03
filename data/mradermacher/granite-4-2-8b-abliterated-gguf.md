# mradermacher/granite-4.2-8b-abliterated-GGUF

## Resumen

Granite-4.2-8b-abliterated-GGUF es una distribucion de cuantizaciones GGUF del modelo Lonelyguyse1/granite-4.2-8b-abliterated, publicada por mradermacher. Se trata de una variante "abliterated" (tambien etiquetada como "heretic" y "refusal-removal") del modelo Granite 4.2 de 8B de IBM, en la que se ha eliminado o atenuado el comportamiento de rechazo (refusal) mediante tecnicas de abliteration, un procedimiento que modifica los pesos para suprimir la direccion de activacion asociada a las negativas del modelo.

El modelo cuenta con 8.791.592.960 parametros (aproximadamente 8,8B) y se distribuye bajo licencia Apache 2.0. Esta publicacion concreta no contiene los pesos originales en safetensors, sino un conjunto de ficheros GGUF en diversas cuantizaciones (desde Q2_K hasta f16), pensados para su uso con llama.cpp y herramientas compatibles como Ollama o LM Studio.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 8B sin censura en hardware de consumo, algo de interes para investigadores que estudian el comportamiento de los modelos, para desarrolladores que necesitan respuestas sin filtros en dominios legitimos (ficcion, analisis de contenido sensible, red teaming) y para quienes trabajan con despliegues locales. No obstante, la eliminacion de rechazos conlleva riesgos importantes que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de IBM Granite 4.2; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card; otros idiomas no disponibles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); tambien existen cuantizaciones ponderadas/imatrix en el repo i1-GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que deriva de IBM Granite 4.2 (una familia de modelos transformer de proposito general). El proceso de "abliteration" aplicado por Lonelyguyse1 consiste en identificar la direccion de activacion responsable del comportamiento de rechazo y proyectarla fuera de los pesos, de modo que el modelo deja de negarse a responder ante ciertas peticiones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

Esta publicacion de mradermacher es exclusivamente un trabajo de cuantizacion: no reentrena ni modifica el modelo, sino que convierte los pesos del modelo abliterated a formato GGUF con distintos niveles de precision. Se ofrecen tanto cuantizaciones estaticas (este repositorio) como cuantizaciones ponderadas con imatrix en el repositorio hermano i1-GGUF, que suelen ofrecer mejor relacion calidad/tamano en tamanos bajos.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo Granite 4.2 de 8B.
- Respuestas sin rechazo ante peticiones que el modelo original declinaria (comportamiento "uncensored"), gracias a la abliteration.
- Uso en ingles como idioma principal segun la model card.
- Compatibilidad con el ecosistema GGUF: llama.cpp, Ollama, LM Studio y otros runners compatibles.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, vision, audio ni modo "thinking" en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como cambia el comportamiento de un LLM al eliminar la direccion de rechazo, comparando respuestas con el Granite 4.2 original en tareas controladas.
- Red teaming y evaluacion de seguridad: util para generar respuestas que un modelo alineado bloquearia y asi probar filtros, clasificadores y sistemas de moderacion en pipelines propios.
- Escritura creativa sin restricciones: generacion de ficcion con tematicas adultas, violencia o contenido sensible donde los filtros del modelo base resultan limitantes, siempre con revision humana.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (6,4 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM o incluso en CPU con llama.cpp, sin depender de APIs externas.
- Analisis de contenido sensible: resumen y clasificacion de textos que contienen lenguaje explicito o material delicado (moderacion, periodismo de sucesos, analisis de discurso de odio) donde un modelo censurado podria negarse a procesar la entrada.
- Prototipado offline y entornos air-gapped: al ser un GGUF local, se puede integrar en aplicaciones de escritorio o servidores sin conexion, con licencia Apache 2.0 que facilita su incorporacion en productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~3,5 GB; Q3_K_M ~4,4 GB; Q4_K_M ~5,4 GB; Q5_K_M ~6,4 GB; Q6_K ~7,3 GB; Q8_0 ~9,4 GB; f16 ~17,7 GB. A estos valores hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: para Q4_K_M o Q5_K_M basta una RTX 3060 de 12 GB, RTX 4060 Ti 16 GB o RTX 4070; para Q8_0 se recomienda RTX 4080/4090 o superior; para f16, A100 40 GB, H100 o RTX 4090 con contexto corto.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4-Q5 con GPUs de 8-12 GB; las versiones Q2/Q3 caben incluso en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runner compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este modelo segun la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-8b-abliterated-GGUF (este) | 8,79B | no disponible | Apache 2.0 | GGUF | Variante sin rechazo, cuantizada por mradermacher |
| Lonelyguyse1/granite-4.2-8b-abliterated | 8,79B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| IBM Granite 4.2 8B (original) | ~8B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo alineado con rechazos; referencia de comparacion |
| mradermacher/granite-4.2-8b-abliterated-i1-GGUF | 8,79B | no disponible | Apache 2.0 | GGUF (imatrix) | Misma base con cuantizaciones ponderadas de mayor calidad |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin advertir. No es apto para exposicion directa a usuarios finales sin capas adicionales de moderacion.
- Riesgo elevado de alucinacion: al igual que el modelo base, no dispone de mecanismos verificados de factualidad; la supresion de rechazos puede aumentar la confianza en respuestas incorrectas.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta documentado y podria ser deficiente.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica sobre el contenido generado, incluido el que el modelo original habria bloqueado.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- Procedencia: es una cuantizacion de terceros de un modelo modificado por otro tercero; no hay garantia de que los pesos coincidan exactamente con el modelo base declarado ni de que el proceso de abliteration no haya degradado capacidades generales.
- No usar en produccion sin evaluacion propia: no hay benchmarks publicados que permitan estimar la perdida de calidad respecto al Granite 4.2 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/granite-4.2-8b-abliterated-GGUF
- Modelo base sin cuantizar: https://huggingface.co/Lonelyguyse1/granite-4.2-8b-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/granite-4.2-8b-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#granite-4.2-8b-abliterated-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
