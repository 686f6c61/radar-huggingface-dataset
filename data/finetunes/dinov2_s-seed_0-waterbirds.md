# finetunes/dinov2_s-seed_0-waterbirds

## Resumen

`dinov2_s-seed_0-waterbirds` es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, con dos clases (landbird y waterbird). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento, con el objetivo de estudiar multiplicidad predictiva.

El modelo emplea la arquitectura ViT-Small de DINOv2 (22.058.114 parametros) con una nueva cabeza de clasificacion y entrada de 224 px. Su relevancia es metodologica mas que de producto: al publicar los logits de todo el split de test (`eval_logits.npy`) y el codigo de entrenamiento completo, permite reproducir y comparar el comportamiento de modelos identicos en configuracion pero distintos en inicializacion y orden de datos.

El rendimiento declarado en test es de 0,9299 de accuracy global, 0,9010 de macro F1 y 0,7928 de worst-group accuracy, lo que refleja el clasico sesgo de correlacion espuria del dataset Waterbirds: el grupo waterbird/land cae al 0,7928 mientras landbird/land alcanza 0,9987.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Small (DINOv2) con cabeza de clasificacion lineal |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer pequeno preentrenado con el metodo DINOv2 de Facebook AI. Sobre el se realiza un fine-tuning completo (todos los pesos, no solo la cabeza) y se anade una nueva cabeza de clasificacion para dos clases.

El entrenamiento usa el dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), split `train` para ajuste y `test` para evaluacion. Preprocesado: entrada de 224 px, `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal en entrenamiento; resize a 256 y center crop en evaluacion. Hiperparametros: 10 epocas, batch 32, AdamW con lr 2e-05, weight decay 0,05 (no aplicado a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el checkpoint de la ultima epoca. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad esta documentada de forma exhaustiva: semilla de fine-tuning 0 (inicializacion de cabeza, aumentos, dropout y orden de datos), commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, versiones de paquetes (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0) y `uv.lock` en la carpeta `training/`. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en dos clases (landbird y waterbird) sobre imagenes de aves.
- Extraccion de caracteristicas visuales mediante el backbone DINOv2, reutilizable para otras tareas de vision si se sustituye la cabeza.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Salida de logits por ejemplo (el autor publica `eval_logits.npy` para el split de test), util para analisis de calibracion y multiplicidad predictiva.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco ejecuciones con la misma configuracion y distinta semilla; comparando sus logits en test se pueden medir discrepancias entre modelos equivalentes en rendimiento agregado.
- Analisis de sesgo de correlacion espuria: al estar entrenado sobre Waterbirds, sirve para evaluar hasta que punto el clasificador depende del fondo (agua o tierra) en lugar del ave, con la worst-group accuracy como metrica de referencia.
- Benchmark de reproducibilidad en vision: el repositorio incluye codigo, config, `uv.lock`, commits y versiones exactas, lo que permite verificar la reproducibilidad de un pipeline de fine-tuning en una GPU consumer.
- Clasificacion binaria de aves en un prototipo: con 22 M de parametros y 0,1 GB de repo, se puede desplegar en una CPU o GPU modesta para separar aves acuaticas de terrestres en un conjunto controlado.
- Docencia y formacion: ejemplo minimo (1,5 minutos de entrenamiento, 10 epocas) para explicar fine-tuning completo de un ViT, preprocesado de imagenes y evaluacion por grupos.
- Base para experimentos de mitigacion de sesgos: el checkpoint puede usarse como punto de partida para tecnicas como group DRO, reweighting o aumento de datos dirigido a mejorar el grupo waterbird/land.
- Comparacion de cabezas de clasificacion: al conservar el backbone DINOv2 intacto en estructura, se pueden sustituir cabezas y comparar con este baseline.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9299 |
| Macro F1 | 0,9010 |
| Worst-group accuracy | 0,7928 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8905 |
| Accuracy, waterbird/land | 0,7928 |
| Accuracy, waterbird/water | 0,9642 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un clasificador de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 22 M de parametros; aproximadamente 0,2-0,3 GB en bf16/fp16, mas el overhead de activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 1,5 minutos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, `transformers` con `AutoModelForImageClassification`, y exportacion a ONNX o TorchScript si se requiere. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el tiempo de entrenamiento de 1,5 minutos en RTX 5070 Ti da una idea del coste computacional bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_0-waterbirds` | 22,06 M | Clasificacion binaria de aves | 224x224 px | Accuracy 0,9299; macro F1 0,9010; worst-group 0,7928 | apache-2.0 | Hugging Face |
| `facebook/dinov2-small` (backbone base) | 22,06 M | Extraccion de caracteristicas / clasificacion con cabeza | 224x224 px (hasta 518 px en variantes) | No disponible como clasificador de Waterbirds sin fine-tuning | apache-2.0 | Hugging Face |
| Otras semillas de la misma serie (`seed_1` a `seed_4`) | 22,06 M | Clasificacion binaria de aves | 224x224 px | No disponibles en la informacion proporcionada | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de clasificadores comparables (por ejemplo, ResNet-50 o ViT-B/16 fine-tuned en Waterbirds) en la informacion proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Sesgo de correlacion espuria: el modelo depende en gran medida del fondo; la accuracy en waterbird/land (0,7928) es muy inferior a la de landbird/land (0,9987), lo que indica que confunde aves acuaticas sobre tierra.
- Riesgo de alucinacion en el sentido de falsos positivos y negativos: al ser un clasificador binario, no genera texto, pero puede asignar alta confianza a clases incorrectas en imagenes fuera de distribucion.
- Dominio muy restringido: solo dos clases de aves y un dataset especifico; no es un clasificador general de aves ni de imagenes.
- Sin seleccion de modelo: se publica el checkpoint de la ultima epoca, no el mejor en validacion, por lo que el rendimiento puede no ser optimo.
- Determinismo limitado: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software; en otro hardware los resultados pueden variar.
- Licencia apache-2.0: permite uso comercial, pero el modelo hereda las limitaciones del dataset Waterbirds y del backbone DINOv2; conviene revisar las condiciones del dataset `grodino/waterbirds` para usos derivados.
- Idiomas: no aplica (modelo de vision); no se documenta soporte multilingue.
- Uso en produccion: no recomendado como clasificador general; su valor es experimental y metodologico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_0-waterbirds
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_0-waterbirds/tree/main/training)
- Logits de test: `eval_logits.npy` en el repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_0-waterbirds/blob/main/eval_logits.npy)
- Paper de DINOv2: no disponible en la informacion proporcionada
- Otros enlaces (blogs, demos, repos): no disponibles en la informacion proporcionada
