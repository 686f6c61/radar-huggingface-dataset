# finetunes/multiberts-seed_10-20newsgroups

## Resumen

`multiberts-seed_10-20newsgroups` es un modelo de clasificacion de texto en ingles basado en BERT, publicado por el usuario `finetunes` en Hugging Face. Consiste en el modelo preentrenado `google/multiberts-seed_10`, que a su vez es una reproduccion con una semilla concreta del famoso BERT-base, afinado sobre el conjunto de datos `SetFit/20_newsgroups` para clasificar noticias en 20 categorias distintas.

El modelo cuenta con 109.497.620 parametros y una longitud maxima de entrada de 512 tokens. Su interes principal no radica en el rendimiento bruto, sino en la reproducibilidad: pertenece a una coleccion de 20 ejecuciones (runs 0 a 19) donde la semilla `k` controla tanto el preentrenamiento como el afinado, permitiendo estudiar la varianza entre semillas en tareas de clasificacion. Ademas, el repositorio incluye artefactos como `eval_logits.npy` y `eval_embeddings.npy` para analisis posteriores.

La relevancia actual es metodologica: es util para investigadores que estudian la sensibilidad de los modelos a la aleatoriedad durante el entrenamiento, asi como para quienes necesitan una referencia ligera y de licencia permisiva (Apache 2.0) para clasificacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT-base orientado a clasificacion de texto: un codificador transformer con una cabeza lineal de clasificacion para 20 clases. Parte de `google/multiberts-seed_10`, una version de BERT reentrenada por Google con la semilla 10 como parte de la familia MultiBERTs, disenada para medir la variabilidad de resultados derivada de la inicializacion aleatoria.

El ajuste fino se realizo sobre el split de `train` del dataset `SetFit/20_newsgroups` y se evaluo sobre `test`, con una longitud maxima de 512 tokens (con truncado), 4 epocas, batch size 8 con 2 pasos de acumulacion, optimizador AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, planificador lineal con 6% de warmup y precision bf16. No hubo seleccion de modelo: se publica la ultima epoca. El tiempo de entrenamiento fue de aproximadamente 3,9 minutos sobre una NVIDIA GeForce RTX 5070 Ti. La semilla de afinado (inicializacion de la cabeza clasificadora, dropout y orden de datos) es tambien 10. Se habilitaron algoritmos deterministas y solo se espera igualdad bit a bit en el mismo hardware y stack de software.

## Capacidades

- Clasificacion de texto en ingles en 20 categorias (noticias de grupos de discusion de Usenet).
- Generacion de logits y embeddings intermedios exportados para analisis de resultados.
- Uso mediante la libreria `transformers` con el pipeline `text-classification`.
- Inferencia compatible con `text-embeddings-inference` y endpoints compatibles.
- No soporta tool calling, agentes, multiples idiomas ni capacidades generativas abiertas.
- No incluye modo de razonamiento ni vision o audio.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo forma parte de una bateria de 20 ejecuciones que permiten medir cuanto cambian las metricas al variar la aleatoriedad del preentrenamiento y del afinado en una tarea fija. Se usaria comparando los 20 pares `multiberts-seed_k-20newsgroups` sobre el mismo test set.
- Clasificacion automatica de noticias y boletines: asignar categorias tematicas a articulos en ingles con una ventana de 512 tokens, suficiente para titulares y extractos o articulos cortos.
- Triaje documental interno: enrutar correos, incidencias o documentacion corporativa en ingles a departamentos o etiquetas predefinidas, aprovechando el bajo coste de inferencia de un BERT-base.
- Modulo de benchmarking academico: servir como linea base respecto a la cual evaluar modelos mas grandes que reclamen mejoras en clasificacion de noticias, gracias a la trazabilidad de commits y configuracion.
- Analisis de comportamiento de embeddings: los ficheros `eval_embeddings.npy` permiten estudios de separabilidad de clases y sesgos sin reejecutar el modelo.
- Experimentos de reproducibilidad: el repo documenta commit, versiones de librerias, kernel GELU y semillas, por lo que puede usarse como caso de prueba para validar pipelines cientificos reproducibles.
- Clasificadores de baja latencia en entornos CPU: al ser un BERT-base con licencia Apache 2.0, es viable desplegarlo en servidores modestos o en contenedores ligeros para clasificacion batch.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Conjunto | Split | Metrica | Valor |
|---|---|---|---|
| SetFit/20_newsgroups | test | Accuracy | 0.7054 |
| SetFit/20_newsgroups | test | Macro F1 | 0.6905 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos mas activaciones; en bf16/fp16 ronda los 0,25 GB.
- Compatible con GPU de consumo: cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM, incluidas RTX 3060, RTX 4070, RTX 5070 Ti o incluso iGPU con suficiente memoria.
- GPU recomendadas para produccion: T4, L4 o A10 son opciones sobradas; A100/H100 solo tendrian sentido si se procesan lotes muy grandes.
- Despliegue: `transformers` (pipeline), `text-embeddings-inference`, y en general cualquier runtime compatible con BERT; tambien puede exportarse a ONNX o cuantizarse externamente para ejecucion en CPU con llama.cpp conversiones, aunque no se distribuye GGUF oficialmente.
- Latencia y throughput: no disponible en la informacion proporcionada. El entrenamiento reportado fue de 3,9 minutos en una RTX 5070 Ti, pero no hay cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_10-20newsgroups` | 109,5 M | 512 tokens | en | apache-2.0 | Hugging Face |
| `google/multiberts-seed_10` (modelo base, sin afinado para 20newsgroups) | ~110 M | 512 tokens | en | no disponible en la informacion | Hugging Face |
| `bert-base-uncased` afinado en 20newsgroups (referencia habitual de la comunidad) | ~110 M | 512 tokens | en | apache-2.0 | Hugging Face (multiples variantes) |
| Otros modelos de la serie `multiberts-seed_k-20newsgroups` (k=0..19) | ~110 M | 512 tokens | en | apache-2.0 | Hugging Face, publicados por el mismo autor |

No hay datos comparativos de accuracy y macro F1 para los otros modelos en la informacion disponible, por lo que no es posible establecer comparaciones cuantitativas mas alla del propio resultado del modelo.

## Limitaciones y advertencias

- Solo soporta ingles: los textos en otros idiomas, incluido el castellano, no estan cubiertos por el entrenamiento y degradaran la precision.
- La clasificacion es limitada a las 20 categorias del dataset `SetFit/20_newsgroups`; no es un clasificador general de temas.
- Ventana de 512 tokens con truncado explicito: los documentos mas largos ven recortada su informacion, lo que puede sesgar predicciones.
- Accuracy de 0,7054 y macro F1 de 0,6905: cifras modestas que conviene considerar como referencia metodologica mas que como resultados orientados a produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero el modelo puede asignar etiquetas erroneas con confianza alta en textos fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del dataset subyacente (`SetFit/20_newsgroups`) deben revisarse por separado antes de un uso en produccion con datos derivados.
- Reproduccion bit a bit solo garantizada con el mismo hardware y stack; el comportamiento de GELU puede variar ligeramente segun la revision del kernel utilizada, como advierte la model card.
- El autor no ha publicado seleccion de hiperparametros ni validacion cruzada: se usa el modelo de la ultima epoca, lo que puede no ser el punto optimo.
- Sin informacion publicada sobre sesgos de genero, etnia o dominio en el conjunto de entrenamiento.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/finetunes/multiberts-seed_10-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_10
- Dataset utilizado: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU referenciado: https://huggingface.co/kernels-community/activation
- No se han encontrado otros enlaces relevantes en la informacion disponible.
