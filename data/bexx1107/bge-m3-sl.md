# Bexx1107/bge-m3-sl

## Resumen

`bge-m3-sl` es un modelo de embeddings densos en esloveno creado por el usuario Bexx1107, obtenido mediante ajuste fino (fine-tuning) del modelo multilingue `BAAI/bge-m3`. Su proposito es la generacion de representaciones vectoriales de alta calidad para busqueda semantica, recuperacion de informacion (retrieval) y sistemas RAG sobre texto en esloveno. Se distribuye en Hugging Face bajo libreria `sentence-transformers` y licencia MIT.

El modelo sigue una receta de entrenamiento en dos fases: primero se ajusta con 40.000 pares no triviales de tipo (consulta, documento) en esloveno extraidos de `rokn/slovlo-dataset-v1`, y despues se refina con tripletas de negativos duros (premisa, implicacion, contradiccion y premisa, implicacion, neutral) procedentes de `cjvt/si_nli`. Esta segunda fase busca evitar el colapso entre similitud y negacion que aparece en modelos entrenados solo para retrieval.

Con 567.754.752 parametros de pesos y la arquitectura XLM-RoBERTa heredada de `bge-m3`, el modelo hereda una ventana de contexto de 8.192 tokens. Es relevante porque cubre un hueco especifico: embeddings dedicados en esloveno con evaluacion publicada frente a `bge-m3` sin ajustar, `snowflake-arctic-l-v2.0` y `slovlo-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base `BAAI/bge-m3`) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | esloveno (`sl`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa derivado de `BAAI/bge-m3`, utilizado como encoder de frases y documentos para generar embeddings densos normalizados. Se emplea en tareas de similitud de frases y recuperacion semantica, no como modelo generativo. La salida es un vector por texto, consumido por librerias `sentence-transformers` o por servidores text-embeddings-inference.

El entrenamiento consta de dos etapas contrastivas. La etapa 1 usa 40.000 pares (consulta, documento) en esloveno de `rokn/slovlo-dataset-v1`, compuesto por fuentes de Wikipedia, `rtvslo.si` y `r/Slovenia`, con separacion estricta respecto al conjunto de evaluacion para evitar fuga de datos. La etapa 2 incorpora tripletas de negativos duros generadas a partir de `cjvt/si_nli` (implicacion frente a contradiccion y frente a neutral). No se documenta el uso de RLHF o DPO, ni el numero total de tokens procesados durante el ajuste, ni detalles sobre hiperparametros como tasa de aprendizaje o tamano de lote.

## Capacidades

- Generacion de embeddings densos y normalizados para similitud semantica en esloveno.
- Recuperacion de informacion (retrieval) de documentos, con soporte de patron consulta-documento.
- Extraccion de caracteristicas textuales para clasificacion y agrupamiento basados en similitud.
- Capacidad multilingue: no disponible; el autor limita el idioma declarado a esloveno.
- Razonamiento, generacion de codigo, matematicas, vision o audio: no disponible, es un encoder, no un modelo generativo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: contexto de 8.192 tokens heredado de `bge-m3`; compatible con `text-embeddings-inference` y `endpoints_compatible` segun metadatos del Hub.

## Casos de uso

- Busqueda semantica interna en esloveno: indexar documentos de la empresa y recuperar los mas relevantes por consulta en lenguaje natural, aprovechando la similitud densa entrenada sobre pares consulta-documento en ese idioma.
- Sistema RAG sobre corpus eslovenos: generar embeddings de fragmentos y de preguntas del usuario, con ventana de 8.192 tokens para trocear documentos largos sin perder contexto.
- Atendimiento de ayuda por busqueda de respuestas: localizar entradas de FAQ o articulos de soporte redactados en esloveno y mostrarlos al cliente ordenados por similitud.
- Clasificacion de contenido esloveno por similitud: crear prototipos de categoria y asignar etiquetas por proximidad de embedding, con zero-shot efectivo.
- Deduplicacion y agrupamiento de noticias o documentos en esloveno: detectar contenidos casi identicos mediante la similitud de sus embeddings.
- Recomendacion de articulos o contenidos editoriales: calcular similitud entre documentos y ordenar candidatos relevantes en un portal en esloveno.
- Evaluacion de similitud entre frases y deteccion de contradicciones: usar los embeddings para filtrar pares con polaridad opuesta, tarea para la que se diseno la etapa 2 con negativos duros de `SI-NLI`.

## Benchmarks y rendimiento

Evaluacion presentada en la model card sobre benchmark retenido en esloveno:

| Modelo | Composite | NDCG@10 (All) | NDCG@10 (Hard) | Recall@10 | SI-NLI Cls Acc | SI-NLI Triplet Acc |
|---|---:|---:|---:|---:|---:|---:|
| `bge-m3-sl (Stage 2: Final)` | 0,6793 | 0,6805 | 0,6589 | 0,8395 | 0,4881 | 0,8895 |
| `bge-m3-sl (Stage 1: Ret)` | 0,6733 | 0,6772 | 0,6555 | 0,8365 | 0,4826 | 0,8779 |
| `bge-m3 (untuned)` | 0,6710 | 0,6542 | 0,6306 | 0,8070 | 0,5155 | 0,8837 |
| `snowflake-arctic-l-v2.0` | 0,6435 | 0,6906 | 0,6684 | 0,8425 | 0,4534 | 0,7616 |
| `slovlo-v1 (2024)` | 0,6399 | 0,7145 | 0,6945 | 0,8735 | 0,4644 | 0,6860 |

Lectura directa de los datos: `bge-m3-sl` obtiene el mejor Composite (0,6793) y la mejor puntuacion en SI-NLI Triplet Acc (0,8895), pero pierde frente a `slovlo-v1` y `snowflake-arctic-l-v2.0` en NDCG@10 (All y Hard) y Recall@10, y frente a `bge-m3` sin ajustar en SI-NLI Cls Acc (0,4881 frente a 0,5155). El conjunto de evaluacion no se especifica mas alla de indicarse que es retenido y en esloveno.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 2,3 GB de VRAM para pesos (567,75 millones de parametros por 4 bytes), mas el material de activacion segun batch y longitud de secuencia.
- Inferencia en FP16/BF16: aproximadamente 1,1 GB de pesos; tamanos de repo descargados de 1,2 GB.
- Consumer GPU: cabe en GPUs de 4-8 GB de VRAM como RTX 3050, RTX 3060, RTX 4060 o RTX 1660 con FP16; con secuencias de 8.192 tokens el pico de memoria aumenta y conviene reducir el batch.
- GPU recomendadas para produccion: A100, H100, L40S o L4, con mayor throughput de embeddings por segundo; tambien RTX 4090 para cargas medianas.
- Opciones de despliegue: `sentence-transformers` en Python, `text-embeddings-inference` (TTEI), Hugging Face Inference Endpoints (`endpoints_compatible` en los metadatos). El repo no publica variantes GGUF ni ONNX, por lo que `llama.cpp` y `Ollama` no estan soportados de forma documentada.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite | NDCG@10 (All) | Recall@10 | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| `bge-m3-sl` | 567,75 M | 8.192 tokens | 0,6793 | 0,6805 | 0,8395 | MIT | Hugging Face |
| `bge-m3 (untuned)` | 567,75 M | 8.192 tokens | 0,6710 | 0,6542 | 0,8070 | MIT | Hugging Face |
| `snowflake-arctic-l-v2.0` | no disponible | no disponible | 0,6435 | 0,6906 | 0,8425 | no disponible | Hugging Face |
| `slovlo-v1 (2024)` | no disponible | no disponible | 0,6399 | 0,7145 | 0,8735 | no disponible | Hugging Face |

La ventaja de `bge-m3-sl` aparece en el Composite global y en SI-NLI Triplet Acc; `slovlo-v1` gana en NDCG@10 (All y Hard) y Recall@10, mientras que `snowflake-arctic-l-v2.0` queda en un punto intermedio con mejor NDCG@10 (Hard) que `bge-m3-sl`. La licencia y el contexto de los dos modelos comparados no aparecen en la informacion disponible.

## Limitaciones y advertencias

- El autor declara unicamente el idioma esloveno; el comportamiento fuera de esloveno no esta evaluado.
- La evaluacion de SI-NLI Cls Acc cae respecto a `bge-m3` sin ajustar (0,4881 frente a 0,5155), por lo que la mejora es parcial en clasificacion de implicacion.
- NDCG@10 y Recall@10 son inferiores a los de `slovlo-v1`; si la metrica prioritaria es el ranking top-10, el ajuste no aporta ventaja.
- No se documenta la composicion completa del conjunto de evaluacion retenido ni los hiperparametros de entrenamiento, lo que dificulta la reproducibilidad.
- No se publican resultados fuera del esloveno ni en tareas generativas; no es un modelo para generar texto, responder preguntas ni llamar herramientas.
- No se documentan sesgos conocidos; al depender de fuentes como Wikipedia, `rtvslo.si` y `r/Slovenia`, existe riesgo de heredar el sesgo del corpus.
- Riesgo de alucinacion: no aplica a generacion de texto, pero si una devolucion de similitud alta sobre un documento incorrecto; conviene calibrar umbrales de similitud para descartar falsos positivos.
- Uso comercial: la licencia MIT lo permite, con las obligaciones de atribucion y distribucion de la licencia incluidas; verificar la licencia del modelo base `BAAI/bge-m3` tambien MIT.
- Adopcion nula en el momento de la consulta: 0 descargas y 0 likes, sin soporte comunitario documentado; valorar en produccion con pruebas propias.
- No hay cuantizaciones publicadas (GGUF, ONNX, INT8), lo que limita el despliegue en entornos de CPU o con herramientas como `llama.cpp` y `Ollama`.

## Enlaces

- Hugging Face: https://huggingface.co/Bexx1107/bge-m3-sl
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Dataset etapa 1: `rokn/slovlo-dataset-v1`
- Dataset etapa 2: `cjvt/si_nli`
- Paper, blog, repositorio y demo: no disponible
