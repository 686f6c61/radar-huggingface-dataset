# lovetech-ai/multimodal-classifier-small

## Resumen

`lovetech-ai/multimodal-classifier-small` es un codificador multimodal de 74,84 millones de parametros desarrollado por LoveTech AI, disenado para tareas de clasificacion y regresion sobre tablas que combinan texto libre, variables numericas y variables categoricas. A diferencia de un LLM generativo, es un encoder especializado: recibe una fila de tabla (con su texto asociado) y devuelve una prediccion, lo que lo hace adecuado para pipelines de datos estructurados donde el coste por documento y la latencia importan.

El modelo pertenece a una familia de cinco tamanos (de 35,7M a 417,1M de parametros) que comparten la misma arquitectura `A6_tri_k64`, la misma API `MultimodalTablePreprocessor` y licencia Apache-2.0. Esta variante "small" se posiciona como el punto dulce entre GPU y CPU: segun el autor, queda a 0,26 puntos de la variante de 162M en su suite de evaluacion sellada, con menos de la mitad de parametros y 83,6 ms por documento en CPU pura.

Su relevancia actual radica en que cubre un nicho poco servido por los LLM: clasificacion y regresion tabular de alta cardinalidad con contexto de texto largo (hasta 7.991 tokens y 64 columnas nativas), con pesos en safetensors de 299 MB en fp32 y 150 MB en bf16, y con requisitos de codigo personalizado (`custom_code`) en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64`: `TriViewNumEncoder` (PLE-32 + codificacion `sin/cos/sign-log10` + valor legible a 3 cifras significativas) + empalme en capas 9/19 + Tabular Skip + FiLM |
| Parametros totales | 74.843.484 (74,84M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 7.991 tokens de texto (atencion global completa) y hasta 64 columnas nativas (`K <= 64`); compresion Perceiver para `K > 64` |
| Tipos de cuantizacion | No se documentan esquemas de cuantizacion en la informacion disponible; el autor reporta pesos fp32 (299 MB) y bf16 (150 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (atribucion obligatoria via fichero `NOTICE`) |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un encoder multimodal con dos vias principales: una torre de texto con atencion global completa y un codificador numerico de tres vistas (`TriViewNumEncoder`) que representa cada valor numerico mediante embeddings PLE-32, codificaciones trigonometricas y de signo-escala (`sin/cos/sign-log10`) y una representacion textual legible a tres cifras significativas. Las dos vias se fusionan mediante un empalme en las capas 9 y 19, un salto tabular (`Tabular Skip`) y modulacion FiLM, lo que permite que las interacciones texto-numero se resuelvan dentro del propio encoder en lugar de delegarse a un GBDT externo.

El entrenamiento se realizo por destilacion desde un profesor de 417M combinado con un `LightGBM` con validacion cruzada de 4 pliegues, sobre 549 "mundos" sinteticos, con un promedio de pesos tipo weight soup coseno tardio al 50/50. El modelo soporta multiples tipos de tarea con la misma arquitectura: clasificacion binaria, multiclase, ordinal, multietiqueta y regresion continua (con 64 bins y perdida HL-Gauss). Tambien admite un modo puro de texto (`K = 0`) sin columnas tabulares. No se documenta el numero exacto de tokens de entrenamiento ni el uso de RLHF/DPO, algo esperable en un encoder discriminativo.

## Capacidades

- Clasificacion binaria, multiclase, ordinal y multietiqueta sobre filas de tabla con texto asociado.
- Regresion continua sobre objetivos numericos (formulacion de 64 bins con HL-Gauss).
- Procesamiento conjunto de texto libre, variables numericas y variables categoricas en una sola pasada.
- Modo puro de texto (`K = 0`) para clasificacion de documentos sin columnas tabulares.
- Contexto de texto largo: hasta 7.991 tokens con atencion global completa.
- Tablas anchas: hasta 64 columnas nativas y compresion Perceiver por encima de ese umbral.
- Capacidad de capturar interacciones 2x2 entre modalidades (el autor reporta metricas especificas de "interaction skill").
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder discriminativo.

## Casos de uso

- Clasificacion de solicitudes en servicios financieros: combinar campos numericos (importe, plazo, ratio de deuda) con texto libre de descripcion para predecir riesgo o categoria, aprovechando las interacciones texto-numero que captura el `TriViewNumEncoder`.
- Scoring de leads y clientes en CRM: procesar filas con atributos categoricos (sector, pais), numericos (facturacion, antiguedad) y notas de texto libre, con regresion continua para estimar probabilidad de conversion.
- Moderacion y triaje de tickets de soporte: clasificacion multietiqueta de incidencias combinando el cuerpo del ticket (hasta 7.991 tokens) con metadatos tabulares como prioridad, producto o cliente.
- Microservicio de inferencia en CPU con SLA inferior a 100 ms: el autor reporta 83,6 ms por documento en CPU con `L=128` y `K=16`, lo que permite desplegar en contenedores sin GPU.
- Procesamiento por lotes de alto rendimiento en GPU: 1.335 documentos por segundo con `bf16` en una RTX 5090 a `L=512` y `K=16`, adecuado para reprocesar historicos tabulares completos.
- Deteccion de fraude o anomalias en transacciones: regresion sobre importes esperados y clasificacion simultanea de etiquetas de fraude usando columnas numericas y descripciones textuales.
- Prediccion de precios o demanda en comercio electronico: regresion continua sobre tablas de producto con titulo y descripcion textual mas atributos numericos (peso, stock, categoria).
- Fine-tuning economico por equipos pequenos: con 74,84M de parametros y licencia Apache-2.0, el ajuste fino cabe en una sola GPU de consumo y en presupuestos reducidos.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en la model card (no verificados de forma independiente).

| Evaluacion | Metrica | Valor |
|---|---|---|
| Sealed 29-Untouched-Table Real-World Multimodal Holdout (13 dominios) | Untouched 29-Table Mean (N=1.000, 3 semillas) | 47,28 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout (13 dominios) | Clasificacion (F1, N=1.000) | 49,10 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout (13 dominios) | Regresion (R2, N=1.000) | 43,24 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout (13 dominios) | Untouched 29-Table Mean (N=500, 3 semillas) | 43,27 |
| Suite completa 31 tablas | All 31-Table Mean (N=1.000, 3 semillas) | 46,04 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic | Classification Test Score (F1) | 76,88 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic | Classification 2x2 Interaction Skill | 15,08 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic | Regression Test R2 | 75,06 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic | Regression 2x2 Interaction Skill | 69,67 |

Tasa de victoria reportada por el autor (N=1.000, 29 tablas no tocadas): supera a `LightGBM` en 26/29 tablas (9/9 en regresion), a `LightGBM+TF-IDF` en 26/29, al hibrido GBDT con 4 pliegues OOF en 21/29 y al modelo solo de texto de 150M en 14/29.

Rendimiento de inferencia declarado:

| Escenario | Throughput |
|---|---|
| RTX 5090, bf16, `L=128`, `K=16` | 3.388 docs/s |
| RTX 5090, bf16, `L=512`, `K=16` | 1.335 docs/s |
| RTX 5090, bf16, `L=2048`, `K=16` | 226,5 docs/s |
| CPU, `L=128`, `K=16` | 83,6 ms/doc (12,0 docs/s) |

## Requisitos de hardware

- VRAM estimada: 299 MB en fp32 y 150 MB en bf16 solo para pesos; el consumo real dependera del tamano de lote y de la longitud de secuencia (hasta 7.991 tokens con atencion global completa).
- GPU recomendadas: el autor reporta mediciones en RTX 5090 con bf16; cualquier GPU con soporte bf16 y al menos 2-4 GB de VRAM efectiva deberia ser suficiente en inferencia por lotes moderados.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060 o superior), dado el tamano de 75M de parametros. Tambien funciona en CPU pura a 83,6 ms/doc.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo usa `custom_code` y la clase `lovetech_multimodal_classifier`). No se documenta soporte de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia estimada: 83,6 ms/documento en CPU con `L=128` y `K=16`; throughput de 1.335 docs/s en GPU a `L=512`.

## Comparativa con modelos similares

La propia model card incluye una tabla comparativa de la familia de LoveTech AI, con resultados declarados por el autor:

| Modelo | Parametros | Sealed 29 (1k / 500) | Cls (1k) | Reg R2 (1k) | GPU `L=512, K=16` | CPU `L=128, K=16` |
|---|---|---|---|---|---|---|
| `multimodal-classifier-large` | 417,1M | 49,02 / 45,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms |
| `multimodal-classifier-base` | 162,3M | 47,54 / 44,13 | 49,53 | 43,13 | 685 docs/s | 202,3 ms |
| `multimodal-classifier-small` (este) | 74,8M | 47,28 / 43,27 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms |
| `multimodal-classifier-tiny` | 35,7M | 45,50 / 42,94 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms |
| `multimodal-regressor-base` | 162,3M | 47,41 / 43,87 | 49,03 | 43,82 | 685 docs/s | 202,3 ms |

El autor tambien compara frente a alternativas no pertenecientes a su familia: supera a `LightGBM` en 26 de 29 tablas, a `LightGBM+TF-IDF` en 26 de 29 y un hibrido GBDT con 4 pliegues OOF en 21 de 29. No hay comparaciones publicadas frente a otros encoders multimodales de terceros (por ejemplo, TabPFN o modelos de tablas especificos), por lo que esos datos quedan como no disponibles.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index; no hay evaluacion independiente conocida.
- El modelo solo soporta ingles (`en`); cualquier tarea en castellano u otros idiomas requerira adaptacion o no esta soportada.
- Es un modelo discriminativo sin generacion de texto, tool calling ni capacidades de agente: no debe considerarse un sustituto de un LLM.
- Requiere codigo personalizado (`custom_code`) y `trust_remote_code=True` en transformers, lo que implica revisar el codigo del repo antes de ejecutarlo en entornos sensibles.
- La licencia Apache-2.0 exige atribucion mediante el fichero `NOTICE`; el uso comercial esta permitido si se cumple esa condicion.
- El autor afirma que no se usaron datasets de entrenamiento no comerciales, pero no se detalla la composicion completa del corpus de entrenamiento (549 "mundos" sinteticos), lo que limita la auditabilidad de sesgos.
- Con fines de regresion y clasificacion tabular de alta cardinalidad, las metricas de la suite sellada rondan 43-49 puntos, lo que sugiere un margen amplio de mejora y hace recomendable validar siempre contra un GBDT en el caso de uso concreto.
- El repo ocupa 0,3 GB y tiene 0 descargas y 0 likes en el momento de la consulta: es un modelo recien publicado (23 de diciembre de 2026) sin adopcion publica contrastada.
- No se documentan esquemas de cuantizacion ni integracion con runtimes de inferencia ligeros, lo que puede complicar el despliegue en entornos que no usen transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/multimodal-classifier-small
- Modelo base de la familia: https://huggingface.co/lovetech-ai/multimodal-classifier-base
- Modelo grande de la familia: https://huggingface.co/lovetech-ai/multimodal-classifier-large
- Modelo tiny de la familia: https://huggingface.co/lovetech-ai/multimodal-classifier-tiny
- Regresor base de la familia: https://huggingface.co/lovetech-ai/multimodal-regressor-base
- Fichero de atribucion de licencia (referenciado en la model card): `./NOTICE` en el repositorio del modelo.
