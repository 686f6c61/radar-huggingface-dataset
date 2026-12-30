# Leona390497/microtensor_doc_extract-4b-general

## Resumen

`microtensor_doc_extract-4b-general` es un repositorio de envio (submission) para la arena `doc_extract-4b-general` de Microtensor, publicado por el usuario Leona390497. No contiene pesos propios: el README indica explicitamente que solo incluye el modelo especialista referenciado (`components: ["slm"]` en `manifest.json`), cuyos artefactos viven en el repositorio hermano `mt_slm_doc_extract-4b-general` en la revision fijada por dicho manifiesto.

El nombre sugiere un modelo de extraccion documental de 4 000 millones de parametros de proposito general dentro de una categoria de model cards donde el repositorio actua como envoltorio de evaluacion. El repositorio incluye `main.py`, `config.json` y `requirements.txt`, que segun el autor son los ficheros sin modificar de la plantilla de minero de Microtensor (commit 6e95aa2) y no se utilizan en una entrada solo de modelo, porque el harness, el router y el "frontier repair" provienen de las partes de referencia de la arena.

Su relevancia es muy limitada a fecha de redaccion: 0 descargas, 0 likes, creado el 28 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, sin pipeline declarado, sin idiomas especificados y con una licencia personalizada (`microtensor-submission`) cuyos terminos remiten a microtensor.cloud. No hay informacion publica sobre arquitectura, contexto ni entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el identificador sugiere 4B; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (campo `languages` vacio en los metadatos) |
| Licencia | `microtensor-submission` (etiquetada como `other`; enlace a los terminos de microtensor.cloud) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo en la model card. El repositorio no describe tipo de red (transformer, MoE, hibrido), numero de capas, dimensiones ni mecanismo de atencion. El unico dato tecnico explicito es que la entrada se limita al componente `slm` (modelo de lenguaje pequeno) y que delega en `mt_slm_doc_extract-4b-general` para los pesos y el registro de entrenamiento, que segun el texto acompana a la revision fijada en `manifest.json`.

Tampoco se documentan volumenes de datos de entrenamiento, composicion del corpus, tecnicas de alineacion (RLHF, DPO, RL) ni innovaciones como decodificacion especulativa o atencion lineal. Los ficheros `main.py`, `config.json` y `requirements.txt` corresponden, segun el autor, a la plantilla de minero de Microtensor (commit 6e95aa2) y no son operativos en esta entrada.

## Capacidades

- No se documenta ninguna capacidad concreta en la informacion disponible.
- El nombre del identificador apunta a extraccion documental (`doc_extract`), pero no hay descripcion funcional, ejemplos ni evaluaciones publicadas en el repositorio.
- No hay evidencia de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- No se especifican capacidades multilingues; el campo de idiomas aparece vacio en los metadatos de Hugging Face.

## Casos de uso

- Extraccion de campos estructurados de documentos: el identificador `doc_extract` sugiere este proposito, pero no existen especificaciones, formato de salida ni ejemplos publicados que permitan describir una integracion concreta.
- Procesamiento de facturas o formularios en un pipeline documental: no disponible, al no conocerse el esquema de entrada ni el de salida del modelo.
- Evaluacion comparativa dentro de la arena de Microtensor: el repositorio esta disenado como envio (`submission`) para dicha arena, de modo que su uso natural es participar en la evaluacion, no desplegarse en produccion.
- Integracion via el harness de la arena: el README indica que el harness, el router y el "frontier repair" vienen de las partes de referencia de la arena, por lo que solo tendria sentido ejecutarlo dentro de ese entorno.
- Generacion de codigo o asistencia conversacional: no disponible, sin capacidades ni benchmarks que lo respalden.
- Despliegue en produccion: no recomendable con la informacion disponible, al faltar contexto, cuantizaciones, licencia clara y evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se confirma el numero de parametros ni el formato de pesos, por lo que no puede estimarse el consumo en FP16, BF16, INT8 o INT4.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo (RTX 4090, RTX 3090, etc.): no disponible; si se confirmase un tamano de 4B en cuantizacion de 4 bits, cabria en GPUs de 8-12 GB, pero es una hipotesis no verificada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio solo menciona el harness y el router de la arena.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `microtensor_doc_extract-4b-general` (este repositorio) | no disponible (nombre sugiere 4B) | no disponible | `microtensor-submission` | Repositorio de submission, 0 descargas | Solo contiene manifiesto y plantilla |
| `mt_slm_doc_extract-4b-general` | no disponible | no disponible | no disponible | Referenciado desde `manifest.json` | Repositorio que aloja los pesos y el registro de entrenamiento |
| Alternativas de extraccion documental de ~4B | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la informacion proporcionada para una comparacion cuantitativa |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un envoltorio de submission; cualquier uso requiere descargar `mt_slm_doc_extract-4b-general` en la revision exacta fijada en `manifest.json`.
- Ausencia total de documentacion sobre arquitectura, contexto, idiomas, cuantizaciones y datos de entrenamiento.
- Licencia personalizada `microtensor-submission` (etiquetada como `other`): las condiciones de uso comercial deben consultarse en https://www.microtensor.cloud/terms; no se garantiza permiso de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluables por falta de benchmarks y de descripcion de datos.
- Cero descargas y cero likes, con actualizacion reciente (29 de diciembre de 2026): no hay validacion de la comunidad ni evidencia de estabilidad.
- Los ficheros `main.py`, `config.json` y `requirements.txt` son plantilla del minero y no deben interpretarse como configuracion real del modelo.
- No hay pipeline declarado en Hugging Face, por lo que la inferencia via API gestionada no esta disponible.

## Enlaces

- Repositorio de submission: https://huggingface.co/Leona390497/microtensor_doc_extract-4b-general
- Repositorio del modelo especialista: https://huggingface.co/Leona390497/mt_slm_doc_extract-4b-general
- Terminos de licencia: https://www.microtensor.cloud/terms
