# MoeGen92/mt_slm_doc_extract-4b-general

## Resumen

mt_slm_doc_extract-4b-general es un modelo multimodal de extraccion de documentos desarrollado por MoeGen92, un ajuste fino del modelo base Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). Su tarea principal es la extraccion estructurada con esquema: recibe como entrada una imagen de pagina y un JSON Schema, y devuelve un JSON que rellena dicho esquema incluyendo, para cada valor, la pagina y la caja (bounding box) donde se encuentra en el documento.

El modelo conserva sin cambios la arquitectura y la torre de vision del Qwen3.5-4B original, y solo se ha ajustado el modelo de lenguaje mediante LoRA de rango 64 fusionado en pesos bf16. Con 4.659.865.088 parametros totales y un repositorio de 9,3 GB en safetensors bf16, esta disenado para pipelines de extraccion documental (facturas, formularios, tablas) donde se necesita salida estructurada y trazabilidad de la ubicacion de cada campo.

Su relevancia actual es limitada pero concreta: es un modelo recien publicado (28 de diciembre de 2026) con 2 descargas y 0 likes, orientado a un nicho especifico de document extraction con grounding espacial, y publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda arquitectura y torre de vision de Qwen/Qwen3.5-4B); ajuste LoRA rango 64 fusionado en bf16 |
| Parametros totales | 4.659.865.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); tamano del repo 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B manteniendo intactas la arquitectura y la torre de vision del original. El ajuste se realizo con LoRA de rango 64 sobre el modelo de lenguaje, posteriormente fusionado en los pesos bf16; el recipe de entrenamiento se publica en `training/recipe.json` del repositorio. El prompt utilizado es el "specialist prompt" del arena, con thinking off y decodificacion greedy, segun indica la model card.

Los datos de entrenamiento provienen de varias fuentes documentales: microtensor-io/doc-parse-4b-general, microtensor-io/doc-parse-4b-general-v1 y microtensor-io/doc-extract-4b-general; VRDU (Google Research, formularios de compra de anuncios y registro, CC-BY-4.0); CORD v2 (Clova AI, split de train, CC-BY-4.0); FinTabNet (IBM) con anotaciones FinTabNet.c (CDLA-Permissive-1.0 y 2.0); PubTables-v2 (Kensho, CDLA-Permissive-2.0); NAF (National Archives Forms, Davis et al., CDLA-Permissive-1.0); paginas sinteticas propias (Apache-2.0) y formularios rellenables del gobierno de EE. UU. (dominio publico). La model card afirma explicitamente que no se usaron salidas de otros modelos de lenguaje como objetivos de entrenamiento. No se indica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion estructurada con esquema: entrada de una imagen de pagina mas un JSON Schema, salida de un JSON que rellena el esquema.
- Grounding espacial: devuelve, para cada valor extraido, la pagina y la caja (box) que lo ubica en el documento.
- Procesamiento image-text-to-text: soporta entrada de imagen y texto (pipeline `image-text-to-text`).
- Conversacional: etiquetado como modelo conversacional en los tags del Hub.
- Extraccion en documentos de tipo formularios, tablas y facturas, segun las fuentes del dataset (VRDU, FinTabNet, PubTables, NAF, CORD).
- Modo de razonamiento: la model card indica "thinking off" en la configuracion de prompt usada; no se documentan otras capacidades de thinking.
- Tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados en el Hub).

## Casos de uso

- Extraccion de facturas y recibos: el modelo recibe la imagen de la factura y un JSON Schema con campos como numero, fecha, emisor y lineas; devuelve los valores junto con la pagina y la caja de cada uno, lo que permite auditar manualmente cualquier campo. Es adecuado por su entrenamiento con CORD v2 y por el grounding espacial.
- Digitalizacion de formularios de registro y compra: con entrenamiento en VRDU, puede rellenar esquemas de formularios de compra de anuncios y registro a partir de la imagen, manteniendo la ubicacion de cada campo para verificacion.
- Extraccion de tablas financieras: el entrenamiento con FinTabNet y PubTables-v2 lo orienta a recuperar celdas y valores tabulares siguiendo un esquema, util en pipelines de contabilidad o analisis financiero.
- Procesamiento de formularios de archivo publico: las fuentes NAF y us-government-fillable-forms lo hacen apto para digitalizar formularios historicos o administrativos con esquema definido.
- Trazabilidad documental en auditoria: al devolver pagina y bounding box por valor, encaja en flujos donde se exige justificar la procedencia de cada dato extraido (por ejemplo, revision de contratos o expedientes).
- Enriquecimiento de repositorios documentales: integrado en un pipeline que recibe un PDF renderizado a imagen y un esquema por tipo de documento, produce registros JSON estructurados para indexar o poblar una base de datos.
- Verificacion asistida por humano en produccion: con decodificacion greedy y thinking off, la salida es determinista y mas facil de revisar; las cajas permiten resaltar en la interfaz la region de cada campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de calculo, los pesos en bf16 suman 4,66 mil millones de parametros (unos 9,3 GB solo de pesos), por lo que la inferencia en bf16 requiere aproximadamente 10-12 GB de VRAM mas el coste de la torre de vision y la cache KV, que no se documenta.
- GPU recomendadas: no indicadas por el autor. Por tamano, seria esperable que funcionara en GPU con al menos 16-24 GB de memoria (por ejemplo, RTX 4090 o A10/L4 con cuantizacion), pero esto no esta confirmado en la informacion disponible.
- Cabe en consumer GPU: no confirmado; con 4,66 mil millones de parametros, una GPU consumer de 12-24 GB podria alojarlo en bf16 o cuantizado, pero no hay datos oficiales.
- Opciones de despliegue: no se indican en la model card. El repositorio solo contiene safetensors; no se publican GGUF ni cuantizaciones listas. Habria que verificar compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_extract-4b-general | 4,66 B | no disponible | Extraccion de documentos con esquema y grounding | Apache 2.0 | Hugging Face, safetensors bf16 |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Multimodal generalista | Apache 2.0 (segun model card) | Hugging Face |
| Otros modelos de extraccion documental con esquema | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

Comparativa detallada: el ajuste fino solo modifica el modelo de lenguaje sobre el Qwen3.5-4B original, por lo que la diferencia frente al base esta en la especializacion (esquema + boxes) y no en tamano ni arquitectura. No se dispone de datos de benchmarks ni de modelos comparables concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al estar entrenado con datasets de origen estadounidense (VRDU, NAF, formularios del gobierno de EE. UU.), es probable un sesgo hacia formatos y documentos anglosajones, aunque esto no esta confirmado.
- Riesgo de alucinacion: no se cuantifica; en tareas de extraccion con esquema, los valores inventados o las cajas erroneas son el riesgo principal. El grounding espacial y la revision humana mitigan pero no eliminan el problema.
- Limitaciones de contexto e idioma: la longitud de contexto no se publica y los idiomas soportados no se indican en el Hub.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero los datasets de entrenamiento tienen licencias mixtas (CC-BY-4.0, CDLA-Permissive-1.0/2.0, dominio publico, Apache-2.0); la model card remite a los LICENSES.md de cada dataset. Conviene revisar esas condiciones antes de un uso comercial de alto volumen.
- Configuracion especifica: la model card describe el uso con un prompt especializado concreto, thinking off y decodificacion greedy; desviarse de esa configuracion puede degradar la calidad.
- Madurez: el modelo tiene 2 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni validacion comunitaria conocida; no se recomienda para produccion sin evaluacion propia.
- No se documentan cuantizaciones, ni requisitos de hardware, ni latencias.

## Enlaces

- Hugging Face: https://huggingface.co/MoeGen92/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Datasets citados en la model card: microtensor-io/doc-parse-4b-general, microtensor-io/doc-parse-4b-general-v1, microtensor-io/doc-extract-4b-general (repositorio de Hugging Face de microtensor-io)
- VRDU (Google Research), CORD v2 (Clova AI), FinTabNet (IBM), PubTables-v2 (Kensho), NAF (National Archives Forms): citados en la model card sin URL directa en la informacion disponible
- Recipe de entrenamiento: `training/recipe.json` dentro del repositorio del modelo
