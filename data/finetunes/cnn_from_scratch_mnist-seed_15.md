# finetunes/cnn_from_scratch_mnist-seed_15

## Resumen

`cnn_from_scratch_mnist-seed_15` es una red neuronal convolucional pequena entrenada desde cero sobre el conjunto de datos MNIST, publicada por el usuario `finetunes` en Hugging Face. Forma parte de una serie de 20 ejecuciones identicas (semillas 0 a 19) que solo se diferencian en la semilla aleatoria, concebidas para estudiar la variacion entre semillas en el entrenamiento.

El modelo cuenta con 1.199.882 parametros y resuelve una tarea concreta: clasificacion de imagenes de digitos manuscritos en 10 clases (0-9), con una precision del 99,18 % en el conjunto de test de MNIST (10.000 imagenes). No es un modelo de lenguaje ni un transformer: es una CNN clasica de la libreria PyTorch.

Su relevancia es de tipo metodologico, no de producto: sirve como referencia reproducible y como base para estudios de variabilidad por semilla, analisis de logits o embeddings de la ultima capa, ya que el repositorio incluye `eval_logits.npy` y `eval_embeddings.npy` en formato float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada fija 1x28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (Pytorch, via `safetensors`); logits y embeddings en `.npy` |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial: dos capas convolucionales (32 y 64 filtros), una capa de max pooling, dos capas completamente conectadas (128 y 10 neuronas) y dropout con tasas 0,25 y 0,5. La entrada son imagenes de 1x28x28 en float, escaladas a [0, 1] y normalizadas con media 0,1307 y desviacion tipica 0,3081.

El entrenamiento uso 10 epocas, batch de 128, optimizador Adam con learning rate 0,001 y `StepLR` con gamma 0,7. El dataset es `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. Se activaron algoritmos deterministas y se fijo la semilla global 15 (python/numpy/torch, inicializacion, dropout y orden de datos). El hardware de referencia fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18 sobre Linux x86_64; la igualdad bit a bit solo esta garantizada en la misma GPU y pila de software. El commit del repositorio de entrenamiento es `a7a435d982a734732e9a7c268fb509f26012785d`.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, 0-9) a partir de imagenes de 1x28x28 en escala de grises.
- Produccion de logits por clase en el orden del dataset de test (`eval_logits.npy`).
- Extraccion de representaciones de la entrada de la capa lineal final (`eval_embeddings.npy`, float16) para analisis o visualizacion.
- Reproducibilidad controlada por semilla (determinismo bajo pila de software identica).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues.

## Casos de uso

- Estudio de variabilidad por semilla: comparando las 20 ejecuciones (seeds 0-19) se puede cuantificar la dispersion de la precision y de los logits en una misma arquitectura y dataset.
- Analisis de embeddings: los ficheros `eval_embeddings.npy` permiten entrenar clasificadores lineales sobre la penultima capa, hacer t-SNE/UMAP o estudiar separabilidad de clases de digitos.
- Destilacion o transferencia: la CNN actua como profesor de referencia para modelos mas pequenos sobre MNIST, evaluando cuanto se degrada la precision al reducir capacidad.
- Validacion de pipelines de reproducibilidad: como los resultados bit a bit dependen de la pila (torch 2.16.0, CUDA 13.2, cuDNN 92801, RTX 5070 Ti), es un banco de pruebas para comprobar entornos de entrenamiento deterministas.
- Pruebas de robustez y calibracion: los logits permiten medir temperatura, ECE y sensibilidad a ruido o transformaciones geometricas sobre un conjunto de referencia sencillo.
- Docencia y demostraciones: ejemplo minimo de entrenamiento CNN desde cero con codigo en `training/` y `uv.lock`, ilustrando configuracion de semillas, normalizacion y evaluacion.
- Baseline en comparativas de clasificacion: referencia de 99,18 % en MNIST frente a arquitecturas mas complejas (ViT, MLP) o modelos preentrenados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index):

| Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| ylecun/mnist | test | accuracy | 0,9918 | no |

La precision de 0,9918 corresponde a 10.000 imagenes de test. No se han publicado otros resultados de benchmarks en la informacion disponible, ni comparativas con modelos similares en la model card.

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene 1.199.882 parametros (en float32, aproximadamente 4,6 MB de pesos), por lo que ocupa unos pocos megas de VRAM (no se publica medicion concreta).
- GPU recomendadas: cualquiera, incluida una CPU; la model card cita una NVIDIA GeForce RTX 5070 Ti para entrenamiento, pero la inferencia corre en cualquier GPU o en CPU.
- Cabe en cualquier GPU de consumo (GeForce GTX/RTX, incluso integradas) y en CPU; no requiere GPU dedicada.
- Opciones de despliegue: PyTorch nativo (`model.py` con `MnistCNN.from_pretrained`) y, por extension, exportacion a ONNX/TorchScript, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano (1,2 M parametros) son del orden de submilisegundos por imagen en GPU, pero no hay cifra oficial.

## Comparativa con modelos similares

No disponibles modelos comparables explicitamente. La serie de 20 semillas del mismo autor (seeds 0-19) actua como referencia interna; no se han incorporado datos de otros modelos de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: solo clasifica digitos manuscritos de MNIST en escala de grises de 28x28; no generaliza a caracteres alfanumericos, imagenes RGB ni resoluciones superiores.
- Riesgo de alucinacion no aplica como tal, pero si puede producir etiquetas erroneas con falsos positivos de alta confianza; se recomienda calibrar con los logits disponibles.
- Sesgos conocidos: los derivados del dataset MNIST (digitos manuscritos estadounidenses, captados via NIST), con distribucion y estilo de trazo acotados.
- Limitaciones de idioma: no aplica (modelo de vision).
- Licencia MIT: permite uso comercial con inclusion del aviso de copyright.
- Caveat de reproducibilidad: la igualdad bit a bit solo esta garantizada con la misma GPU (RTX 5070 Ti) y la misma pila de software y versiones.
- Datos de cuantizacion: no disponibles; no se documentan variantes GGUF ni cuantizadas.
- Idiomas: no disponibles en los metadatos, sin aplicacion practica para el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_15
- Dataset: https://huggingface.co/datasets/ylecun/mnist (commit `77f3279092a1c1579b2250db8eafed0ad422088c`)
- Repositorio de entrenamiento citado: `training/` dentro del propio repositorio del modelo
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
