# lovetech-ai/multimodal-classifier-base

## Resumen

`lovetech-ai/multimodal-classifier-base` es un encoder multimodal de 162,27 millones de parámetros desarrollado por LoveTech AI para clasificación y regresión sobre tablas que combinan texto libre, variables numéricas y variables categóricas. Pertenece a la familia de encoders multimodales de la compañía, compuesta por cinco variantes (tiny, small, base, large y un regresor dedicado) que comparten la misma arquitectura `A6_tri_k64` y la misma API de preprocesado (`MultimodalTablePreprocessor`).

El modelo resuelve un problema concreto: los pipelines tabulares clásicos (LightGBM, TF-IDF + GBDT) no aprovechan bien las columnas de texto libre, mientras que los transformers de texto puro ignoran las señales numéricas y categóricas. Este encoder procesa las tres modalidades de forma conjunta en un único pase de atención, con soporte de hasta 7.991 tokens de texto y hasta 64 columnas nativas por tabla (con compresión tipo Perceiver por encima de ese ancho).

Su relevancia radica en la relación precisión/rendimiento: con 162 millones de parámetros ocupa 649 MB en fp32 y 325 MB en bf16, y declara 685 documentos por segundo en GPU con `L=512` y `K=16`. Está pensado como sustituto directo de pipelines de clasificación de la clase 150M tipo BERT o ModernBERT, así como de la propio `lovetech-ai/text-classifier-large` (incluso en modo texto puro con `K = 0`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64` (encoder con `TriViewNumEncoder`, splice de capas 11 y 22, Tabular Skip y FiLM) |
| Parametros totales | 162.265.180 (162,27 M) |
| Parametros activos | No aplica (no es MoE; todos los parametros son activos) |
| Longitud de contexto | Hasta 7.991 tokens de texto (atencion global completa) y K <= 64 columnas nativas (Perceiver para K > 64) |
| Tipos de cuantizacion | No disponible en la model card; el repositorio publica pesos safetensors en fp32 (`649 MB`) y bf16 (`325 MB`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (requiere atribucion mediante fichero `NOTICE`) |
| Formato de pesos | Safetensors (libreria `transformers`, codigo personalizado `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multimodal con atencion global completa. Los numeros pasan por una rama `TriViewNumEncoder` de tres vistas: embeddings PLE de 32 dimensiones, una vista trigonometrica/logaritmica (`sin/cos/sign-log10`) y una vista de valor legible con tres cifras significativas. El texto se codifica como stream de tokens y las categorias se incorporan como caracteristicas tabulares. La integracion entre streams se realiza mediante un splice de las capas 11 y 22, conexiones residuales tabulares (Tabular Skip) y modulacion FiLM. Para tablas de mas de 64 columnas se aplica compresion Perceiver.

En cuanto a entrenamiento, la model card declara que el modelo parte de `lovetech-ai/text-classifier-large` como inicializacion y se destila ortogonalmente tanto de un profesor neuronal de 417 millones de parametros como de un LightGBM con validacion out-of-fold de 4 pliegues, sobre un conjunto de 549 dominios o «mundos». La card afirma que no se emplearon conjuntos de datos de entrenamiento no comerciales. Soporta tareas de clasificacion binaria, multiclase, ordinal y multietiqueta, asi como regresion continua discretizada mediante HL-Gauss de 64 bins. No se especifica el numero exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no disponible).

## Capacidades

- Clasificacion tabular mixta (binaria, multiclase, ordinal, multietiqueta) sobre tablas con texto libre, numeros y categorias.
- Regresion continua sobre la misma entrada multimodal, mediante discretizacion HL-Gauss de 64 bins.
- Modo texto puro (`K = 0`), declarado como actualizacion estricta de `text-classifier-large` con +0,08 puntos de F1.
- Contexto de texto largo: hasta 7.991 tokens con atencion global completa.
- Tablas anchas: hasta 64 columnas nativas y compresion Perceiver para tablas mayores.
- Robustez declarada frente a parafraseo del texto (caida de 0,0005 segun la model card).
- API de preprocesado compartida `MultimodalTablePreprocessor` entre los cinco modelos de la familia.
- Procesamiento por lote de alta densidad en GPU y despliegue en CPU.
- No incluye generacion de texto, razonamiento autoregresivo, tool calling, agentes, vision ni audio.

## Casos de uso

- Clasificacion de formularios y solicitudes: en un flujo de atencion al cliente o seguros, el modelo recibe campos numericos (importe, antiguedad) y categorias (producto, region) junto al texto libre de la descripcion y devuelve la clase del ticket. Su ventana de 7.991 tokens permite incluir historicos de conversacion sin truncar.
- Deteccion de fraude con senales mixtas: las vistas numericas `PLE-32` y `sin/cos/sign-log10` conservan magnitud y signo de importes y ratios, lo que permite clasificar transacciones con importes extremos y texto explicativo asociado en un solo modelo.
- Regresion de valor o precio en marketplaces: la cabecera de regresion con HL-Gauss de 64 bins estima variables continuas (valoracion, precio recomendado) usando texto del anuncio, metadatos numericos y categorias.
- Scoring de leads en marketing: con 685 documentos por segundo en GPU (`L=512`, `K=16`), basta un nodo para puntuar millones de registros al dia combinando notas de CRM, importe de operacion y sector.
- Priorizacion de revisiones y moderacion: clasificacion multietiqueta sobre texto libre de denuncias mas campos como antiguedad del usuario, contador de reportes y categoria de producto.
- Migracion sin regresion de pipelines BERT existentes: el modelo declara ser sustituto directo de `text-classifier-large` con mejora en texto puro (`K = 0`), lo que reduce el coste de salida si la mayoria del trafico entrante no tiene columnas tabulares.
- Inferencia en microservicios de CPU: con 202,3 ms por documento en CPU (`L=128`, `K=16`), es viable en servicios sin GPU cuando el volumen no justifica aceleracion.
- Microservicios de baja latencia en borde: la variante `tiny` de la familia ejecuta en ~33 ms por documento en CPU; `base` actua como escalon intermedio cuando se necesita mas precision con coste contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (ninguno verificado por terceros; `verified: false`).

| Evaluacion | Tarea | Dato evaluado | Valor | Tipo |
|---|---|---|---|---|
| Conjunto sellado de 29 tablas intactas (13 dominios) | Clasificacion tabular | Media 29 tablas intactas (N=1.000, 3 semillas) | 47,54 | Metrica propia |
| Conjunto sellado de 29 tablas intactas | Clasificacion tabular | Clasificacion 29 tablas intactas (N=1.000) | 49,53 | F1 |
| Conjunto sellado de 29 tablas intactas | Clasificacion tabular | Regresion 29 tablas intactas (N=1.000) | 43,13 | R2 |
| Conjunto sellado de 29 tablas intactas | Clasificacion tabular | Media 29 tablas intactas (N=500, 3 semillas) | 44,13 | Metrica propia |
| Conjunto sellado de 31 tablas | Clasificacion tabular | Media 31 tablas (N=1.000, 3 semillas) | 45,93 | Metrica propia |
| Diagnostico contrafactual de 36 mundos (industrias no vistas) | Clasificacion tabular | Score de test de clasificacion | 82,53 | F1 |
| Diagnostico contrafactual de 36 mundos | Clasificacion tabular | Habilidad de interaccion 2x2 de clasificacion | 40,23 | Metrica propia |
| Diagnostico contrafactual de 36 mundos | Clasificacion tabular | R2 de test de regresion | 78,29 | R2 |
| Diagnostico contrafactual de 36 mundos | Clasificacion tabular | Habilidad de interaccion 2x2 de regresion | 73,23 | Metrica propia |

Tasas de victoria declaradas por el autor (N=1.000, 29 tablas intactas): vence a LightGBM en 24/29 tablas (9/9 en regresion), a LightGBM + TF-IDF en 25/29, a un hibrido GBDT de 4 pliegues en 21/29 y a un modelo solo-texto de 150M en 18/29.

Rendimiento de inferencia declarado por el autor (K=16):

| Hardware | Configuracion | Rendimiento |
|---|---|---|
| RTX 5090 (bf16) | L=128 | 2.608 docs/s |
| RTX 5090 (bf16) | L=512 | 685 docs/s |
| RTX 5090 (bf16) | L=2.048 | 123,5 docs/s |
| CPU | L=128 | 202,3 ms/doc (4,9 docs/s) |

## Requisitos de hardware

- Pesos: 649 MB en fp32 y 325 MB en bf16. Con `K = 16` y `L = 512` la memoria de activaciones es reducida, por lo que el modelo cabe comodamente en cualquier GPU consumer de 8 GB o mas; en cuantizaciones de 8 bits o 4 bits el peso baja por debajo de 200 MB, aunque la model card no publica cuantizaciones oficiales (no disponible).
- GPU recomendadas: RTX 5090 es la referencia declarada por el autor con 2.608 docs/s en bf16 a `L=128`; una A100, H100 o H200 escala el throughput en funcion de congestión de batch y ancho de banda de memoria.
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080 y similares con holgura. Para CPU, el modelo ejecuta a 4,9 docs/s con `L=128`.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repo incluye `custom_code`). No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF (no disponible).
- Latencia y throughput: los valores anteriores son declarados por el autor; la latencia por documento en CPU con `L=128` es de 202,3 ms y el throughput en GPU RTX 5090 con bf16 a `L=512` es de 685 docs/s.

## Comparativa con modelos similares

Miembros de la misma familia, datos declarados por el autor:

| Modelo | Parametros activos | Media 29 tablas (N=1.000) | Cls F1 (N=1.000) | Reg R2 (N=1.000) | GPU (L=512, K=16) | CPU (L=128, K=16) | Licencia |
|---|---|---|---|---|---|---|---|
| `multimodal-classifier-large` | 417,1 M | 49,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms | Apache-2.0 |
| `multimodal-classifier-base` | 162,3 M | 47,54 | 49,53 | 43,13 | 685 docs/s | 202,3 ms | Apache-2.0 |
| `multimodal-classifier-small` | 74,8 M | 47,28 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms | Apache-2.0 |
| `multimodal-classifier-tiny` | 35,7 M | 45,50 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms | Apache-2.0 |
| `multimodal-regressor-base` | 162,3 M | 47,41 | 49,03 | 43,82 | 685 docs/s | 202,3 ms | Apache-2.0 |

Frente a alternativas de clase 150M de texto puro (BERT, ModernBERT) o a GBDT clasicos (LightGBM, LightGBM + TF-IDF), el autor declara las tasas de victoria citadas en la seccion de benchmarks. No se dispone de resultados de terceros ni de comparaciones con modelos como DeBERTa o XGBoost en los datos proporcionados (no disponible).

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y figuran con `verified: false`. Las cifras absolutas del conjunto sellado (media 47,54; F1 49,53; R2 43,13) proceden de metricas propias de LoveTech AI, no de tareas estandar como MMLU o GLUE.
- Trafico de tren inferior: F1 de 49,53 en el conjunto sellado frente a 82,53 en el diagnostico contrafactual, y habilidad de interaccion 2x2 de clasificacion de solo 40,23. El rendimiento en tablas reales de dominios nuevos es considerablemente menor que en el diagnostico sintetico.
- Solo soporta ingles (`en`). Cualquier texto en castellano se procesara como entrada no entrenada.
- Requiere `trust_remote_code` por el codigo personalizado `lovetech_multimodal_classifier`; en entornos de produccion conviene auditar el codigo del repositorio antes de cargarlo.
- Licencia Apache-2.0 con atribucion obligatoria mediante el fichero `NOTICE`. Es compatible con uso comercial, pero hay que conservar los avisos.
- La model card no documenta sesgos, tasas de alucinacion, comportamiento fuera de distribucion mas alla de lo citado, ni procedimiento de calibracion de probabilidades.
- No se publican cuantizaciones GGUF ni oficiales de 8 o 4 bits: si se necesita despliegue en CPU cuantizado, habra que generarlo por cuenta propia sin garantia del autor.
- El modelo no genera texto ni ejecuta tool calling: es estrictamente un encoder de clasificacion y regresion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/multimodal-classifier-base
- Variante grande: https://huggingface.co/lovetech-ai/multimodal-classifier-large
- Variante pequena: https://huggingface.co/lovetech-ai/multimodal-classifier-small
- Variante minima: https://huggingface.co/lovetech-ai/multimodal-classifier-tiny
- Regresor dedicado: https://huggingface.co/lovetech-ai/multimodal-regressor-base
- Fichero de atribucion NOTICE: https://huggingface.co/lovetech-ai/multimodal-classifier-base/blob/main/NOTICE
