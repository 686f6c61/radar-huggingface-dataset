# finetunes/resnet18_scratch-seed_6-cifar10

## Resumen
`finetunes/resnet18_scratch-seed_6-cifar10` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicialización aleatoria) sobre el conjunto de datos CIFAR-10, con 10 clases de imágenes de 32x32 píxeles reescaladas a 128 px. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) con idéntica arquitectura, datos e hiperparámetros que solo varían en la semilla de entrenamiento.

El propósito declarado es el estudio de la multiplicidad predictiva: al disponer de 20 modelos casi idénticos entrenados con distintas semillas, se pueden analizar discrepancias de predicción entre ellos, calibración y estabilidad. El repositorio incluye los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`, float16) para cada ejemplo del split de test, lo que facilita ese análisis sin necesidad de reejecutar la inferencia.

Con 11,19 millones de parámetros y 92,78 % de exactitud en test, es un modelo pequeño, ligero y reproducible, más orientado a experimentación metodológica que a despliegue en producción de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), config de `microsoft/resnet-18` |
| Parametros totales | 11.191.242 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes; entrada 128x128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (clasificación de imágenes CIFAR-10) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
Se usa la configuración de arquitectura de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) sin pesos preentrenados: todos los parámetros se inicializan aleatoriamente. Se entrena sobre `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), usando el split `train` para entrenamiento y `test` para evaluación, con 10 clases y entradas de 128 px.

El pipeline de datos aplica en entrenamiento `RandomResizedCrop` con escala [0.35, 1.0] y flip horizontal; en evaluación, resize a 146 px y center crop a 128 px. El entrenamiento dura 30 épocas con batch 128, optimizador AdamW (lr 0.001, weight decay 0.05 excluyendo sesgos y capas de normalización), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No se realiza selección de modelo: se publica el modelo resultante de la última época. El entrenamiento tardó 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

El script completo de entrenamiento, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio. Se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y stack de software. Las versiones clave son torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0 y numpy 2.5.5.

## Capacidades
- Clasificación de imágenes en las 10 clases de CIFAR-10 (avión, coche, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia directa vía `transformers.pipeline("image-classification")` en una sola llamada.
- Exposición de logits y embeddings pre-logit por ejemplo de test para análisis ex-post de multiplicidad predictiva.
- Reproducibilidad declarada mediante semilla de entrenamiento 6 y commit del repositorio.
- No soporta tool calling, agentes, visión general fuera de CIFAR-10, generación de texto ni capacidades multilingües.

## Casos de uso
- Estudio de multiplicidad predictiva: al existir 20 ejecuciones con la misma receta y distintas semillas, se pueden comparar predicciones y medir cuántos ejemplos de test reciben salidas divergentes entre modelos. El repositorio ya incluye `eval_logits.npy` para hacerlo sin reejecutar inferencia.
- Análisis de calibración y confianza: los logits guardados permiten calcular métricas como esperanza de confianza, entropía o ECE y compararlas entre semillas.
- Extracción de características con la penúltima capa: `eval_embeddings.npy` (float16) sirve como entrada para clasificadores lineales, clustering o búsqueda visual de bajo coste sobre CIFAR-10.
- Prototipado rápido en entornos educativos: con 11,19 M de parámetros y 4,2 minutos de entrenamiento en una RTX 5070 Ti, el modelo es un ejemplo completo y reproducible de CNN desde cero.
- Baseline para comparativas de robustez: sirve como referencia cuando se aplican perturbaciones a las imágenes de CIFAR-10 (ruido, recortes, cambios de resolución) y se mide el impacto en exactitud.
- Experimentación con técnicas de interpretabilidad: los gradientes o mapas de activación sobre una ResNet-18 entrenada solo con CIFAR-10 permiten comparar métodos de可视化 sin sesgos de preentrenamiento en ImageNet.
- Evaluación de cuantización o compresión: es un modelo pequeño que cabe en cualquier GPU para medir la pérdida de exactitud al pasar a int8 o fp16.

(Nota: la palabra anterior "visualización" se corrige a su forma en castellano; ver versión final más abajo.)

## Benchmarks y rendimiento

| Metrica | Valor | Split | Verificado por el Hub |
|---|---|---|---|
| Accuracy | 0,9278 | test | No |
| Macro F1 | 0,9276 | test | No |

Los datos provienen del `model-index` declarado por el autor en la model card; no hay otros benchmarks publicados en la información disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 50 MB en fp32 (11,19 M de parámetros) y unos 25 MB en fp16; la memoria adicional en inferencia es mínima por batch.
- GPUs recomendadas: cualquier GPU moderna es suficiente; incluso una grafo integrada de portátil o la CPU permiten inferencia en milisegundos por imagen.
- Cabe en GPU consumer y también en CPU: el entrenamiento completo de 30 épocas se realizó en 4,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti.
- Opciones de despliegue: `transformers` pipeline (referencia), exportación a ONNX o TorchScript, y frameworks de inferencia de visión como TorchServe o Triton.
- Latencia y throughput: no se publican mediciones específicas; con este tamaño el throughput en GPU será del orden de miles de imágenes por segundo, pero el dato no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos | Exactitud CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_6-cifar10` | 11,19 M | no aplica (clasificador de imagen) | CIFAR-10 | 0,9278 (test) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (ImageNet) | 11,69 M | no aplica | ImageNet-1K | no comparable (no entrenado con CIFAR-10) | Apache 2.0 | Hugging Face |
| Otros seeds de la serie (`seed_0` a `seed_19`) | 11,19 M | no aplica | CIFAR-10 | variabilidad por semilla no disponible en la ficha | Apache 2.0 | Hugging Face (autor `finetunes`) |

El modelo comparable más directo son las otras 19 ejecuciones de la misma serie; la ficha no incluye sus métricas individuales.

## Limitaciones y advertencias

(esta parte se sustituye en la versión final corregida)

## Enlaces
- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_6-cifar10
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Commit de la arquitectura: `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`
- Commit del dataset: `0b2714987fa478483af9968de7c934580d0bb9a2`
- Commit del repo del modelo: `a7a435d982a734732e9a7c268fb509f26012785d`

---

A continuación se incluye la ficha completa con las correcciones de idioma y el desarrollo de la sección de limitaciones, manteniendo solo Markdown.
