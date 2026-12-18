# ahamad-ai/indicclaimver-fire2026-reranker

## Resumen

IndicClaimVer-fire2026-reranker es un cross-encoder de reordenamiento (reranker) desarrollado por el equipo OU-Pramana-AI (Shaik Ahamad y V B Narsimha, Departamento de CSE, UCE(A), Universidad de Osmania, Hyderabad) para la tarea IndicClaimVer@FIRE 2026. Su funcion es puntuar como de bien sirve un pasaje como evidencia para una afirmacion (claim), de modo que la evidencia mas relevante quede en la parte superior de una lista ordenada. Trabaja con texto en ingles, hindi, bengali y texto code-mixed (mezcla de idiomas y transliteraciones).

El modelo parte de BAAI/bge-reranker-v2-m3 (arquitectura BERT, 117,65 millones de parametros) y se ha ajustado fino sobre el conjunto de entrenamiento de la Subtarea 1 de IndicClaimVer@FIRE 2026 (4.536 claims y un pool de 13.333 pasajes de evidencia). Es relevante porque demuestra que un ajuste fino con una funcion de perdida listwise (LambdaLoss) y mineria de negativos duros mejora de forma sustancial el reordenamiento de evidencia en lenguas indias: en el conjunto de desarrollo, la posicion 1 la ocupa la evidencia correcta en el 67 % de los claims, frente al 22 % antes del ajuste.

Se distribuye bajo licencia Apache 2.0, en formato safetensors, con una longitud maxima de secuencia de 256 tokens y una libreria de uso sencilla (sentence-transformers). Su publicacion coincide con las notas del taller FIRE 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (base model BAAI/bge-reranker-v2-m3); 1 puntuacion de salida por par (claim, pasaje) |
| Parametros totales | 117.654.145 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (maxima secuencia guardada con el modelo) |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | Ingles (en), hindi (hi), bengali (bn) y texto code-mixed |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de arquitectura BERT, derivado de BAAI/bge-reranker-v2-m3. Recibe conjuntamente el claim y un pasaje candidato y devuelve una unica puntuacion de relevancia, en lugar de generar representaciones independientes como haria un bi-encoder. La longitud maxima de secuencia es de 256 tokens.

El ajuste fino se realizo sobre el conjunto de entrenamiento de la Subtarea 1 de IndicClaimVer@FIRE 2026: 4.536 claims construidos a partir del recurso IndicClaimBuster, con un pool de 13.333 pasajes de evidencia. La funcion objetivo es LambdaLoss (NDCGLoss2++), de tipo listwise, en lugar de entropia cruzada binaria pointwise, de modo que la senal de entrenamiento es la propia posicion en el ranking. Para la mineria de negativos duros se empleo un enfoque positive-aware: cada candidato se vectoriza con BAAI/bge-m3 y se descarta cualquier candidato con similitud coseno superior a 0,95 respecto al pasaje gold (por ser casi copias validas de la evidencia correcta), conservando los mas dificiles del resto. Cada claim dispone de un pasaje gold y ocho negativos minados. Los hiperparametros fueron 3 epocas, tamano de lote 16, tasa de aprendizaje 2e-5, planificador lineal con 10 % de warmup y semilla 42.

## Capacidades

- Reordenamiento (reranking) de pasajes candidatos segun su utilidad como evidencia para un claim.
- Puntuacion de pares (claim, pasaje) mediante cross-encoder, con una puntuacion por par.
- Soporte multilingue: ingles, hindi, bengali y texto code-mixed.
- Integracion con pipelines de recuperacion en dos fases: se usa tras un primer recuperador (BM25, denso BGE-M3, rankers de grafos de conocimiento) para reordenar los 50 mejores candidatos.
- Compatible con la libreria sentence-transformers (clase CrossEncoder) y con text-embeddings-inference / endpoints compatibles.
- Orientado especificamente a tareas de verificacion de afirmaciones y recuperacion de evidencia (claim verification, evidence retrieval).
- No dispone de modo thinking, vision, audio ni tool calling.

## Casos de uso

- Verificacion de afirmaciones (fact-checking) en redacciones y agencias: el modelo reordena los pasajes recuperados de una base documental para colocar en primer lugar la evidencia mas relevante para cada afirmacion, acelerando la revision humana.
- Sistemas de respuesta con citas (RAG con atribucion): tras recuperar candidatos con un buscador hibrido, el reranker prioriza los fragmentos que mejor respaldan la respuesta antes de pasarlos al generador, reduciendo citas irrelevantes.
- Moderacion de desinformacion en redes sociales en hindi y bengali: dado un claim viral, el modelo ordena las pruebas disponibles en un archivo de noticias o base de datos para que el analista vea primero la evidencia mas solida.
- Busqueda documental en corpus multilingues indios: en portales gubernamentales o legales con documentos en ingles, hindi y bengali, el reranker mejora la precision de los tres primeros resultados de una busqueda ya filtrada.
- Investigacion academica en recuperacion de informacion: como componente reproducible en experimentos de fusion de rankers (RRF) y evaluacion de pipelines de verificacion sobre FIRE.
- Integracion en pipelines de text-embeddings-inference: el modelo es compatible con endpoints de TEI, lo que permite desplegarlo como servicio de reordenamiento detras de una API de busqueda.
- Analisis de contenido code-mixed: aunque con rendimiento limitado, puede usarse como primera aproximacion para ordenar evidencia en publicaciones que mezclan hindi e ingles.

## Benchmarks y rendimiento

Conjunto de desarrollo, Subtarea 1a (puntuaciones del pipeline completo de recuperacion, no solo de este modelo):

| Configuracion | Success@3 | nDCG@3 |
|---|---|---|
| Fusion RRF de 4 vias | 0.846 | 0.564 |
| + cross-encoder off-the-shelf | 0.860 | 0.558 |
| + este reranker con blend-back RRF (enviado) | 0.890 | 0.801 |

El ajuste fino situa la evidencia gold en la posicion 1 en el 67 % de los claims de desarrollo, frente al 22 % antes del ajuste.

Resultados oficiales de test de IndicClaimVer@FIRE 2026, Subtarea 1a:

| Idioma | Success@3 | MRR@3 | nDCG@3 |
|---|---|---|---|
| Ingles | 81.75 | 70.65 | 73.52 |
| Hindi | 83.25 | 60.79 | 66.56 |
| Bengali | 72.92 | 61.25 | 64.25 |
| Code-Mix | 25.33 | 19.89 | 21.29 |
| Media | 65.81 | 53.15 | 56.41 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision completa (modelo de 117,65 M de parametros, repo de 0,5 GB); menos de 0,5 GB con cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en A100, H100, L4, T4 y GPUs de consumo como RTX 3060, RTX 4090 o superiores. Tambien puede ejecutarse en CPU para volumenes moderados.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: sentence-transformers (CrossEncoder), text-embeddings-inference (endpoints compatibles), y exportacion a ONNX u otros formatos segun el soporte de la libreria base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un cross-encoder, el coste escala con el numero de pares (claim, pasaje) evaluados; en el pipeline del paper se reordenan 50 candidatos por claim.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (IndicClaimVer-fire2026-reranker) | 117,65 M | 256 tokens | en, hi, bn, code-mixed | Apache 2.0 | Ajustado a evidencia de IndicClaimVer@FIRE 2026 |
| BAAI/bge-reranker-v2-m3 | No disponible en la informacion | No disponible en la informacion | Multilingue (segun su model card) | No disponible en la informacion | Modelo base; el paper lo usa para Subtarea 2 en dominio abierto |
| Cross-encoder off-the-shelf evaluado en el paper | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | En desarrollo: Success@3 0.860, nDCG@3 0.558 frente a 0.890 y 0.801 del modelo ajustado |

No se dispone de datos de benchmarks de otros rerankers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La recuperacion en texto code-mixed es debil (nDCG@3 de 21,29 en test): las menciones de entidades transliteradas rara vez coinciden con el texto de los pasajes.
- El modelo esta ajustado al pool de evidencia de este benchmark; para dominio abierto (por ejemplo, Wikipedia) el paper recomienda usar el modelo base BAAI/bge-reranker-v2-m3.
- Las puntuaciones enviadas dependen del paso de blend-back con RRF; usado de forma aislada, el ranking puede variar.
- Longitud maxima de secuencia de 256 tokens: los pasajes y claims largos se truncan, lo que puede degradar la puntuacion.
- Es un modelo de reordenamiento, no un verificador: no emite etiquetas de veracidad (para eso el sistema cuenta con el clasificador indicclaimver-fire2026-muril-veracity).
- Riesgo de sesgo ligado a los datos de entrenamiento (IndicClaimBuster y el pool de FIRE 2026), no cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del benchmark y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahamad-ai/indicclaimver-fire2026-reranker
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Modelo de embeddings usado para mineria de negativos: https://huggingface.co/BAAI/bge-m3
- Clasificador de veracidad relacionado: https://huggingface.co/ahamad-ai/indicclaimver-fire2026-muril-veracity
- Paper: "Arbitrating Disagreeing Evidence Signals for Claim Verification in Indian Languages", Ahamad y Narsimha, Working Notes of FIRE 2026 (CEUR Workshop Proceedings)
- Libreria Sentence Transformers: https://www.sbert.net
