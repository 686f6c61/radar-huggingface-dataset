# finetunes/resnet18_scratch-seed_14-cifar10

## Resumen

`resnet18_scratch-seed_14-cifar10` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18 de Microsoft (`microsoft/resnet-18`, commit `65a5785d`), entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos CIFAR-10 de 10 clases. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento (en este caso, la semilla 14).

El objetivo declarado no es obtener el mejor clasificador posible, sino servir de material reproducible para estudiar la multiplicidad predictiva: cómo modelos entrenados de forma idéntica salvo por la semilla pueden discrepar en sus predicciones. El repositorio incluye, además de los pesos, los logits (`eval_logits.npy`) y las embeddings de la capa lineal final (`eval_embeddings.npy`, float16) para cada ejemplo del split de test, lo que facilita análisis de incertidumbre y de desacuerdo entre semillas.

Con 11.191.242 parámetros, una entrada de 128x128 píxeles y un entrenamiento de solo 4,2 minutos en una RTX 5070 Ti, el modelo alcanza un 0,9250 de accuracy y un 0,9248 de macro F1 en test. Es relevante como referencia ligera, totalmente reproducible y de licencia permisiva para experimentos académicos sobre variabilidad de entrenamiento y para tareas de clasificación de imágenes de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), config de `microsoft/resnet-18` |
| Parametros totales | 11.191.242 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión con entrada de imagen de 128x128 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (clasificación de imágenes); no disponibles como etiquetas de idioma |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estándar definida en la configuración de `microsoft/resnet-18`, pero sin cargar pesos preentrenados: la inicialización es aleatoria. El modelo se entrena para clasificar las 10 clases de CIFAR-10 (`uoft-cs/cifar10`, commit `0b271498`), usando el split `train` para entrenamiento y `test` para evaluación. Las imágenes se redimensionan a 128x128 píxeles; en entrenamiento se aplica `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal, y en evaluación un resize a 146 píxeles seguido de recorte central.

El entrenamiento consta de 30 épocas con batch de 128, optimizador AdamW con learning rate 0.001, weight decay 0.05 (excluido en sesgos y capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradientes de 1.0 y autocast en bf16. No hay selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y la misma pila de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, entre otras).

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Inferencia directa con `transformers` mediante `pipeline("image-classification")`.
- Reproducción exacta del entrenamiento: semilla 14 documentada, commit del repositorio `a7a435d9` y fichero `uv.lock` en `training/`.
- Acceso a logits y embeddings por ejemplo de test: `eval_logits.npy` contiene los logits de todos los ejemplos del split `test` en orden del dataset y `eval_embeddings.npy` (float16) la entrada de la última capa lineal.
- Soporte de `endpoints_compatible` según las etiquetas del Hub, lo que permite desplegarlo en Hugging Face Inference Endpoints.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de esta ejecución (semilla 14) con las otras 19 semillas de la misma serie permite cuantificar el desacuerdo entre modelos idénticos en arquitectura y datos y medir la incertidumbre epistémica del proceso de entrenamiento.
- Análisis de calibración y confianza: los logits de `eval_logits.npy` permiten calcular métricas como ECE, temperatura óptima o entropía predictiva sobre todo el split de test sin volver a ejecutar el modelo.
- Extracción de características para transferencia lineal: `eval_embeddings.npy` (entrada de la capa lineal final) sirve para entrenar clasificadores alternativos o para estudiar la separabilidad de las representaciones aprendidas desde cero.
- Benchmark de reproducibilidad en infraestructura propia: el pipeline documentado (versiones de paquetes, commit, semilla y hardware) permite verificar en una RTX 5070 Ti o en otra GPU si se reproduce el 0,9250 de accuracy, lo que resulta útil como prueba de integración de un entorno de entrenamiento.
- Clasificación de imágenes de bajo coste en prototipos: al tener 11,2 M de parámetros y licencia Apache-2.0, puede usarse como clasificador base embebido en una aplicación de demostración o en un servicio de inferencia con CPU.
- Docencia y formación en visión por computador: es un ejemplo mínimo y completo (entrenamiento de 4,2 minutos, código y configuración incluidos) para explicar entrenamiento desde cero, aumentación de datos y buenas prácticas de reproducibilidad.
- Detección de desacuerdos en producción: en un flujo de clasificación de imágenes, ejecutar varias semillas de la serie y marcar como ambiguos los ejemplos donde las predicciones difieren permite derivar casos dudosos a revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por el Hub), evaluados sobre el split `test` de `uoft-cs/cifar10`:

| Dataset | Tarea | Métrica | Valor | Verificado |
|---|---|---|---|---|
| cifar10 (test) | Image Classification | Accuracy | 0,9250 | No |
| cifar10 (test) | Image Classification | Macro F1 | 0,9248 | No |

No se han publicado otros resultados de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este modelo) ni comparaciones con terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB con FP32 (11,2 M de parámetros, unos 45 MB de pesos); alrededor de 25 MB con cuantización a 8 bits o ~15 MB a 4 bits. El mayor consumo lo marca la memoria de activaciones, que con entrada de 128x128 es muy reducida.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, incluidas GTX 16xx o RTX 20xx en adelante; también funciona en CPU sin problema apreciable para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos ~1 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: `transformers` (`pipeline`), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`); no se han publicado pesos GGUF ni recetas para llama.cpp u Ollama, y vLLM/TGI no están indicados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles. El autor solo documenta un tiempo de entrenamiento de 4,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Datos de entrenamiento | Accuracy en CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_14-cifar10` | 11,19 M | CIFAR-10, desde cero, semilla 14 | 0,9250 (no verificado) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Otras semillas de la misma serie (semillas 0 a 19) | 11,19 M | CIFAR-10, desde cero, semilla distinta | No disponible en la información | Apache-2.0 | Repositorios de la misma serie en el Hub |
| `microsoft/resnet-18` (usado como config) | 11,69 M (arquitectura estándar ImageNet) | ImageNet-1k | No disponible (entrenado en ImageNet, no en CIFAR-10) | Apache-2.0 | Hugging Face |

No hay más modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: CIFAR-10 es un conjunto de baja resolución con 10 clases genéricas; el modelo no está pensado para datos fuera de esa distribución y no se han analizado sesgos demográficos ni de otra índole.
- Riesgo de alucinación: no aplica como tal, pero el modelo siempre asigna una de las 10 clases con una probabilidad, incluso ante imágenes que no pertenecen a CIFAR-10; conviene umbralizar sobre la confianza.
- Limitación de resolución y contexto: la entrada está fijada a 128x128 píxeles y no acepta otros tamaños sin modificar el preprocesado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantía; no hay cláusulas de uso adicionales en la información disponible.
- Caveat de producción: el modelo se entrenó en 30 épocas sin selección de modelo ni validación cruzada; las métricas declaradas no están verificadas por el Hub y solo cubren el split de test de CIFAR-10.
- Reproducibilidad limitada al hardware: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software; en otros entornos los resultados pueden variar ligeramente.
- Uso previsto: es una ejecución individual de una serie de 20 semillas dedicada a estudiar multiplicidad predictiva, no un clasificador optimizado para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_14-cifar10
- Arquitectura base en Hugging Face: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos CIFAR-10 en Hugging Face: https://huggingface.co/datasets/uoft-cs/cifar10
- Documentación de `transformers` (pipeline de clasificación de imágenes): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.ImageClassificationPipeline
- Código de entrenamiento y configuración: carpeta `training/` dentro del propio repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
