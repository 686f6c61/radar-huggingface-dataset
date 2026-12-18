# ahamad-ai/indicclaimver-fire2026-muril-veracity

## Resumen

IndicClaimVer@FIRE 2026 MuRIL veracity es un clasificador de secuencias basado en `google/muril-base-cased` que decide si un pasaje de evidencia **RESPALDA** (SUPPORTS) o **REFUTA** (REFUTES) una afirmacion. Lo desarrolla el equipo OU-Pramana-AI (Shaik Ahamad y V B Narsimha, Departamento de CSE de la UCE(A), Universidad de Osmania, Hyderabad) como parte de su participacion en la tarea IndicClaimVer@FIRE 2026, y es el modelo de veracidad de la Subtarea 1 de su sistema completo.

El modelo resuelve un problema concreto de la verificacion de hechos en lenguas indias: dada una afirmacion y un conjunto de pasajes recuperados, emitir un veredicto binario. Funciona sobre pares de frases (afirmacion + pasaje) con un maximo de 512 tokens y cubre ingles, hindi, bengali y texto code-mixed. Su relevancia reside en que forma parte de un sistema completo que obtuvo un macro-F1 medio de 81,62 en el conjunto de test oficial de la Subtarea 1b, con un rendimiento especialmente solido en hindi (86,03).

Arquitectonicamente es un transformer BERT con 237.557.762 parametros y una cabeza de clasificacion de dos etiquetas, publicado bajo licencia Apache 2.0 y en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (`BertForSequenceClassification`, 2 etiquetas) |
| Parametros totales | 237.557.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, hindi, bengali y texto code-mixed |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/muril-base-cased`, un transformer encoder de tipo BERT preentrenado para lenguas indias, y anade una cabeza de clasificacion de dos clases sobre la representacion del token `[CLS]`. La entrada es un par de frases: primero la afirmacion y despues el pasaje de evidencia, truncado a 512 tokens. Las etiquetas son `0` = SUPPORTS y `1` = REFUTES.

El ajuste fino se realizo sobre el conjunto de entrenamiento de la Subtarea 1 de IndicClaimVer@FIRE 2026 (4.536 afirmaciones), construido a partir del recurso IndicClaimBuster. Un detalle metodologico importante es que se entreno con el pasaje recuperado en primera posicion para cada afirmacion, no con el pasaje gold, para evitar el desajuste entre entrenamiento y test. Se uso entropia cruzada ponderada por clase con pesos inversos a la frecuencia, dado que la distribucion era aproximadamente 2:1 entre SUPPORTS y REFUTES. Los hiperparametros fueron: longitud maxima 512, 4 epocas, tamano de lote 16, tasa de aprendizaje 2e-5 y semilla 42. Se conservo el checkpoint con mejor macro-F1 en desarrollo.

En el sistema del paper, el modelo no se usa de forma aislada: se puntuan los cinco pasajes recuperados principales para cada afirmacion, se promedia P(SUPPORTS) sobre los cinco y se predice SUPPORTS si el promedio es al menos 0,225. Este umbral, ajustado solo en desarrollo, eleva el macro-F1 de 0,709 (con 0,5) a 0,863.

## Capacidades

- Clasificacion binaria de veracidad: determina si un pasaje RESPALDA o REFUTA una afirmacion.
- Entrada en pares de frases (afirmacion + evidencia) con hasta 512 tokens.
- Multilingue: ingles, hindi, bengali y texto code-mixed.
- Integrable en pipelines de recuperacion y reranking como componente de un sistema de fact-checking.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No incluye generacion de texto, tool calling ni razonamiento multi-paso: es un clasificador puro.

## Casos de uso

- Verificacion de afirmaciones en noticias en hindi y bengali: dado un titular o afirmacion y los pasajes recuperados de un corpus de noticias, el modelo emite un veredicto SUPPORTS/REFUTES, lo que permite construir un pipeline de fact-checking automatizado con el umbral calibrado de 0,225.
- Moderacion de contenido en plataformas indias: para detectar afirmaciones no respaldadas por fuentes en publicaciones en ingles, hindi o bengali, el modelo puede actuar como filtro de primera linea antes de revision humana.
- Sistemas de respuesta con citas (RAG): tras recuperar pasajes, el modelo valida si la evidencia respalda la afirmacion generada, reduciendo alucinaciones en asistentes sobre contenido en lenguas indias.
- Analisis de desinformacion electoral: en elecciones indias, con afirmaciones de caracter politico en noticias, el modelo puede clasificar rapidamente afirmaciones frente a un corpus de evidencia recuperado.
- Investigacion academica en verificacion de hechos: como baseline o componente en experimentos sobre lenguas indias y texto code-mixed, dado que su entrenamiento y evaluacion estan documentados en un paper de FIRE 2026.
- Verificacion de afirmaciones en redes sociales con texto code-mixed (hindi-ingles, bengali-ingles): aunque es la condicion mas debil (77,24 macro-F1 en test), el modelo esta entrenado explicitamente para este tipo de texto.
- Integracion en pipelines de CI/CD de contenido editorial: para validar automaticamente afirmaciones en articulos antes de su publicacion frente a un corpus de referencia.

## Benchmarks y rendimiento

Resultados oficiales de test de IndicClaimVer@FIRE 2026, Subtarea 1b (macro-F1). Corresponden al sistema completo (recuperacion, reranking y este modelo), no al modelo aislado.

| Condicion | Macro-F1 |
|---|---|
| Ingles | 80,44 |
| Hindi | 86,03 |
| Bengali | 82,75 |
| Code-Mix | 77,24 |
| Media | 81,62 |

En desarrollo, con umbral 0,5 el macro-F1 es 0,709 y con umbral 0,225 es 0,863.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,95 GB solo para pesos; en fp16/bf16, aproximadamente 0,48 GB. Con activaciones y batch pequeno, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (libreria nativa), text-embeddings-inference, endpoints de Hugging Face; tambien es viable exportarlo a ONNX o a llama.cpp/GGUF mediante conversion, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponible (no se publican datos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicClaimVer MuRIL veracity | 237,5 M | 512 | Veracidad binaria SUPPORTS/REFUTES | Apache 2.0 | Hugging Face |
| google/muril-base-cased | 236,6 M | 512 | Representaciones multilingues (base) | Apache 2.0 | Hugging Face |
| IndicClaimVer reranker (mismo sistema) | no disponible | no disponible | Reranking de evidencia | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Clasificacion binaria: no existe etiqueta de "informacion insuficiente".
- Entrenado en un unico benchmark de afirmaciones de estilo noticioso; se espera menor precision en otros dominios. En frases cortas de conocimiento general suele devolver su puntuacion mas baja (P(SUPPORTS) alrededor de 0,075, es decir, REFUTES) incluso cuando el pasaje respalda la afirmacion.
- El umbral 0,225 esta ajustado al conjunto de desarrollo de este benchmark; debe recalibrarse para datos nuevos.
- El texto code-mixed es la condicion mas debil de las cuatro evaluadas (77,24 macro-F1).
- El veredicto depende de la evidencia recibida: una recuperacion deficiente produce veredictos deficientes.
- Los resultados publicados (81,62 de media) son del sistema completo, no del modelo aislado; no deben atribuirse al clasificador por separado.
- Riesgo de sesgo y de alucinacion: no documentado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de la licencia del modelo base MuRIL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahamad-ai/indicclaimver-fire2026-muril-veracity
- Modelo base: https://huggingface.co/google/muril-base-cased
- Reranker relacionado: https://huggingface.co/ahamad-ai/indicclaimver-fire2026-reranker
- Paper (cita en la model card): Ahamad, S. y Narsimha, V. B. (2026), "Arbitrating Disagreeing Evidence Signals for Claim Verification in Indian Languages", Working Notes of FIRE 2026, CEUR Workshop Proceedings.
