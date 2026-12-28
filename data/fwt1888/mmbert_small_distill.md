# fwt1888/mmbert_small_distill

## Resumen

`fwt1888/mmbert_small_distill` es un encoder ModernBERT destilado y publicado por el usuario fwt1888 en Hugging Face el 28 de diciembre de 2026. Deriva del modelo base `jhu-clsp/mmBERT-small` (desarrollado por el grupo JHU-CLSP de la Universidad Johns Hopkins) y conserva 7 de sus capas, seleccionadas de forma no uniforme (capas 0, 4, 8, 12, 16, 19 y 21), con un tamaño oculto de 384 y una longitud maxima de posiciones de 8192 tokens.

El objetivo de la destilacion es reducir el coste de inferencia del encoder manteniendo la informacion que el modelo base captura, de modo que pueda desplegarse en entornos con restricciones de VRAM o latencia. El proceso se realizo sobre 272.151 textos (283.594 muestras) durante 3 epocas y 13.296 pasos, con learning rate 2e-5, batch global 64 y batch micro 16.

Es relevante porque el repositorio contiene unicamente el encoder base, sin cabezas de clasificacion especificas de tarea: los pesos son un punto de partida para fine-tuning downstream (clasificacion, ner, retrieval) con el codigo de `transformers`, y el repositorio pesa aproximadamente 0,5 GB en precision float32. No hay informacion de benchmarks, licencia ni idiomas en la model card publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, `ModernBertModel`) |
| Parametros totales | no disponible (hidden size 384, 7 capas, contexto 8192) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (max position embeddings) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, float32) |
| Modelo base | `jhu-clsp/mmBERT-small` |
| Capas conservadas | 0, 4, 8, 12, 16, 19, 21 (7 capas) |
| Hidden size | 384 |
| Subcarpeta de pesos | `270k_distilled/` |
| Tokenizer | heredado del modelo base |
| Tamano del repositorio | ~0,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT, con representacion de embeddings, atencion bidireccional y MLPs residuales al estilo BERT, pero con las innovaciones propias de ModernBERT (posiblemente atencion rotatoria y activaciones GeGLU, dado que la arquitectura es ModernBertModel). La destilacion se realizo eliminando capas del modelo base: se conservan las capas 0, 4, 8, 12, 16, 19 y 21, lo que reduce el numero total de capas respecto al `jhu-clsp/mmBERT-small` original. La dimensionalidad oculta se mantiene en 384.

El entrenamiento de destilacion usó 272.151 textos (283.594 muestras) durante 3 epocas, 13.296 pasos, learning rate 2e-5, batch global 64, batch micro 16 y semilla 42. La model card no especifica si se emplearon tecnicas de RLHF, DPO ni la composicion del dataset de destilacion. Tampoco hay innovaciones tecnicas adicionales documentadas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de representaciones de texto (embeddings de fino a 8192 tokens) para clasificacion, regresion y recuperacion de informacion mediante fine-tuning de una cabeza tower.
- Comprension contextual bidireccional con ventana de 8192 tokens, adecuada para documentos largos (articulos, informes, contratos).
- Soporte de fine-tuning para tareas clasicas de NLP: clasificacion de secuencias, token classifciation (ner), question answering extractivo y sentence similarity.
- Capacidades multilingues: no disponibles en la documentacion (aunque el modelo base `mmBERT` sugiere cobertura multilingue, el autor no lo declara).
- Tool calling / function calling: no documentado y no esperado en un encoder sin cabeza generativa.
- Agentes y razonamiento multi-paso: no aplica; el modelo es un encoder, no un chat model.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Clasificacion de documentos largos: el modelo puede recibir textos de hasta 8192 tokens de una sola pasada y clasificarlos tras fine-tuning de una cabeza lineal; la ventana larga elimina la necesidad de trocear y agregar.
- Recuperacion de pasajes y reranking: servir como encoder para generar embeddings y construir un sistema de busqueda semantica o un re-ranker ligero gracias a su tamaño reducido y al formato safetensors compatible con `transformers`.
- NER en textos largos: con una cabeza de token classification, detectar entidades en articulos o expedientes sin segmentacion previa, apoyandose en el contexto completo de 8192 tokens.
- Evaluacion de calidad y moderacion de contenido: clasificar comments, tickets o reseñas en lote; el modelo destilado reduce el coste de inferencia en CPU o GPU de gama baja.
- Analisis de contratos y textos legales: clasificar clausulas o extraer relaciones en documentos extensos, aprovechando que el encoder maneja la longitud completa con un presupuesto de memoria moderado.
- Pipeline de preprocesado en producción: generar embeddings de features para modelos downstream (recomendación, clustering, búsqueda híbrida) en entornos donde no cabe un encoder grande.
- Base para distilacion adicional o fine-tuning especifico de dominio: al estar publicado solo el encoder y con pesos float32, puede adaptarse a un dominio concreto y luego cuantizarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (forward pass, batch 1, secuencia 512–1024): aproximadamente 0,5–1,0 GB en float32; alrededor de 0,25–0,5 GB en float16/bfloat16. El modelo completo en float32 ocupa ~0,5 GB en disco.
- La ventana de 8192 tokens incrementa el uso de memoria por atencion; para secuencias completas conviene usar batching pequeno o fp16.
- GPU recomendadas: cualquier GPU moderna con >= 4 GB de VRAM (T4, RTX 3060, RTX 4090, A100, H100) puede ejecutar fine-tuning e inferencia; también cabe en CPU con un throughput moderado.
- Cabe en consumer GPU: si, en tarjetas con 4–8 GB, incluyendo portatiles de gama media.
- Opciones de despliegue: `transformers` (metodo documentado), ONNX Runtime, y conversiones a llama.cpp no aplicables al ser encoder; vLLM y TGI no estan orientados a encoders tipo BERT, por lo que no se recomiendan.
- Latencia y throughput estimados: no disponibles en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fwt1888/mmbert_small_distill | no disponible (7 capas, hidden 384) | 8192 | no disponible | Hugging Face |
| jhu-clsp/mmBERT-small (base) | no disponible | no disponible | no disponible | Hugging Face |
| BERT-base (bert-base-uncased) | 110 M | 512 | Apache 2.0 | Hugging Face, widely used |
| ModernBERT-base | ~149 M (no verificado) | 8192 | no disponible en la informacion | Hugging Face |

Los datos de parametros y licencia de `mmBERT-small` y ModernBERT no estaban disponibles en la informacion de la busqueda, por lo que la comparativa debe tomarse como orientativa.

## Limitaciones y advertencias

- Al ser un modelo destilado y sin evaluacion publicada, no hay evidencia de su rendimiento criteria frente al modelo base; conviene validarlo en una tarea concreta antes de producción.
- No incluye cabezas de clasificacion: el autor indica explicitamente que solo contiene el encoder base, por lo que requiere fine-tuning o una cabeza adicional.
- Licencia desconocida: no se declara érmites ni condiciones de uso comercial; en produccion, verifcar la licencia del modelo base (`jhu-clsp/mmBERT-small`) y su compatibilidad.
- Idiomas no declarados: aunque el nombre "mmBERT" sugiere multilingüismo, la model card no lo documenta y no debe asumirse cobertura de castellano.
- Riesgo de sesgos y alucinacion: los textos de destilacion no se describen (272.151 textos), por lo que no hay control documentado sobre la composicion ni sobre sesgos heredados del modelo base.
- La eliminacion no uniforme de capas (0, 4, 8, 12, 16, 19, 21) puede degradar la representacion en tareas donde las capas eliminadas eran criticas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria.
- Al ser float32, el almacenamiento se reduce respecto a una version cuantizada; para despliegues grandes conviene aplicar cuantizacion dinamica o int8.

## Enlaces

- Hugging Face: https://huggingface.co/fwt1888/mmbert_small_distill
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se encontraron otros enlaces (paper, blog, repo o demo) en la informacion disponible.
