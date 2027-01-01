# claaat/opensearch-neural-sparse-encoding-doc-v2-distill-onnx-int8

## Resumen

`claaat/opensearch-neural-sparse-encoding-doc-v2-distill-onnx-int8` es una version cuantizada a int8 y exportada a ONNX del modelo de recuperacion dispersa `opensearch-project/opensearch-neural-sparse-encoding-doc-v2-distill`, publicado por el usuario `claaat` con licencia Apache 2.0. Se trata de un codificador de recuperacion neural dispersa (neural sparse retrieval) basado en DistilBERT que genera, para cada documento, un conjunto de tokens con pesos (expansion de documentos con terminos relacionados), de forma que la busqueda se realiza sobre un indice invertido convencional como OpenSearch o Lucene sin necesidad de GPU.

La caracteristica clave es que solo los documentos requieren ejecutar el modelo, una unica vez durante la construccion del indice; las consultas no necesitan el modelo porque cada palabra de la consulta tiene un peso fijo precalculado en `idf.json`. Ademas del ahorro de calculo en tiempo de consulta frente a un bi-encoder denso, reduce el tamano del artefacto de 268 MB a 105 MB y acelera la inferencia entre 1,7 y 1,8 veces en una CPU de 12 hilos, manteniendo segun el autor al menos el 99% de la calidad de recuperacion de la version completa.

El modelo esta orientado exclusivamente al ingles y se distribuye con soporte para Sentence Transformers (backend ONNX), ONNX Runtime en Python sin PyTorch y transformers.js en JavaScript, lo que facilita su despliegue en entornos sin acelerador grafico. Es relevante porque combina calidad semantica de modelos neuronales con la infraestructura y latencia de la busqueda por palabras clave, un patron de creciente interes en motores de busqueda open source como OpenSearch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (encoder transformer) para recuperacion neural dispersa tipo SPLADE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado configurado en el ejemplo) |
| Tipos de cuantizacion | int8 (`model_quantized.onnx`); el autor declara reducir de 268 MB a 105 MB |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8), safetensors, `idf.json` con pesos fijos de consulta |

Datos adicionales del repositorio: tamano del repo 0,1 GB; pipeline `feature-extraction`; libreria declarada `sentence-transformers`; modelo base `opensearch-project/opensearch-neural-sparse-encoding-doc-v2-distill` con relacion `quantized`.

## Arquitectura y entrenamiento

El modelo hereda de la familia `opensearch-neural-sparse-encoding-doc-v2-distill` de OpenSearch, una arquitectura DistilBERT optimizada para expansión de documentos en el ambito de recuperacion dispersa aprendida (learned sparse retrieval, estilo SPLADE). La salida es un vector disperso sobre el vocabulario del tokenizador: para cada documento se toman los logits de la cabeza, se aplica `log1p(max(0, logit))` sobre el maximo a lo largo de la secuencia y se conservan los tokens con peso positivo, generando terminos que no aparecen literalmente en el texto (expansion) con su peso asociado.

Sobre el entrenamiento del modelo original (corpus, numero de tokens, uso de RLHF o DPO, funcion de perdida exacta) no hay informacion en la disponible. La version publicada por `claaat` es una cuantizacion a int8 de los pesos del modelo base y una conversion a ONNX, sin modificar la arquitectura; incluye un fichero `idf.json` con los pesos de consulta precalculados para permitir la consulta sin ejecutar el modelo. El autor reporta que el proceso mantiene entre 1,00 y 1,02 veces el numero de palabras generadas por documento respecto al modelo original, lo que implica un indice de tamano practicamente identico.

## Capacidades

- Recuperacion de informacion (retrieval) en ingles: convierte documentos en listas de palabras con peso indexables en un indice invertido (OpenSearch, Lucene).
- Expansion de documentos: el vector disperso incluye terminos relacionados ausentes en el texto original (`york`, `ny`, `weather`, `rain` para la frase "Currently New York is rainy.").
- Codificacion de consultas sin modelo: los pesos de consulta se obtienen directamente de `idf.json` mediante el tokenizador, con scoring por suma de productos.
- Inferencia en CPU: `CPUExecutionProvider` de ONNX Runtime, 1,7-1,8 veces mas rapido que el ONNX fp32 completo en un CPU de 12 hilos.
- Ejecucion sin codigo remoto (`trust_remote_code` no necesario) en Python (Sentence Transformers u ONNX Runtime puro) y JavaScript (transformers.js con `dtype: "q8"`).
- Compatibilidad con endpoints tipo `text-embeddings-inference` declarada en los tags del repositorio.
- No dispone de generacion de texto ni de capacidades multimodales; es un modelo de codificacion para `feature-extraction`.

## Casos de uso

- Busqueda semantica en OpenSearch sobre corpus en ingles sin GPUs: se ejecuta el modelo una sola vez por documento al construir el indice y las consultas se resuelven con `idf.json`; encaja en clusters con nodos solo-CPU y volumen alto de consultas.
- Motor de busqueda para aplicaciones documentales o wikis: expansion de terminos permite que una consulta sobre "weather in ny" encuentre documentos que dicen "New York is rainy", superando a BM25 puro sin desplegar un bi-encoder denso.
- Despliegue en el navegador o en el edge con transformers.js: la inferencia se ejecuta en JavaScript con `dtype: "q8"`, adecuada para demos, extensiones o busqueda local en aplicaciones web.
- Indexacion de articulos de noticias o catalogo de productos en ingles: la expansion de documentos mejora el recall ante terminologia variada; la aceleracion de 1,7-1,8 veces reduce el tiempo de indexacion en pipelines batch.
- Filtrado inicial (recall) en arquitecturas de recuperacion de dos etapas: al ser compatible con indices Lucene/OpenSearch, puede actuar como primera etapa para recuperar cientos de candidatos antes de un re-ranker cross-encoder.
- Automatizacion de pipelines en Python sin PyTorch: el ejemplo con `onnxruntime`, `tokenizers` y `numpy` evita la dependencia de PyTorch y reduce el tamano del entorno de despliegue en contenedores.
- Busqueda sobre registros historicos o de atencion al cliente en ingles: pesos fijos de consulta y ausencia de inferencia en tiempo de consulta aseguran latencias estables y coste predecible.

## Benchmarks y rendimiento

En la informacion disponible solo constan las metricas de calidad y rendimiento reportadas por el autor frente al ONNX sin cuantizar, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, BEIR).

| Metrica | Resultado reportado | Referencia |
|---|---|---|
| Calidad de busqueda | al menos 99% de la calidad del original en dos pruebas del autor (los detalles de las pruebas estan cortados en el README) | modelo base / ONNX completo |
| Velocidad de inferencia | 1,7 a 1,8 veces mas rapido en 1 CPU con 12 hilos | ONNX completo |
| Tamano de artefacto | 105 MB frente a 268 MB | ONNX completo |
| Tamano del indice por documento | 1,00 a 1,02 veces el numero de palabras del original | modelo base |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia solo en CPU: el modelo esta pensado para `CPUExecutionProvider`; tamano de artefacto 105 MB en int8 (268 MB en la version ONNX completa).
- GPU: no requerida. No hay datos de despliegue en GPU, aunque ONNX Runtime podria ejecutarlo en CUDA.
- VRAM estimada: no disponible; en CPU el consumo de RAM es del orden del tamano del modelo mas los buffers de inferencia (64 MB en int8 segun el tamano reportado).
- Cabe en cualquier equipo consumer, incluido un portatil sin GPU; incluso en el navegador via transformers.js.
- Opciones de despliegue: Sentence Transformers 5 con `backend="onnx"` (`sentence-transformers[onnx]>=5.7,<6` con `transformers<4.58` segun nota del autor de diciembre de 2026), ONNX Runtime puro en Python, transformers.js en JavaScript, y compatibilidad declarada con endpoints `text-embeddings-inference`.
- Throughput y latencia: el autor indica 1,7-1,8 veces la velocidad del ONNX completo en un CPU de 12 hilos; valores absolutos no disponibles.
- En tiempo de consulta no se ejecuta el modelo; el scoring usa `idf.json` y requiere solo operaciones de lookup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| claaat/...doc-v2-distill-onnx-int8 (este) | no disponible | 512 tokens | Sparse encoder, ONNX int8 | Apache 2.0 | 105 MB, CPU, consultas sin modelo |
| opensearch-project/opensearch-neural-sparse-encoding-doc-v2-distill | no disponible | 512 tokens | Sparse encoder, DistilBERT | Apache 2.0 | Modelo base, 268 MB en ONNX, calidad de referencia |
| opensearch-project/opensearch-neural-sparse-encoding-doc-v1 | no disponible | no disponible | Sparse encoder | Apache 2.0 | Version anterior de la familia; no se dispone de metricas comparadas en la informacion |
| Bi-encoders densos tipo MS MARCO MiniLM | no disponible | 512 tokens | Dense encoder | MIT/Apache (varia) | Requieren inferencia tambien en consulta; indice de vectores en lugar de indice invertido |

No se dispone de resultados comparativos publicados entre estas opciones en la informacion proporcionada, salvo la afirmacion del autor de mantener al menos el 99% de la calidad del modelo base.

## Limitaciones y advertencias

- Solo soporta ingles (`language: [en]`); su uso con otros idiomas no esta validado.
- La longitud de contexto queda truncada a 512 tokens en los ejemplos, por lo que documentos mas largos pierden contenido.
- La evaluacion de calidad la reporta el propio autor (dos pruebas internas); no hay benchmarks de terceros publicados en la informacion disponible.
- La expansion de terminos puede introducir ruido en consultas muy cortas o ambiguas, al igual que otros modelos SPLADE; los pesos dependen de `idf.json`, que debe distribuirse junto al modelo para consultas.
- Es una cuantizacion int8: existe una perdida potencial de calidad frente a fp32 (el autor reporta al menos 99% de la calidad, pero no el detalle de las pruebas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una exportacion de terceros, no oficial de OpenSearch, por lo que conviene verificar su reproducibilidad frente al modelo base.
- La integracion con Sentence Transformers requiere versiones concretas: `sentence-transformers[onnx]>=5.7,<6` y `transformers<4.58` segun la nota del autor (diciembre de 2026); con Sentence Transformers 6 debe usarse ONNX Runtime directamente.
- ONNX Runtime recopila telemetria por defecto; el autor muestra `ORT_DISABLE_TELEMETRY=1` para desactivarla.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/claaat/opensearch-neural-sparse-encoding-doc-v2-distill-onnx-int8
- Modelo base: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-doc-v2-distill
- Libreria transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Documentacion de Sentence Transformers (backend ONNX): no disponible en la informacion proporcionada
- Paper, blog o demo del autor: no disponibles en la informacion proporcionada
