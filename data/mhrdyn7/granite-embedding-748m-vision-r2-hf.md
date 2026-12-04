# MHRDYN7/granite-embedding-748m-vision-r2-hf

## Resumen

Granite-Embedding-748M-Vision-R2 es un modelo de embeddings multimodal desarrollado por el Granite Embedding Team de IBM, disenado para la recuperacion de paginas de documentos directamente a partir de sus imagenes. Dado un texto de consulta, localiza las paginas relevantes de informes, presentaciones, formularios escaneados, estados financieros o manuales sin necesidad de construir un pipeline de OCR, analisis de maquetacion o troceado. El modelo se publica bajo licencia Apache 2.0 y esta pensado tanto para uso comercial como de investigacion.

El modelo cuenta con 748 millones de parametros totales, de los cuales el tronco de texto ModernBERT de 22 capas aporta 110 millones, e incorpora una torre de vision NaFlex que procesa cada pagina a una relacion de aspecto cercana a la nativa. En una sola pasada hacia delante genera dos tipos de embedding: un vector unico de 768 dimensiones para busqueda aproximada de primera etapa y multi-vectores de 128 dimensiones por token para puntuacion por interaccion tardia (MaxSim). Esta dualidad permite construir un indice compacto (unos 147 KiB por pagina) y combinar recuperacion rapida con reranking preciso.

Su relevancia actual reside en que elimina la dependencia de pipelines OCR para recuperacion documental visual, mantiene capacidad como recuperador de texto y hereda el soporte multilingue de su modelo base, granite-embedding-311m-multilingual-r2, con consultas posibles en mas de 200 idiomas (52 con soporte reforzado). Los datos de entrenamiento pasaron por el proceso de revision de gobernanza de datos de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: tronco de texto ModernBERT (22 capas, 110M) + torre de vision NaFlex; cabeceras de embedding simple y multi-vector |
| Parametros totales | 748.282.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (multi-vectores almacenables en int8 sin coste medible) |
| Idiomas soportados | 200+ en el codificador de texto (52 con soporte reforzado); datos visuales de entrenamiento en 22 idiomas: ar, bn, de, en, es, fr, gu, hi, it, ja, kn, ko, ml, mr, or, pa, pt, ru, sa, ta, te, th, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un tronco de texto ModernBERT de 22 capas y 110 millones de parametros, heredado de granite-embedding-311m-multilingual-r2, con una torre de vision NaFlex que procesa cada pagina a una relacion de aspecto proxima a la nativa. Una sola pasada hacia delante produce dos salidas: un vector unico de 768 dimensiones (truncable via Matryoshka a 512, 384, 256 o 128) y multi-vectores de 128 dimensiones por token puntuados con interaccion tardia tipo ColBERT (MaxSim). El vector unico puede preseleccionar paginas que luego el cabezal multi-vector reordena.

Los datos de entrenamiento incluyen paginas PDF con consultas en 22 idiomas, consultas sinteticas en aleman, ingles, espanol, frances, italiano y portugues, pasajes MIRACL renderizados en 16 idiomas y leyendas de imagenes en 10 idiomas. La alineacion de modalidades empleo paginas PDF en los mismos 22 idiomas. Todo el material paso el proceso de revision de gobernanza de datos de IBM. El informe tecnico (arXiv 2611.35217) documenta arquitectura, entrenamiento y comparativas frente a otros recuperadores visuales en precision, velocidad de codificacion y tamano de indice. El indice multi-vector puede reducirse en tiempo de indexacion sin reentrenar: el vector simple a 384 dimensiones pierde solo 0,004 nDCG en recuperacion visual y 0,001 en texto con la mitad de almacenamiento, y el agrupamiento de tokens a 128 por pagina conserva el 98,8% de la calidad con un indice un 78% menor, reducible a la mitad con int8.

## Capacidades

- Recuperacion de documentos visuales: localiza paginas relevantes directamente desde imagenes, sin OCR ni analisis de maquetacion.
- Doble representacion en una sola pasada: vector unico de 768 dimensiones y multi-vectores de 128 dimensiones por token.
- Puntuacion por interaccion tardia (MaxSim, estilo ColBERT) para reranking de alta precision.
- Busqueda hibrida: el vector simple preselecciona y el multi-vector reordena.
- Recuperacion de texto: pasajes de texto y paginas de imagen pueden compartir un mismo indice.
- Consultas multilingues: hereda el soporte de 200+ idiomas del codificador de texto, con 52 reforzados.
- Truncado Matryoshka del vector simple a 512, 384, 256 o 128 dimensiones sin reentrenar.
- Agrupamiento de tokens en los multi-vectores para ajustar el tamano del indice.
- Capacidad de localizacion de terminos de consulta sobre la pagina (alineacion palabra-region).
- No se documentan capacidades de generacion de texto, razonamiento, codigo ni tool calling; es un modelo de embeddings.

## Casos de uso

- Recuperacion en repositorios de PDF corporativos: indexar informes, manuales y estados financieros como imagenes de pagina y localizar las relevantes con una consulta textual, evitando el pipeline de OCR y troceado que introduciria errores de extraccion en tablas y graficos.
- Busqueda en presentaciones y documentos escaneados: el modelo procesa diapositivas y formularios escaneados a su relacion de aspecto nativa, lo que resulta adecuado cuando la informacion clave esta en diagramas o maquetaciones complejas.
- RAG sobre documentos visuales: usar el vector unico para una primera etapa de recuperacion aproximada y el multi-vector para reranking, alimentando un sistema de generacion aumentada con las paginas mas relevantes sin depender de la extraccion de texto.
- Atencion al cliente sobre documentacion tecnica: consultas en varios idiomas (por ejemplo espanol, aleman o japones) contra un corpus de manuales, aprovechando el soporte multilingue del codificador de texto.
- Busqueda hibrida texto-imagen en un unico indice: indexar conjuntamente pasajes de texto y paginas de imagen para que una misma consulta recupere ambos tipos de contenido, util en bases de conocimiento mixtas.
- Localizacion de evidencia en documentos regulatorios o financieros: la alineacion palabra-region permite identificar donde aparece un termino en la pagina, util para auditoria y verificacion de citas.
- Despliegue con restricciones de almacenamiento: truncar el vector simple a 384 dimensiones y agrupar los multi-vectores a 128 por pagina para reducir el indice un 78% con perdida minima de calidad, adecuado para entornos con almacenamiento limitado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| nDCG medio en 8 benchmarks de recuperacion visual de documentos | 0,721 |
| Velocidad de codificacion (1 x NVIDIA H200) | 35,3 imagenes de pagina por segundo |
| Perdida de nDCG al truncar el vector simple a 384 dimensiones (visual) | 0,004 |
| Perdida de nDCG al truncar el vector simple a 384 dimensiones (texto) | 0,001 |
| Calidad retenida con 128 multi-vectores por pagina | 98,8% |
| Tamano de indice multi-vector por pagina | ~147 KiB (128 dimensiones por token, ~600 vectores por pagina) |

No se han publicado en la informacion disponible resultados desglosados por benchmark individual (ViDoRe u otros) ni comparativas numericas frente a modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 748M parametros en precision completa se situa en torno a 3 GB de pesos, mas memoria para activaciones de la torre de vision al procesar imagenes de pagina.
- GPU de referencia: NVIDIA H200, con 35,3 imagenes de pagina por segundo en una sola unidad.
- GPU recomendadas: H200 para maxima velocidad; A100 o H100 como alternativas de centro de datos; no se documenta el rendimiento en GPU de consumo.
- GPU de consumo: no se confirma compatibilidad ni rendimiento en tarjetas consumer; el tamano de pesos sugiere que podria caber en GPUs con 8-12 GB, pero no hay datos publicados.
- Opciones de despliegue: libreria sentence-transformers; el ecosistema IBM Granite Embedding incluye notebook de ejemplo. No se documentan integraciones explicitas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 35,3 imagenes de pagina por segundo en un H200; no se publican cifras de latencia por consulta ni de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-Embedding-748M-Vision-R2 | 748M | no disponible | Multimodal (texto + imagen), doble cabecera | Apache 2.0 | Hugging Face |
| granite-embedding-311m-multilingual-r2 | 311M | no disponible | Texto | Apache 2.0 | Hugging Face |
| granite-embedding-97m-multilingual-r2 | 97M | no disponible | Texto | Apache 2.0 | Hugging Face |

Los dos modelos de texto de la familia Granite son las alternativas directas para colecciones que solo contienen texto: segun la model card, granite-embedding-311m-multilingual-r2 es aproximadamente igual de preciso en recuperacion de texto con menos de la mitad del tamano. No se dispone en la informacion proporcionada de comparativas numericas frente a otros recuperadores visuales de documentos (por ejemplo, modelos ViDoRe de otros fabricantes).

## Limitaciones y advertencias

- No se documentan sesgos conocidos; los datos de entrenamiento pasaron la revision de gobernanza de IBM, pero no se publican analisis de sesgo especificos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion puede devolver paginas irrelevantes; el rendimiento depende de la calidad de la indexacion y del truncado elegido.
- La cobertura de los datos visuales de entrenamiento se limita a 22 idiomas, aunque las consultas puedan formularse en mas idiomas gracias al codificador de texto.
- Para colecciones exclusivamente de texto, el modelo es menos eficiente en tamano que granite-embedding-311m-multilingual-r2, que logra precision similar con menos de la mitad de parametros.
- El truncado Matryoshka y el agrupamiento de tokens reducen el indice pero introducen perdidas de calidad medibles (0,004 nDCG en visual a 384 dimensiones).
- No se publican datos de longitud de contexto, cuantizacion ni rendimiento en GPU de consumo, lo que limita la planificacion de despliegues en hardware modesto.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica adopcion temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHRDYN7/granite-embedding-748m-vision-r2-hf
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Modelo de texto alternativo: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Repositorio GitHub: https://github.com/ibm-granite/granite-embedding-models
- Notebook de ejemplos: https://github.com/ibm-granite/granite-embedding-models/blob/main/code/granite_embedding_748m_vision_r2_examples.ipynb
- Pagina del proyecto IBM Granite: https://www.ibm.com/granite
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.35217
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
