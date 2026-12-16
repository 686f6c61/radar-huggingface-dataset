# ml-intern-internal/ml-eval-arxiv-long-docs-d799ca-r0

## Resumen

`ml-intern-internal/ml-eval-arxiv-long-docs-d799ca-r0` es un modelo de clasificación de texto basado en `distilbert-base-uncased` que clasifica articulos de arXiv en 11 categorias tematicas (math.AC, cs.CV, cs.AI, cs.SY, math.GR, cs.CE, cs.PL, cs.IT, cs.DS, cs.NE y math.ST) a partir de su texto completo. Lo publica la organizacion `ml-intern-internal` como resultado de un pipeline automatizado de evaluacion (tag `ml-eval`) y esta pensado para el dataset `ccdv/arxiv-classification`, donde todos los documentos superan los 4.000 tokens.

La aportacion tecnica es el mecanismo de chunk-mean: el documento se divide en fragmentos de 512 tokens, cada fragmento se codifica con DistilBERT, se aplica masked-mean pooling sobre los embeddings de tokens y luego un mean pooling sobre los vectores de fragmento para obtener un unico vector de documento que alimenta una cabeza lineal de clasificacion. La clase empaquetada (`modeling_chunk_mean.py`, cargada con `trust_remote_code=True`) implementa ese pooling internamente, de modo que acepta entradas de longitud arbitraria sin truncar el prefijo.

Es relevante ahora porque ataca un cuello de botella clasico de los modelos encoder con limite de 512 tokens: la clasificacion de documentos largos. Sin embargo, el propio autor declara que **todavia no hay pesos entrenados publicados** en el repositorio; lo que se distribuye es el script `train.py` y la definicion del modelo, con las metricas pendientes de completar cuando termine el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) con chunk-mean pooling y cabeza lineal de clasificacion |
| Parametros totales | no disponible (heredados de distilbert-base-uncased, ~66 M; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento; sin limite en el documento completo gracias al chunk-mean |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el tokenizer base es `uncased` en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se han publicado pesos; el codigo espera el formato de `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased` como encoder. Cada documento se trocea en fragmentos de 512 tokens con el tokenizer de DistilBERT. Durante el entrenamiento se codifican 8 fragmentos muestreados aleatoriamente por documento en cada paso; de cada fragmento se obtiene un vector mediante masked-mean pooling de los embeddings de tokens, y esos vectores de fragmento se promedian para formar un vector de documento que se clasifica con una cabeza lineal sobre 11 clases. El entrenamiento previsto es de 2 epocas con un tamano de batch efectivo de 16 documentos.

En evaluacion se codifican y promedian **todos** los fragmentos del documento, de forma que la puntuacion refleja el texto completo y no un prefijo truncado. El dataset de entrenamiento es `ccdv/arxiv-classification` (config `default`), en el que todos los documentos superan los 4.000 tokens. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste supervisado clasico de clasificacion. El script `train.py` incluido en el repositorio es autocontenido: carga el dataset, tokeniza, entrena, evalua en validacion y test, registra metricas en un dashboard de trackio y sube el modelo entrenado al repositorio.

## Capacidades

- Clasificacion de texto multietiqueta-simple (una etiqueta por documento) en 11 categorias de arXiv: math.AC, cs.CV, cs.AI, cs.SY, math.GR, cs.CE, cs.PL, cs.IT, cs.DS, cs.NE y math.ST.
- Procesamiento de documentos largos sin truncado: el chunk-mean interno permite pasar el texto completo aunque exceda los 512 tokens del encoder.
- Inferencia con la API estandar de `transformers` para `text-classification`, con la salvedad de que requiere `trust_remote_code=True` para cargar `modeling_chunk_mean.py`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un clasificador.
- Capacidades multilingues: no disponibles; el backbone y el tokenizer estan orientados a ingles.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Triaje de articulos cientificos en repositorios internos: dado un PDF convertido a texto, el modelo asigna la categoria arXiv en una sola pasada sobre el documento completo, lo que evita perder informacion de las secciones finales (experimentos, conclusiones) que un encoder truncado a 512 tokens descartaria.
- Enrutamiento de revision por pares: al recibir un manuscrito, el clasificador sugiere el area tematica para asignar revisores con la especialidad adecuada, aprovechando que el pooling sobre todos los fragmentos captura senal de todo el texto.
- Indexacion y busqueda facetada en bibliotecas digitales: etiquetar automaticamente corpus historicos de preprints para construir filtros por categoria sin anotacion manual.
- Deteccion de deriva tematica en un corpus: ejecutar el clasificador sobre lotes periodicos de articulos y comparar la distribucion de etiquetas para identificar cambios en la produccion cientifica de una institucion.
- Filtrado previo en pipelines de datos de entrenamiento: descartar o separar documentos de dominios concretos (por ejemplo, cs.PL frente a math.ST) antes de alimentar un modelo mayor, reduciendo coste de curacion.
- Clasificacion de documentacion tecnica interna: el mismo esquema chunk-mean sirve para textos largos de cualquier dominio (informes, actas, manuales) si se reentrena la cabeza lineal con etiquetas propias.
- Evaluacion comparativa de metodos de clasificacion de documentos largos: el repositorio incluye el script de entrenamiento y evaluacion, por lo que sirve como baseline reproducible frente a enfoques con attention lineal o jerarquicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de accuracy y macro-F1 de validacion y test se incluiran cuando finalice el entrenamiento; en el momento de la consulta no hay pesos ni metricas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del backbone DistilBERT (~66 M de parametros) el modelo cabe holgadamente en menos de 1 GB en fp32, aunque el coste crece con el numero de fragmentos por documento.
- GPU recomendadas: el autor indica que el entrenamiento completo tarda aproximadamente 1 hora en una GPU de clase A10G; para inferencia son suficientes GPUs consumer (RTX 3060, RTX 4090) o incluso CPU para documentos moderados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas; no hay datos oficiales de requisitos minimos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; el pipeline `text-classification` de Hugging Face es compatible segun los tags (`endpoints_compatible`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que en general no estan orientados a este tipo de clasificador con pooling personalizado.
- Latencia y throughput: no disponibles. El coste de inferencia escala linealmente con el numero de fragmentos de 512 tokens del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-eval-arxiv-long-docs-d799ca-r0` | no disponible (~66 M heredados de DistilBERT) | 512 por fragmento, ilimitado por chunk-mean | Clasificacion arXiv (11 clases) | apache-2.0 | Codigo y script; sin pesos publicados |
| `distilbert-base-uncased` | ~66 M | 512 tokens | Clasificacion generica (requiere fine-tuning) | apache-2.0 | Pesos publicados |
| `bert-base-uncased` | ~110 M | 512 tokens | Clasificacion generica (requiere fine-tuning) | apache-2.0 | Pesos publicados |
| Longformer / BigBird | ~110-130 M | 4.096 tokens (con attention dispersa) | Clasificacion de documentos largos | apache-2.0 | Pesos publicados |

La ventaja diferencial frente a un DistilBERT estandar es que no trunca el documento: el chunk-mean permite cubrir el texto completo con un coste computacional proporcional a la longitud, a cambio de perder las interacciones de atencion entre fragmentos lejanos, que si conservan las arquitecturas de attention dispersa como Longformer o BigBird.

## Limitaciones y advertencias

- **No hay pesos entrenados publicados**: el repositorio contiene el script de entrenamiento y la definicion del modelo, pero no un checkpoint listo para usar; cualquier uso en produccion exige ejecutar `train.py` primero.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio (`modeling_chunk_mean.py`); conviene auditar el archivo antes de cargarlo en entornos sensibles.
- El chunk-mean descarta las interacciones de atencion entre fragmentos: la informacion de secciones muy separadas solo se combina mediante promedios, lo que puede degradar la clasificacion en documentos donde la evidencia decisiva depende de relaciones a larga distancia.
- El muestreo aleatorio de 8 fragmentos por paso durante el entrenamiento introduce varianza en el gradiente y puede infrarrepresentar secciones cortas pero informativas.
- El backbone y el tokenizer estan orientados a ingles; el rendimiento en otros idiomas no esta documentado.
- Sesgos conocidos: no disponibles; al heredar de DistilBERT y entrenarse sobre arXiv, el modelo refleja la distribucion tematica y estilistica de ese corpus y puede generalizar mal fuera de el.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en documentos ambiguos o interdisciplinares.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion y sin garantias; el dataset `ccdv/arxiv-classification` tiene sus propias condiciones que deben revisarse por separado.
- No se documentan metricas, curvas de calibracion ni evaluacion por clase, por lo que no es posible valorar el rendimiento real antes de ejecutar el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-d799ca-r0
- Dataset de entrenamiento: https://huggingface.co/datasets/ccdv/arxiv-classification
- Dashboard de seguimiento (trackio): https://huggingface.co/spaces/ml-intern-internal/arxiv-long-docs-classifier-trackio
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Referencia citada en la dataset card: He et al., "Long Document Classification From Local Word Glimpses via Recurrent Attention Learning", IEEE Access 2019, doi:10.1109/ACCESS.2019.2913828
- Resultado de busqueda web sin relacion con el modelo (descartado): https://fr.wikipedia.org/wiki/ML
