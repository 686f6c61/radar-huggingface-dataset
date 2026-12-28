# handwoven8588/snowflake-arctic-embed-m-v2.0-tf5

## Resumen

`snowflake-arctic-embed-m-v2.0-tf5` es una copia adaptada del modelo de embeddings de frases `Snowflake/snowflake-arctic-embed-m-v2.0`, publicada por el usuario `handwoven8588`. No es un modelo nuevo ni ha sido reentrenado: mantiene los pesos y el tokenizador originales de Snowflake y solo modifica el codigo remoto para que funcione en versiones recientes de la libreria `transformers` (5.17 y posteriores). La tarea principal es la similitud semantica entre frases (`sentence-similarity`), es decir, generar representaciones vectoriales densas para busqueda semantica, recuperacion de informacion (RAG) y agrupamiento de textos.

El modelo base es de arquitectura GTE (General Text Embeddings) y cuenta con 305.368.320 parametros, un tamano de repositorio de 1,2 GB y licencia Apache 2.0. Su relevancia actual es practica: la implementacion original de Snowflake dependia de `PreTrainedModel.get_extended_attention_mask`, eliminada en `transformers` 5.17, y de buffers de atencion rotatoria que la version 5 deja sin inicializar tras la carga. Esta copia resuelve ambos problemas y desactiva `use_memory_efficient_attention` y `unpad_inputs`, con lo que elimina la dependencia de `xformers`. La ficha se centra en lo que aporta esta distribucion concreta, ya que el autor remite a la model card original para descripcion, benchmarks y prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GTE (General Text Embeddings), encoder tipo transformer con atencion rotatoria; codigo remoto `modeling_hf_alibaba_nlp_gte.py` |
| Parametros totales | 305.368.320 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; las pruebas de equivalencia incluyen textos truncados a 8.192 tokens |
| Tipos de cuantizacion | No disponible; las pruebas se realizaron en fp32, bf16 y fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (los archivos ONNX se han omitido en esta copia) |
| Libreria / pipeline | `sentence-transformers` / `sentence-similarity` |
| Modelo base | `Snowflake/snowflake-arctic-embed-m-v2.0` (commit `95c2741480856aa9666782eb4afe11959938017f`) |
| Compatibilidad | `transformers` 5.17 o posterior; verificado en 5.16.1 y 5.27.1 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un encoder de texto basado en la familia GTE, con atencion rotatoria y una cabeza de embedding que produce vectores para similitud de frases. Los pesos son identicos a los del modelo original de Snowflake. Esta copia no realiza ningun entrenamiento: solo adapta el codigo remoto (`modeling_hf_alibaba_nlp_gte.py`) y la configuracion.

Los cambios tecnicos son tres. Primero, la mascara aditiva de atencion se construye directamente en el codigo, porque la implementacion original llamaba a `PreTrainedModel.get_extended_attention_mask`, funcion eliminada en `transformers` 5.17. Segundo, `_init_weights` rellena los buffers de atencion rotatoria y de posicion, que en `transformers` 5 quedan sin inicializar tras la carga y que en el original hay que reconstruir a mano. Tercero, en `config.json` se desactivan `use_memory_efficient_attention` y `unpad_inputs`, de modo que no se necesita `xformers`. El autor verifica que los vectores son identicos bit a bit a los del modelo original en `transformers` 5.16.1, tanto si la copia se ejecuta en 5.16.1 como en 5.27.1. Las pruebas cubren CPU en fp32 con 48 fragmentos de codigo Python, y GPU (RTX 5090 Laptop) en fp32, bf16 y fp16 con atencion SDPA sobre 46 textos de codigo Python, seis de ellos truncados a 8.192 tokens. No se han probado la atencion con `xformers`, las entradas sin relleno (unpadded) ni las mascaras de atencion tridimensionales.

## Capacidades

- Generacion de embeddings densos de frases y textos para tareas de similitud semantica.
- Recuperacion de informacion y busqueda semantica vectorial (indexacion y consulta por vecinos mas cercanos).
- Agrupamiento (clustering) y clasificacion zero-shot de textos a partir de sus representaciones.
- Deteccion de duplicados y deduplicacion de contenido.
- Procesamiento de textos largos: las pruebas de equivalencia incluyen fragmentos truncados a 8.192 tokens.
- Ejecucion en CPU y GPU, en fp32, bf16 y fp16, con atencion SDPA.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento: es un modelo de embeddings, no un generador.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- **Busqueda semantica en documentacion tecnica**: el modelo genera vectores para cada fragmento de documentacion y para la consulta del usuario; la recuperacion se hace por similitud coseno sobre un indice vectorial. Es adecuado porque su salida es un embedding de frases y porque las pruebas del autor se hicieron sobre codigo Python, un dominio cercano a la documentacion tecnica.
- **RAG sobre bases de conocimiento internas**: se indexan los documentos de la empresa y se recuperan los pasajes mas relevantes para alimentar a un LLM generador. La ventaja de esta copia es que funciona en `transformers` 5.17 o posterior sin `xformers`, lo que simplifica el despliegue en entornos actualizados.
- **Deduplicacion de corpus de entrenamiento**: se calculan embeddings de millones de documentos y se eliminan los pares con similitud superior a un umbral. El modelo es apropiado por su tamano manejable (305 millones de parametros, repo de 1,2 GB) y su ejecucion eficiente en GPU.
- **Motor de recomendacion de contenido**: se representan articulos o publicaciones como vectores y se recomiendan los mas proximos al historial del usuario. El modelo sirve como componente de recuperacion de candidatos antes de un reordenador.
- **Clasificacion de tickets de soporte**: se agrupan los tickets por similitud con prototipos de cada categoria (facturacion, incidencias tecnicas, etc.) sin entrenar un clasificador supervisado. Es util porque el modelo produce representaciones comparables directamente.
- **Migracion de pipelines existentes a `transformers` 5**: los equipos que ya usaban `snowflake-arctic-embed-m-v2.0` pueden sustituirlo por esta copia sin cambiar los vectores resultantes (son identicos bit a bit), evitando las roturas de API de `transformers` 5.17.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite explicitamente a la model card del repositorio original (`Snowflake/snowflake-arctic-embed-m-v2.0`) para los benchmarks. La unica verificacion publicada es la equivalencia numerica: vectores identicos bit a bit frente al modelo original en CPU (fp32, 48 fragmentos de codigo Python) y GPU RTX 5090 Laptop (fp32, bf16 y fp16, 46 textos de codigo Python, seis truncados a 8.192 tokens).

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 305 millones de parametros, aproximadamente 1,2 GB en fp32, unos 0,6 GB en fp16 o bf16 y del orden de 0,3 GB en cuantizacion de 8 bits (estimacion a partir del numero de parametros; no se han publicado cifras oficiales).
- **GPU recomendadas**: cualquier GPU con al menos 2-4 GB de VRAM para fp16; el autor verifico el modelo en una RTX 5090 Laptop. Para lotes grandes o indexacion masiva son adecuadas A100, H100 o L40S.
- **Consumer GPU**: si, cabe en practicamente cualquier GPU de consumo moderna (RTX 3060 en adelante) y tambien en CPU para volumenes moderados, dado que el autor lo probo en CPU en fp32.
- **Opciones de despliegue**: `sentence-transformers`, `transformers` (5.17 o posterior, con `trust_remote_code=True` por el codigo remoto), servidores de inferencia compatibles con `sentence-transformers` (por ejemplo, Text Embeddings Inference o vLLM en modo embedding, aunque no se han verificado en esta copia). No se incluyen archivos ONNX, por lo que el despliegue via ONNX Runtime requiere exportarlos.
- **Latencia y throughput**: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `handwoven8588/snowflake-arctic-embed-m-v2.0-tf5` (esta copia) | 305,4 M | No disponible | Apache 2.0 | Copia sin reentrenar; compatible con `transformers` 5.17+; sin ONNX; 0 descargas |
| `Snowflake/snowflake-arctic-embed-m-v2.0` (original) | 305,4 M | No disponible | Apache 2.0 | Mismo modelo; requiere reconstruir buffers y falla en `transformers` 5.17+ sin parches; incluye ONNX; mantenido por Snowflake |
| Otros modelos de embeddings de tamano similar (por ejemplo, familia GTE o BGE) | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa relevante es frente al original: esta copia no mejora calidad ni rendimiento, solo resuelve la compatibilidad con `transformers` 5.17 o posterior y elimina la dependencia de `xformers`. A cambio, no incluye los archivos ONNX y no esta publicada ni respaldada por Snowflake.

## Limitaciones y advertencias

- **No es un modelo generativo**: solo produce embeddings; no genera texto, no razona y no soporta tool calling ni agentes.
- **Copia no oficial**: el autor indica explicitamente que no esta publicada ni respaldada por Snowflake. Para produccion conviene evaluar si se prefiere el repositorio original con el parche aplicado o esta copia.
- **Sin datos de idiomas**: no se especifica que idiomas soporta; no se debe asumir un rendimiento multilingue sin evaluarlo.
- **Sin benchmarks propios**: no hay resultados de MMLU, MTEB ni similares en la informacion disponible; el autor remite al repositorio original.
- **Pruebas limitadas**: solo se verifico con textos de codigo Python; no se han probado atencion con `xformers`, entradas sin relleno ni mascaras de atencion tridimensionales.
- **Sin archivos ONNX**: los despliegues basados en ONNX Runtime requieren exportar el modelo.
- **Riesgo de alucinacion**: no aplica directamente al no generar texto, pero los embeddings pueden producir recuperaciones erroneas en dominios muy alejados de los datos de entrenamiento.
- **Licencia**: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- **Actividad nula en el Hub**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/handwoven8588/snowflake-arctic-embed-m-v2.0-tf5
- Modelo original: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- Commit de referencia de los pesos originales: `95c2741480856aa9666782eb4afe11959938017f` (en el repositorio de Snowflake)
