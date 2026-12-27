# finetunes/vit_b16-seed_10-waterbirds

## Resumen

`finetunes/vit_b16-seed_10-waterbirds` es un ajuste fino completo de Vision Transformer ViT-Base (`google/vit-base-patch16-224-in21k`) sobre el conjunto de datos Waterbirds, un benchmark de clasificacion binaria de imagenes (ave terrestre frente a ave acuatica) disenado para estudiar el sesgo por correlacion espuria entre la clase y el fondo. El modelo tiene 85.800.194 parametros, procesa entradas de 224 px divididas en parches de 16x16 y produce una salida de dos clases.

Su interes no reside en la tarea en si, sino en su papel como pieza de un estudio de multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente por la semilla de ajuste fino. El repositorio publica ademas los logits de todo el split de test (`eval_logits.npy`) y las embeddings de entrada de la capa lineal final en float16 (`eval_embeddings.npy`), lo que permite analizar la variabilidad entre ejecuciones identicas en configuracion.

La relevancia practica es doble: por un lado sirve como referencia reproducible para metodologias de evaluacion de robustez y sesgo; por otro, el desglose por grupos muestra un rendimiento alto en la media (exactitud 0.941) pero una caida apreciable en el peor grupo (0.8022), un aviso util para cualquiera que despliegue clasificadores de imagen en entornos con distribuciones sesgadas. La licencia Apache 2.0 y el formato estandar de `transformers` facilitan su uso inmediato en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, parches 16x16, entrada 224x224) |
| Parametros totales | 85.800.194 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (clasificacion de imagen, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cabe cuantizacion posterior generica) |
| Idiomas soportados | No disponibles (modelo de vision sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Backbone ViT-Base preentrenado en ImageNet-21k (`google/vit-base-patch16-224-in21k`, commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y ajustado de forma completa en todas sus capas, con una nueva cabeza de clasificacion lineal para dos clases. La entrada es de 224 px; el preprocesado de entrenamiento aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y el de evaluacion redimensiona a 256 y recorta al centro.

El ajuste se hizo sobre el split `train` de `grodino/waterbirds` (commit del dataset `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 10 epocas, con batch 32, AdamW (lr 3e-05, weight decay 0.05 sin aplicar a biases ni normas), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast bf16. No hubo seleccion de modelo: se publica el resultado de la ultima epoca. El tiempo total de entrenamiento declarado es de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es un objetivo explicito del repositorio: la semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de datos) es 10, se activaron algoritmos deterministas y se documenta el stack completo (`transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0, `puncc...` no disponible). Cabe advertir que `transformers` 5 sustituye la GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` la reproduccion exacta se rompe, y la revision `6064191d675bef0616c20c22cc66a24bf7a800f1` equivalente es la empleada en las primeras semillas.

## Capacidades

- Clasificacion binaria de imagenes (aves terrestres frente a acuaticas) en el dominio de Waterbirds.
- Extraccion de caracteristicas visuales mediante el backbone ViT; la model card publica las embeddings de entrada de la capa lineal final para el split de test.
- Reproduccion de logits y embeddings por ejemplo en el orden del dataset, util para analisis estadistico de multiplicidad predictiva.
- Integracion en el ecosistema `transformers` via `pipeline("image-classification")` y compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multimodales de texto; es un clasificador de vision puro.
- No dispone de modo de razonamiento ni de etiquetas think; no hay componente conversacional.

## Casos de uso

- Auditoria de sesgo en clasificadores de imagen: el desglose por grupos publicado (landbird/land 0.9982, landbird/water 0.9140, waterbird/land 0.8022, waterbird/water 0.9735) permite medir cuanto rendimiento depende de la correlacion espuria fondo-clase y evaluar tecnicas de mitigacion.
- Estudio de multiplicidad predictiva: al disponer de 20 ejecuciones con identicos datos e hiperparametros y solo la semilla como variable, se puede cuantificar el desacuerdo entre modelos que deberian ser equivalentes y su impacto en despliegues reales.
- Linea base para metodos de reentrenamiento o correccion de sesgo: sirve como referencia minima contra la que comparar perdidas focalizadas, reweighting por grupo, desconocimiento de fondo o ajuste adversarial.
- Docencia y validacion de pipelines: con 85,8 M de parametros y 0,3 GB de repo, se ejecuta en equipos modestos y en tiempos de segundos, lo que lo hace adecuado para talleres sobre sesgo y reproducibilidad en aprendizaje profundo.
- Analisis de representaciones: las embeddings publicadas en float16 de la capa anterior a la clasificacion permiten clustering, deteccion de subgrupos y comparativas entre semillas sin necesidad de recalcular el forward.
- Pruebas de regresion del propio stack de inferencia: al comparar los logits almacenados con los producidos por una instalacion concreta (incluida la variante del kernel GELU del Hub) se detectan cambios de precision o de version que afecten a resultados bit a bit.
- Investigacion sobre transferencia con ViT-Base en entornos de bajo presupuesto: el coste de 2,7 minutos por ejecucion en una GPU de consumo establece un piso realista para experimentos sobre datos pequeños y poco desbalanceados en tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (semilla 10, split `test` de `grodino/waterbirds`; no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9410 |
| Macro F1 | 0.9157 |
| Worst-group accuracy | 0.8022 |
| Accuracy, landbird/land | 0.9982 |
| Accuracy, landbird/water | 0.9140 |
| Accuracy, waterbird/land | 0.8022 |
| Accuracy, waterbird/water | 0.9735 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,35 GB en float32 para 85,8 M de parametros, mas el pico de activaciones del forward (en inferencia por lotes pequenos, tipicamente por debajo de 2 GB). En fp16/bf16 baja aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM es suficiente; el entrenamiento del autor se hizo en una NVIDIA GeForce RTX 5070 Ti (2,7 minutos, 10 epocas, batch 32, bf16). Modelos como A100, H100 o RTX 4090 estan sobredimensionados para inferencia pero acelerarian lotes grandes.
- Cabe en GPU de consumo: si, practicamente en cualquier tarjeta actual, incluidas GTX 1650, RTX 3050, RTX 4060 o similares.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints de Hugging Face, TorchScript/ONNX mediante exportacion estandar, o despliegues de servicio a traves de TGI; llama.cpp y Ollama no aplican de forma nativa al tratarse de un modelo de vision.
- Latencia y throughput: no disponibles de forma medida; el entrenamiento completo de 10 epocas en 2,7 minutos sobre 4.795 imagenes de `train` sugiere un coste por imagen bajo, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metrica principal en Waterbirds | Licencia |
|---|---|---|---|---|
| `finetunes/vit_b16-seed_10-waterbirds` (este) | 85,8 M | Imagen 224x224 | Accuracy 0.9410, macro F1 0.9157, worst-group 0.8022 | Apache 2.0 |
| Otras semillas de la misma serie (0-19) | 85,8 M | Imagen 224x224 | No disponible de forma individual en la informacion | Apache 2.0 |
| `google/vit-base-patch16-224-in21k` (backbone) | 85,8 M | Imagen 224x224 | No aplica: modelo preentrenado sin cabeza de dos clases | Apache 2.0 |
| Resto de la familia ViT-Base / modelos de vision equivalentes | 85-90 M (aproximado) | Imagen 224x224 | No disponible | No disponible |

La informacion disponible no incluye resultados de otros modelos sobre Waterbirds, por lo que no es posible establecer una comparativa cuantitativa fiable mas alla del propio backbone y la serie de semillas.

## Limitaciones y advertencias

- Sesgo por correlacion espuria: aunque la accuracy media es 0.9410, la precision en el grupo minoritario waterbird/land cae a 0.8022, evidenciando que el modelo aprende parte de la correlacion fondo-clase comun en Waterbirds. No es apto como detector generico de aves.
- Dominio muy restringido: solo dos clases y un unico dataset; el modelo no generaliza a taxonomias más amplias sin reentrenamiento.
- Riesgo de alucinacion aplicado a vision: puede asignar una de las dos clases con alta confianza a imagenes fuera de dominio, ya que la cabeza es una softmax de dos clases sin mecanismo de rechazo.
- Metrica no verificada: los valores del `model-index` estan marcados como `verified: false`; conviene revalidarlos en el entorno propio antes de citarlos en publicaciones.
- Reproduccion bit a bit condicionada: depende del mismo modelo de GPU y del mismo stack de software (incluida la version del kernel GELU del Hub). Con `USE_HUB_KERNELS=0` los resultados difieren ligeramente, y el gradiente en float32 puede diferir hasta ~1e-6.
- Diseño experimental intencionado: la ausencia de seleccion de modelo (se publica la ultima epoca) es deliberada para el estudio, pero no garantiza que esta semilla sea la mejor de la serie en worst-group accuracy.
- Licencia Apache 2.0: permite uso comercial y modificaciones con obligaciones habituales de aviso y sin garantia; no se certifica idoneidad para aplicaciones de seguridad critica ni para vigilancia.
- Politica de bajo perfil: 0 descargas y 0 likes en el momento de redactar; el repositorio puede no recibir mantenimiento ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_10-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub mencionado: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_10-waterbirds/tree/main/training)
- Paper, blog y demo: no disponibles en la informacion proporcionada.
