# cuongdk253/icd-search

## Resumen

ICD Search es un sistema de recuperación semántica para el mapeo de diagnósticos médicos en vietnamita a códigos ICD-10. Lo desarrolla el usuario cuongdk253 y se construye como un fine-tune del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, empaquetado junto con un índice FAISS de vectores precalculados. El repositorio combina tres artefactos: los pesos del modelo afinado, un índice FAISS de tipo IndexFlatIP con 15.867 vectores y ficheros de metadatos que mapean cada fila del índice a su código y nombre ICD.

El problema que resuelve es concreto: dado un texto libre de diagnóstico en vietnamita, devolver el código ICD-10 correspondiente mediante búsqueda por similitud de coseno (producto interno sobre vectores normalizados). Es relevante para pipelines de codificación clínica, facturación sanitaria y normalización de registros médicos en entornos de habla vietnamita, donde los modelos de embeddings genéricos suelen rendir peor por la terminología especializada.

La arquitectura subyacente es la de Qwen3-Embedding-0.6B, un transformer encoder de 0,6 mil millones de parámetros orientado a representaciones densas. El autor reporta un Recall@1 del 54,6 % sobre el conjunto de validación de diagnósticos (dx_val), además de umbrales operativos de confianza. El repositorio ocupa 2,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3-Embedding-0.6B, fine-tune) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | vietnamita (especializado); capacidades multilingues heredadas del modelo base, no documentadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo) + índice FAISS binario (index.faiss) + JSON |
| Dimension de embeddings | no disponible |
| Tamano del indice | 15.867 vectores (IndexFlatIP) |
| Metrica de similitud | producto interno (IP) |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-Embedding-0.6B, un encoder transformer denso de 0,6 mil millones de parámetros. El autor lo empaqueta como un SentenceTransformer bajo la ruta `model/` y lo acompaña de un índice FAISS `IndexFlatIP` construido sobre 15.867 nombres de ICD en vietnamita. La instrucción de consulta documentada es: "Represent this medical diagnosis for searching the corresponding ICD-10 code: ".

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de embeddings). El autor reporta un resultado de Recall@1 del 54,6 % sobre el split de validación de diagnósticos (dx_val), lo que indica que el fine-tune se evaluó con un conjunto propio. El corpus primario se distribuye como `corpus_primary.json`, un diccionario que mapea código ICD a nombre en vietnamita.

La innovación práctica del paquete no está en la arquitectura, sino en la integración de modelo, índice y umbrales de decisión en un único artefacto reproducible. Los umbrales publicados son: puntuación ≥ 0,836 se clasifica como alta confianza, entre 0,70 y 0,836 como revisión manual, y por debajo de 0,70 se descarta.

## Capacidades

- Búsqueda semántica de diagnósticos en vietnamita contra un catálogo ICD-10 de 15.867 entradas.
- Generación de embeddings densos para textos clínicos cortos mediante SentenceTransformer.
- Recuperación top-k con similitud de coseno a través de FAISS IndexFlatIP.
- Clasificación por umbrales de confianza (alta, revisión, descarte) integrada en el flujo de decisión.
- Mapeo inverso código → nombre mediante `index_meta.json` y `corpus_primary.json`.
- No documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No documenta capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües no verificadas; el fine-tune está orientado a vietnamita.

## Casos de uso

- Codificación clínica asistida: dado un diagnóstico escrito por un facultativo en vietnamita, el sistema recupera el código ICD-10 candidato y aplica los umbrales para decidir si se acepta automáticamente o se deriva a revisión humana.
- Normalización de registros sanitarios: convertir texto libre de historiales en códigos estandarizados para explotación analítica y agregación de datos.
- Facturación y reclamaciones a aseguradoras: mapear descripciones de episodios a códigos ICD-10 válidos antes de enviar la reclamación, reduciendo rechazos por codificación incorrecta.
- Construcción de ontologías y catálogos: usar `corpus_primary.json` y el índice para enlazar terminología local con la clasificación internacional.
- Enrutamiento en asistentes clínicos: clasificar la consulta del paciente en una categoría diagnóstica antes de derivarla al especialista o protocolo adecuado.
- Auditoría de calidad de datos: detectar inconsistencias entre el código asignado y el texto diagnóstico comparando la puntuación de similitud frente al umbral de revisión.
- Búsqueda dentro de sistemas de historia clínica electrónica: permitir consultas en lenguaje natural que devuelvan códigos y descripciones relacionados, con el índice FAISS como backend de baja latencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Recall@1 | 54,6 % | dx_val (validación de diagnósticos) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas con otros sistemas de codificación ICD.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,2-1,5 GB en fp16 para los 0,6 mil millones de parámetros, más el índice FAISS en RAM (15.867 vectores, tamaño dependiente de la dimensión, típicamente decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: SentenceTransformer en PyTorch, exportación a ONNX, o servidores de embeddings tipo TEI; FAISS como librería de recuperación en proceso.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y del índice, se espera latencia de milisegundos por consulta en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICD Search (este) | 0,6 B | no disponible | ICD-10 vietnamita | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 0,6 B | no disponible | Embeddings generales | Apache 2.0 | Hugging Face |
| BAAI/bge-m3 | no disponible | no disponible | Embeddings multilingues | MIT | Hugging Face |
| SapBERT | no disponible | no disponible | Entidades biomedicas (ingles) | MIT | Hugging Face |

La comparación cuantitativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada; solo se conoce el Recall@1 del 54,6 % de este modelo sobre su propio conjunto de validación.

## Limitaciones y advertencias

- El Recall@1 del 54,6 % implica que aproximadamente la mitad de las consultas no recuperan el código correcto en primera posición; el sistema está diseñado para operar con revisión humana en la franja 0,70-0,836.
- El índice cubre 15.867 entradas ICD, un subconjunto del catálogo completo; diagnósticos fuera de ese corpus no se resolverán correctamente.
- Especializado en vietnamita: no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No se documentan sesgos, composición del dataset de entrenamiento ni procedencia de los datos, lo que dificulta evaluar su comportamiento en subpoblaciones o terminologías minoritarias.
- Riesgo de alucinación presente en cualquier sistema de recuperación: una puntuación alta no garantiza que el código sea clínicamente correcto; requiere validación por personal sanitario.
- Aunque la licencia es Apache 2.0, el uso en producción sanitaria exige cumplimiento normativo local (protección de datos de salud) no cubierto por la licencia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.
- No se especifican la dimensión de embeddings ni el contexto máximo, datos necesarios para dimensionar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cuongdk253/icd-search
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- FAISS (librería de recuperación): https://github.com/facebookresearch/faiss
- SentenceTransformers: https://www.sbert.net/
- Clasificación ICD-10 (OMS): https://www.who.int/standards/classifications/classification-of-diseases
