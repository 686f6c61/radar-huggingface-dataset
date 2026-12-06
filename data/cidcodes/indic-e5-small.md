# cidcodes/indic-e5-small

## Resumen

indic-e5-small es un modelo de embeddings de frases (sentence-transformers) de 46,8 millones de parámetros desarrollado por cidcodes, orientado a la recuperación y comparación semántica de texto en 13 lenguas índicas y en inglés. Su rasgo diferencial es que maneja tanto texto en escritura nativa (devanagari, bengalí, tamil, etc.) como texto romanizado, mal escrito de forma casual o con mezcla de código (hinglish, tanglish), proyectando ambas variantes al mismo espacio vectorial. Es, por tanto, una adaptación de `intfloat/multilingual-e5-small` con el vocabulario recortado de 250K a 64K tokens y de 118M a 47M parámetros, destilada dos veces.

La primera destilación (v1) alinea texto romanizado, casual y code-mixed con la representación que el profesor (el e5-small original congelado) asigna al texto nativo, siguiendo el esquema de Reimers y Gurevych (2020). La segunda (v2) destila desde `bge-m3` (568M parámetros, 12 veces mayor). El resultado es un modelo pequeño que, según la model card, supera en MTEB(Indic) a `multilingual-e5-large` y a `bge-m3` pese a ser un orden de magnitud menor, con un rendimiento especialmente fuerte en recuperación romanizado→nativo.

Es relevante para aplicaciones de búsqueda y similitud semántica en contextos indios reales, donde los usuarios escriben en alfabeto latino con ortografía variable. Su licencia MIT y su tamaño (53 MB en ONNX int8) facilitan el despliegue en navegador o en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), base `intfloat/multilingual-e5-small` |
| Parametros totales | 46.805.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base e5-small; no se especifica en la model card) |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`, 53 MB, con tres proyecciones FFN en fp32 por valores atipicos de activacion); safetensors en fp32 |
| Idiomas soportados | hi, bn, ta, te, ml, mr, gu, kn, pa, or, as, ur, ne, en (13 lenguas indicas + ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (incluye variante cuantizada int8) |
| Dimension del embedding | 384 |
| Prefijos requeridos | `query: ` para consultas y tareas simetricas; `passage: ` para documentos |
| Libreria | sentence-transformers (encode_query / encode_document en v5+) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 47M parámetros y embeddings de 384 dimensiones, derivado de `multilingual-e5-small`. El proceso de construccion consta de tres fases descritas en la model card. Primero, se recorta el vocabulario: a partir de frecuencias de tokens de Wikipedia y Sangraha en 13 lenguas mas texto romanizado, se conservan los 64K fragmentos mas utiles y todos los caracteres individuales de las escrituras objetivo, recogiendo las filas de embedding correspondientes (MTEB(Indic) 0.6471 frente a 0.6484 del modelo completo).

Segundo, se aplica destilacion de romanizacion (Reimers y Gurevych, 2020): sobre 256K parrafos alineados nativo/romanizado del split sintetico de Sangraha, se entrena al estudiante para que las representaciones de texto nativo, romanizado, romanizado casual y romanizado con mezcla de codigo coincidan con la representacion del profesor (e5-small congelado) del texto nativo; el texto en ingles se alinea con el ingles del profesor. La mezcla de codigo se genera sustituyendo palabras por terminos ingleses mediante un lexico inducido de los propios embeddings del profesor.

Tercero (v2), se destila desde `bge-m3` (568M, embeddings de 1024 dimensiones) mediante dos perdidas que no requieren compartir espacio: una cabeza lineal 384→1024 inicializada por minimos cuadrados (descartada tras el entrenamiento) que proyecta al estudiante sobre el embedding del profesor, y una correlacion de Pearson por fila entre las similitudes coseno del estudiante y del profesor dentro de cada lote. Se anaden vistas romanizadas, casuales y code-mixed, parrafos en ingles (objetivo: mezcla equitativa de similitudes de bge-m3 y e5-small) y 870K pares ingles↔indico (PMIndia y los conjuntos Wiki y Daily de BPCC). El entrenamiento de v2 fue de dos epocas en una GPU L4, unas 4 horas. Los checkpoints se eligieron solo con datos retenidos de la distribucion de entrenamiento.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion (pipeline sentence-similarity).
- Manejo de texto en escritura nativa de 13 lenguas indicas y en alfabeto latino romanizado.
- Alineacion de texto romanizado, mal escrito de forma casual o con mezcla de codigo (hinglish, tanglish) con su equivalente nativo en el mismo espacio vectorial.
- Recuperacion cross-lingue y romanizado↔nativo (R@1 de 0.931 en Dakshina roman→native y 0.926 en native→roman).
- Capacidad de busqueda semantica y deteccion de duplicados sobre documentos multilingues.
- Soporte de inferencia en navegador o Node mediante transformers.js con ONNX int8.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto, codigo o matematicas.

## Casos de uso

- Busqueda semantica en asistentes para usuarios indios: el modelo indexa documentos en escritura nativa y resuelve consultas tecleadas en alfabeto latino ("mujhe kal office jana hai") contra pasajes en devanagari, gracias a la destilacion romanizado→nativo.
- Atencion al cliente multilingue: permite recuperar respuestas de una base de conocimiento cuando el cliente escribe en hinglish o tanglish, alineando la consulta con articulos en escritura nativa o en ingles.
- Deduplicacion y agrupacion de contenido generado por usuarios: detecta parrafos equivalentes escritos en distintas variantes (nativo, romanizado, mezcla de codigo) en foros o redes sociales.
- Recuperacion aumentada (RAG) en aplicaciones de bajo recursos: con 53 MB en ONNX int8 puede ejecutarse en el navegador o en dispositivos modestos, generando embeddings de consulta localmente antes de llamar a un LLM.
- Moderacion y clasificacion de contenido: los embeddings sirven como entrada a clasificadores ligeros para detectar texto similar a patrones conocidos en cualquiera de las 13 lenguas soportadas.
- Sistemas de recomendacion y busqueda en comercio electronico: emparejar descripciones de productos en escritura nativa con consultas de usuarios en romanizado o mezcla de codigo.
- Traduccion asistida y alineacion de corpus: los 870K pares ingles↔indico usados en entrenamiento y la capacidad de recuperacion cross-lingue permiten construir memorias de traduccion y alinear oraciones paralelas.

## Benchmarks y rendimiento

Datos de la model card (MTEB(Indic) v1, media sobre 20 tareas; retrieval, media de dos tareas de recuperacion; Dakshina, recuperacion R@1 sobre 2.000 oraciones por lengua en 10 lenguas; TanglishSTS, Spearman sobre 325 pares tamil-ingles):

| Modelo | Parametros | MTEB(Indic) | Retrieval | Dakshina roman→native R@1 | Native→roman R@1 | TanglishSTS |
|---|---|---|---|---|---|---|
| indic-e5-small v2 | 47M | 0.673 | 0.835 | 0.931 | 0.926 | 0.760 |
| indic-e5-small v1 | 47M | 0.651 | 0.780 | 0.827 | 0.905 | 0.699 |
| multilingual-e5-small | 118M | 0.648 | 0.768 | 0.396 | 0.498 | 0.729 |
| multilingual-e5-large | 560M | 0.680 | 0.826 | 0.435 | 0.556 | 0.721 |
| bge-m3 | 568M | 0.686 | 0.824 | 0.534 | 0.586 | 0.758 |
| Qwen3-Embedding-0.6B | 596M | 0.653 | 0.787 | – | – | – |
| LaBSE | 471M | 0.617 | 0.643 | 0.478 | 0.436 | 0.750 |
| L3Cube indic-sentence-similarity-sbert | 238M | 0.592 | 0.676 | 0.772 | 0.819 | 0.692 |

Desglose de retrieval: Belebele 0.748 (frente a 0.611 en v1) y XQuAD 0.921. En ingles: STSB 0.808 (multilingual-e5-small 0.841) y SICK-R 0.766 (0.775). La model card advierte que TanglishSTS es pequeno y que la diferencia de +0.031 frente a multilingual-e5-small tiene un intervalo de confianza bootstrap pareado del 95% de [-0.012, +0.074], por lo que no es significativa.

## Requisitos de hardware

- Inferencia en fp32: el modelo completo ocupa aproximadamente 190 MB de pesos (47M parametros), por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- Inferencia ONNX int8: 53 MB, apto para navegador, Node y dispositivos moviles.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (RTX 3060, RTX 4090, A100, H100) es suficiente; el cuello de botella sera el throughput, no la memoria.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650 en adelante).
- Opciones de despliegue: sentence-transformers (Python), transformers.js (navegador/Node), ONNX Runtime, y text-embeddings-inference (el tag del repo lo indica). Compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una sola GPU L4 durante unas 4 horas para dos epocas, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB(Indic) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-e5-small v2 | 47M | no disponible | 0.673 | MIT | Hugging Face, ONNX |
| multilingual-e5-small | 118M | no disponible | 0.648 | MIT | Hugging Face |
| multilingual-e5-large | 560M | no disponible | 0.680 | MIT | Hugging Face |
| bge-m3 | 568M | no disponible | 0.686 | MIT | Hugging Face |
| LaBSE | 471M | no disponible | 0.617 | Apache 2.0 (segun modelo original) | Hugging Face |

Frente a `multilingual-e5-small`, indic-e5-small ofrece mejor MTEB(Indic) (0.673 frente a 0.648), mejor retrieval (0.835 frente a 0.768) y una ventaja muy marcada en recuperacion romanizado↔nativo (0.931 frente a 0.396), con la mitad de parametros. Frente a `bge-m3` y `multilingual-e5-large`, queda ligeramente por debajo en MTEB(Indic) global (0.673 frente a 0.686 y 0.680) pero los supera en retrieval (0.835 frente a 0.824 y 0.826) y muy ampliamente en Dakshina. En ingles queda algo por detras de e5-small (STSB 0.808 frente a 0.841), un compromiso asumido por el foco indico.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede generar texto, codigo ni responder preguntas directamente.
- Rendimiento en ingles ligeramente inferior al de `multilingual-e5-small` (STSB 0.808 frente a 0.841; SICK-R 0.766 frente a 0.775).
- La mejora en TanglishSTS no es estadisticamente significativa segun la propia model card (IC 95% [-0.012, +0.074]).
- La longitud de contexto no se especifica en la informacion proporcionada; conviene verificar la del modelo base e5-small antes de usarlo con documentos largos.
- Requiere los prefijos `query: ` y `passage: ` para un rendimiento correcto; omitirlos degrada la calidad de los embeddings.
- Los sesgos de los datos de entrenamiento (Wikipedia, Sangraha, BPCC, PMIndia) pueden reflejarse en los embeddings; no se documentan evaluaciones de sesgo en la model card.
- Cobertura limitada a 13 lenguas indicas y al ingles; otras lenguas no estan soportadas.
- El modelo tiene pocas descargas y likes (103 y 1 en el momento de la consulta), por lo que la validacion comunitaria es escasa.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene conservar el aviso de copyright y verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cidcodes/indic-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor de la segunda destilacion: https://huggingface.co/BAAI/bge-m3
- Codigo de entrenamiento: https://github.com/codewithcid/indic-embed
- Pull request de MTEB: https://github.com/embeddings-benchmark/mteb/pull/6014
- Demo Space: https://huggingface.co/spaces/cidcodes/indic-e5-small-demo
- transformers.js: https://github.com/huggingface/transformers.js
- Paper de destilacion de Reimers y Gurevych (2020): https://arxiv.org/abs/2004.09813
- Paper de Sentence-BERT: https://arxiv.org/abs/2001.09907
- Dataset Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Dataset BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
