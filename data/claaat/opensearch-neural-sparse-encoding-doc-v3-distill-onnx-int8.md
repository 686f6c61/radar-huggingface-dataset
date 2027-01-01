# claaat/opensearch-neural-sparse-encoding-doc-v3-distill-onnx-int8

## Resumen

`claaat/opensearch-neural-sparse-encoding-doc-v3-distill-onnx-int8` es una version cuantizada a int8 y exportada a ONNX del modelo de recuperacion dispersa aprendida (neural sparse) `opensearch-project/opensearch-neural-sparse-encoding-doc-v3-distill` de OpenSearch. Se basa en un DistilBERT de 66 millones de parametros full-MLM (arquitectura SPLADE, es decir, masked language modelling con expansion de terminos) que asigna a cada documento una lista de terminos con pesos, incluyendo terminos relacionados que no aparecen literalmente en el texto.

Su funcion principal es la indexacion de documentos en un motor de busqueda lexico convencional (OpenSearch, Lucene) de modo que las consultas se resuelven sin ejecutar el modelo en tiempo de consulta: la consulta se pondera con un fichero `idf.json` estatico y la puntuacion es el producto escalar de pesos. Frente al modelo original en ONNX ocupa 169 MB en lugar de 268 MB, conserva al menos el 99 % de calidad segun sus pruebas y es entre 1,3 y 1,4 veces mas rapido en CPU con 12 hilos.

Es relevante porque permite despliegues de busqueda semantica en produccion sobre CPU y sin GPU, con compatibilidad con Sentence Transformers, `onnxruntime`, `transformers.js` y OpenSearch, manteniendo las ventajas de un indice invertido: baja latencia de consulta y ausencia de coste de inferencia en el momento de la busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (DistilBERT) con cabeza de masked language modelling (MLM) para expansion dispersa tipo SPLADE |
| Parametros totales | No disponible de forma explicita en la informacion; el modelo base es DistilBERT (66 M de parametros en el backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado a 512 en los ejemplos de tokenizador) |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), safetensors; repo de 0,2 GB; 169 MB el fichero ONNX cuantizado |

## Arquitectura y entrenamiento

El modelo es una exportacion a ONNX cuantizada en int8 del modelo `opensearch-project/opensearch-neural-sparse-encoding-doc-v3-distill`. El modelo base usa una arquitectura DistilBERT con tarea de masked language modelling sobre todos los tokens (full-MLM), que es la formulacion clasica SPLADE para recuperacion dispersa aprendida: la salida logit por token del vocabulario se transforma con `log1p(log1p(max(...)))` en un peso no negativo, generando un vector disperso sobre el vocabulario del tokenizador (wordpiece). El termino "distill" del nombre indica que el modelo base es una version destilada del modelo mayor de OpenSearch neural sparse doc-v3.

El proceso de cuantizacion que da lugar a esta ficha transforma los pesos a int8 y los serializa en ONNX, con el objetivo de ejecutar la inferencia en CPU mediante el proveedor `CPUExecutionProvider` de `onnxruntime`. No se especifican en la ficha los detalles de datos de entrenamiento del modelo base (numero de tokens, composicion del corpus ni uso de RLHF/DPO), por lo que deben consultarse en la model card del modelo original. La caracteristica tecnica diferencial es la "inferencia libre en consultas" (`inference-free`): la consulta no pasa por el transformer, sino que se pondera con los valores `idf` fijos del fichero `idf.json`, de modo que solo los documentos requieren inferencia, y esta se realiza una unica vez durante la construccion del indice.

## Capacidades

- Generacion de embeddings dispersos sobre el vocabulario completo del tokenizador (wordpiece), con pesos reales por termino.
- Expansion documental: anade a cada documento terminos relacionados que no aparecen literalmente en el texto (por ejemplo, el termino `weather` a partir de una frase sobre lluvia), lo que permite recuperacion semantica sobre un indice invertido clasico.
- Recuperacion dispersa (learned sparse retrieval) compatible con indices de terminos tipo OpenSearch o Lucene.
- Inferencia libre en consultas: las preguntas se ponderan con `idf.json` sin invocar el modelo.
- Ejecucion en CPU sin dependencia de PyTorch mediante `onnxruntime`, `tokenizers` y `huggingface_hub`.
- Uso desde Sentence Transformers con la API `SparseEncoder` (`encode_document`, `encode_query`, `similarity`, `decode`).
- Uso desde JavaScript con `transformers.js` (`AutoModelForMaskedLM`, `AutoTokenizer`, `dtype: "q8"`).
- No dispone de capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes; no es un modelo conversacional.
- Capacidad multilingue: no, solo ingles.
- No se mencionan etiquetas think ni modos de razonamiento en la model card.

## Casos de uso

- Busqueda documental en OpenSearch sin GPU: se indexan los documentos una sola vez generando los terminos y pesos que produce el modelo, y las consultas se resuelven con un producto escalar sobre el indice invertido ponderado con `idf.json`. Adecuado porque la inferencia no se ejecuta en tiempo de consulta y la latencia queda dominada por el motor de busqueda.
- Motores de busqueda en produccion sobre CPU: el fichero ONNX int8 pesa 169 MB y ejecuta entre 1,3 y 1,4 veces mas rapido que el ONNX completo en un solo procesador con 12 hilos, lo que facilita la reindexacion de corpus grandes sin aceleradores.
- Recuperacion semantica en aplicaciones web mediante `transformers.js`: la integracion en navegador o en Node.js con `q8` permite construir prototipos de busqueda semantica con expansion de terminos sin servidor de inferencia dedicado.
- RAG sobre corpus en ingles con infraestructura lexica existente: como el modelo expande el documento con sinonimos y terminos relacionados, un sistema RAG que ya disponga de un indice invertido puede mejorar su recuperacion sin migrar a una base vectorial.
- Busqueda en catalogos de productos en ingles: la expansion de terminos permite que una consulta con terminos coloquiales recupere fichas que emplean terminologia tecnica, manteniendo el coste de un busqueda por palabras clave.
- Reindexacion masiva y pipelines de ingesta: el modelo solo se aplica a los documentos y admite truncado a 512 tokens con lotes en `onnxruntime`, por lo que puede integrarse en un pipeline de indexacion por lotes sobre hardware modesto.
- Despliegue en infraestructura sin dependencias de Python: la variante JavaScript o la API de `onnxruntime` sin PyTorch permiten servicio de embeddings en entornos ligeros y contenedores reducidos.
- Evaluacion de calidad de recuperacion: `decode(documents[0], top_k=5)` expone los terminos y pesos principales de cada documento, lo que facilita auditar por que un documento puntua alto en una consulta determinada.

## Benchmarks y rendimiento

| Metrica declarada | Resultado |
|---|---|
| Retencion de calidad frente al modelo original | Al menos 99 % en las dos pruebas realizadas por el autor |
| Velocidad frente al ONNX completo | 1,3 a 1,4 veces mas rapido (CPU, un procesador, 12 hilos) |
| Tamano del indice frente al original | 0,96 a 0,97 veces tantos terminos por texto |
| Tamano del fichero | 169 MB frente a 268 MB del ONNX original |

No se han publicado resultados de benchmarks de recuperacion estandar (BEIR, MS MARCO, TREC) en la informacion disponible; las cifras anteriores son comparativas relativas del autor frente al modelo base.

## Requisitos de hardware

- Inferencia en CPU: es el modo objetivo del modelo. Se ejecuta con `CPUExecutionProvider` de `onnxruntime`; los ejemplos del autor usan un lote con truncado a 512 tokens y el rendimiento medido es con 12 hilos.
- VRAM estimada: no disponible; el despliegue previsto es en CPU y no requiere GPU.
- GPU recomendadas: no aplica de forma especifica; al ser un modelo ONNX int8 de 169 MB puede ejecutarse en cualquier GPU con soporte ONNX Runtime, pero no se documentan cifras.
- GPU de consumo: una DistilBERT de 66 M en int8 cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090), aunque la configuracion documentada es CPU.
- Despliegue: `onnxruntime` (Python), Sentence Transformers (`backend="onnx"`), `transformers.js` con `dtype: "q8"`, y almacenamiento del indice en OpenSearch o Lucene.
- Latencia y throughput: no se dan valores absolutos, solo la mejora relativa de 1,3 a 1,4 veces frente al ONNX sin cuantizar en CPU con 12 hilos.
- Repo y huella en disco: 0,2 GB para el repositorio completo; el fichero de pesos cuantizado ocupa 169 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `claaat/opensearch-neural-sparse-encoding-doc-v3-distill-onnx-int8` | Base DistilBERT (66 M en backbone) | 512 tokens | ONNX int8, 169 MB | Apache 2.0 | Cuantizado en int8, inferencia libre en consulta |
| `opensearch-project/opensearch-neural-sparse-encoding-doc-v3-distill` | Base DistilBERT (66 M en backbone) | 512 tokens | ONNX safetensors, 268 MB | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| `opensearch-project/opensearch-neural-sparse-encoding-doc-v3` | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | Variante no destilada del mismo proyecto |
| Otros modelos SPLADE en el ecosistema (p. ej. Splade) | No disponible en la informacion | 512 tokens | safetensors, ONNX | No disponible | Alternativas generales de recuperacion dispersa; no verificadas en esta busqueda |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada, por lo que la unica comparacion cuantificada es la del autor con su modelo base (99 % de calidad retenida, 1,3-1,4 veces mas rapido).

## Limitaciones y advertencias

- Solo ingles: el modelo no esta entrenado ni validado para otros idiomas, y la expansion de terminos con el vocabulario wordpiece produce resultados degradados fuera del ingles.
- Ventana de contexto de 512 tokens: los documentos mas largos se truncan en la tokenizacion de los ejemplos; las secciones finales de textos extensos no contribuyen al embedding.
- Riesgo de expansion excesiva: como ocurre en SPLADE, el modelo puede añadir terminos espurios, lo que infla la longitud de la representacion dispersa y puede generar falsos positivos en consultas ambiguas; no hay un parametro de umbral documentado en la ficha.
- Dependencia de la exactitud de `idf.json`: las consultas se ponderan con pesos fijos, por lo que la calidad de la recuperacion depende de que ese fichero se distribuya y utilice correctamente.
- Compatibilidad de versiones: el ejemplo con Sentence Transformers exige la version 5 (`>=5.7,<6`) y `transformers<4.58`; con Sentence Transformers 6 el ejemplo basado en ONNX puro no instala junto a la parte ONNX (situacion de diciembre de 2026).
- Cuantizacion int8: aunque el autor declara retener al menos el 99 % de calidad en dos pruebas, no se detalla la metodologia ni el conjunto de evaluacion, por lo que conviene validar la perdida de calidad en el corpus propio.
- El modelo no es generativo: no puede responder preguntas ni sintetizar texto; su unica salida es una representacion dispersa de terminos con pesos.
- No se documentan sesgos del modelo ni su comportamiento en dominios especializados (medico, legal, financiero); el corpus de entrenamiento del modelo base no se describe en la informacion disponible.
- No se especifica en el repositorio un registro de versiones ni fecha de la cuantizacion mas alla de la fecha del propio repo.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/opensearch-neural-sparse-encoding-doc-v3-distill-onnx-int8
- Modelo base: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-doc-v3-distill
- `transformers.js`: https://www.npmjs.com/package/@huggingface/transformers
