# ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es la conversion a formato GGUF del modelo multimodal NemoChonk-Flash-422B-A24B-Preview, publicado originalmente por mistralai y convertido por ggml-org para su uso con llama.cpp. Se trata de un modelo de mezcla de expertos (MoE) de gran escala, con 422.234.747.987 parametros totales y 24.100 millones activos por token, disenado para tareas de imagen-texto-a-texto (image-text-to-text) y conversacion.

El modelo base destaca por su arquitectura profunda (92 capas) con 512 expertos enrutados mas un experto compartido por bloque, ademas de una capa MTP (multi-token prediction) que permite decodificacion especulativa. Esta version GGUF incluye cuantizaciones agresivas (MXFP4 y Q2_K) que reducen drasticamente el peso del modelo, junto con un sidecar MTP separado en MXFP4 y un mmproj en Q8_0 para el codificador de vision.

Su relevancia actual radica en que permite ejecutar localmente un modelo de mas de 400.000 millones de parametros en hardware de consumo o estaciones de trabajo, algo impensable con los pesos en precision completa. El repositorio acumula 42.478 descargas y esta bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 92 capas, 512 expertos enrutados + 1 experto compartido por bloque, 1 capa MTP |
| Parametros totales | 422.234.747.987 (422,1B) |
| Parametros activos | 24,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados en MXFP4, resto en Q8_0, tensores pequenos en BF16); Q2_K (down experts en Q2_K, up experts en MXFP4, resto en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (dividido en shards) + sidecar MTP en MXFP4 + mmproj Q8_0 para vision |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 92 capas y 512 expertos enrutados mas un experto compartido en cada bloque de expertos. Con 422,1B parametros totales y 24,1B activos, mantiene el coste computacional de un modelo de ~24B mientras escala la capacidad de representacion a mas de 400B. Incluye una capa MTP (multi-token prediction) que habilita decodificacion especulativa, lo que puede acelerar la generacion reduciendo el numero de pasos de decodificacion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a GGUF la realiza automaticamente la herramienta ggml-org/convert. En la cuantizacion MXFP4, los expertos enrutados se mantienen en MXFP4, los tensores cuantizables restantes en Q8_0 y los tensores pequenos de hyper-connection e indexer en BF16. La variante Q2_K usa Q2_K para los down experts enrutados, mantiene los up experts en MXFP4 y aplica Q8_0 al resto, sin usar imatrix.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes mediante el codificador de vision incluido (mmproj en Q8_0).
- Razonamiento y comprension multimodal (imagen + texto como entrada).
- Decodificacion especulativa gracias a la capa MTP y su sidecar MXFP4.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imagenes y texto para responder preguntas sobre capturas, diagramas o documentos escaneados, ejecutandose en local con llama.cpp gracias a la cuantizacion MXFP4.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando el codificador de vision con la generacion de texto del MoE.
- Generacion de codigo asistida por capturas: el modelo puede interpretar capturas de pantalla de errores o interfaces y proponer codigo o correcciones, siempre que se confirme su rendimiento en tareas de codigo (no disponible en la informacion).
- Prototipado de agentes conversacionales: la ventana de contexto y el soporte conversacional permiten construir chatbots multi-turno; la longitud exacta de contexto no esta disponible.
- Investigacion en decodificacion especulativa: la capa MTP y el sidecar MXFP4 permiten experimentar con tecnicas de aceleracion de inferencia en modelos MoE de gran escala.
- Despliegue en estaciones de trabajo con GPU consumer: la variante Q2_K reduce el peso lo suficiente para entornos con VRAM limitada, aunque el rendimiento y la calidad pueden degradarse respecto a MXFP4.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece MXFP4 y Q2_K, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 1.080,8 GB, por lo que cada variante cuantizada requiere descargar todos sus shards. La variante Q2_K reduce sustancialmente el peso frente a MXFP4, pero no se proporcionan cifras exactas de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada en la informacion; el uso de Q2_K sugiere que el autor busca reducir requisitos, pero no hay datos de VRAM minima.
- Opciones de despliegue: llama.cpp (requiere los PR #35028 y #35052), Llama app (https://llama.app) y `llama serve -hf ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF:MXFP4`. Otras opciones como vLLM, Ollama o TGI no estan confirmadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, del que esta version GGUF es una conversion cuantizada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GGUF | 422,1B (24,1B activos) | no disponible | mistral-5-ecosystem-open-weight-license | GGUF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B (24,1B activos) | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de gran escala, debe validarse en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial.
- La variante Q2_K no usa imatrix, lo que puede afectar a la calidad de la cuantizacion.
- Requiere versiones especificas de llama.cpp (PR #35028 y PR #35052); sin ellas el modelo no funcionara correctamente.
- El modelo esta dividido en shards: hay que descargar todos los shards de una variante y pasar el primero a `llama serve`.
- El repositorio ocupa 1.080,8 GB en total; el almacenamiento necesario es considerable.
- La cuantizacion MXFP4 y Q2_K pueden degradar la calidad respecto a los pesos originales; no se aportan metricas de dicha degradacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Llama app: https://llama.app
- Herramienta de conversion: https://github.com/ggml-org/convert
- PR de llama.cpp #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- PR de llama.cpp #35052: https://github.com/ggml-org/llama.cpp/pull/35052
