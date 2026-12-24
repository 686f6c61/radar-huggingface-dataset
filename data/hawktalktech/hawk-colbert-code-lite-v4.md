# hawktalktech/hawk-colbert-code-lite-v4

## Resumen

`hawk-colbert-code-lite-v4` es un reranker de codigo basado en late interaction de tipo ColBERT-Lite, desarrollado por hawktalktech y derivado de `sentence-transformers/all-MiniLM-L6-v2`. Con 22,7 millones de parametros, esta disenado para funcionar en CPU sin dependencia de PyTorch: la inferencia se realiza con `onnxruntime`, `tokenizers` y NumPy. El modelo resuelve el cuello de botella de los cross-encoders de reranking, que deben recodificar cada par consulta-fragmento de codigo en cada consulta, frente a una alternativa que precalcula representaciones multi-vector por fragmento.

La propuesta tecnica consiste en dividir cada fragmento de codigo en cuatro vistas estructurales —firma, documentacion, imports y cuerpo— y codificar cada una en un subvector de 128 dimensiones normalizado. En tiempo de consulta, el modelo codifica la consulta una sola vez y puntua los candidatos mediante MaxSim en NumPy, con soporte opcional de RRF ponderado sobre BM25. El modelo se distribuye como ONNX FP16 de 43,58 MiB y es relevante para pipelines de busqueda de codigo en entornos con CPU, donde el latido de latencia y el coste de memoria son restrictivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con late interaction multi-vector de 4 vistas (ColBERT-Lite), derivada de all-MiniLM-L6-v2 |
| Parametros totales | 22,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 ONNX; soporte Matryoshka 128d y 64d en la representacion de salida |
| Idiomas soportados | en, code |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2` y aplica un esquema de interaccion tardia con cuatro vistas estructurales por fragmento: `[SIG]` para firma y simbolos, `[DOC]` para docstrings y comentarios, `[IMP]` para imports y anotaciones de tipo, y `[BODY]` para flujo de control y rutas de error. Cada vista se codifica en un tensor normalizado de `(4, 128)`, lo que produce 1.024 bytes por fragmento en FP16 o 512 bytes con reduccion Matryoshka a 64 dimensiones. El entrene incluye InfoNCE con Matryoshka (`64d + 128d`), una perdida de margen de rango en etapa 1 y destilacion KL por lista desde `BAAI/bge-reranker-v2-m3`. No se indica el numero de tokens ni la composicion completa del dataset de entrenamiento.

En tiempo de indexado, cada fragmento se codifica en frio a 35-55 ms por fragmento en una CPU Intel Skylake de cuatro nucleos. En tiempo de consulta, la consulta se codifica una sola vez en `(4, 128)` y se compara mediante MaxSim en NumPy, con un coste aproximado de 0,1-0,2 ms adicionales. El autor indica que la latencia de consulta reportada mide codificacion de consulta mas MaxSim sobre vectores precalculados, no la codificacion en frio de los fragmentos.

## Capacidades

- Reranking de fragmentos de codigo mediante representaciones multi-vector de cuatro vistas estructurales.
- Recuperacion de codigo y busqueda semantica sobre repositorios, con puntuacion MaxSim.
- Integracion de resultados con BM25 o rankings híbridos mediante Reciprocal Rank Fusion ponderada.
- Soporte de reduccion Matryoshka de 128 a 64 dimensiones para ahorrar memoria de indice.
- Ejecucion en CPU pura con `onnxruntime` y `tokenizers`, sin PyTorch.
- Manejo de codigo en varios lenguajes evaluados: Python, Go, JavaScript, Java y Ruby.
- No se documentan capacidades de generacion de texto, razonamiento general, tool calling ni agentes.

## Casos de uso

- Busqueda de codigo en repositorios: indexar un repositorio una vez con las cuatro vistas por fragmento y usar el modelo para reordenar los candidatos recuperados por BM25 o por un retriever vectorial. El coste de consulta de 4-6 ms en CPU permite busquedas interactivas.
- Reranking en entornos sin GPU: el modelo cabe en 43,58 MiB de ONNX FP16 y se ejecuta con CPUExecutionProvider, por lo que es adecuado para servicios de busca de codigo desplegados en contenedores sin acelerador.
- Busqueda de simbolos y funciones por firma: la vista `[SIG]` captura firmas y simbolos, lo que permite localizar funciones por nombre, parametros y tipos sin depender de coincidencias lexicales exactas.
- Asistentes de desarrollo integrados en IDE: con una latencia p50 de 4,4-6,2 ms por consulta sobre candidatos precalculados, el modelo puede reordenar resultados mientras el desarrollador escribe.
- Deteccion de codigo duplicado o similar: las representaciones por vista permiten comparar fragmentos de codigo con estructura similar aunque cambien docstrings o comentarios, al separar `[DOC]` del cuerpo.
- Reranking de commits o cambios en revision de codigo: el modelo se evalua sobre commits de repositorios OSS con resultados de R@1 del 76,0% con cabeceras completas y del 64,7% con cabeceras eliminadas.
- Reduccion de huella de indice: con Matryoshka a 64d, cada fragmento ocupa 512 bytes en FP16, lo que permite indexar corpus grandes con menor consumo de memoria.

## Benchmarks y rendimiento

Los datos proceden de la model card y se evaluaron en CPU Intel Core i7-6820HQ con `onnxruntime 1.28.0` y `K=20`.

| Benchmark | N | v4 R@1 / MRR@10 | BM25 R@1 / MRR@10 | ms-marco INT8 R@1 / MRR@10 | v4 p50 | Aceleracion frente a ms-marco |
|---|---:|---|---|---|---|---:|---:|
| CSN Python sin docstrings | 500 | 52,8% / 0,6214 | 45,0% / 0,5390 | 51,0% / 0,5962 | 6,22 ms | 111,5x |
| CSN Go + JavaScript | 500 | 65,2% / 0,7244 | 55,0% / 0,6369 | 58,4% / 0,6723 | 5,61 ms | 122,9x |
| CSN Java + Ruby | 300 | 63,7% / 0,7167 | 51,3% / 0,6198 | 56,3% / 0,6641 | 6,08 ms | 115,5x |
| CoSQA Official Test | 500 | 5,6% / 0,1197 | 4,6% / 0,0994 | 4,6% / 0,1008 | 4,38 ms | 79,4x |
| 25 repos OSS commits con cabeceras | 150 | 76,0% / 0,8478 | 15,3% / 0,2334 | 52,7% / 0,6576 | 5,31 ms | 95,1x |
| 25 repos OSS commits sin cabeceras | 150 | 64,7% / 0,7585 | 15,3% / 0,2334 | 37,3% / 0,5363 | 5,28 ms | 94,4x |

En CSN Python sin docstrings, la configuracion Fused obtiene 52,8% de R@1 y 0,6214 de MRR@10, frente a 45,0% y 0,5390 de BM25. Los intervalos de confianza son de 1.000 remuestreos bootstrap pareados con semilla 42. El autor indica que Java y Ruby participaron en el entrenamiento multilingue, aunque las consultas de test no tienen solapamiento con el cuerpo de entrenamiento.

## Requisitos de hardware

- Inferencia en CPU: el ONNX FP16 ocupa 43,58 MiB (45,69 MB); no se requiere GPU ni PyTorch.
- GPU recomendadas: no disponibles; el modelo esta orientado expresamente a CPU.
- Cabe en hardware consumer: si, en cualquier equipo con `onnxruntime` y AVX2; las mediciones se hicieron en un Intel Core i7-6820HQ de cuatro nucleos.
- Opciones de despliegue: `onnxruntime` con `CPUExecutionProvider`, `tokenizers` y NumPy. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: p50 de 4,4-6,2 ms por consulta sobre vectores precalculados; codificacion en frio de 35-55 ms por fragmento; MaxSim aproximadamente 0,1-0,2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 CSN Python sin docstrings | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| hawk-colbert-code-lite-v4 | 22,7 M | no disponible | 52,8% (Fused) | Apache 2.0 | Hugging Face |
| ms-marco-MiniLM-L-6-v2 INT8 | no disponible en la informacion | no disponible | 51,0% | no disponible en la informacion | baseline citado en la model card |
| BM25 Stage-1 | no aplica | no aplica | 45,0% | no aplica | baseline lexical |
| BAAI/bge-reranker-v2-m3 | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | citado como profesor de destilacion |

El modelo se presenta como alternativa a cross-encoders como ms-marco-MiniLM-L-6-v2 y jina-reranker-v1-tiny-en, con una aceleracion de 79x a 123x en latencia de consulta en los benchmarks evaluados.

## Limitaciones y advertencias

- El modelo esta orientado a reranking de codigo y busqueda semantica; no es un modelo generativo ni un asistente conversacional.
- El contexto maximo no se documenta en la informacion disponible.
- Los resultados en CoSQA son bajos: 5,6% de R@1 y 0,1197 de MRR@10, muy inferiores a los de CSN y commits.
- Java y Ruby fueron incluidas en el entrenamiento, por lo que sus resultados no son estrictamente zero-shot.
- La latencia publicada no incluye la codificacion en frio de fragmentos nuevos; en actualizaciones de indice hay que sumar 35-55 ms por fragmento.
- El modelo puede heredar sesgos del modelo base `all-MiniLM-L6-v2` y de los datos de codigo utilizados en el entrenamiento.
- No se documentan riesgos de alucinacion porque no genera texto, pero si riesgos de falso positivo o falso negativo en el ranking.
- Licencia Apache 2.0, permisiva para uso comercial con las obligaciones de atribucion y aviso correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hawktalktech/hawk-colbert-code-lite-v4
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Profesor de destilacion citado: BAAI/bge-reranker-v2-m3 (no se incluye enlace en la informacion proporcionada)
- No se proporcionan enlaces adicionales a papers, blogs, repositorios o demos.
