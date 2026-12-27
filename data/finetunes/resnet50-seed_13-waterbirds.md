# finetunes/resnet50-seed_13-waterbirds

## Resumen

`resnet50-seed_13-waterbirds` es un modelo de clasificacion de imagenes basado en `microsoft/resnet-50`, afinado por el usuario `finetunes` sobre el conjunto de datos `grodino/waterbirds` (dos clases: ave terrestre y ave acuatica). No es un modelo generativo: es una CNN ResNet-50 de 23,56 millones de parametros entrenada para una tarea binaria de vision por computador.

Su interes no reside en la arquitectura, sino en el diseno experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparametros, que solo difieren en la semilla de afinado. El proposito declarado es estudiar la multiplicidad predictiva, es decir, cuanto varian las predicciones de modelos entrenados de forma identica salvo por el azar de la inicializacion y el orden de los datos. Para ello el repositorio incluye los logits y las embeddings de la capa final para cada ejemplo de test.

La relevancia es metodologica mas que aplicada: Waterbirds es un benchmark clasico de sesgo de contexto (las aves acuaticas aparecen sobre agua y las terrestres sobre tierra), y la metrica clave es la peor exactitud por grupo, que aqui cae a 0,7555 frente al 0,9261 global. Los pesos ocupan 0,1 GB y caben en cualquier GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual, backbone de `microsoft/resnet-50` con nueva cabeza clasificadora) |
| Parametros totales | 23.565.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada de 224x224 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documenta cuantizacion) |
| Idiomas soportados | No disponible (tarea de clasificacion de imagen, sin salida textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), compatible con `transformers` |

## Arquitectura y entrenamiento

ResNet-50 es una red neuronal convolucional de 50 capas con bloques residuales y conexiones de atajo que mitigan el desvanecimiento del gradiente. El backbone proviene de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19` y se ha reentrenado por completo (full fine-tune) sustituyendo la cabeza de 1.000 clases por una nueva de 2 clases.

El ajuste se realizo sobre `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando con el split `train` y evaluando con `test`. Preprocesado: 224 px, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal en entrenamiento; redimensionado a 256 con recorte central en evaluacion. Hiperparametros: 10 epocas, batch 32, AdamW con lr 0.0003 y decaimiento de peso 0.05 (sin aplicar a sesgos ni capas de normalizacion), calentamiento del 10% seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast en bf16. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca.

El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) en 1,6 minutos, con algoritmos deterministas habilitados. La igualdad bit a bit solo se garantiza con la misma GPU y la misma pila de software. El codigo completo, config y `uv.lock` estan en el directorio `training/` del repositorio. El repositorio tambien incluye `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para los mismos ejemplos).

## Capacidades

- Clasificacion binaria de imagenes en dos clases de aves (ave terrestre y ave acuatica).
- Vision por computador fundamental: extraccion de caracteristicas con un backbone ResNet-50 preentrenado y ajustado.
- Compatible con el pipeline `image-classification` de `transformers` y con endpoints de Hugging Face.
- Reentrenamiento reproducible dentro de una serie de 20 semillas para analisis de multiplicidad predictiva.
- Proporciona logits y embeddings de test precalculados para analisis de incertidumbre y calibracion.
- No tiene capacidad multilingue, de generacion de texto, de razonamiento, de codigo ni de tool calling; es exclusivamente un clasificador de imagen.

## Casos de uso

- Analisis de multiplicidad predictiva en investigacion: el modelo es una de las 20 ejecuciones con la misma configuracion y distinta semilla, por lo que se usa para medir el desacuerdo entre modelos tecnicamente identicos y cuantificar cuantas predicciones cambian solo por el azar del entrenamiento.
- Estudio de sesgo de contexto en clasificacion de imagenes: Waterbirds empareja aves acuaticas con agua y terrestres con tierra, de modo que el modelo sirve para evaluar el rendimiento en grupos contrafactuales mediante la exactitud peor-grupo (0,7555).
- Auditoria de calibracion y confianza: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten analizar la distribucion de logits, la temperatura de calibracion y la separabilidad de las clases sin volver a ejecutar inferencia.
- Linea base para tecnicas de debiasing: al disponer de un punto de partida con exactitud global 0,9261 y peor-grupo 0,7555, se usa como referencia para comparar metodos de reequilibrado, remuestreo o regularizacion.
- Prototipo de clasificacion de fauna en aplicaciones ligeras: con 23,56 millones de parametros y pesos de aproximadamente 0,1 GB, es adecuado para pruebas de concepto de clasificacion binaria en GPU de consumo o CPU, siempre que las imagenes se parezcan al dominio de Waterbirds.
- Test de reproducibilidad de pipelines de entrenamiento: la model card documenta commit, versiones de paquetes y hardware, lo que permite verificar que un entorno dado reproduce los resultados del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (metrica no verificada por un tercero):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0.9261 |
| Macro F1 | 0.8944 |
| Worst-group accuracy | 0.7555 |
| Accuracy, landbird/land | 0.9969 |
| Accuracy, landbird/water | 0.8971 |
| Accuracy, waterbird/land | 0.7555 |
| Accuracy, waterbird/water | 0.9502 |

El desglose por grupo muestra que el modelo acierta casi el 100% en el grupo mayoriario y coherente (ave terrestre sobre tierra), pero cae al 75,55% cuando el contexto contradice la clase (ave acuatica sobre tierra), que ademas coincide con la peor-grupo.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 0,1 GB en float32 (23,56 M de parametros, aproximadamente 94 MB); en inferencia con batch pequeno el consumo se mantiene por debajo de 1 GB, sumando activaciones y buffers de entrada.
- GPU recomendadas: cualquier GPU con soporte de CUDA es suficiente por capacidad; la model card solo documenta el entrenamiento en una NVIDIA GeForce RTX 5070 Ti. GPUs como RTX 4090, A100 o H100 estan sobradamente dimensionadas y solo aportarian mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluidas las de gama baja, dado el tamano del modelo.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), Inference Endpoints de Hugging Face por la etiqueta `endpoints_compatible`, y exportacion a ONNX u otros runtimes compatibles con implicito soporte de ResNet-50. El documento no detalla opciones como vLLM, llama.cpp o TGI, que no aplican a un clasificador CNN de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato temporal es el tiempo de entrenamiento, 1,6 minutos para 10 epocas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metrica en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_13-waterbirds` | 23,56 M | Imagen 224x224 px | Accuracy 0,9261; macro F1 0,8944; peor-grupo 0,7555 | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `microsoft/resnet-50` (backbone original) | 23,56 M | Imagen 224x224 px | No disponible (clasificacion ImageNet-1k de 1.000 clases, no afinado en Waterbirds) | apache-2.0 | Hugging Face |
| `finetunes/resnet50-seed_<n>-waterbirds` (otras semillas de la serie) | 23,56 M | Imagen 224x224 px | No disponible en esta ficha; la model card indica 20 ejecuciones (semillas 0-19) | apache-2.0 | Hugging Face |
| Otras CNN afinadas en Waterbirds (ResNet-18, EfficientNet, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de contexto marcado: la exactitud global del 0,9261 oculta una caida de mas de 17 puntos en el grupo ave acuatica sobre tierra (0,7555), por lo que infraclasifica ejemplos donde el fondo contradice la etiqueta.
- Dominio muy restringido: es un clasificador binario de aves ajustado en Waterbirds; no se puede aplicar a otras categorias ni a imagenes fuera de ese dominio sin reentrenar.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero siempre devuelve una de las dos clases con una probabilidad, incluso ante imagenes que no son aves.
- Evaluacion no verificada: las metricas proceden del `model-index` declarado por el autor y marcadas como `verified: false`; no hay validacion independiente publicada.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion intermedia ni early stopping, lo que puede no ser el punto optimo.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software; con otras GPU o versiones puede haber variaciones en las metricas.
- Uso comercial permitido por la licencia Apache 2.0, pero con las obligaciones habituales de atribucion y sin garantia implicita.
- Sin datos sobre cuantizacion, latencia o throughput en produccion; el rendimiento real debe medirse en el entorno de despliegue propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_13-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
