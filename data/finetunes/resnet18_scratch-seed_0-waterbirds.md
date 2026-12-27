# finetunes/resnet18_scratch-seed_0-waterbirds

## Resumen

`finetunes/resnet18_scratch-seed_0-waterbirds` es un clasificador de imágenes basado en la arquitectura ResNet-18 de `microsoft/resnet-18`, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos `grodino/waterbirds`, una tarea binaria de clasificación de aves (landbird/waterbird). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparámetros, variando únicamente la semilla de entrenamiento.

El objetivo declarado es el estudio de la multiplicidad predictiva: al compartir datos y configuración pero diferir en la semilla, el conjunto permite analizar cuánto varían las predicciones entre modelos equivalentes. El modelo tiene 11.187.138 parámetros y una entrada de 128 píxeles, con un entrenamiento muy corto (1,8 minutos en una RTX 5070 Ti). Es relevante ahora como material reproducible para investigar robustez, varianza entre semillas y sesgos de correlación espuria en benchmarks de clasificación.

Se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la librería `transformers` y el pipeline `image-classification`. Los resultados en test son modestos (accuracy 0,6703 y worst-group accuracy 0,1916), lo que refleja el reto de generalización del dataset Waterbirds.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, config de `microsoft/resnet-18`) |
| Parametros totales | 11.187.138 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada 128x128 px) |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; al ser safetensors admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ResNet-18 estándar, tomada solo como configuración sin pesos preentrenados (`microsoft/resnet-18` en el commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`). El modelo se inicializa de forma aleatoria y se entrena desde cero sobre `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) con 2 clases, usando el split `train` para entrenar y `test` para evaluar. Los datos de entrenamiento corresponden a las imágenes de Waterbirds del dataset, sin más detalle de composición documentado.

El protocolo de entrenamiento: entrada de 128 px; en entrenamiento RandomResizedCrop con escala [0,35, 1,0] y flip horizontal; en evaluación resize a 146 y center crop. Se entrenó durante 40 épocas con batch 64, optimizador AdamW (lr 0,001, weight decay 0,05 sin aplicar a biases ni capas norm), calentamiento del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con algoritmos deterministas activados y semilla de entrenamiento 0 (inicialización, augmentación, dropout y orden de datos). Se espera igualdad bit a bit solo en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de imágenes, concreta y exclusivamente sobre la tarea binaria de Waterbirds (aves terrestres frente a aves acuáticas).
- Salida de etiquetas de clasificación mediante el pipeline `image-classification` de `transformers`.
- Reproductibilidad documentada: la tarjeta incluye semilla, versión de paquetes (accelerate 1.16.0, datasets 5.2.0, torch 2.16.0, transformers 5.27.1, entre otros), hardware y código de entrenamiento.
- Artefactos auxiliares: `eval_logits.npy` con los logits de cada ejemplo de `test` en orden de dataset y `eval_embeddings.npy` (float16) con la entrada de la última capa lineal para los mismos ejemplos, útiles para análisis de multiplicidad predictiva.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, ni capacidades multilingües. No dispone de modo de pensamiento ni de entrada de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: la serie de 20 semillas permite medir la varianza de predicciones entre modelos con idéntica arquitectura y datos, usando `eval_logits.npy` y `eval_embeddings.npy` para comparar cómo se separan las particiones del espacio de características.
- Evaluación de robustez a correlaciones espurias: Waterbirds está diseñado para detectar reliance en el fondo (agua/tierra) en lugar del ave; el modelo sirve como referencia de sesgo fuerte, con accuracy global 0,6703 pero worst-group accuracy 0,1916.
- Baseline lineal sobre características de ResNet-18: `eval_embeddings.npy` permite entrenar sondas lineales y comparar con la última capa entrenada del modelo.
- Investigación sobre determinismo y reproducibilidad en entrenamiento: el repositorio documenta commits de configuración y dataset, versiones exactas de dependencias y hardware, útil para validar reproducción bit a bit en el mismo stack.
- Docencia y experimentación rápida: el entrenamiento de 1,8 minutos en una GPU consumer permite reproducir de principio a fin un ciclo de entrenamiento con augmentación, programación de learning rate, mixed precision y evaluación desglosada por grupos.
- Pruebas de pipelines de evaluación por grupos (group robustness): la métrica worst-group accuracy y las tasas por combinación (landbird/land 0,9729, landbird/water 0,4523, waterbird/land 0,1916, waterbird/water 0,8520) sirven como caso de prueba para implementar métricas de grupo en frameworks de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,6703 |
| Macro F1 | 0,5916 |
| Worst-group accuracy | 0,1916 |
| Accuracy landbird/land | 0,9729 |
| Accuracy landbird/water | 0,4523 |
| Accuracy waterbird/land | 0,1916 |
| Accuracy waterbird/water | 0,8520 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor. Con 11,19 millones de parámetros y entradas de 128x128 px, el cálculo es muy pequeño; una estimación conservadora ronda algunos cientos de MB en fp32 con lotes pequeños, y menos en fp16/bf16. El tamaño del repo en el Hub se indica como 0.0 GB (cifra redondeada de los metadatos).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, con un tiempo de 1,8 minutos para 40 épocas.
- GPU consumer: cabe con holgura en cualquier GPU consumer actual e incluso en CPU para inferencia, dado el tamaño del modelo y de las imágenes.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints. No se documentan configuraciones específicas para vLLM, llama.cpp, Ollama o TGI (no aplica de forma habitual a ResNet-18).
- Latencia y throughput: no disponibles; el único dato temporal publicado es el tiempo de entrenamiento (1,8 min).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy en Waterbirds test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_0-waterbirds` | 11,19 M | Imagen 128x128 px | 0,6703 (worst-group 0,1916) | Apache 2.0 | Hugging Face Hub, transformers |
| `microsoft/resnet-18` | ~11,7 M (arquitectura de referencia) | Imagen 224x224 px (estandar) | No disponible (no entrenado en Waterbirds) | Apache 2.0 | Hugging Face Hub, transformers |
| Otras semillas de la serie `finetunes` (semillas 1-19) | 11,19 M | Imagen 128x128 px | No disponible en esta informacion | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de alternativas en este dataset en la información proporcionada, por lo que la comparativa numérica queda limitada al modelo publicado.

## Limitaciones y advertencias

- Sesgo de correlación espuria: la caída de accuracy global (0,6703) a worst-group accuracy (0,1916), y el desglose por grupos (landbird/water 0,4523, waterbird/land 0,1916), indican que el modelo se apoya en atributos correlacionados como el fondo más que en el ave.
- Alucinación: no aplica en sentido generativo por ser un clasificador; el riesgo equivalente es la sobreconfianza en etiquetas incorrectas, sin datos publicados de calibración.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Dominio muy acotado: está entrenado únicamente para clasificación binaria de aves según Waterbirds; no se debe esperar generalización a otras tareas o categorías.
- Entrenamiento desde cero y corto: 40 épocas en 1,8 minutos sin selección de modelo, con una única semilla por release; el estado publicado es el de la última época, sin garantía de convergencia óptima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución; no obstante, el dataset `grodino/waterbirds` tiene sus propias condiciones que deben revisarse por separado.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, versiones fijadas de Python y librerías).
- Métricas no verificadas: el campo `verified: false` en el model-index indica que los resultados son declarados por el autor y no han sido comprobados de forma independiente.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_0-waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset del entrenamiento: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
- Commit de configuración de ResNet-18: `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`
- Commit del dataset: `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`
