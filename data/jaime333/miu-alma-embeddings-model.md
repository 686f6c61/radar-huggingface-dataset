# Jaime333/miu-alma-embeddings-model

## Resumen

`miu-alma-embeddings-model` es un modelo de embeddings de frases (*sentence transformer*) afinado por el usuario Jaime333 a partir de `intfloat/multilingual-e5-small`. Su función es proyectar textos en un espacio vectorial denso de 384 dimensiones para tareas de similitud semántica, búsqueda semántica, minería de paráfrasis, clasificación y agrupamiento (*clustering*). El modelo se publica con la librería `sentence-transformers` y sigue la arquitectura estándar de tres módulos: un `BertModel` como codificador, una capa de *pooling* por media y una capa de normalización L2.

El ajuste se ha realizado con un conjunto de datos muy pequeño (1.257 muestras) y una función de pérdida `TripletLoss`, sobre tripletas de frases (`sentence_0`, `sentence_1`, `sentence_2`). El contenido de los ejemplos del *widget* y de las tripletas sugiere un dominio muy especializado: fragmentos de documentación técnica en castellano con etiquetas de nivel de evidencia ("Nivel: SE", "Nivel: CONJETURO"), fuentes y verificadores, junto con expresiones físicas y referencias a un proyecto denominado MIU. No hay información pública sobre el conjunto de entrenamiento más allá del tamaño y las columnas.

El modelo es relevante únicamente como pieza de un sistema de recuperación o deduplicación semántica dentro de ese dominio concreto. Al estar afinado sobre una base multilingüe pequeña (`multilingual-e5-small`) y con tan pocos ejemplos, su utilidad fuera del corpus de entrenamiento es dudosa y no se han publicado evaluaciones que la respalden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SentenceTransformer con `BertModel` (encoder tipo BERT), pooling por media y normalización L2 |
| Parametros totales | 117.653.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máxima secuencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | No disponibles en la model card; hereda el multilingüismo de `intfloat/multilingual-e5-small` |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repositorio: 0,5 GB) |
| Dimension de salida | 384 dimensiones |
| Funcion de similitud | Similitud del coseno |
| Modalidad | Texto |

## Arquitectura y entrenamiento

La arquitectura es la de un *sentence transformer* clásico construido sobre `intfloat/multilingual-e5-small` (revisión `614241f622f53c4eeff9890bdc4f31cfecc418b3`). El pipeline consta de tres módulos encadenados: (0) un `BertModel` configurado en tarea de *feature-extraction* que devuelve `last_hidden_state`; (1) una capa `Pooling` con dimensión de embedding 384, modo `mean` e `include_prompt: True`; y (2) una capa `Normalize` que normaliza el vector de salida. La longitud máxima de secuencia es de 512 tokens.

El entrenamiento se ha realizado mediante ajuste fino supervisado con `TripletLoss` sobre un conjunto de 1.257 muestras con tres columnas de texto (`sentence_0`, `sentence_1`, `sentence_2`), lo que corresponde a tripletas ancla-positivo-negativo. No se documenta el número de épocas, la tasa de aprendizaje, el hardware de entrenamiento ni el proceso de construcción de las tripletas. Los ejemplos visibles en el *widget* y en la sección de uso muestran frases del dominio MIU con anotaciones de nivel de evidencia, fuentes y verificadores, lo que indica que el ajuste se ha orientado a distinguir la similitud semántica entre registros de ese corpus. No se menciona el uso de RLHF, DPO ni ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings densos de 384 dimensiones para frases y fragmentos de texto de hasta 512 tokens.
- Similitud semántica entre pares de textos mediante similitud del coseno.
- Búsqueda semántica sobre corpus documentales.
- Minería de paráfrasis y detección de duplicados semánticos.
- Clasificación de textos mediante características vectoriales (por ejemplo, con un clasificador lineal aguas abajo).
- Agrupamiento (*clustering*) de documentos por proximidad en el espacio de embeddings.
- Extracción de características (*feature-extraction*) a nivel de secuencia.
- Compatibilidad declarada con `text-embeddings-inference` y con *endpoints* compatibles del Hub.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, *tool calling* ni agentes. No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Recuperación semántica dentro del corpus MIU: indexar los registros con anotaciones de nivel ("SE", "CONJETURO"), fuente y verificador, y recuperar entradas relacionadas con una consulta. Es adecuado porque el ajuste con tripletas sobre ese vocabulario específico alinea las representaciones de registros del mismo tipo.
- Deduplicación de registros documentales: detectar entradas repetidas o casi idénticas (por ejemplo, el mismo "Sustrato" con distinta fuente) comparando embeddings con un umbral de coseno. El modelo está entrenado para acercar variantes del mismo concepto.
- Búsqueda de expresiones físicas y referencias técnicas: localizar fragmentos que contengan magnitudes como `Σm_ν = 60.8 ± 0.5 meV` o `γ−1 = -3.1e-5` y recuperar sus entradas asociadas. La ventana de 512 tokens cubre registros cortos de este tipo.
- Clasificación automática de niveles de evidencia: usar los embeddings como entrada de un clasificador que etiquete registros nuevos como "SE", "CONJETURO" u otros niveles, aprovechando que el ajuste ha separado esas categorías.
- Agrupamiento de documentación por temas: aplicar *clustering* sobre los embeddings para organizar el corpus (`docs/README.md`, `Grimorio.zip`, `PILARES_VALIDADOS.md`, etc.) en grupos temáticos sin etiquetas previas.
- Verificación de coherencia entre fuentes: comparar la representación de una afirmación con la de su fuente declarada y marcar discrepancias semánticas como candidatas a revisión manual.
- Integración en un pipeline de búsqueda con `text-embeddings-inference`: desplegar el modelo como servidor de embeddings y conectar un índice vectorial para consultas en tiempo real sobre el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,47 GB solo para pesos (117,65 M de parámetros), más overhead de activaciones y del runtime; en la práctica, alrededor de 1 GB.
- En fp16/bf16: aproximadamente 0,24 GB de pesos, con un total estimado inferior a 1 GB incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en todas las gamas actuales; también es viable en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `sentence-transformers` (Python), `text-embeddings-inference` (compatibilidad declarada en los tags), *endpoints* compatibles del Hub, y exportación a ONNX u otros formatos mediante las utilidades de `sentence-transformers`. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles. Al tratarse de un BERT pequeño con secuencias de hasta 512 tokens, se espera un throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Jaime333/miu-alma-embeddings-model` | 117,65 M | 512 tokens | 384 | No disponible | Hugging Face (0 descargas, 0 likes) |
| `intfloat/multilingual-e5-small` (modelo base) | 117,65 M | 512 tokens | 384 | MIT (según la model card del base) | Hugging Face, ampliamente usado |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | ~118 M | 128 tokens | 384 | Apache 2.0 | Hugging Face, muy usado |
| `BAAI/bge-small-en-v1.5` | ~33 M | 512 tokens | 384 | MIT | Hugging Face, solo inglés |

El modelo aquí descrito comparte arquitectura, tamaño y dimensión de salida con su base `multilingual-e5-small`, pero se diferencia por un ajuste fino sobre 1.257 tripletas de un dominio muy específico. Frente a alternativas multilingües consolidadas como `paraphrase-multilingual-MiniLM-L12-v2`, ofrece el doble de contexto (512 frente a 128 tokens) pero carece de evaluaciones públicas y de licencia declarada. Frente a `bge-small-en-v1.5`, el modelo base es multilingüe, aunque la model card no confirma qué idiomas conserva tras el ajuste.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (1.257 muestras): alto riesgo de sobreajuste al dominio MIU y de degradación fuera de él.
- No se ha publicado ninguna evaluación (benchmarks, MTEB u otras) que permita verificar la calidad de los embeddings.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base `intfloat/multilingual-e5-small` antes de usarlo en producción.
- No se especifican los idiomas soportados tras el ajuste; aunque el base es multilingüe, el ajuste con textos en castellano puede haber sesgado el espacio vectorial hacia ese idioma.
- El modelo no genera texto: no debe emplearse para tareas de generación, razonamiento o respuesta a preguntas sin un componente adicional.
- Ventana máxima de 512 tokens: los documentos más largos deben trocearse, con el riesgo de perder contexto en los fragmentos.
- Los ejemplos del *widget* y de la model card contienen anotaciones internas del proyecto ("Nivel: SE", "Nivel: CONJETURO", verificadores como `sha256sum` o `audit.py`); su presencia en la documentación pública no implica que el modelo sea fiable para juzgar la veracidad de esas etiquetas.
- Riesgo de falsos positivos en similitud semántica si se aplica a corpus ajenos al de entrenamiento.
- El repositorio registra 0 descargas y 0 likes, y las fechas de creación y actualización son del 14 de diciembre de 2026, lo que indica que es un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaime333/miu-alma-embeddings-model
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Modelos con la librería sentence-transformers: https://huggingface.co/models?library=sentence-transformers
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de triplet loss / face recognition (arXiv:1703.07737): https://arxiv.org/abs/1703.07737
- Referencia arXiv citada en los tags (arXiv:2611.02650): https://arxiv.org/abs/2611.02650
