# fdd27-gr3/qa-user-distilbert-base-uncased-r05b13880-74f3-45ff-aa40-30a9fa41a09c

## Resumen

El modelo `qa-user-distilbert-base-uncased-r05b13880-74f3-45ff-aa40-30a9fa41a09c` es un clasificador binario de discurso de odio (hate speech) obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased` (revision `12040accade4e8a0f71eabdb258fecc2e7e948be`). Lo ha desarrollado el grupo 3 de FDD (UDC, curso 2026/2027) dentro de un flujo automatizado identificado como `qa-user` (peticion 05b13880-74f3-45ff-aa40-30a9fa41a09c). El pipeline declarado es `text-classification` y las etiquetas son `0` = no hate speech y `1` = hate speech.

Se trata de un modelo encoder-only de tipo DistilBERT, con 66.955.010 parametros, entrenado con LoRA y posteriormente fusionado, sobre un conjunto de datos de solo 480 filas de entrenamiento y con truncado de entradas a 256 tokens. Su relevancia practica es limitada: los resultados publicados en el split de test (60 filas) muestran una exactitud de 0,7000 pero un F1 de clase 1 igual a 0,0000, lo que indica que el clasificador no detecta ninguna instancia positiva en la evaluacion. Es, por tanto, un artefacto academico o de experimentacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only, destilado de BERT base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado de entrada segun model card); contexto nativo de DistilBERT base: 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es DistilBERT, un transformer encoder-only de 6 capas obtenido por destilacion de BERT base (12 capas), con vocabulario uncased. El ajuste fino se realizo con LoRA sobre el modelo base y los pesos se fusionaron posteriormente en un unico checkpoint. El entrenamiento empleo 3 epocas, una tasa de aprendizaje de 2e-05 y el 80 % de las filas del dataset para entrenar.

El dataset de entrenamiento es `1c89b843-98da-4ac6-be88-acb6cad5807c`, version `v2`, con 480 filas en total. La evaluacion se hizo sobre un split de test de 60 filas que no se uso ni para entrenar ni para seleccionar la mejor epoca. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve `0` (no hate speech) o `1` (hate speech).
- Entrada truncada a 256 tokens, adecuada para comentarios y frases cortas.
- Uso directo mediante `transformers.pipeline("text-classification", ...)`.
- Compatible con Text Embeddings Inference y endpoints compatibles con la API de Hugging Face (segun tags del Hub).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni flujos de agentes.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Moderacion experimental de comentarios cortos en ingles: el modelo puede integrarse en un script de preprocesado para etiquetar comentarios de hasta 256 tokens, aunque su recall de clase 1 nulo en test lo desaconseja para moderacion real.
- Filtrado previo en pipelines de analisis de opinion: como primer filtro de bajo coste en CPU para separar comentarios potencialmente abusivos antes de un modelo mayor.
- Investigacion academica sobre destilacion y ajuste fino con LoRA: sirve como ejemplo reproducible de un flujo completo de fine-tuning con pocos datos (480 filas).
- Evaluacion de sesgos y errores en clasificadores de hate speech: util para estudiar por que un modelo con exactitud del 70 % puede tener F1 de clase 1 igual a cero (colapso hacia la clase mayoritaria).
- Clasificacion por lotes en entornos con recursos muy limitados: DistilBERT con 66,9 M de parametros corre en CPU y en GPUs consumer pequenas, lo que permite procesar grandes volumenes de texto corto.
- Benchmark interno de referencia: comparar contra este modelo para medir mejoras al ampliar el dataset o cambiar la estrategia de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un split de test de 60 filas no usado en entrenamiento ni en seleccion de epoca:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7000 |
| F1 (macro) | 0,4118 |
| F1 clase 1 | 0,0000 |
| Precision clase 1 | 0,0000 |
| Recall clase 1 | 0,0000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores indican que el modelo predice siempre la clase 0 en el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 M de parametros, aproximadamente 268 MB de pesos) y en torno a 0,1-0,3 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060 e incluso en GPUs integradas.
- Cabe holgadamente en GPU consumer y en CPU.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (segun tags del Hub), endpoints compatibles con la API de Hugging Face; tambien es convertible a ONNX o a formatos de llama.cpp si se requiere.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano de modelo, la inferencia en CPU para lotes pequenos es del orden de milisegundos por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qa-user-distilbert-base-uncased-r05b13880 (este) | 66,9 M | 256 tokens (truncado) | Clasificacion binaria hate speech, en | apache-2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (encoder), en | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base (encoder), en | apache-2.0 | Hugging Face |
| DistilBERT fine-tuned para hate speech (modelos publicos de la comunidad) | ~66,9 M | 512 tokens | Clasificacion hate speech, en | variable | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El F1 de clase 1 es 0,0000 en test: el modelo no detecta ninguna instancia positiva, probablemente por colapso hacia la clase mayoritaria con solo 480 filas de entrenamiento.
- Dataset de entrenamiento muy pequeno (480 filas) y split de test de solo 60 filas, insuficiente para conclusiones estadisticamente solidas.
- Entrada truncada a 256 tokens: se pierde informacion en textos largos.
- Solo ingles; no hay soporte multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque el colapso hacia la clase 0 implica un sesgo sistematico hacia la no deteccion.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si hay riesgo de falsos negativos masivos.
- Licencia apache-2.0: permite uso comercial, pero el rendimiento publicado desaconseja su uso en produccion.
- No apto para moderacion real sin reentrenamiento y evaluacion con conjuntos mas amplios.

## Enlaces

- Hugging Face: https://huggingface.co/fdd27-gr3/qa-user-distilbert-base-uncased-r05b13880-74f3-45ff-aa40-30a9fa41a09c
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (referenciado en la busqueda web): no disponible como URL directa en la informacion proporcionada
- Repositorio de codigo de destilacion (referenciado en la busqueda web): no disponible como URL directa en la informacion proporcionada
