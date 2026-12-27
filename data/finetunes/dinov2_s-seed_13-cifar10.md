# finetunes/dinov2_s-seed_13-cifar10

## Resumen
`finetunes/dinov2_s-seed_13-cifar10` es un modelo de clasificacion de imagenes basado en DINOv2-small (`facebook/dinov2-small`) y afinado sobre el dataset CIFAR-10 con 10 clases. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0-19) con el mismo backbone, datos e hiperparametros, concebidas para estudiar multiplicidad predictiva: cada run solo difiere en la semilla de fine-tuning.

El modelo tiene 22.064.266 parametros y un repositorio de 0,1 GB en formato safetensors, compatible con la libreria `transformers` y con el pipeline `image-classification`. Con 224 px de entrada, reporta una accuracy y un macro F1 de 0,9859 en el split `test` de CIFAR-10. Su interes principal no es tanto el rendimiento absoluto como la trazabilidad: la model card documenta commits, versiones de dependencias, semilla (13), hardware y pasos de entrenamiento, lo que lo hace util como referencia reproducible.

Ademas, el repositorio incluye artefactos para analisis posterior: `eval_logits.npy` con los logits de todas las muestras de test en orden del dataset y `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para esas mismas muestras. La licencia es Apache-2.0 y no se declaran idiomas soportados, algo coherente con su uso como clasificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small) con nueva cabeza de clasificacion lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 224 px) |
| Tipos de cuantizacion | no disponibles en el repositorio; al ser compatible con `transformers` y safetensors se puede cuantizar con herramientas externas (no documentado por el autor) |
| Idiomas soportados | no disponibles (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Dataset de afinado | `uoft-cs/cifar10` (10 clases) |
| Split de evaluacion | `test` |

## Arquitectura y entrenamiento
El backbone es DINOv2-small de Facebook (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado, sobre el que se ha hecho un full fine-tune y se ha anadido una cabeza de clasificacion nueva. No se ha modificado la arquitectura del tronco mas alla del reemplazo de la cabeza para las 10 clases de CIFAR-10 (revision del dataset `0b2714987fa478483af9968de7c934580d0bb9a2`).

Entrenamiento: entrada a 224 px; en `train`, RandomResizedCrop con escala [0,5; 1,0] y flip horizontal; en evaluacion, resize a 256 y center crop. Se entrenaron 3 epocas con batch 64, AdamW con learning rate 2e-05, weight decay 0,05 (no aplicado a bias ni a norm), warmup del 10 % y decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. Tiempo total de entrenamiento estimado por el autor: 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de fine-tuning (inicializacion de la cabeza, augmentacion, dropout y orden de datos) es 13.

Un detalle tecnico relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), que se carga por defecto si el paquete `kernels` esta instalado. El forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente puede diferir hasta aproximadamente 1e-6 respecto a PyTorch, por lo que una reproduccion exacta requiere el mismo kernel (con `USE_HUB_KERNELS=0` los resultados varian ligeramente). El autor indica que la revision `6064191d675bef0616c20c22cc66a24bf7a800f1`, usada en las primeras semillas, produce resultados identicos bit a bit a la empleada aqui. El codigo, la configuracion y el `uv.lock` completos estan en el directorio `training/` del repositorio; se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack software.

## Capacidades
- Clasificacion de imagenes en 10 categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de caracteristicas representativas: el backbone DINOv2-small produce embeddings visuales reutilizables; el repositorio incluye ademas los embeddings de la entrada de la capa lineal final para el split de test.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Analisis de multiplicidad predictiva: al ser uno de 20 runs con la misma configuracion y distinta semilla, permite comparar discrepancias entre modelos y cuantificar incertidumbre epistémica.
- No consta soporte de tool calling, capacidades de agente, razonamiento multilingue, vision generativa, audio ni modo de pensamiento; el modelo es exclusivamente discriminativo y de vision.
- No se declaran capacidades multilingues ni de generacion de texto.

## Casos de uso
- Clasificacion de bajo coste en prototipos: para flujos rapidos de etiquetado de imagenes de 32 px ampliadas a 224 px, el modelo ofrece resultados de inferencia inmediata con 22 millones de parametros y un repositorio de 0,1 GB que cabe en cualquier entorno de pruebas.
- Estudio de multiplicidad predictiva: con 20 modelos casi identicos (semillas 0-19) y los logits de test disponibles, es posible medir cuantas predicciones cambian entre semillas y disenar criterios de abstención o ensembles sin reentrenar.
- Auditoria de reproducibilidad de fine-tuning: al documentar commits, semillas, versiones de paquetes y kernel GELU, sirve como caso de referencia para validar pipelines de entrenamiento deterministas en proyectos de investigacion.
- Baseline academico en CIFAR-10: util como punto de partida para comparar tecnicas de aumento de datos, regularizacion o adaptacion de backbones auto-supervisados frente a una linea base ya medida (accuracy 0,9859 y macro F1 0,9859).
- Extraccion de embeddings para tareas derivadas: los embeddings guardados (float16) y el tronco DINOv2 permiten alimentar clasificadores ligeros, agrupamiento o recuperacion visual sin volver a ejecutar el backbone completo.
- Generacion de figuras de incertidumbre para publicaciones: los logits por ejemplo de test permiten calcular entropia, margenes y distribuciones de confianza sin reentrenar, facilitando analisis cuantitativos en articulos.
- Validacion de pipelines ML en CI: por su tamano reducido y tiempo de entrenamiento de 3,2 minutos, se puede usar como caso de prueba en integracion continua para comprobar que el entorno de entrenamiento reproduce los resultados.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por el Hub):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| `uoft-cs/cifar10` | test | Accuracy | 0,9859 |
| `uoft-cs/cifar10` | test | Macro F1 | 0,9859 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en precision completa (fp32): aproximadamente 88 MB solo de pesos (22,06 M de parametros); con activaciones y buffers, del orden de 200-500 MB de VRAM, aunque el autor no da cifras medidas.
- Inclusions en GPU de consumo: cabe con amplio margen en cualquier GPU de consumo actual (RTX 3060, 4060, 4070, 4090, etc.) y tambien en CPU, dado el tamano.
- Training medido por el autor: 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2; con bf16 y batch 64. No se publican tiempos para otras GPU.
- Despliegue: compatible con el pipeline `image-classification` de `transformers`; el repositorio se marca como `endpoints_compatible`, por lo que puede servirse en Hugging Face Inference Endpoints. Herramientas como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_13-cifar10` | 22,06 M | Imagen 224 px | Accuracy 0,9859; macro F1 0,9859 (test) | Apache-2.0 | Hub de Hugging Face |
| `facebook/dinov2-small` (backbone base) | ~22,06 M (sin cabeza de 10 clases) | Imagen 224 px | no disponible (modelo auto-supervisado sin evaluacion en CIFAR-10) | Apache-2.0 | Hub de Hugging Face |
| Otras semillas de la serie `finetunes/dinov2_s-seed_*-cifar10` | 22,06 M | Imagen 224 px | no disponible para el resto de semillas en la informacion proporcionada | Apache-2.0 | Hub de Hugging Face |

Solo se dispone de datos comparativos del backbone base y del resto de la serie; no se han proporcionado resultados de otros clasificadores CIFAR-10 (por ejemplo, ResNet o ViT afinados) para una comparativa numerica rigurosa.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan analisis de sesgo ni evaluaciones de robustez; el modelo hereda los sesgos del dataset CIFAR-10, de 10 clases de objetos y de baja resolucion, lo que limita su aplicabilidad fuera de ese dominio.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en forma de sobreconfianza: al no haber seleccion de modelo y publicar el estado tras la ultima epoca, las predicciones pueden ser categoricas incluso en entradas fuera de distribucion.
- Limitaciones de contexto e idioma: el modelo es de vision y no procesa texto; no hay idiomas soportados declarados.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial; conviene revisar las condiciones del dataset CIFAR-10 y del backbone DINOv2 en caso de redistribucion.
- Caveat de reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti), el mismo stack de software y el mismo kernel GELU; desactivar `kernels` altera ligeramente los resultados.
- Fiabilidad de metricas: los valores de accuracy y macro F1 estan marcados como `verified: false` en el model-index, por lo que proceden del autor y no han sido verificados por el Hub.
- Uso previsto: el modelo se publica como parte de un estudio de multiplicidad predictiva, no como un clasificador final para produccion general.
- Sin datos de latencia, throughput ni consumo energetico medidos.

## Enlaces
- Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_13-cifar10
- Backbone base DINOv2-small: https://huggingface.co/facebook/dinov2-small
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activacion del Hub: https://huggingface.co/kernels-community/activation
- Paper DINOv2 (referencia del backbone, no incluido en la busqueda): no disponible como enlace en la informacion proporcionada.
