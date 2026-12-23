# HrFlowAI/PeopleBERT-0.5B

## Resumen

PeopleBERT-0.5B es un modelo de embeddings de frases (sentence-transformers) desarrollado por HrFlowAI, especializado en similitud semantica y recuperacion de informacion dentro del dominio de reclutamiento: emparejamiento de curriculos con ofertas de empleo y ranking de candidatos. Se construye sobre una arquitectura XLM-RoBERTa con 567.754.752 parametros (aproximadamente 0,5B), lo que lo situa en la categoria de encoders multilingues de tamano medio, adecuados para despliegue en produccion con costes de inferencia contenidos.

Su relevancia actual radica en que cubre una necesidad muy concreta del sector de RRHH y HR-tech: representar textos de curriculos y descripciones de puesto en un espacio vectorial comun y multilingue (mas de 40 idiomas, incluido espanol), de modo que la similitud coseno entre embeddings sirva para ordenar candidatos o recomendar vacantes sin necesidad de un LLM generativo. El acceso al modelo esta restringido (gated) en Hugging Face y su licencia es propia ("peoplebert-open-weight-license"), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, tarea de feature-extraction) |
| Parametros totales | 567.754.752 (~0,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a cargo del runtime) |
| Idiomas soportados | 40+ idiomas: af, sq, ar, bn, bg, ca, zh, hr, cs, da, nl, en, et, fi, fr, de, el, he, hi, hu, id, it, ja, ko, lv, lt, mk, ne, no, fa, pl, pt, ro, ru, sk, sl, es, sv, tl, th, tr, uk, vi |
| Licencia | peoplebert-open-weight-license (licencia propia, acceso gated) |
| Formato de pesos | safetensors (tamano del repo: 2,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura XLM-RoBERTa, un encoder transformer multilingue preentrenado con enmascaramiento de tokens sobre corpus en mas de 100 idiomas. Sobre esa base, HrFlowAI lo ha adaptado como modelo de embeddings de frases para la tarea de similitud semantica (pipeline `sentence-similarity`), lo que implica que las representaciones se generan a nivel de frase o documento completo y se comparan mediante similitud coseno.

No se dispone de informacion publica en la ficha sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste (presumiblemente pares curriculo-vacante y pares de similitud en el dominio de reclutamiento), ni sobre si se emplearon tecnicas de contrastive learning, RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa; al ser un encoder, no aplica la generacion autoregresiva.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica.
- Recuperacion semantica (semantic search) y ranking por similitud coseno.
- Emparejamiento curriculo-vacante (job-matching) y ranking de candidatos (CV-ranking).
- Extraccion de caracteristicas (feature-extraction) a nivel de secuencia.
- Multilingue: soporte declarado para mas de 40 idiomas, incluido espanol.
- Integracion con la libreria `sentence-transformers` y con Text Embeddings Inference (TEI).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Ranking de candidatos en un ATS: dado un vector de embedding de la oferta de empleo, el modelo genera embeddings de todos los curriculos y los ordena por similitud coseno, permitiendo priorizar los perfiles mas afinados sin intervencion manual.
- Recomendacion de vacantes a candidatos: a partir del embedding del CV de un usuario, se buscan en un indice vectorial (por ejemplo FAISS, Qdrant o pgvector) las ofertas con mayor similitud semantica.
- Busqueda semantica en portales de empleo: sustituye o complementa la busqueda por palabras clave, capturando equivalencias como "analista de datos" y "data analyst" en distintos idiomas.
- Deduplicacion y agrupacion de curriculos: detectar perfiles duplicados o muy similares en una base de candidatos comparando embeddings por pares o mediante clustering.
- Clasificacion y enrutamiento de candidaturas: asignar automaticamente una candidatura a la categoria de puesto o equipo adecuado calculando la similitud con descripciones de referencia.
- Analisis de equidad y cobertura de talento: comparar la distribucion semantica de candidatos frente a una oferta para detectar sesgos o carencias en el pipeline de seleccion.
- Extraccion de similitud entre descripciones de puesto: medir el solapamiento semantico entre vacantes para consolidar ofertas redundantes o construir taxonomias de roles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,3 GB solo de pesos (567M parametros x 4 bytes), mas overhead de activaciones; en FP16/BF16 se reduce a unos 1,1-1,2 GB.
- GPU recomendadas para produccion: NVIDIA A10, L4, T4 o superiores; A100/H100 solo si se requiere alto throughput por lotes.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 3060) en FP16; en CPU es viable con cuantizacion o lotes pequenos.
- Opciones de despliegue: `sentence-transformers` en Python, Text Embeddings Inference (TEI), y servidores de embeddings compatibles con endpoints de Hugging Face; tambien es posible exportar a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PeopleBERT-0.5B (HrFlowAI) | ~0,57B | no disponible | peoplebert-open-weight-license (gated) | Hugging Face, acceso restringido |
| multilingual-e5-base | ~0,28B | 512 tokens (tipico en XLM-R base) | MIT | Hugging Face, abierto |
| paraphrase-multilingual-MiniLM-L12-v2 | ~0,12B | 128 tokens (tipico) | Apache 2.0 | Hugging Face, abierto |
| BGE-M3 | ~0,57B | 8192 tokens | MIT | Hugging Face, abierto |

La comparativa se basa en caracteristicas publicas conocidas de modelos de embeddings multilingues de proposito general; no se dispone de datos de rendimiento de PeopleBERT-0.5B para establecer una comparacion cuantitativa. La principal diferencia de PeopleBERT-0.5B es su especializacion declarada en reclutamiento y su licencia propia con acceso restringido, frente a alternativas abiertas de proposito general.

## Limitaciones y advertencias

- Riesgo de sesgo: al estar especializado en reclutamiento, puede heredar sesgos de los datos de curriculos y ofertas (genero, edad, origen, nombre de universidades), con implicaciones legales en seleccion de personal.
- Alucinacion: al ser un encoder de embeddings no genera texto, pero las similitudes pueden producir falsos positivos si los textos comparten vocabulario sin afinidad real de perfil.
- Limitaciones de contexto: no se especifica la longitud maxima de secuencia; los modelos XLM-R suelen limitarse a 512 tokens, insuficiente para curriculos largos sin truncado o chunking.
- Restricciones de licencia: la licencia `peoplebert-open-weight-license` es propia y el acceso es gated; es imprescindible revisar los terminos antes de uso comercial o redistribucion.
- Caveat de produccion: el modelo no es generativo, por lo que no debe usarse para redactar respuestas ni para tareas de razonamiento; su uso se limita a representacion vectorial y similitud.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se han publicado benchmarks ni detalles de entrenamiento, lo que dificulta evaluar su calidad frente a alternativas abiertas.

## Enlaces

- Hugging Face: https://huggingface.co/HrFlowAI/PeopleBERT-0.5B
