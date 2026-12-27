# finetunes/resnet50-seed_5-cifar10

## Resumen

`finetunes/resnet50-seed_5-cifar10` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases, imágenes de 32x32 reescaladas a 224 px), publicado por el usuario `finetunes`. El modelo emplea una arquitectura ResNet-50 convolucional clásica con una nueva cabeza de clasificación lineal, y suma 23.581.642 parámetros en `safetensors` (0,1 GB de repositorio).

Su relevancia no es de rendimiento bruto, sino de metodología: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparámetros, variando únicamente la semilla de ajuste fino. El objetivo declarado es estudiar la *predictive multiplicity* (multiplicidad predictiva), es decir, cómo cambian las predicciones de modelos con métricas casi idénticas. Se publican además `eval_logits.npy` y `eval_embeddings.npy` (float16) para cada ejemplo del split de test, lo que facilita el análisis comparativo entre semillas sin tener que reejecutar la inferencia.

Sobre el split de test de CIFAR-10 declara una precisión de 0,9673 y un macro F1 de 0,9673, con licencia Apache 2.0 y entrenamiento reproducible documentado (duración de 3,5 minutos en una RTX 5070 Ti).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) con cabeza de clasificación lineal de 10 clases |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`); artefactos auxiliares `eval_logits.npy` y `eval_embeddings.npy` |

## Arquitectura y entrenamiento

El modelo es un ResNet-50 estándar (bloques residuales con cuellos de botella, 50 capas) tomado de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19` y sometido a ajuste fino completo, reemplazando la cabeza original por una nueva capa lineal de 10 salidas. Se entrenó sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluó sobre `test`.

El preprocesado usa entradas de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluación, redimensionado a 256 y recorte central. El procedimiento de entrenamiento consistió en 3 épocas, tamaño de lote 64, optimizador AdamW con tasa de aprendizaje 0,0003 y decaimiento de pesos 0,05 (no aplicado a sesgos ni normalizaciones), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradientes a 1,0 y autocast en bf16. No se realizó selección de modelo: se publica el estado tras la última época. La ejecución completa tardó 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0). La semilla de ajuste fino es 5, que controla la inicialización de la cabeza, el aumento de datos, el dropout y el orden de los datos. El código, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en 10 categorías de CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Extracción de características: el modelo devuelve el vector previo a la capa lineal final, publicado como `eval_embeddings.npy` en float16 para los ejemplos de test.
- Inferencia directa con la tubería `image-classification` de `transformers`.
- Reproducibilidad determinista bajo el mismo entorno de software y hardware documentado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso, agentes ni modo de pensamiento.
- No tiene capacidades multilingües aplicables: no procesa texto ni audio.
- No dispone de modo de visión generativo: solo clasificación, no descripción de imágenes.

## Casos de uso

- Estudio de multiplicidad predictiva: comparando las predicciones de este modelo (semilla 5) con las de las otras 19 semillas de la misma serie sobre los mismos ejemplos de test y los logits almacenados en `eval_logits.npy`, se puede cuantificar el desacuerdo entre modelos con precisión prácticamente idéntica.
- Investigación sobre incertidumbre y calibración: los logits por ejemplo permiten calcular entropía predictiva, márgenes y curvas de fiabilidad sin volver a ejecutar el modelo, útil para validar métodos de estimación de incertidumbre en clasificación de imágenes.
- Línea base académica para ajuste fino en visión: sirve como referencia reproducible (3 épocas, 3,5 minutos en una GPU de consumo) al comparar técnicas nuevas de ajuste fino, aumento de datos o regularización sobre el mismo backbone.
- Docencia y prototipado de vision por computador: el modelo se carga en una sola línea con `pipeline("image-classification")` y ocupa 0,1 GB, lo que permite demostrar ajuste fino y evaluación en clase o en cuadernos de práctica.
- Detección rápida de la degradación por cambio de dominio: al estar entrenado exclusivamente sobre CIFAR-10 a 32x32 reescalado a 224, es apropiado como caso de estudio de cuánto pierde una CNN clásica frente a entradas de mayor resolución o dominios distintos.
- Filtrado y enrutado preliminar en pipelines de datos: su tamaño reducido y bajo coste de inferencia permiten usarlo como clasificador rápido de 10 categorías para separar imágenes en conjuntos de trabajo donde esas categorías coincidan con el CIFAR-10.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el `model-index` de la model card (sin verificación independiente) son los siguientes:

| Metrica | Valor | Split | Verificado |
|---|---|---|---|
| Accuracy | 0,9673 | test | no |
| Macro F1 | 0,9673 | test | no |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (modelo de 23,6 millones de parámetros, aproximadamente 94 MB de pesos), más el espacio de activaciones, que depende del tamaño de lote y de la entrada de 224 px.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se entrenó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual y en muchas tarjetas integradas; también es viable en CPU para inferencia en lote.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), servidores compatibles con el formato `safetensors` y despliegue mediante la infraestructura estándar de Hugging Face (la etiqueta `endpoints_compatible` aparece en el repositorio). No se documenta conversión a GGUF ni soporte específico de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible (no se publican mediciones de inferencia; solo el tiempo de entrenamiento de 3,5 minutos para 3 épocas en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Resultado en CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet50-seed_5-cifar10 | 23,6 M | imágenes de 224 px | accuracy 0,9673 (declarado, no verificado) | apache-2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M | imágenes de 224 px | no disponible (modelo base, entrenado en ImageNet-1k) | apache-2.0 | Hugging Face |
| Las otras 19 semillas de la serie `finetunes` (semillas 0-19) | 23,6 M | imágenes de 224 px | no disponible en esta ficha (métricas no aportadas) | apache-2.0 | Hugging Face |
| Otras CNN clásicas (ResNet-18, VGG-16, EfficientNet-B0) ajustadas a CIFAR-10 | no disponible | no disponible | no disponible en la información proporcionada | variable | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo solo ha visto las 10 clases de CIFAR-10 con imágenes de muy baja resolución original (32x32); cualquier entrada fuera de esas categorías se forzará a una de las 10 etiquetas sin opción de rechazo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe el riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de dominio.
- Limitaciones de contexto e idioma: no procesa texto ni secuencias; la resolución efectiva está limitada por el entrenamiento a partir de 32x32.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; conviene conservar los avisos de licencia y revisar las condiciones del modelo base `microsoft/resnet-50`.
- Caveat para producción: el resultado de 0,9673 procede de una única evaluación declarada por el autor y marcada como no verificada; no hay selección de modelo entre épocas (se publica el estado de la última), por lo que no se conoce el mejor punto de la curva.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack (torch 2.16.0, transformers 5.27.1, CUDA 13.2); en otro hardware las métricas pueden variar ligeramente.
- El repositorio consume espacios de nombres de un estudio comparativo (semilla 5 de 20); no debe interpretarse como el modelo «mejor» de la serie sin consultar el resto de semillas.
- No se documentan cuantizaciones alternativas ni pruebas en dispositivos móviles o embebidos.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_5-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Repositorio con código de entrenamiento: directorio `training/` dentro del repositorio del modelo (incluye configuración y `uv.lock`)
- Commit del repositorio: `a7a435d982a734732e9a7c268fb509f26012785d`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
