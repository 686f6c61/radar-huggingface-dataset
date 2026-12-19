# fdd27-gr3/qa-user-distilbert-base-uncased-r2dfed426-d657-482b-96a6-e712a3711104

## Resumen

El modelo `qa-user-distilbert-base-uncased-r2dfed426-d657-482b-96a6-e712a3711104` es un clasificador binario de discurso de odio (hate speech) en ingles, obtenido mediante ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased`. Lo desarrolla el grupo 3 de FDD (UDC, curso 2026/2027), bajo el identificador de usuario `fdd27-gr3`, como parte de un ejercicio de ajuste de modelos para la tarea de clasificacion de texto.

El modelo recibe texto en ingles, lo trunca a 256 tokens y devuelve una etiqueta binaria: `0` para "no hate speech" y `1` para "hate speech". Se entrenó con LoRA sobre el modelo base y posteriormente se fusionaron los pesos, con 3 epocas, una tasa de aprendizaje de 2e-05 y un 80 % de las filas destinadas a entrenamiento. El conjunto de datos tenía 4000 filas de entrenamiento y la evaluacion se hizo sobre un split de test de 500 filas no utilizado ni para entrenar ni para seleccionar la mejor epoca.

Su relevancia es limitada: se trata de un modelo de tamano pequeno (distilBERT, 66,9 millones de parametros), con licencia Apache 2.0, pensado para tareas de moderacion de contenido en ingles. No es un modelo generativo ni conversacional, sino un clasificador de secuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en la entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased` (revision `12040accade4e8a0f71eabdb258fecc2e7e948be`), un transformer encoder de 6 capas y 66,9 millones de parametros que es una version destilada de BERT-base. Sobre esa base se aplico un ajuste fino con LoRA (Low-Rank Adaptation) para una tarea de clasificacion binaria de secuencias, y los pesos adaptadores se fusionaron posteriormente en el modelo final.

El entrenamiento se realizo durante 3 epocas con una tasa de aprendizaje de 2e-05, usando el 80 % de las filas del dataset `1c89b843-98da-4ac6-be88-acb6cad5807c` (version `v3`, 4000 filas de entrenamiento). No se indica en la informacion disponible si hubo tecnicas adicionales como RLHF, DPO, aumento de datos o regularizacion especifica. Las entradas se truncan a 256 tokens, lo que limita la capacidad de clasificar documentos largos.

## Capacidades

- Clasificacion binaria de texto en ingles: distingue entre "hate speech" (etiqueta `1`) y "no hate speech" (etiqueta `0`).
- Inferencia de texto corto o medio, con truncado a 256 tokens.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification", ...)`.
- Compatible con `text-embeddings-inference` y endpoints compatibles segun los tags del Hub.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues (solo ingles).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales en ingles: el modelo clasifica cada comentario como hate speech o no hate speech, permitiendo filtrar o marcar contenido para revision humana. Es adecuado por su bajo coste de inferencia y su tamano reducido.
- Pre-filtrado en pipelines de moderacion a gran escala: al ser un modelo de 66,9 millones de parametros, puede procesar grandes volumenes de texto en CPU o GPU de gama baja antes de pasar los casos dudosos a un modelo mayor o a revision humana.
- Clasificacion de resenas o mensajes de usuarios en plataformas de atencion al cliente: permite detectar lenguaje ofensivo en tickets o mensajes entrantes y enrutarlos a un flujo especializado.
- Construccion de datasets etiquetados de forma automatica: el modelo puede usarse como etiquetador debil para generar conjuntos de datos de hate speech en ingles que luego se revisen manualmente.
- Investigacion academica en deteccion de discurso de odio: sirve como linea base (baseline) reproducible con licencia permisiva para comparar con otros clasificadores.
- Monitorizacion de comunidades en linea: integrado en un sistema de analisis de comentarios, permite generar metricas agregadas de toxicidad por canal o periodo.
- Filtro previo en sistemas de recomendacion de contenido generado por usuarios: descarta comentarios ofensivos antes de mostrarlos o indexarlos.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de evaluacion del autor sobre un split de test de 500 filas no utilizado ni para entrenar ni para seleccionar la mejor epoca:

| Metrica | Valor |
|---|---|
| Accuracy | 0.7940 |
| F1 (macro) | 0.7504 |
| F1 clase 1 | 0.6460 |
| Precision clase 1 | 0.6667 |
| Recall clase 1 | 0.6267 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es generativo y no aplica ese tipo de evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precision completa (float32) para los 66,9 millones de parametros, y menos de 0,2 GB en float16 o int8. El tamano del repositorio es de 0,3 GB.
- GPU recomendadas: cualquier GPU consumer es suficiente, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc. Tambien funciona en CPU sin problema.
- Cabe en cualquier GPU consumer actual y en la mayoria de CPUs modernas.
- Opciones de despliegue: `transformers` (pipeline), `text-embeddings-inference` segun los tags del Hub, y en general cualquier runtime compatible con modelos `transformers`. No se indica soporte explicito para vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja (milisegundos por muestra en GPU), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qa-user-distilbert-base-uncased-r2dfed426-d657-482b-96a6-e712a3711104 | 66,9 M | 256 tokens | Clasificacion binaria de hate speech (en) | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (encoder) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base (encoder) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base (encoder) | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores de hate speech en la informacion proporcionada. La comparativa se limita a modelos base de la misma familia y tamano, ya que no se han identificado alternativas especificas de clasificacion de hate speech con metricas publicadas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al entrenarse sobre un dataset de 4000 filas, el modelo puede heredar sesgos del conjunto de datos y del modelo base.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir falsos positivos y falsos negativos en la clasificacion (F1 de clase 1 de 0.6460, recall de 0.6267).
- Limitaciones de contexto: las entradas se truncan a 256 tokens, por lo que textos mas largos pierden informacion.
- Limitaciones de idioma: solo soporta ingles (`en`); no debe usarse con textos en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se mantenga el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: el modelo es un clasificador binario con metricas moderadas (accuracy 0.7940); se recomienda validacion adicional en el dominio concreto de uso y revision humana en casos sensibles. No se han publicado datos sobre calibracion de probabilidades ni sobre rendimiento fuera del split de test del autor.
- El modelo se creo en el contexto de un ejercicio academico (grupo 3 de FDD, UDC, 2026/2027) y no cuenta con documentacion extensa ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/fdd27-gr3/qa-user-distilbert-base-uncased-r2dfed426-d657-482b-96a6-e712a3711104
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
