# fdd27-gr3/rafa-distilbert-base-uncased-rt57-e2e-1

## Resumen

`rafa-distilbert-base-uncased-rt57-e2e-1` es un clasificador binario de discurso de odio en ingles, obtenido mediante ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased` (revision `12040accade4e8a0f71eabdb258fecc2e7e948be`) por el grupo 3 de FDD (UDC, curso 2026/2027). El modelo resuelve una tarea concreta de moderacion de contenido: etiquetar un texto como `0` (no discurso de odio) o `1` (discurso de odio), truncando la entrada a 256 tokens.

Se trata de un modelo pequeno (66.955.010 parametros, repositorio de 0,3 GB) pensado para inferencia rapida y despliegue sencillo en entornos con recursos limitados. Su relevancia practica radica en que sirve como pieza base para pipelines de moderacion automatica, filtrado de comentarios o analisis de toxicidad, aunque su entrenamiento se realizo sobre un conjunto de datos muy reducido (480 filas de entrenamiento), lo que limita su generalizacion.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con `transformers` y `text-embeddings-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entradas truncadas a 256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT base uncased, un transformer encoder de 6 capas y 66 millones de parametros que es una version destilada de BERT-base. Sobre esa base se aplico un ajuste fino con LoRA (pesos fusionados posteriormente) para la tarea de clasificacion binaria de texto, con una cabeza de clasificacion de dos etiquetas (`0` = no hate speech, `1` = hate speech).

Los datos de entrenamiento provienen del dataset `t57-sample`, version `v1`, con 480 filas de entrenamiento, de las cuales el 80 % se usaron para entrenar. Se realizaron 2 epocas con una tasa de aprendizaje de 0,0002. No se documenta el uso de RLHF, DPO ni tecnicas adicionales de alineacion. La evaluacion se llevo a cabo sobre un split de test de 60 filas que no se utilizo ni para entrenar ni para seleccionar la mejor epoca.

## Capacidades

- Clasificacion binaria de texto: distingue entre discurso de odio (`1`) y no discurso de odio (`0`).
- Procesamiento de texto en ingles, con truncado de entradas a 256 tokens.
- Integracion directa con la libreria `transformers` mediante el pipeline `text-classification`.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento (thinking) ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Moderacion de comentarios en plataformas web: el modelo clasifica cada comentario como discurso de odio o no, permitiendo filtrado automatico previo a revision humana; su tamano reducido permite procesar grandes volumenes en CPU.
- Filtrado de contenido en foros y redes sociales: integrado en un pipeline de ingestion, descarta mensajes marcados como `1` antes de su publicacion o los envia a una cola de revision.
- Analisis de toxicidad en datasets de investigacion: etiquetado rapido de corpus en ingles para estudios sobre incidencia de discurso de odio, usando el pipeline de `transformers`.
- Clasificacion previa en sistemas de atencion al cliente: deteccion de mensajes abusivos en bandejas de entrada para priorizar o escalar casos.
- Prototipado academico y docente: ejemplo de fine-tuning con LoRA sobre DistilBERT para cursos de procesamiento de lenguaje natural (el propio modelo surge de un trabajo de grupo en la UDC).
- Servicio de inferencia ligero en entornos con recursos limitados: al ocupar 0,3 GB, puede desplegarse en contenedores pequenos o incluso en CPU para tareas de clasificacion por lotes.
- Pre-filtrado en pipelines de anotacion: reduce el volumen de textos que deben revisar anotadores humanos, marcando los casos positivos con alta precision (0,8750 en clase 1).

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre un split de test de 60 filas:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8000 |
| F1 (macro) | 0,7980 |
| F1 clase 1 | 0,7778 |
| Precision clase 1 | 0,8750 |
| Recall clase 1 | 0,7000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precision completa (modelo de 66,9 M de parametros, repo de 0,3 GB); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100, H100, etc., aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference`, endpoints compatibles; no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rafa-distilbert-base-uncased-rt57-e2e-1 | 66.955.010 | 256 tokens | Clasificacion binaria de hate speech (en) | apache-2.0 | Hugging Face |
| distilbert/distilbert-base-uncased (base) | 66,9 M aprox. | 512 tokens | Modelo base sin cabeza de clasificacion | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M aprox. | 512 tokens | Modelo base sin cabeza de clasificacion | apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros clasificadores de hate speech en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 480 filas, lo que implica un riesgo alto de sobreajuste y baja generalizacion a dominios distintos del dataset `t57-sample`.
- Evaluacion sobre solo 60 filas de test: las metricas tienen alta varianza y no son estadisticamente robustas.
- Recall de la clase 1 de 0,7000: aproximadamente un 30 % de los casos de discurso de odio no se detectan, lo que es critico en aplicaciones de moderacion.
- Solo soporta ingles; no hay capacidades multilingues.
- Entradas truncadas a 256 tokens: textos mas largos pierden informacion, lo que puede degradar la clasificacion.
- Riesgo de sesgos heredados de DistilBERT base y del dataset de entrenamiento, no documentados en la model card.
- La salida es una etiqueta binaria sin puntuacion de confianza documentada ni explicabilidad; en produccion conviene combinarlo con revision humana.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- El modelo no ha sido auditado para uso en produccion; su origen academico y su tamano de datos lo hacen adecuado para prototipos, no para sistemas criticos sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/fdd27-gr3/rafa-distilbert-base-uncased-rt57-e2e-1
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
