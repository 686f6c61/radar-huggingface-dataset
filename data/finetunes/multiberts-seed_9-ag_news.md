# finetunes/multiberts-seed_9-ag_news

## Resumen

multiberts-seed_9-ag_news es un modelo de clasificacion de texto derivado de google/multiberts-seed_9, un checkpoint BERT preentrenado con la semilla 9 del proyecto MultiBERTs de Google. El modelo ha sido ajustado (fine-tuning) sobre el dataset ag_news, que contiene noticias en ingles clasificadas en cuatro categorias (World, Sports, Business y Sci/Tech). Lo publica la organizacion finetunes como parte de una serie de 20 ejecuciones destinadas a estudiar la variabilidad entre semillas en el ajuste fino de modelos de lenguaje.

Con 109,5 millones de parametros y una arquitectura transformer encoder de tipo BERT, el modelo resuelve la tarea concreta de clasificar titulares y textos breves de noticias. Su interes no reside en una innovacion arquitectonica, sino en su caracter reproducible: cada ejecucion k empareja la semilla de preentrenamiento k con la semilla de ajuste fino k, y se publican los logits y las embeddings de evaluacion del split de test para permitir analisis detallados de sensibilidad a la semilla.

El modelo alcanza un 94,63 % de accuracy y un 94,64 % de macro F1 en el split de test de ag_news, con una ventana de contexto practica de 128 tokens (truncando entradas mas largas). Es relevante ahora como pieza de investigacion metodologica sobre reproducibilidad y varianza experimental, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base, 12 capas), cabeza de clasificacion lineal de 4 clases |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (truncado durante el entrenamiento; el backbone BERT base admite hasta 512, no se indica otra longitud de inferencia) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos del repositorio: tamano del repo 0,4 GB; pipeline text-classification; compatible con text-embeddings-inference y endpoints; el repo incluye eval_logits.npy (logits de cada ejemplo de test en orden del dataset) y eval_embeddings.npy en float16 (entrada de la capa lineal final para los mismos ejemplos).

## Arquitectura y entrenamiento

La arquitectura es un BERT base clasico de 12 capas y 109,5 millones de parametros, inicializado desde google/multiberts-seed_9 (commit 225772f575cc16e5e1f27e06a6c4d888dc82ddab). El proyecto MultiBERTs proporciona checkpoints de BERT preentrenados con distintas semillas para permitir estudios controlados de reproducibilidad. Sobre ese checkpoint se anade una cabeza lineal de clasificacion de 4 clases y se ajusta sobre fancyzhx/ag_news (commit eb185aade064a813bc0b7f42de02595523103ca4), entrenando con el split train y evaluando en test.

Los hiperparametros de ajuste son: max_length 128 con truncado, 2 epocas, batch de 32 sin acumulacion de gradientes, AdamW con learning rate 2e-05 y weight decay 0,01, schedule lineal con 6 % de warmup y precision bf16. No se realizo seleccion de modelo: se publica el checkpoint tras la ultima epoca. El ajuste completo tardo 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. No se aplicaron tecnicas como RLHF, DPO ni decodificacion especulativa, ya que el modelo es discriminativo, no generativo.

La reproducibilidad es un rasgo central: la semilla de preentrenamiento y la de ajuste fino son ambas 9 (la semilla de ajuste controla la inicializacion de la cabeza, el dropout y el orden de los datos). Se activaron algoritmos deterministas y se documenta el stack completo (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0), junto con el commit del repo. Se advierte de que transformers 5 sustituye la activacion GELU por el kernel del Hub kernels-community/activation (revision ac1456bb9b6a4afaafda9e7813162f9a6b8fd762), cuyo forward coincide bit a bit con torch.nn.functional.gelu pero cuyo gradiente en float32 difiere hasta ~1e-6; con USE_HUB_KERNELS=0 el resultado varia ligeramente. Ademas, los logits de evaluacion se guardaron inicialmente en el orden del LengthGroupedSampler y se reordenaron al orden del split de test invirtiendo el sampler sembrado; la accuracy resultante coincide con metrics.json.

## Capacidades

- Clasificacion de texto en ingles en 4 categorias de noticias (World, Sports, Business, Sci/Tech) mediante ag_news.
- Inferencia rapida sobre textos cortos de hasta 128 tokens (titulares y resumenes de noticias).
- Generacion de logits y embeddings de la capa penultima por ejemplo, utiles para analisis de incertidumbre, calibracion y estudios de variedad entre semillas.
- Uso directo con la pipeline text-classification de transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de "thinking": es un modelo encoder discriminativo sin capacidad generativa.
- No tiene capacidades multilingues (solo ingles), ni vision, ni audio.

## Casos de uso

- Estudio de varianza entre semillas: el modelo forma parte de un conjunto de 20 ejecuciones con semillas emparejadas de preentrenamiento y ajuste, lo que permite medir cuanto varian accuracy, macro F1 y logits entre semillas con el mismo protocolo y datos.
- Analisis de calibracion y confianza: los ficheros eval_logits.npy y eval_embeddings.npy permiten estudiar temperatura, calibracion y geometria del espacio de representacion sobre un benchmark fijo (ag_news test).
- Clasificacion de titulares de noticias en pipelines editoriales: etiquetar automaticamente titulares o sumarios en categorias tematicas para enrutado o recomendacion, con entradas truncadas a 128 tokens.
- Enrutado de contenidos en un agregador: asignar rapidamente categoria a articulos breves (RSS, boletines) antes de un procesamiento mas costoso, con requisitos de computo muy bajos al ser un modelo de ~109 millones de parametros.
- Deteccion y filtrado tematico: usar la probabilidad de la clase Sci/Tech o Business para cribar contenidos antes de derivarlos a equipos especializados o a modelos mas grandes.
- Evaluacion metodologica y docencia: ejemplo reproducible de fine-tuning de BERT con stack documentado y seeds controladas, util para ensenar practicas de reproducibilidad en NLP.
- Validacion de compatibilidad de despliegue: verificar la integracion con text-embeddings-inference y endpoints antes de llevar modelos derivados a produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split test de fancyzhx/ag_news:

| Modelo | Accuracy | Macro F1 | Dataset |
|---|---|---|---|
| multiberts-seed_9-ag_news | 0,9463 | 0,9464 | ag_news (test) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-1 GB en float32/bf16 (109,5 millones de parametros; el repo pesa 0,4 GB); puede reducirse con cuantizacion int8 o int4, aunque no se publican variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer o de datacenter con al menos ~2 GB de VRAM libre; la referencia de entrenamiento es una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Cabe holgadamente en GPU consumer, incluidas gamas de entrada y GPUs integradas con suficiente memoria; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: transformers pipeline de text-classification, text-embeddings-inference, endpoints compatible en el Hub; para ejecucion en CPU o GPU consumer pueden usarse backends habituales de transformers/ONNX, aunque no se declaran exportaciones concretas.
- Latencia y throughput: no disponibles de forma oficial; el entrenamiento de 2 epocas completo tomo 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_9-ag_news | 109,5 M | 128 tokens (entrenamiento) | 0,9463 | Apache 2.0 | Hugging Face (finetunes) |
| Otros miembros de la serie multiberts-seed_k-ag_news | ~109,5 M | 128 tokens | No disponible en esta ficha | Apache 2.0 (segun la serie) | Hugging Face (finetunes) |
| BERT base estandar ajustado a ag_news | ~110 M | 512 tokens en el backbone (128 en este protocolo) | No disponible | Apache 2.0 (segun el backbone original) | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparados en la informacion proporcionada; la comparativa se limita a arquitectura, tamano, licencia y disponibilidad. El valor diferencial de esta variante frente a un BERT base ajustado convencional es el emparejamiento de semillas y la publicacion de logits y embeddings para estudios de variabilidad.

## Limitaciones y advertencias

- Es un clasificador especifico de 4 clases sobre ag_news en ingles; no es un modelo de proposito general y no puede responder preguntas ni generar texto.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y no se recomienda su uso.
- Las entradas se truncan a 128 tokens durante el entrenamiento; textos mas largos pierden informacion y pueden clasificarse erroneamente.
- Las metricas declaradas (accuracy 0,9463, macro F1 0,9464) no estan verificadas por un tercero (verified: false en el model-index).
- Sesgos: no se documentan analisis de sesgo; al proceder de un BERT preentrenado en corpus web en ingles y de un dataset de noticias, puede heredar sesgos de ambos. La alucinacion no aplica en sentido generativo, pero si errores de clasificacion con confianza alta.
- No se realizo seleccion de modelo (se publica el checkpoint tras la ultima epoca), por lo que no hay garantia de un punto optimo de validacion distinto del final del entrenamiento.
- Reproducibilidad bit a bit condicionada a la misma GPU, stack de software y al kernel GELU del Hub; con USE_HUB_KERNELS=0 se producen diferencias pequenas (~1e-6 en gradiente float32).
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de notificacion y atribucion; conviene verificar tambien las condiciones del dataset ag_news y del checkpoint base google/multiberts-seed_9.
- Los ficheros eval_logits.npy y eval_embeddings.npy corresponden al split de test reordenado; el orden depende de la inversion del LengthGroupedSampler y de las versiones de librerias documentadas.
- Al ser un modelo de investigacion sobre semillas, no se ha validado en entornos de produccion ni se han publicado pruebas de robustez adversarial.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_9-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_9
- Datos: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Paper de MultiBERTs (no incluido en la informacion proporcionada; no disponible como enlace verificado en la ficha): no disponible
