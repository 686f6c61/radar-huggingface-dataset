# lovetech-ai/schema-matcher-base

## Resumen

`lovetech-ai/schema-matcher-base` es un modelo neuronal de *schema matching* (emparejamiento de esquemas y columnas) para datos tabulares, desarrollado por LoveTech AI. Parte del codificador multilingue `Alibaba-NLP/gte-multilingual-base` y anade una cabeza de atencion axial 2D con memoria de historial condicionada por conflictos, de modo que compara simultaneamente filas y columnas de dos tablas para decidir que columnas son equivalentes. El resultado es un modelo de 307,16 millones de parametros con licencia Apache-2.0 y soporte declarado para 17 idiomas.

El problema que resuelve es el de la integracion de datos: al unir tablas de fuentes distintas (catalogo de producto, registros clinicos, portales estadisticos) hay que identificar que columna de la tabla A corresponde a que columna de la tabla B, con nombres heterogeneos, idiomas distintos o incluso sin cabeceras. El autor publica resultados sobre los 551 escenarios oficiales del benchmark Valentine, sobre armonizacion biomedica Magneto/GDC y sobre conjuntos de prueba sinteticos y reales fuera de distribucion, con hasta un 99,42 % de precision en modo de aplicacion automatica a umbral 0,90.

Es relevante ahora por dos motivos practicos: rinde por delante de los metodos clasicos del benchmark Valentine (COMA, Similarity Flooding, Jaccard-Levenshtein) declarados por el propio autor, y su tamano (307 millones de parametros, repositorio de 1,2 GB) permite desplegarlo en una sola GPU, incluida una GPU de consumo en cuantizacion de 4 a 8 bits, si se genera la version cuantizada. La ficha se limita a los datos publicados por el autor; no se han publicado resultados de benchmarks verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion axial 2D y memoria de historial condicionada por conflictos (`gated_xattn`), construida sobre el codificador `Alibaba-NLP/gte-multilingual-base` |
| Parametros totales | 307.164.897 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor no publica versiones cuantizadas; al ser pesos safetensors de PyTorch, caben cuantizaciones de 8 y 4 bits en carga) |
| Idiomas soportados | 17 idiomas declarados: en, de, fr, es, pt, it, nl, sv, da, nb, pl, tr, ru, ar, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch safetensors (repositorio de 1,2 GB) |

Otros metadatos: `library_name: pytorch`, `pipeline_tag: tabular-classification`, modelo base `Alibaba-NLP/gte-multilingual-base` con fine-tuning. Repositorio creado el 23 de diciembre de 2026 y actualizado el 25 de diciembre de 2026. Descargas registradas en el Hub en el momento de la consulta: 19.

## Arquitectura y entrenamiento

El modelo hereda el codificador multilingue `gte-multilingual-base` (Alibaba-NLP) y lo reentrena para una tarea de emparejamiento estructural. Las etiquetas del repositorio indican atencion axial (`axial-attention`), una cabeza de emparejamiento basada en Sinkhorn (`sinkhorn`, matriz de transporte para asignacion 1:1) y una memoria de historial con compuerta cruzada (`gated_xattn`) que recibe los mapeos previos. Esta memoria es la que permite, segun el autor, evitar la repeticion ciega de enlaces obsoletos: en el reto `slot_history` de 4.608 oportunidades de conflicto, la tasa de repeticion de un mapeo caducado es del 0,00 %, frente al 100 % de repeticion ciega que el autor atribuye a los sesgos escalares de historial.

El entrenamiento combina datos tabulares permisivos de fuentes abiertas con pares sinteticos y aplica, segun la model card, un muro de contaminacion estricto para que no haya solapamiento con los conjuntos de evaluacion: Valentine (ChEMBL, TPC-DI, OpenData, Wikidata y Magellan) declarado con 0 % de solapamiento de entrenamiento, y Magneto GDC (10 estudios de cancer, 165 columnas fuente mapeadas contra 736 columnas diana). No se publica el numero de tokens, la composicion exacta del corpus ni si se empleo RLHF o DPO. Tampoco se especifica la longitud de contexto efectiva ni la dimension de los embeddings producidos.

## Capacidades

- Emparejamiento 1:1 de columnas entre esquemas tabulares: el autor declara precision del 87,58 % y exhaustividad del 83,25 % en la metrica Hard 1:1 F1 del benchmark Valentine.
- Emparejamiento basado solo en valores (`values-only`), sin cabeceras de la tabla origen: 84,60 % de F1 declarado.
- Asignacion probabilistica por Sinkhorn, que produce una distribucion de correspondencia entre columnas y hace posible la reasignacion global en lugar de la coincidencia independiente.
- Calibrada para aplicacion automatica: 99,42 % de precision en tablas no vistas de Valentine con umbral 0,90, y 99,96 % de exhaustividad al 99 % de precision en 8.224 pares sinteticos de calibracion (ECE de 0,0066).
- Multilingue: 17 idiomas, con resultados declarados de 92,00 % de F1 en emparejamiento sueco-ingles en zero-shot.
- Memoria de historial con deteccion de conflictos: evita reaprovechar enlaces antiguos cuando la evidencia actual contradice el historial.
- Integracion sobre el dominio biomedico con Magneto/GDC (MRR de 0,6445 y Rec@5 de 0,7758).
- No se declara soporte de tool calling, function calling, modo de razonamiento explicito (etiquetas think), vision, audio ni capacidad conversacional: es un modelo de puntuacion de correspondencias, no un generador de texto.

## Casos de uso

- Integracion de catalogos de producto en comercio electronico: al fusionar el catalogo de un proveedor con el maestro de la empresa, el modelo empareja atributos como "color" o "ancho" aunque el nombre venga en otro idioma o con abreviaturas, gracias al codificador multilingue gte y a la asignacion Sinkhorn 1:1.
- Armonizacion de datos clinicos entre estudios: el flujo de Magneto GDC (10 estudios de cancer, 165 columnas fuente a 736 columnas diana GDC) es reproducible con el modelo para ordenar candidatos y despues revisar manualmente solo los de baja confianza, dados su MRR de 0,6445 y su Rec@5 de 0,7758.
- Canalizacion hacia almacenamiento y ETL: integrado como paso previo a dbt o Airflow, el modelo propone el mapeo columna a columna y, con el umbral 0,90, aplica automaticamente los enlaces de alta confianza (99,42 % de precision declarada) dejando en cola solo el resto.
- Catalogos estadisticos y portales publicos: con 92,00 % de F1 en pares reales sueco-ingles de PxWeb, es util para unificar tablas de institutos estadisticos en distintos idiomas antes de cargarlas en un data warehouse.
- Unificacion de esquemas en federacion de bases de datos de investigacion: para bases con decenas de tablas y cabeceras inconsistentes, la comparacion axial de dos tablas por ejecucion evita la expansion combinatoria que tienen los metodos clasicos del benchmark Valentine.
- Tablas sin cabeceras de origen: con un 84,60 % de F1 declarado en modo solo-valores, sirve para recuperar correspondencias cuando la tabla origen pierde los nombres de columna (exportaciones, ficheros legados, volcados).
- Aplicacion agentica: el modelo no conversa, pero su salida ordenada por probabilidad puede alimentar un agente de integracion que inicie un paso de aclaracion con el usuario por cada emparejamiento por debajo del umbral.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el `model-index` de la model card; ninguno figura como verificado de forma independiente.

| Evaluacion | Metricas declaradas |
|---|---|
| Valentine (551 tareas oficiales, 0 % solapamiento de entrenamiento) | Hard 1:1 F1 = 0,8536 (precision 0,8758, exhaustividad 0,8325); Recall@GT oficial con Sinkhorn P = 0,8079; precision en aplicacion automatica (tau=0,90) = 0,9942 |
| Magneto GDC (10 estudios de cancer, 165 columnas fuente a 736 dianas) | MRR = 0,6445; Recall@1 = 0,5333; Recall@5 = 0,7758 |
| Zero-shot sueco-ingles (508 pares reales PxWeb, CC-BY-4.0) | Hard 1:1 F1 (tau=0,01) = 0,9200 |
| Holdout real OOD de empresa, sector civic y cientifico (792 pares no-WDC) | Hard 1:1 F1 (tau=0,40) = 0,9371 |
| Suite sintetica permisiva (61.468 pares): en distribucion (13.244 pares) | F1 = 0,9996 |
| Suite sintetica: dominios no vistos (20.000 pares) | F1 = 0,9887 |
| Suite sintetica: personas e idiomas no vistos (20.000 pares) | F1 = 0,9438 |
| Suite sintetica: solo valores, sin cabeceras (F1) | F1 = 0,8460 |
| Reto `slot_history` (576x6, menor es mejor) | Tasa de repeticion de historial obsoleto = 0,0000 (0 de 4.608) |

Comparaciones declaradas por el autor sobre Valentine completo (551 tareas):

| Modelo | Recall@GT oficial | Hard 1:1 F1 |
|---|---|---|
| `lovetech-ai/schema-matcher-base` | 80,79 % | 85,36 % |
| COMA (Schema + Instances), TU Delft | +13,0 pts inferior | +28,0 pts inferior |
| COMA (Schema-Only), TU Delft | +15,3 pts inferior | +14,9 pts inferior |
| Similarity Flooding, TU Delft | +27,3 pts inferior | +29,0 pts inferior |
| Jaccard-Levenshtein, TU Delft | +41,5 pts inferior | +29,9 pts inferior |
| Distribution-Based, TU Delft | +46,2 pts inferior | +48,7 pts inferior |
| `Alibaba-NLP/gte-multilingual-base` congelado | +39,8 pts inferior | +21,7 pts inferior |

Desglose por escenario de Valentine declarado por el autor: Unionable 89,7 %, Joinable 88,3 %, View-Unionable 73,9 %, Semantically-Joinable 72,5 % y Magellan 100,0 %.

## Requisitos de hardware

- Parametros y tamano: 307,16 millones de parametros en safetensors; el repositorio ocupa 1,2 GB (mas que los 1,23 GB de peso bruto en fp32, por lo que el repo incluye activos adicionales).
- VRAM estimada en inferencia (calculo no publicado por el autor): del orden de 1,5 a 2 GB en fp16, aproximadamente 1 GB en 8 bits y alrededor de 0,7 GB en 4 bits, mas el sobrecoste de los tensores activos al puntuar bloques de filas de dos tablas. No hay cifra oficial de memoria.
- GPU recomendadas: no declaradas por el autor. Por tamano, el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 u RTX 4090 sin cuantizar; para lotes grandes de pares de tablas o mayor exhaustividad en la matriz de asignacion conviene una A100 u H100.
- Opciones de despliegue: el repo es `pytorch` con safetensors y no publica versiones GGUF ni ONNX, por lo que llama.cpp y Ollama no lo soportan de forma directa. El despliegue natural es un script PyTorch propio o un servidor de inferencia que cargue el checkpoint; TGI no cubre la tarea de emparejamiento de tablas sin adaptacion.
- Latencia y throughput: no disponibles. La tarea implica calcular embeddings por columna y una matriz de asignacion Sinkhorn por par de tablas, cuya coste crece con el numero de columnas de cada tabla; no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idioma | Licencia | Rendimiento en Valentine |
|---|---|---|---|---|---|
| `lovetech-ai/schema-matcher-base` | Encoder con atencion axial y Sinkhorn | 307,16 M | 17 idiomas | Apache-2.0 | 85,36 % F1 y 80,79 % Recall@GT (declarado por el autor) |
| `Alibaba-NLP/gte-multilingual-base` | Codificador de embeddings multilingue | No disponible en la fuente | Multilingue | Apache-2.0 | 39,8 pts menos de Recall@GT y 21,7 pts menos de F1 (declarado por el autor) |
| COMA (Schema + Instances), TU Delft | Metodo clasico de emparejamiento de esquemas | No aplica (algoritmo) | No aplica | No disponible en la fuente | 13,0 pts menos de Recall@GT y 28,0 pts menos de F1 (declarado por el autor) |
| Jaccard-Levenshtein | Heuristica lexica | No aplica | No aplica | No disponible en la fuente | 41,5 pts menos de Recall@GT y 29,9 pts menos de F1 (declarado por el autor) |

No se dispone de datos de otros modelos neuronales de *schema matching* comparables en la informacion proporcionada; la comparativa con alternativas neuronales queda como no disponible.

## Limitaciones y advertencias

- Todos los numeros de rendimiento proceden del autor y figuran como no verificados en el propio `model-index`. Las comparativas con COMA, Similarity Flooding, Jaccard-Levenshtein y Distribution-Based se presentan como diferencias relativas, sin la fuente del sistema de referencia.
- Los conjuntos sinteticos de evaluacion (61.468 pares) estan generados por el propio autor, por lo que los valores cercanos a 1 (0,9996 en distribucion) deben leerse como evidencia de ajuste al generador, no como rendimiento real.
- El rendimiento en escenarios de Valentine mas exigentes baja de forma notable: View-Unionable 73,9 % y Semantically-Joinable 72,5 %, frente al 100 % declarado en Magellan. En dominios con relaciones semanticas no lexicales conviene revision humana.
- Con modelos de 307 millones de parametros el riesgo de alucinacion se traslada al emparejamiento: un enlace incorrecto aplicado automaticamente puede corromper una unificacion de datos. La recomendacion operativa es usar el umbral alto (tau=0,90) solo para auto-aplicacion y revisar el resto.
- Sesgos concretos: no se publican analisis de sesgo por tipo de tabla, dominio sectorial ni idioma. El zero-shot sueco-ingles se evalua con 508 pares, una muestra pequena.
- Longitud de contexto y numero maximo de columnas por tabla no estan documentados; no hay garantia publicada sobre el comportamiento con esquemas muy anchos.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el autor declara que el entrenamiento uso solo datos permisivos, sin auditabilidad publica del corpus ni del muro de contaminacion mencionado.
- No es un modelo generativo: no responde preguntas, no redacta y no admite tool calling; integrarlo en un flujo agentico exige logica externa.
- Repositorio joven (creado en diciembre de 2026) con 19 descargas y 0 likes en el momento de la consulta: sin base comunitaria de incidencias ni soporte contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/schema-matcher-base
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Benchmark Valentine (TU Delft), citado en la model card: no disponible como URL en la informacion proporcionada
- Benchmark Magneto GDC, citado en la model card: no disponible como URL en la informacion proporcionada
- Imagen del benchmark en el repositorio: assets/benchmark_valentine.png (ruta relativa dentro del repo de Hugging Face)
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada
