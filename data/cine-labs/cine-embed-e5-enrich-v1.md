# cine-labs/cine-embed-e5-enrich-v1

## Resumen

cine-embed-e5-enrich-v1 es un modelo de embeddings de frases especializado en similitud de catálogos de cine y television, desarrollado por cine-labs. Se trata de un fine-tune de intfloat/multilingual-e5-base (278 millones de parámetros, arquitectura XLM-RoBERTa) orientado a una tarea concreta: dado un título con metadatos (sinopsis, etiquetas cinemáticas de arco emocional, ritmo, narrativa y subgéneros), producir un vector de 768 dimensiones que recupere títulos similares dentro de un catálogo. Forma parte de una familia de cinco encoders intercambiables del motor de recomendación cine-rec-engine.

El modelo resuelve el problema de la recuperación semántica multilingüe en catálogos audiovisuales: combina consultas en inglés y hebreo sobre un mismo espacio vectorial, algo que los encoders solo-inglés no consiguen. Su principal argumento es la eficiencia: con 278 millones de parámetros supera en similitud de género a modelos de propósito general de 560-568 millones como BAAI/bge-m3 y multilingual-e5-large, con una mejora medida de +0,036 y +0,039 respectivamente sobre la métrica genre-Jaccard@5 en un conjunto de validación de 80 títulos.

La relevancia actual reside en su carácter de componente de producción: licencia MIT, formato safetensors, integración directa con sentence-transformers y text-embeddings-inference, y convenciones E5 estándar (prefijos `query:` y `passage:`). Es un modelo pequeño, desplegable en CPU, pensado para incrustarse en pipelines de recomendación y búsqueda más que para uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), fine-tune de intfloat/multilingual-e5-base |
| Parametros totales | 278.043.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantizacion estandar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | he, en (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Tamano del repositorio | 0,6 GB |
| Pipeline | feature-extraction / sentence-similarity |
| Prefijos de entrada | `query: ` y `passage: ` (convencion E5) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional basado en XLM-RoBERTa, heredado de intfloat/multilingual-e5-base (Apache-2.0), con 278 millones de parámetros y salida de 768 dimensiones. La innovación no está en la arquitectura sino en el ajuste fino: el autor entrena sobre pares de títulos de TMDB enriquecidos con etiquetas cinemáticas (arco emocional, ritmo, narrativa, subgéneros, experiencia) además de título, año y sinopsis, de modo que el espacio vectorial captura similitud de género y tono, no solo similitud léxica de sinopsis.

El detalle del dataset de entrenamiento, el número de tokens y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada. La model card indica que la evaluación se realizó sobre 80 títulos de TMDB nunca usados como anclas de entrenamiento, con vecinos extraídos solo de esos 80, y bootstrap pareado sobre títulos (10.000 remuestreos) para cada diferencia reportada. El modelo mantiene las convenciones de entrada de la familia E5: prefijo `passage: ` en el lado del catálogo y `query: ` en el lado de la consulta.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación (feature-extraction).
- Similitud de catálogo audiovisual: recupera títulos con género, tono y subgéneros afines a partir de metadatos enriquecidos.
- Recuperación multilingüe inglés-hebreo en un espacio vectorial compartido: consultas en hebreo recuperan títulos descritos en inglés.
- Procesamiento de entradas estructuradas de varias líneas (título, año, etiquetas cinemáticas, sinopsis).
- Integración con sentence-transformers, text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder, no un modelo generativo.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Recomendación de títulos en plataformas de streaming: se indexa el catálogo con el prefijo `passage:` y se calcula la similitud coseno contra el vector de un título de referencia para generar la sección "títulos similares"; los 768 dimensiones y 278 millones de parámetros permiten indexar catálogos de decenas de miles de títulos en memoria.
- Búsqueda semántica en hebreo sobre catálogos descritos en inglés: un usuario escribe una descripción libre en hebreo y el modelo la sitúa en el mismo espacio que las sinopsis en inglés, algo que los encoders solo-inglés no logran (0/12 aciertos en top-50 en la sonda del autor).
- Motor de recomendación híbrido dentro de cine-rec-engine: el modelo actúa como una de las cinco columnas de embeddings del motor, intercambiable con cine-embed-bge-v1 o cine-embed-mpnet-v1 sin cambiar el pipeline de recuperación.
- Deduplicación y clustering de catálogo: agrupar títulos por similitud de género y tono para detectar duplicados, franquicias o títulos mal etiquetados en la base de datos.
- Enriquecimiento de fichas editoriales: dado un título nuevo con sinopsis escueta, recuperar los títulos más próximos del catálogo para sugerir etiquetas de subgénero o arco emocional.
- Filtrado y reordenación de resultados de búsqueda: como segunda etapa de un buscador léxico, reordenar los candidatos por similitud semántica con la consulta del usuario.
- Despliegue en CPU para servicios de bajo coste: al ser un encoder de 278 millones de parámetros con salida de 768 dimensiones, puede servirse con text-embeddings-inference o sentence-transformers en hardware sin GPU para volúmenes moderados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Métrica: genre-Jaccard@5 sobre 80 títulos de TMDB nunca usados en entrenamiento.

| Encoder | Dim | Genre-Jaccard@5 | Delta vs su base (IC 95%) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0,325 | +0,026 [-0,004, +0,055] |
| cine-embed-e5-enrich-v1 | 768 | 0,310 | +0,054 [+0,026, +0,083] |
| BAAI/bge-base-en-v1.5 (base de bge) | 768 | 0,299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0,290 | +0,026 [+0,002, +0,049] |
| cine-embed-mpnet-v1 | 768 | 0,281 | +0,016 [-0,009, +0,040] |
| BAAI/bge-m3 (568M, proposito general) | 1024 | 0,274 | — |
| intfloat/multilingual-e5-large (560M) | 1024 | 0,272 | — |
| all-mpnet-base-v2 | 768 | 0,271 | — |
| paraphrase-multilingual-mpnet-base-v2 | 768 | 0,264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0,263 | -0,008 [-0,037, +0,021] |
| cine-embed-minilm-v1 | 384 | 0,259 | +0,027 [+0,007, +0,048] |
| intfloat/multilingual-e5-base (base) | 768 | 0,257 | — |
| all-MiniLM-L6-v2 | 384 | 0,232 | — |

Diferencias entre familias (IC 95%, asterisco = significativa): cine-embed-e5-enrich-v1 supera a BAAI/bge-m3 en +0,036 [+0,012, +0,061]* y a multilingual-e5-large en +0,039 [+0,014, +0,063]*.

Sonda de consultas libres en hebreo (12 descripciones escritas a mano, rango frente a 828 títulos del catálogo de demostración):

| Encoder | Aciertos en top-10 | Rango mediano |
|---|---|---|
| cine-embed-mpnet-v1 | 8/12 | 6 |
| cine-embed-mpnet-enrich-v1 | 7/12 | 8 |
| cine-embed-e5-enrich-v1 | 6/12 | 8 |
| paraphrase-multilingual-mpnet-base-v2 | 7/12 | 6 |
| intfloat/multilingual-e5-base | 7/12 | 7 |
| BAAI/bge-m3 | 9/12 | 1 |
| intfloat/multilingual-e5-large | 7/12 | 2 |
| beeformer/Llama-movielens-mpnet | 0/12 | 468 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 para los pesos; en torno a 1,1-1,2 GB en fp32. El pico de memoria depende de la longitud de secuencia y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para lotes pequenos; para alto throughput, A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (RTX 3060, RTX 4060, RTX 4090). También es viable en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (etiqueta `endpoints_compatible`), y el propio motor cine-rec-engine mediante `models/fetch_encoders.py embed --space e5_enrich`. Al ser safetensors, puede convertirse a otros formatos con herramientas estándar.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Dim | Contexto | Genre-Jaccard@5 | Hebreo top-10 | Licencia |
|---|---|---|---|---|---|---|
| cine-embed-e5-enrich-v1 | 278M | 768 | no disponible | 0,310 | 6/12 | MIT |
| intfloat/multilingual-e5-base (base) | 278M | 768 | 512 (E5 estandar) | 0,257 | 7/12 | MIT |
| BAAI/bge-m3 | 568M | 1024 | 8192 | 0,274 | 9/12 | MIT |
| intfloat/multilingual-e5-large | 560M | 1024 | 512 (E5 estandar) | 0,272 | 7/12 | MIT |
| cine-embed-bge-v1 | no disponible | 768 | no disponible | 0,325 | no aplica (solo inglés) | no disponible |

El modelo se posiciona como la opción equilibrada de la familia: mejor que su base en similitud de catálogo (+0,054), por encima de gigantes de propósito general con la mitad de parámetros, pero por debajo de cine-embed-bge-v1 en catálogos solo-ingleses y por debajo de cine-embed-mpnet-v1 y bge-m3 en recuperación en hebreo.

## Limitaciones y advertencias

- Requiere las convenciones E5: prefijo `query: ` en consultas y `passage: ` en documentos. Omitirlos degrada la calidad de la recuperación.
- La recuperación en hebreo queda por detrás de cine-embed-mpnet-v1 dentro de la familia y de BAAI/bge-m3 (cuatro veces mayor) en la sonda publicada; es la opción de equilibrio, no la mejor en hebreo.
- Las métricas se midieron sobre un único catálogo de demostración de 828 títulos de TMDB con una partición de validación de 80 títulos; el autor advierte que márgenes inferiores a ±0,03 deben tratarse como paridad.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Riesgo de alucinación no aplica en el sentido generativo (es un encoder), pero sí existe riesgo de falsos positivos en similitud: títulos con sinopsis parecidas pueden pertenecer a géneros distintos.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el modelo base intfloat/multilingual-e5-base es Apache-2.0 y conviene conservar sus avisos.
- El modelo no genera texto ni razona; no debe emplearse como sustituto de un LLM en tareas conversacionales o de tool calling.
- La longitud máxima de contexto no está documentada en la información disponible; asumir el límite estándar de la familia E5 (512 tokens) salvo verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-e5-enrich-v1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Repositorio del motor: https://github.com/cine-labs/cine-rec-engine
- Script de evaluación: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- intfloat/multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
- BAAI/bge-base-en-v1.5: https://huggingface.co/BAAI/bge-base-en-v1.5
