# NayonAhmed09/sondhan-embed-small-v1

## Resumen

`sondhan-embed-small-v1` es un modelo de embeddings de 35,6 millones de parámetros desarrollado por Noyon Ahmed Joy (usuario NayonAhmed09 en Hugging Face) para bengalí, banglish (bengalí romanizado) e inglés. Se entrenó desde cero con una arquitectura transformer encoder propia de 6 capas, dimensión oculta 512 y 8 cabezas de atención, con un tokenizador BPE Metaspace personalizado de 32.000 tokens. Produce embeddings L2-normalizados de 512 dimensiones mediante mean pooling con máscara de atención.

Su valor diferencial está en el emparejamiento de frases entre escrituras y lenguas: el modelo alinea una misma oración escrita en banglish, en bengalí y en inglés, un problema poco cubierto por los modelos multilingües genéricos. El autor lo presenta explícitamente como un modelo experimental pequeño: la recuperación general de pasajes en bengalí sigue siendo débil frente a BM25 y mDPR, por lo que debe evaluarse con datos propios antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder personalizado (6 capas, hidden 512, 8 cabezas, intermediate 2048, embeddings posicionales aprendidos, máximo 512 posiciones) |
| Parametros totales | 35.562.496 (modelo MLM completo); el encoder publicado excluye la cabeza MLM |
| Parametros activos | No es MoE |
| Longitud de contexto | 512 tokens (entrada truncada a 510 tokens del tokenizador más tokens especiales; el entrenamiento de retrieval usó pasajes de hasta 192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bengalí (bn), banglish (bengalí romanizado), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas con dimensión oculta 512, 8 cabezas de atención e intermediate size 2048, con embeddings posicionales aprendidos hasta posición 512. Usa un tokenizador BPE Metaspace propio de 32.000 tokens. Las entradas se pasan a minúsculas y se truncan a 510 tokens del tokenizador más tokens especiales. El pool se realiza con mean pooling ponderado por la máscara de atención y la salida se normaliza L2 a 512 dimensiones. El repo incluye código propio de modelado (`modeling_sondhan` con la clase `SondhanEmbedder`) y requiere PyTorch y `tokenizers`.

El entrenamiento se realizó en tres fases: (1) pretraining de masked language modeling sobre aproximadamente 1.050 millones de tokens procedentes de FineWeb2 Bengali, FineWeb-Edu English y BanglaTLit (bengalí romanizado), eliminando filas de evaluación reservadas; (2) alineamiento contrastivo con 37.284 pares bangla-banglish de BanglaTLit train y 60.000 pares bangla-inglés de OPUS GlobalVoices, con validación y test reservados; (3) fine-tuning de retrieval sobre el split de entrenamiento de MIRACL Bengali con negativos duros juzgados, negativos in-batch entre consultas, una penalización de isotropía y replay de pares bangla-banglish y bangla-inglés.

## Capacidades

- Generación de embeddings de frases de 512 dimensiones, L2-normalizados, para similitud semántica y emparejamiento de pares.
- Alineamiento cross-script: relaciona banglish con bengalí con alto rendimiento en emparejamiento de frases.
- Alineamiento cross-lingual: relaciona bengalí con inglés a nivel de frase.
- Recuperación de pasajes (retrieval) en bengalí, aunque con calidad limitada frente a baselines léxicos y neuronales establecidos.
- Extracción de características (`feature-extraction`) y similitud de frases (`sentence-similarity`).
- Soporte de búsqueda semántica y ranking mediante similitud coseno sobre los vectores producidos.
- No dispone de tool calling, capacidades de agente, modo de razonamiento, visión ni audio: es exclusivamente un encoder de embeddings.

## Casos de uso

- Deduplicación y normalización de corpus bengalí: agrupar documentos escritos en banglish y en bengalí que representan el mismo contenido, usando el emparejamiento cross-script que el modelo mide con Recall@1 de 0,88 en banglish→bangla.
- Búsqueda bilingüe de soporte técnico: indexar preguntas frecuentes en bengalí y permitir consultas en inglés o banglish, aprovechando el Recall@1 de 0,72 en bangla→inglés antes del fine-tuning de retrieval.
- Clasificación y clustering de textos cortos: agrupar titulares, comentarios o mensajes de redes sociales en bengalí y banglish por similitud semántica de sus embeddings de 512 dimensiones.
- Filtrado de pares de traducción: construir y depurar corpus paralelos bangla-inglés o bangla-banglish evaluando la similitud coseno entre oraciones candidatas.
- Sistemas de recomendación de contenido local: calcular similitud entre titulares o descripciones en bengalí para sugerir artículos relacionados en un corpus pequeño.
- Prototipado de RAG en bengalí: usar el modelo como retriever en un pipeline experimental, aceptando que el nDCG@10 de 0,1379 en MIRACL Bengali dev es muy inferior al baseline BM25 (0,508) y que se recomienda combinarlo con búsqueda léxica.
- Detección de duplicados en formularios o bases de datos: identificar registros de personas o direcciones escritos alternativamente en bengalí y banglish mediante similitud de embeddings.

## Benchmarks y rendimiento

Emparejamiento de pares, 2.500 pares reservados por test, antes del fine-tuning de retrieval:

| Tarea | Recall@1 | Recall@5 | MRR |
|---|---:|---:|---:|
| Banglish a Bangla | 0.8812 | 0.9532 | 0.9135 |
| Bangla a Banglish | 0.8764 | 0.9536 | 0.9108 |
| Bangla a English | 0.7196 | 0.8612 | 0.7808 |
| English a Bangla | 0.7060 | 0.8520 | 0.7730 |

Tras el fine-tuning de retrieval, validación de emparejamiento de pares (1.500 pares cada uno): Recall@1 medio banglish-bangla de 0,8883 y Recall@1 medio bangla-inglés de 0,7443.

Recuperación de pasajes en MIRACL Bengali dev (411 consultas, 297.265 pasajes, longitud máxima 192):

| Modelo | nDCG@10 | Recall@100 | MRR@10 |
|---|---:|---:|---:|
| sondhan-embed-small-v1 | 0.1379 | 0.4722 | 0.1577 |
| Baseline BM25 publicado | 0.508 | 0.909 | - |
| Baseline mDPR publicado | 0.443 | 0.819 | - |

Nota del autor: MIRACL Bengali dev se usó durante la iteración de diseño, por lo que el resultado es de conjunto de ajuste y no de test intacto.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 35,6 millones de parámetros (unos 142 MB de pesos), más el overhead de activaciones; el tamaño del repo es de 0,1 GB.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo muy modestas (GTX 1650, RTX 3050, RTX 4090) e incluso puede ejecutarse en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer.
- Opciones de despliegue: el repo usa código de modelado propio (`modeling_sondhan.SondhanEmbedder`) con PyTorch y `tokenizers`; no se documentan exportaciones a ONNX, GGUF ni integración con vLLM, llama.cpp, Ollama o TGI. La inferencia se realiza cargando el modelo directamente desde el directorio o repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento MIRACL Bengali dev |
|---|---|---|---|---|---|
| sondhan-embed-small-v1 | 35,6 M | 512 tokens | bn, banglish, en | MIT | nDCG@10 0.1379 |
| mDPR baseline (publicado) | no disponible | no disponible | bn, en | no disponible | nDCG@10 0.443 |
| BM25 baseline (publicado) | no aplica (léxico) | no disponible | bn | no disponible | nDCG@10 0.508 |

El modelo se compara en la model card únicamente con los baselines publicados de MIRACL Bengali (BM25 y mDPR), frente a los cuales queda claramente por debajo en recuperación de pasajes. No se proporcionan comparativas con otros modelos de embeddings multilingües (por ejemplo, familia multilingual-e5 o LaBSE) en la información disponible.

## Limitaciones y advertencias

- La recuperación general de pasajes en bengalí es sustancialmente peor que BM25 y mDPR en MIRACL Bengali dev (nDCG@10 de 0,1379 frente a 0,508 y 0,443).
- Las métricas de emparejamiento de pares miden correspondencia de la misma oración entre escrituras o lenguas; no implican una calidad equivalente en RAG o recuperación de pasajes.
- No se han evaluado de forma exhaustiva el comportamiento en documentos largos, la transferencia a dominios nuevos ni la equidad entre dialectos y estilos ortográficos del bengalí.
- La ortografía banglish es muy variable; grafías inusuales pueden degradar la calidad del emparejamiento.
- El modelo no se ha evaluado como sustituto de APIs de embeddings de producción.
- El resultado en MIRACL Bengali dev es de conjunto de ajuste (usado durante el diseño), no un test intacto.
- El modelo es experimental y tiene 0 descargas y 1 like en el Hub en el momento de la consulta; no hay evidencia de uso en producción.
- Licencia MIT para los pesos, pero las licencias y obligaciones de atribución de los datasets de origen (FineWeb2, FineWeb-Edu, BanglaTLit, OPUS GlobalVoices, MIRACL) siguen recayendo en sus respectivos titulares; el autor remite a `ATTRIBUTION.md`.
- La entrada se trunca a 510 tokens del tokenizador más tokens especiales; el entrenamiento de retrieval usó pasajes de hasta 192 tokens, por lo que textos más largos pueden degradar la recuperación.
- Requiere código de modelado personalizado (`modeling_sondhan`) y no es compatible directamente con librerías estándar como `sentence-transformers` sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NayonAhmed09/sondhan-embed-small-v1
- Dataset BanglaTLit: no disponible en la información proporcionada
- Dataset MIRACL: no disponible en la información proporcionada
- Dataset FineWeb2: no disponible en la información proporcionada
- Dataset OPUS GlobalVoices: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
