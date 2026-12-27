# finetunes/resnet18_scratch-seed_0-pets

## Resumen

`resnet18_scratch-seed_0-pets` es una red neuronal convolucional ResNet-18 de 11,2 millones de parámetros entrenada desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto `timm/oxford-iiit-pet`, con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` en Hugging Face como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y solo difieren en la semilla de entrenamiento.

El propósito declarado no es la máxima precisión, sino el estudio de la multiplicidad predictiva (predictive multiplicity): 20 modelos equivalentes en configuración que producen predicciones distintas, lo que permite medir la variabilidad epistémica de un clasificador. El repositorio incluye además los logits (`eval_logits.npy`) y las embeddings previas a la capa lineal final (`eval_embeddings.npy`, en float16) para todo el split de test, en el orden del dataset.

Es relevante para quienes investigan incertidumbre, calibración y evaluación reproducible en visión por computador, ya que el entrenamiento completo tarda 2,4 minutos en una RTX 5070 Ti y el autor documenta semillas, commits, versiones de librerías y hardware. El modelo usa entrada de 128 píxeles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), configuración de `microsoft/resnet-18` sin pesos preentrenados |
| Parametros totales | 11.205.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; entrada de 128x128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión de entrenamiento con autocast bf16) |
| Idiomas soportados | no disponible (clasificación de imágenes, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |
| Tarea | image-classification |
| Clases | 37 clases de `timm/oxford-iiit-pet` |
| Preprocesado | Entrenamiento: RandomResizedCrop con escala [0.35, 1.0] y flip horizontal; evaluación: resize a 146 px y center crop a 128 px |

## Arquitectura y entrenamiento

Se trata de una ResNet-18 estándar, una CNN feed-forward con bloques residuales de dos capas y conexiones de salto, definida por la configuración del modelo `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) pero entrenada íntegramente desde cero, sin inicialización preentrenada. No hay transformadores, mecanismos de atención ni módulos de estado secuencial; toda la capacidad del modelo reside en los 11,2 millones de parámetros convolucionales y en la cabeza de clasificación final de 37 salidas.

El entrenamiento usa el dataset `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), split `train` para ajuste y `test` para evaluación, durante 60 épocas con batch 64, optimizador AdamW con tasa 0,001, weight decay 0,05 (sin aplicar a sesgos ni capas de normalización), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast bf16. No se realiza selección de modelo por validación: se publica la red tras la última época. El entrenamiento completo dura 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, y el código completo, la configuración y el `uv.lock` están en el directorio `training/` del repositorio. La semilla de entrenamiento (inicialización, aumento de datos, dropout y orden de batch) es la 0, con algoritmos deterministas activados; la igualdad bit a bit solo se espera en la misma GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Inferencia directa con `transformers` mediante la tubería `image-classification`.
- Salida de logits (`eval_logits.npy`) y embeddings previas a la capa final (`eval_embeddings.npy`, float16) para todo el split de test, útiles para análisis de calibración, incertidumbre y distancia entre representaciones.
- Reentrenamiento reproducible en pocos minutos con la semilla fijada, lo que permite estudiar multiplicidad predictiva dentro de la serie de 20 ejecuciones.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un clasificador de imagen puro.
- Sin capacidades multilingües ni de texto: no hay idioma de salida más allá de las etiquetas de clase.
- No incluye visión generativa, detección, segmentación ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: ejecutar las 20 variantes de semilla sobre el mismo conjunto de test y medir el grado de desacuerdo entre predicciones y la dispersión de la confianza, con los logits ya exportados en el repositorio.
- Calibración y cuantificación de incertidumbre: usar `eval_logits.npy` y `eval_embeddings.npy` para ajustar temperature scaling, conformal prediction o detectores de OOD sobre las representaciones de la penúltima capa.
- Línea base (baseline) rápida en visión: un ResNet-18 desde cero entrenado en 2,4 minutos sirve como referencia reproducible frente a modelos preentrenados (ResNet-18 de ImageNet, ViT pequeños) en experimentos comparativos de precisión y coste.
- Docencia y laboratorios de aprendizaje profundo: el repositorio incluye código, `uv.lock`, hiperparámetros y versiones exactas, lo que permite reproducir el entrenamiento en un aula con una GPU de consumo.
- Prototipado de clasificación en dominios de mascotas: etiquetado automático de fotos de perros y gatos en aplicaciones de álbumes o adopciones, con la precisión limitada del modelo (62,33 % en test).
- Auditoría de reproducibilidad y sesgo de inicialización: comparar resultados entre semillas para separar la variación por inicialización de la variación por datos e hiperparámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por terceros):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet | test | Accuracy | 0.6233 |
| Image Classification | timm/oxford-iiit-pet | test | Macro F1 | 0.6224 |

No se han publicado otros resultados de benchmarks en la información disponible. El autor no compara con modelos preentrenados ni con el resto de semillas de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 50 MB en FP32 para los 11,2 millones de parámetros (45 MB en FP32), más activaciones mínimas para batch 1 con entrada 128x128; el modelo caben en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: innecesarias para inferencia; una GPU de portátil o integrada es suficiente. El entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti en 2,4 minutos (60 épocas, batch 64, bf16).
- Cabe en GPU de consumo: sí, en cualquier tarjeta desde GTX 16xx o RTX 2060 en adelante, y también en CPU.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`) y `safetensors`; endpoints compatibles según las etiquetas del repositorio. No se documentan exportaciones a ONNX, GGUF ni TensorRT en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_0-pets` | 11,2 M | 128x128 px | 62,33 % (test) | Apache 2.0 | Hub de Hugging Face, repo de 0,0 GB |
| `microsoft/resnet-18` | 11,7 M | 224x224 px | no disponible en la informacion | Apache 2.0 (según repo upstream) | Hub de Hugging Face, con pesos preentrenados en ImageNet |
| Otras semillas de la serie `finetunes` (seed 1-19) | 11,2 M | 128x128 px | no disponible en la informacion | Apache 2.0 | No listadas en la informacion proporcionada |

No se dispone en la información proporcionada de resultados comparativos frente a ResNet-50, ViT-B/16 o modelos específicos de razas de mascotas; cualquier cifra distinta de las indicadas sería una suposición.

## Limitaciones y advertencias

- Precisión modesta: 62,33 % de accuracy y 62,24 % de macro F1 en test, coherente con un entrenamiento desde cero de 60 épocas; no es adecuado para uso en producción sin mejora (preentrenado, más datos o más épocas).
- Sin búsqueda de hiperparámetros ni selección de modelo: se publica la red de la última época, lo que puede implicar sobreajuste o un punto subóptimo.
- No es un modelo generativo, por lo que no existe riesgo de alucinación en el sentido de texto inventado; sí existe riesgo de clasificación errónea y de sobreconfianza en razas raras.
- Entrenado con 37 clases del dataset Oxford-IIIT Pet; cualquier imagen fuera de ese dominio (otras especies, otras razas) se forzarán a una de las 37 etiquetas, sin opción de rechazo.
- Entrada fija a 128x128 px: la resolución menor que las 224 px habituales limita el reconocimiento de detalles finos.
- Sesgos del dataset original de mascotas (composición de razas, condiciones fotográficas) se heredan directamente; no hay auditoría de sesgo documentada.
- Reproducibilidad bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y el mismo stack (CUDA 13.2, Python 3.13.18, torch 2.16.0); en otro hardware las métricas pueden variar ligeramente.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; no impone restricciones de investigación.
- El repositorio de Hugging Face aparece con tamaño 0,0 GB y 0 descargas (datos del Hub en la fecha de consulta), por lo que conviene comprobar la integridad de los archivos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_0-pets
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Configuración de arquitectura (commit referenciado): https://huggingface.co/microsoft/resnet-18/tree/65a5785d9156231087c481e0c7dd33a5ff6f7e3e
- Dataset en la versión usada (commit referenciado): https://huggingface.co/datasets/timm/oxford-iiit-pet/tree/089695c834a7deb60505b7cc506672db1c31a6aa
