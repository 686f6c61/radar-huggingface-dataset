# caeher/mbert-toxicidad-sv-v2

## Resumen

mBERT toxicidad SV (dataset v2.0.0) es un clasificador de texto multietiqueta de cuatro clases (No Tóxico, Lenguaje Ofensivo, Discurso de Odio, Amenazas/Violencia) ajustado desde `google-bert/bert-base-multilingual-cased` para detectar toxicidad en espanol salvadoreno. Lo desarrolla un equipo de la Universidad de El Salvador (Escalante Hernandez, Chavez Servellon y De La Quadra Mata) en el marco del curso de Especializacion en Machine Learning, proyecto `cde-project-ml-2026`, rama `v3-cristian`.

El modelo parte de un encoder BERT multilingue de 177 millones de parametros y se afina con 20.028 filas de `train.csv` del dataset v2.0.0, con validacion sobre 2.773 filas (val + val_hilos) y sin peso adicional para ejemplos nuevos. La relevancia practica radica en que la toxicidad en espanol salvadoreno tiene un lexico y unos patrones discursivos propios (jerga local, hilos de conversacion) que los clasificadores genericos en espanol no capturan bien.

El modelo reportado no es un checkpoint unico, sino un ensemble: promedio de probabilidades de tres semillas (42, 1337 y 2026), cada una con su propio directorio en el repositorio. El autor lo declara explicitamente como herramienta de investigacion y apoyo a revision humana, no validada para moderacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT multilingue (encoder transformer), base `bert-base-multilingual-cased` |
| Parametros totales | 177 M (modelo base); no disponible el recuento exacto del ensemble |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length indicado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (espanol; el modelo base es multilingue, pero el ajuste se limita a espanol salvadoreno) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification multietiqueta, 4 clases |
| Tamano del repositorio | 2,1 GB (incluye tres checkpoints por semilla) |
| Normalizador | `normalization.py`, version v1.2, funcion `normalizar()` aplicada antes de tokenizar |

## Arquitectura y entrenamiento

El modelo es un encoder BERT multilingue (`bert-base-multilingual-cased`) con cabeza de clasificacion de 4 clases. El ajuste se realizo solo con `train.csv` del dataset v2.0.0 (20.028 filas) y `--peso_nuevos 0`. La seleccion de early stopping y de receta se hizo exclusivamente con val + val_hilos (2.773 filas), lo que evita fuga de datos de test en la seleccion de hiperparametros.

La receta elegida (M2, receta B de Optuna) usa learning rate 3,92e-5, batch 32, 4 epocas, weight decay 0,006, warmup 0,116, peso_hilos 1,53 y peso_clase_extra 1,91. Esta receta supero a M1 (lr 2e-5, batch 16) en F1 de validacion en la semilla 42: 0,7099 frente a 0,7008. Se entrenaron tres semillas independientes (42, 1337, 2026) y la inferencia reportada promedia las probabilidades de las tres.

## Capacidades

- Clasificacion de texto en cuatro clases: 0 No Tóxico, 1 Lenguaje Ofensivo, 2 Discurso de Odio, 3 Amenazas/Violencia.
- Deteccion de toxicidad en espanol salvadoreno, con jerga local y contexto de hilos de conversacion.
- Procesamiento de textos cortos (hasta 128 tokens tras normalizacion).
- Normalizacion de texto integrada (`normalizar()` v1.2) para reducir variacion ortografica antes de tokenizar.
- Inferencia por ensemble de tres semillas para reducir varianza entre inicializaciones.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un clasificador puro.

## Casos de uso

- Revision humana asistida en moderacion de redes sociales: el modelo preclasifica publicaciones de X y Facebook en espanol salvadoreno y prioriza las de mayor probabilidad de discurso de odio o amenazas para revision manual. Es adecuado porque el autor lo disena explicitamente como apoyo a revision humana, no como sancion automatica.
- Investigacion academica sobre toxicidad en espanol salvadoreno: permite medir prevalencia de las cuatro clases en corpus locales y comparar resultados entre semillas gracias al ensemble y a los tres checkpoints publicados.
- Analisis de hilos de conversacion: el entrenamiento con `peso_hilos` y la evaluacion por hilos (F1 test_hilos 0,602) lo hacen util para estudiar como escala la toxicidad dentro de una discusion.
- Filtrado previo en pipelines de anotacion: antes de pasar textos a anotadores humanos, el modelo descarta o marca los casos claramente no toxicos, aunque con FPR 0,157 sobre No Tóxico hay que revisar los falsos positivos.
- Deteccion de jerga local: el conjunto de evaluacion incluye 65 tuits de jerga salvadorena como unidades independientes, lo que lo hace mas fiable que clasificadores genericos en espanol para ese registro.
- Auditoria de sesgo en plataformas: al reportar recall por clase (0,84 / 0,70 / 0,52 / 0,63) permite analizar que categorias se detectan peor (discurso de odio, recall 0,52) y disenar correcciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1-macro, test principal (test_hilos + banco congelado) | 0,642 [IC 95 %: 0,618, 0,664] |
| F1-macro con remuestreo agrupado por hilo (15 hilos y 65 tuits de jerga) | IC 95 %: [0,559, 0,667] |
| Recall No Tóxico / Lenguaje Ofensivo / Discurso de Odio / Amenazas | 0,84 / 0,70 / 0,52 / 0,63 |
| FPR sobre No Tóxico | 0,157 |
| F1 test_hilos / F1 banco congelado | 0,602 / 0,639 |
| F1 test oficial (Etapa I) | 0,808 |
| Bateria adversarial (144 casos) | 124 aciertos |
| F1 validacion semilla 42, receta M2 | 0,7099 (frente a 0,7008 de M1) |

Las cifras se reprodujeron el 27 de noviembre de 2026 con los pesos de la revision `a774917` y el mismo contrato de inferencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia: un checkpoint BERT-base (177 M parametros) en fp32 ocupa aproximadamente 0,7 GB; el ensemble de tres semillas suma unos 2,1 GB en fp32, y menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el ensemble en fp16; una RTX 4090, A100 o H100 es sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1060 6 GB en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe o un servidor FastAPI propio; vLLM, TGI y llama.cpp no aplican porque no es un modelo generativo ni GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada; con secuencias de 128 tokens y un BERT-base en GPU consumer se espera del orden de milisegundos por muestra, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mBERT toxicidad SV v2 (este) | 177 M por semilla, ensemble de 3 | 128 tokens | Apache-2.0 | Especifico para espanol salvadoreno, 4 clases, F1-macro 0,642 |
| `bert-base-multilingual-cased` (base sin ajustar) | 177 M | 512 tokens | Apache-2.0 | No es un clasificador de toxicidad; requiere ajuste propio |
| Clasificadores de toxicidad multilingues genericos en espanol | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se han encontrado en la informacion disponible otros modelos comparables con metricas publicadas sobre el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- El autor declara que el modelo no esta validado para moderacion automatica; su uso previsto es investigacion y apoyo a revision humana.
- Las etiquetas de los hilos son consenso de anotadores LLM y no tienen validacion humana, lo que introduce ruido en la evaluacion.
- El recall de Discurso de Odio es 0,52 y el de Amenazas 0,63: se escapan aproximadamente la mitad de los casos de odio.
- El FPR sobre No Tóxico es 0,157: aproximadamente 1 de cada 6 textos no toxicos se marca como toxico, lo que genera falsas alarmas si se usa para sancionar.
- La bateria adversarial solo acierta 124 de 144 casos (86 %), por lo que es vulnerable a evasion deliberada.
- La ventana de contexto es de 128 tokens: textos largos se truncan y se pierde contexto.
- El modelo solo esta ajustado para espanol salvadoreno; el autor excluye explicitamente textos de otros paises, imagenes, audio y mensajes privados.
- Los datos de entrenamiento provienen de publicaciones publicas de X y Facebook y conservan los derechos de sus autores y los terminos de las plataformas; no se distribuyen con el modelo.
- No usar para vigilar o perfilar personas ni como prueba de un delito.
- Licencia Apache-2.0, la misma del modelo base, sin restricciones adicionales para uso comercial, aunque el uso previsto recomendado es de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caeher/mbert-toxicidad-sv-v2
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Cita (BibTeX en la model card): Escalante Hernandez, Cristian Antonio; Chavez Servellon, Willian Alexander; De La Quadra Mata, Julio Enrique (2026). Universidad de El Salvador, Curso de Especializacion en Machine Learning.
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
