# developmentseed/stac-zap-models

## Resumen

`stac-zap-models` es un conjunto de modelos encoder pequenos desarrollados por Development Seed para convertir peticiones en lenguaje natural en busquedas STAC (SpatioTemporal Asset Catalog) dentro de la herramienta [stac-zap](https://github.com/developmentseed/stac-zap). Se basan en el encoder IBM Granite Embedding 30M English (Apache-2.0), afinado con tres cabezas de salida (retriever, decider y tagger) y exportado a ONNX para ejecutarse en el navegador mediante transformers.js, sin API key ni servidor.

La version actual (`shared/v7/`) unifica en un unico encoder tres tareas: recuperacion de colecciones candidatas mediante el vector CLS normalizado, seleccion de coleccion/opcion mediante logits por par (pregunta, opcion), y etiquetado token a token de lugar, tiempo y cobertura nubosa. El modelo cuantizado en int8 ocupa 31,4 MB, lo que permite cargarlo directamente desde el Hub en una pagina web.

Es relevante porque demuestra un caso de uso de IA en el borde (browser) para observacion de la Tierra y busqueda geoespacial, sustituyendo modelos hosted de terceros por inferencia local reproducible con licencia permisiva. El estado del proyecto es demo de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: IBM Granite Embedding 30M English) con tres cabezas de salida |
| Parametros totales | ~30M (modelo base); no disponible el desglose exacto tras el afinado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | int8 (pesos int8, computo fp32) y fp32 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de ~30M parametros derivado de IBM Granite Embedding 30M English, afinado para tres salidas simultaneas: `last_hidden_state` (vector CLS normalizado usado como retriever sobre 1.021 colecciones curadas), `decider_logits` (una puntuacion por par pregunta-opcion para elegir coleccion, `keep` o un lugar entre resultados del geocodificador) y `tag_logits` (etiquetado BIO con `B-/I-PLACE`, `TIME`, `CLOUD` por token). En inferencia, stac-zap combina el softmax del decider con el softmax del retriever sobre la lista corta elevado a 0,5.

Los datos de entrenamiento se generaron a partir de plantillas con etiquetas exactas, usando metadatos de colecciones STAC de 33 APIs publicas, GeoNames (CC BY 4.0) y Natural Earth (dominio publico). No se incluyo salida de modelos cerrados (Jev, Clairic, Claude u otros) en el dataset. El dataset (`developmentseed/stac-zap-data`) permanece privado hasta completar la revision de licencia, y el generador (`training/generate.ts`) esta en el repositorio stac-zap. No se indica numero de tokens de entrenamiento ni detalles de RLHF/DPO.

## Capacidades

- Clasificacion de texto y recuperacion de colecciones STAC a partir de peticiones cortas en ingles.
- Seleccion entre opciones (coleccion candidata, `keep` o resultado de geocodificador) mediante puntuaciones por par pregunta-opcion.
- Etiquetado de entidades por token: lugar (`PLACE`), tiempo (`TIME`) y cobertura nubosa (`CLOUD`).
- Ejecucion en navegador via transformers.js con pesos ONNX (int8 o fp32).
- Sin dependencia de API key ni servidor externo.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda geoespacial en aplicaciones web: el usuario escribe "Sentinel-2 over Lisbon last summer with few clouds" y el modelo recupera colecciones candidatas y extrae lugar, fecha y nubosidad para construir una consulta STAC en el cliente.
- Cliente STAC sin backend: integracion directa en una pagina que carga `shared/v7/` desde el Hub, eliminando la necesidad de un servicio de inferencia y de claves de API de terceros.
- Enrutado de consultas a catalogos: el retriever puntua las 1.021 colecciones curadas y el decider elige la coleccion y el catalogo correspondiente, util en portales con multiples APIs STAC federadas.
- Extraccion de parametros de consulta: el tagger convierte menciones de lugar, fecha y nubosidad en valores estructurados que el codigo cliente transforma en filtros STAC.
- Prototipado e investigacion en observacion de la Tierra: base reproducible (Apache-2.0) para experimentar con busqueda semantica sobre metadatos STAC sin coste de inferencia.
- Despliegue en entornos con conectividad o privacidad restringida: al ejecutarse en el navegador con un modelo de 31,4 MB, la peticion del usuario no sale del cliente.

## Benchmarks y rendimiento

Prueba de campo de stac-zap con 30 peticiones y catalogos curados (v7 con voto del retriever):

| Metrica | v7 (retriever vote) | Jev 1.13 | Clairic |
|---|---|---|---|
| Catalogo correcto | 26/30 | 28/30 | no disponible |
| Catalogo y coleccion correctos | 24/28 | 27/27 | no disponible |
| Lugar, tiempo y nubosidad | 80/85 | 80/85 | 84/85 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador con ONNX Runtime Web via transformers.js; el modelo cuantizado int8 ocupa 31,4 MB en disco.
- VRAM/RAM estimada: no disponible de forma explicita; por tamano (~30M parametros) es viable en CPU y en cualquier GPU consumer.
- GPU recomendadas: no aplica de forma especifica; el despliegue previsto es cliente (navegador) o CPU.
- Cabe en GPU consumer (RTX 4090, etc.) con holgura; tambien en CPU y en movil.
- Opciones de despliegue: transformers.js (objetivo principal), ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stac-zap-models (v7) | ~30M | no disponible | Recuperacion/clasificacion STAC + etiquetado | Apache-2.0 | Hugging Face, ONNX |
| IBM Granite Embedding 30M English | ~30M | no disponible | Embeddings de texto | Apache-2.0 | Hugging Face |
| Jev 1.13 (referencia en la model card) | no disponible | no disponible | Decision de busqueda STAC (hosted) | no disponible | Servicio hosted |
| Clairic (referencia en la model card) | no disponible | no disponible | Extraccion de campos (hosted) | no disponible | Servicio hosted |

## Limitaciones y advertencias

- Solo ingles; peticiones en otros idiomas no estan soportadas.
- Entrenado con peticiones generadas por plantillas: las peticiones por tema ("drone imagery", "wildfires in Los Angeles") funcionan mal.
- La seleccion de lugar sigue el orden del geocodificador ("Perth" puede devolver Perth, Escocia).
- Los modelos eligen entre las colecciones que se les proporcionan; no mantienen una lista de catalogos.
- Estado de demo de investigacion: no apto para produccion sin validacion adicional.
- Riesgo de alucinacion en la extraccion de entidades no cuantificado en la model card.
- El dataset de entrenamiento es privado hasta completar la revision de licencia.
- Licencia Apache-2.0 permisiva para uso comercial, pero el proyecto se declara demo de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/developmentseed/stac-zap-models
- Repositorio stac-zap: https://github.com/developmentseed/stac-zap
- Documentacion de limites (rama phase0-local-model): https://github.com/developmentseed/stac-zap/blob/phase0-local-model/docs/local-model.md
- Modelo base IBM Granite Embedding 30M English: https://huggingface.co/ibm-granite/granite-embedding-30m-english
- transformers.js: https://github.com/huggingface/transformers.js
- Development Seed: https://developmentseed.org
