# mobilint/EXAONE-Deep-2.4B-Batch16-aries-rb

## Resumen

EXAONE-Deep-2.4B-Batch16-aries-rb es una compilacion cuantizada del modelo LGAI-EXAONE/EXAONE-Deep-2.4B, realizada por Mobilint para su acelerador NPU aries-rb. El repositorio contiene los pesos y artefactos de ejecucion que el runtime de Mobilint necesita para desplegar el modelo en un entorno de inferencia con lotes de 16 solicitudes simultaneas. El modelo base es un LLM generativo de texto de 2.400 millones de parametros desarrollado por LG AI Research, orientado a tareas conversacionales y de razonamiento.

La relevancia de esta variante reside en la compilacion para hardware NPU especifico: no se trata de un checkpoint generico, sino de un paquete optimizado para una configuracion concreta de memoria, anchos de bit y chunking de prefill. Su ejecucion requiere los paquetes `transformers-mblt` y `vllm-mblt`, lo que condiciona el despliegue a la infraestructura de Mobilint. El modelo se distribuye bajo la licencia EXAONE AI Model License Agreement 1.1 - NC, sin derechos adicionales sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer auto-regresivo de LG AI Research) |
| Parametros totales | 2.400 millones (262.144.000 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens de secuencia maxima; cache maxima de 4.096 tokens; prefill en bloques de 1.024, 2.048 y 3.072 |
| Tipos de cuantizacion | Pesos a 4 y 8 bits segun proyeccion; activaciones de 16 y 8 bits (ver detalle en arquitectura) |
| Idiomas soportados | No disponibles |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (id: other) |
| Formato de pesos | safetensors, GGUF no disponible; artefacto especifico `decoder.mxq` para runtime Mobilint |

## Arquitectura y entrenamiento

El modelo base es EXAONE-Deep-2.4B de LG AI Research, un LLM auto-regresivo de 2.400 millones de parametros. La variante publicada por Mobilint corresponde a la configuracion `llm-b16-s1024-c4k-cut3-global8`, compilada para el NPU aries-rb con un esquema de inferencia `global8`, batch size de 16, longitud de secuencia maxima de 1.024 y cache maxima de 4.096 tokens. El checkpoint upstream correspondiente es `LGAI-EXAONE/EXAONE-Deep-2.4B@69d80cdf4784e2c182854d83e9b2d02494626a3e`.

La cuantizacion aplicada es mixta por proyeccion: `ffn.down`, `ffn.gate`, `ffn.up` y `output` usan pesos de 4 bits y activaciones de 16 bits; `key`, `query` y `router` usan pesos de 4 bits y activaciones de 8 bits; `value` y `head` usan 8 bits tanto en pesos como en activaciones. Las capas se ejecutan en modos de core mixtos con `core_mode` en `auto` y un tamano de prefill de 256 tokens por modo. No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno mediante `text-generation` y configuracion `conversational`.
- Razonamiento textual dentro de la ventana efectiva de 1.024 tokens de entrada.
- Ejecucion por lotes de hasta 16 solicitudes concurrentes en el runtime de Mobilint.
- Compatibilidad con APIs `AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`.
- Integracion con vLLM mediante el paquete `vllm-mblt` (version evaluada 0.11.0).
- No hay informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la documentacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones con historial acotado a 1.024 tokens de secuencia y hasta 4.096 tokens de cache, suficiente para sesiones de soporte breve en un NPU de bajo consumo.
- Clasificacion y resumen de documentos cortos: util para pipelines que procesan fichas, correos o notas hasta 1.024 tokens y requieren respuestas rapidas en lote de 16.
- Asistente de busqueda interna: respuestas extractivas o generativas sobre fragmentos recuperados por un sistema RAG que recorte los contextos a la ventana soportada.
- Generacion de borradores en aplicaciones de escritorio o embebidas: el despliegue sobre NPU aries-rb reduce dependencia de GPU y permite inferencia local en equipos con ese acelerador.
- Filtrado y moderacion de texto: procesamiento por lotes de 16 mensajes para etiquetado o reescritura de contenido en entornos con requisitos de soberania de datos.
- Evaluacion de prompts en entornos de desarrollo: uso de `vllm-mblt` para medir calidad y latencia antes de escalar a un modelo de mayor tamano.

## Benchmarks y rendimiento

Unica metrica publicada por el autor, comparada con el modelo en precision flotante sobre el mismo conjunto y protocolo:

| Benchmark | Protocolo | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Exactitud | 0,4396 | 0,4448 | 98,83 % |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: NPU Mobilint aries-rb; no es un despliegue generico sobre GPU.
- Tamano del repositorio: 10,9 GB (incluye `decoder.mxq` de 1,62 GB y `model.safetensors` de 1,05 GB, ademas de tokenizer y metadatos).
- VRAM estimada en GPU: no disponible; el modelo esta compilado para NPU, por lo que los datos de memoria en GPU no se proporcionan.
- GPU recomendadas: no disponible; el despliegue documentado es en aries-rb.
- Opciones de despliegue: `transformers-mblt` (Transformers 0.8.0 evaluado) y `vllm-mblt` (vLLM 0.11.0 evaluado), ambos con `trust_remote_code=True`.
- Parametros de ejecucion: batch 16, `maxSequenceLength` 1.024, `maxCacheLength` 4.096, `maxCoreDataLength` 256, chunk de prefill 256.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-Deep-2.4B-Batch16-aries-rb | 2.400 M (262.144.000 en metadatos) | 1.024 de secuencia, cache 4.096 | MMLU 5-shot 0,4396 en NPU; 0,4448 en float | EXAONE AI Model License Agreement 1.1 - NC | Hugging Face, runtime Movilint |
| LGAI-EXAONE/EXAONE-Deep-2.4B | 2.400 M | No disponible | Modelo de referencia en float | EXAONE AI Model License Agreement 1.1 - NC | Hugging Face |
| Otros modelos de ~2.400 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoria y tamano de otros autores.

## Limitaciones y advertencias

- La licencia EXAONE AI Model License Agreement 1.1 - NC es no comercial: no permite uso comercial sin autorizacion expresa del titular.
- La ventana de secuencia maxima es de 1.024 tokens en esta configuracion; tareas con prompts mas largos requeriran recorte o otro despliegue.
- El modelo esta compilado para el NPU aries-rb y depende de `transformers-mblt` y `vllm-mblt`; no es portable a GPU estandar sin recompilacion.
- Riesgo de alucinacion inherente a un LLM de 2.400 millones de parametros y con rendimiento MMLU 5-shot de 0,4396: insuficiente para tareas de alta precision sin verificacion humana.
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- Idiomas soportados: no disponibles; no hay garantia de rendimiento multilingue.
- El checkpoint upstream este fijado (`69d80cdf4784e2c182854d83e9b2d02494626a3e`); los cambios en el modelo base no se reflejan automaticamente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio (`proxy_exaone.py`); auditar antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-2.4B-Batch16-aries-rb
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/blob/69d80cdf4784e2c182854d83e9b2d02494626a3e/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/EXAONE-Deep-2.4B_CalibrationDataset/tree/aedfd2798c86d08681303f0da48312cbb986e23b
