# Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB

## Resumen

NemoChonk Flash 422B A24B Unshackled (oQ4e, 4,46 BPW) es una cuantizacion para Apple Silicon del checkpoint Derisked de Blackfrost-Research, distribuida por Hygaard. El modelo original es un transformer disperso (MoE) de 422.000 millones de parametros totales con 24.000 millones activos por token, derivado de la familia Mistral Large 5 y con capacidad multimodal (image-text-to-text). Incluye encoder de vision, projector y pesos MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta ficha concreta es de despliegue: el autor convirtio el backbone BF16 con expertos enrutados en MXFP4 a un formato mixto de 4,46 bits por peso, con el objetivo de cargar todos los expertos en memoria en un Mac de 256 GB unificado. El repositorio ocupa 242,9 GB y se compone de 66 archivos de pesos que suman 226,20 GiB. Las mediciones publicadas reportan 57,8 tokens/s de decodificacion con una peticion de 128K de contexto en un M5 Ultra, y 70,4 tokens/s en el mejor caso (32K, una peticion).

La variante "Unshackled" procede de las ediciones de Blackfrost mediante Domain Weight Modification (DWM) ponderada por curvatura, aplicada a 80 matrices. Hygaard documenta el impacto de cuantizar esas 80 matrices editadas a INT8 frente a mantenerlas en BF16: 98,84 % de coincidencia en el siguiente token y una divergencia KL media de 0,001713 nats.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia mistral_large5) con encoder de vision, projector y pesos MTP; expertos enrutados en MXFP4 |
| Parametros totales | 422B (según el identificador del modelo; recuento de parametros no verificado) |
| Parametros activos | 24B por token (según el identificador del modelo) |
| Longitud de contexto | Hasta 128K probados por el autor (no se declara el maximo oficial) |
| Tipos de cuantizacion | oQ4e a 4,46 BPW: expertos enrutados en MXFP4 + cuantizacion afin de 8 bits con group size 64 en embeddings, output head, expertos compartidos, capas feed-forward densas y proyecciones seleccionadas de atencion y MTP; encoder de vision y projector sin cuantizar (BF16) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other", con LICENSE.md) |
| Formato de pesos | safetensors (66 archivos, 226,20 GiB; repositorio de 242,9 GB), libreria mlx |
| Pipeline | image-text-to-text |
| Modelo base | Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked |
| Runtime probado | oMLX 0.8.9 con parche de draft head INT4 para Flash |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de 422B parametros totales y 24B activos por token, con capacidad de vision incorporada. El checkpoint base de Blackfrost mantiene el backbone en BF16 con los expertos enrutados en MXFP4; Hygaard conserva esos expertos y sus escalas sin modificar y aplica cuantizacion afin de 8 bits (group size 64) al resto de modulos (embeddings, output head, expertos compartidos, capas densas y algunas proyecciones de atencion y MTP). El encoder de vision y el projector no se cuantizan.

El modelo incorpora pesos MTP para decodificacion especulativa: en el parche de runtime se crea en memoria una copia INT4 del output head para el borrador y se verifica con la cabeza INT8. En cuanto a entrenamiento, no hay informacion disponible sobre tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni hiperparametros. La unica informacion tecnica de edicion es la aplicacion de Domain Weight Modification ponderada por curvatura sobre 80 matrices por parte de Blackfrost, sobre el checkpoint Derisked.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Entrada multimodal de imagen y texto (image-text-to-text) mediante encoder de vision y projector propios.
- Razonamiento y generacion de codigo: los tests de fidelidad de cuantizacion cubren prose general, matematicas y ciencia, software y documentacion tecnica.
- Decodificacion especulativa mediante pesos MTP, con cabeza borradora INT4 y verificacion INT8.
- Soporte de prompts largos: el autor valida hasta 128K tokens con prefill de 1.441 tokens/s y decodificacion de 57,8 tokens/s en una sola peticion.
- Concurrencia: probado con dos peticiones simultaneas de 128K y 2.048 tokens de salida.
- Tool calling, modo thinking o capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion estructurada de registros a JSON Lines: es exactamente el escenario que el autor uso para medir rendimiento (convertir logs de job simulados en JSONL con 2.048 tokens de salida por peticion), lo que lo hace adecuado para pipelines ETL sobre logs con prompts de decenas de miles de tokens.
- Procesamiento de documentacion tecnica y software en lote: las pruebas de fidelidad de cuantizacion muestran un comportamiento estable en software (98,97 % de coincidencia top-1) y documentacion tecnica (99,02 %), por lo que es adecuado para resumenes, extraccion y generacion asistida sobre repositorios y manuales.
- Analisis multilingue o multimodal de imagenes tecnicas en local: al incluir encoder de vision y projector en BF16, resulta util para tareas que combinan capturas, diagramas o capturas de pantalla con texto, sin salir de un equipo Apple Silicon.
- Asistente conversacional de contexto muy largo en escritorio: con 128K de contexto y 57,8 tokens/s en una peticion, es viable mantener conversaciones largas con documentos completos cargados en el prompt en un entorno interactivo.
- Investigacion y experimentacion con razonamiento matematico y cientifico en local: las mediciones de fidelidad reportan 99,17 % de coincidencia top-1 en matematicas y ciencia al cuantizar las ediciones a INT8, lo que respalda su uso para evaluaciones y pruebas internas.
- Benchmarking de cuantizacion e inferencia especulativa: el modelo sirve como caso de estudio reproducible en Apple Silicon (medicion de prefill, decode, TTFT y concurrencia con MTP frente a sin MTP) para quien investiga formatos de cuantizacion.
- Despliegue de dos flujos concurrentes en un solo equipo: con dos streams activos se agregan hasta 76,7-91,5 tokens/s combinados entre 4K y 16K de contexto, util para servidores personales que atienden dos clientes simultaneos.
- Evaluacion de licencia y trazabilidad de ediciones: la documentacion sobre las 80 matrices editadas con DWM permite auditar el impacto de la cuantizacion sobre modificaciones de dominio antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de throughput y de fidelidad de cuantizacion:

| Contexto | Streams | Prefill por peticion (tok/s) | Prefill combinado (tok/s) | Decode por peticion (tok/s) | Decode combinado (tok/s) |
|---|---:|---:|---:|---:|---:|
| 4K | 1 | 1.636 | 1.636 | 63,4 | 63,4 |
| 4K | 2 | 1.055 | 1.222 | 37,4 | 76,7 |
| 8K | 1 | 1.772 | 1.772 | 63,2 | 63,2 |
| 8K | 2 | 1.145 | 1.381 | 35,4 | 73,4 |
| 16K | 1 | 1.755 | 1.755 | 64,3 | 64,3 |
| 16K | 2 | 1.157 | 1.310 | 42,0 | 91,5 |
| 32K | 1 | 1.712 | 1.712 | 70,4 | 70,4 |
| 32K | 2 | 1.168 | 1.337 | 33,3 | 71,9 |
| 64K | 1 | 1.622 | 1.622 | 66,0 | 66,0 |
| 64K | 2 | 1.120 | 1.276 | 34,8 | 78,8 |
| 128K | 1 | 1.441 | 1.441 | 57,8 | 57,8 |
| 128K | 2 | 1.009 | 1.176 | 27,9 | 62,1 |

Medido en un M5 Ultra con oMLX 0.8.9 y prompts sin cache, 2.048 tokens de salida por peticion. A 128K con dos streams, el primer request devolvio tokens tras 92 s y el segundo tras 223 s; 62,1 tokens/s combinados durante 14 s de solapamiento y 22,7 tokens/s en toda la ventana de salida.

Fidelidad de la cuantizacion INT8 sobre las 80 matrices editadas con DWM (referencia: BF16):

| Texto | Posiciones | Coincidencia top-1 | KL media (nats) |
|---|---:|---:|---:|
| Prose general | 2.048 | 98,19 % | 0,000947 |
| Matematicas y ciencia | 2.048 | 99,17 % | 0,001421 |
| Software | 2.048 | 98,97 % | 0,001810 |
| Documentacion tecnica | 2.048 | 99,02 % | 0,002672 |
| Total | 8.192 | 98,84 % | 0,001713 |

La NLL media sobre el texto real fue de 1,14902 nats/token con ediciones BF16 y 1,14818 con ediciones INT8. Las 261 comprobaciones de recarga de las 80 proyecciones editadas y 7 de MTP coincidieron exactamente.

## Requisitos de hardware

- Memoria unificada: 256 GB en Apple Silicon es el objetivo del autor; los pesos ocupan 226,20 GiB (66 archivos) y el repositorio completo 242,9 GB.
- GPU comprobada: M5 Ultra. No hay datos para otros modelos de Apple Silicon ni para GPU discretas.
- Cuantizacion: oQ4e de 4,46 BPW, con expertos MXFP4 y modulos restantes en INT8 afin (group size 64); encoder de vision y projector en BF16.
- Runtime: MLX (libreria mlx), oMLX 0.8.9; se requiere el parche de draft head INT4 de Jundot (PR 6993 en omlx) para la decodificacion especulativa con MTP.
- No hay informacion sobre vLLM, llama.cpp, Ollama o TGI para esta conversio, al estar orientada a Apple Silicon.
- Latencia y throughput: 1.441 tokens/s de prefill y 57,8 tokens/s de decode a 128K con una peticion; TTFT de 92 s en la primera peticion a 128K con prompts sin cache. El mejor decode medido fue 70,4 tokens/s a 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB | 422B totales / 24B activos | Hasta 128K probados | 57,8 tok/s decode a 128K (1 stream), 70,4 tok/s a 32K | mistral-5-ecosystem-open-weight-license | Safetensors MLX, repositorio de 242,9 GB |
| Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked (base) | 422B totales / 24B activos | no disponible | No disponible en esta informacion | Segun modelo base (no confirmada) | Backbone BF16 con expertos MXFP4 |
| Otras variantes cuantizadas de NemoChonk Flash 422B A24B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la unica comparacion posible es frente al checkpoint base del que deriva.

## Limitaciones y advertencias

- El recuento de parametros (422B totales / 24B activos) figura en el identificador del modelo y no ha sido verificado de forma independiente.
- Es una cuantizacion de un checkpoint editado por un tercero (DWM de Blackfrost); los resultados de calidad del modelo base no se trasladan automaticamente.
- La licencia mistral-5-ecosystem-open-weight-license no es una licencia abierta estandar: hay que revisar LICENSE.md antes de uso comercial y sobre las restricciones aplicables a modelos derivados y cuantizados.
- No hay informacion sobre idiomas soportados ni sobre sesgos o tasas de alucinacion. Los benchmarks miden fragilidad de cuantizacion, no fiabilidad de contenido.
- Los numeros de rendimiento corresponden a un test de transformacion de logs a JSON Lines, no a prosa libre; el propio autor advierte que no espera la misma tasa en generacion abierta.
- Con dos peticiones concurrentes a 128K, el decode por peticion cae de 57,8 a 27,9 tokens/s y el TTFT de la segunda peticion alcanza 223 s, por lo que para uso interactivo se recomienda un solo slot.
- Requiere un parche no oficial de oMLX para la cabeza de borrador INT4 con MTP; sin el parche, el rendimiento de decodificacion especulativa no estara disponible.
- El repositorio es muy grande (242,9 GB) y esta pensado para un Mac de 256 GB; no cabe en configuraciones de memoria unificada inferiores.
- No se proporcionan datos de cuantizaciones alternativas (2, 3 o 4 bits) ni de despliegue fuera de Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB
- Checkpoint base (Derisked): https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked/tree/8ab2dd9468352d043f3291d3dead4c53643c9bbc
- Runtime oMLX: https://github.com/jundot/omlx
- Parche de draft head INT4 para Flash (PR): https://github.com/jundot/omlx/pull/6993
- Resultados de benchmark (CSV): https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB/resolve/main/performance.csv
- Grafico de throughput por longitud de contexto: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB/resolve/main/charts/lines.png
- Grafico de tasas por peticion y combinadas: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB/resolve/main/charts/bars.png
