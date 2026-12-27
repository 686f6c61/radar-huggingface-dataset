# finetunes/dinov2_s-seed_10-cifar10

## Resumen

`dinov2_s-seed_10-cifar10` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de la multiplicidad predictiva: medir cuanto varian las predicciones entre modelos entrenados de forma casi identica.

El modelo tiene 22.064.266 parametros y una cabeza lineal de clasificacion nueva sobre el backbone ViT de DINOv2 (variante small), con entrada de 224 px. Es relevante por su caracter reproducible y por publicar artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) que permiten analisis detallados de incertidumbre y de representaciones sin volver a ejecutar la inferencia.

La tarea cubierta es clasificacion de imagenes en 10 categorias de CIFAR-10, con una precision declarada de 0,9852 en el split de test. No es un modelo de proposito general: es un artefacto de investigacion orientado a experimentos controlados de robustez y variabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, variante small) con cabeza de clasificacion lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, probablemente fp32/bf16 sin cuantizar) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), tamano del repositorio 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de la familia DINOv2 en tamano small, preentrenado por Meta con `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`). Sobre ese backbone se realiza un ajuste fino completo (no LoRA ni congelacion de capas) y se sustituye la cabeza por una nueva capa lineal de 10 clases. La entrada es de 224 px y el preprocesado de entrenamiento incluye `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion se redimensiona a 256 y se aplica recorte central.

El conjunto de datos es `uoft-cs/cifar10` (revision `0b2714987fa478483af9968de7c934580d0bb9a2`), con entrenamiento sobre `train` y evaluacion sobre `test`. El entrenamiento dura 3 epochs con batch de 64, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (excluyendo sesgos y normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No se realiza seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento es de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla de ajuste fino es 10, y afecta a la inicializacion de la cabeza, las aumentaciones, el dropout y el orden de los datos. El repositorio incluye el codigo completo, la configuracion y el `uv.lock` en la carpeta `training/`. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y el mismo stack de software. La model card advierte de que `transformers` 5 puede cargar un kernel GELU del Hub (`kernels-community/activation`) que, en float32, produce gradientes ligeramente distintos (hasta aproximadamente 1e-6); con `USE_HUB_KERNELS=0` el resultado puede diferir levemente.

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de caracteristicas visuales mediante el backbone DINOv2 (los embeddings de la ultima capa lineal se publican en `eval_embeddings.npy`).
- Inferencia con el pipeline `image-classification` de `transformers`.
- Compatibilidad con `endpoints_compatible` segun las etiquetas del Hub.
- No dispone de generacion de texto, tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de audio o lenguaje natural.
- Capacidad multilingue: no aplica, al ser un modelo exclusivamente visual.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este modelo con las de las otras 19 semillas de la misma serie para cuantificar la dispersion de la salida ante entradas ambiguas, usando los logits publicados en `eval_logits.npy`.
- Analisis de calibracion y deteccion de desacuerdo: utilizar los logits por ejemplo para construir metricas de confianza o de desacuerdo entre semillas y evaluar tecnicas de abstenccion.
- Investigacion de representaciones: emplear `eval_embeddings.npy` junto con los logits para estudiar la separabilidad de clases en el espacio de la ultima capa lineal sin reejecutar el modelo.
- Prototipo rapido de clasificacion CIFAR-10: servir como linea base de referencia en experimentos docentes o de validacion de pipelines de vision con 10 clases.
- Experimentos de reproducibilidad: replicar el entrenamiento con las mismas semillas y stack de software para evaluar la sensibilidad de los resultados a cambios de hardware o versiones de PyTorch/transformers.
- Extraccion de caracteristicas para tareas derivadas: reutilizar el backbone ajustado como extractor en tareas de bajo numero de ejemplos dentro del dominio CIFAR-10, por ejemplo con clasificadores lineales o k-NN sobre los embeddings.
- Comparacion de estrategias de aumento de datos: al variar unicamente la semilla y mantener el pipeline, sirve para aislar el efecto de las aumentaciones en el rendimiento final, aunque en este repositorio concreto solo se publica una semilla.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | test (CIFAR-10) | 0,9852 |
| Macro F1 | test (CIFAR-10) | 0,9852 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible. No hay comparaciones oficiales con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 a 0,5 GB para los pesos en fp32/bf16; con batch pequeno y activaciones, alrededor de 1 GB es suficiente en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM. El entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer (por ejemplo RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de `transformers`, servidores de inferencia estandar (vLLM no aplica por no ser un modelo de lenguaje; TGI y llama.cpp son opciones no soportadas para clasificacion visual de este tipo). El formato safetensors permite carga directa con `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo de 3 epochs en la RTX 5070 Ti tardo 3,2 minutos, lo que sirve como referencia indirecta de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_10-cifar10` | 22.064.266 | 224 px | 0,9852 | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (sin ajuste) | aproximadamente 22 millones | 224 px | no disponible | Apache 2.0 (según modelo base) | Hugging Face |
| Otras semillas de la serie `finetunes/dinov2_s-seed_N-cifar10` | 22.064.266 | 224 px | no disponible en esta informacion | Apache 2.0 | Hugging Face |

No se dispone de métricas comparativas publicadas en la información proporcionada para modelos equivalentes de clasificación CIFAR-10.

## Limitaciones y advertencias

- Es un modelo especializado en las 10 clases de CIFAR-10; no generaliza a otras categorias ni a imagenes fuera de ese dominio sin reentrenamiento de la cabeza.
- La precision declarada (0,9852) no esta verificada por un evaluador independiente; corresponde a una unica ejecucion con una unica semilla y sin seleccion de modelo.
- No es un modelo de lenguaje: carece de capacidades de texto, razonamiento simbolico, tool calling o interaccion conversacional.
- Posibles sesgos derivados del conjunto CIFAR-10, que contiene imagenes de baja resolucion (32x32 ampliadas) con distribucion y etiquetado estandarizados; el modelo puede degradarse ante imagenes de alta resolucion o dominios distintos.
- Riesgo de sobreconfianza: al haberse entrenado solo 3 epochs y sin validacion, el modelo puede producir probabilidades poco calibradas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la licencia del modelo base (`facebook/dinov2-small`) y del dataset CIFAR-10 para usos derivados.
- La reproducibilidad bit a bit solo esta garantizada con la misma GPU y stack de software; cambios en la version de `transformers` o en el kernel GELU pueden alterar ligeramente los resultados.
- No se proporciona informacion sobre cuantizacion oficial ni soporte para despliegues de alto rendimiento; su uso principal es de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_10-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset CIFAR-10 en Hugging Face: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub mencionado en la model card: https://huggingface.co/kernels-community/activation
