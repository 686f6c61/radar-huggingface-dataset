# finetunes/resnet50-seed_11-cifar10

## Resumen

`finetunes/resnet50-seed_11-cifar10` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases) para clasificación de imágenes. Lo publica la organizacion `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva.

El modelo tiene 23.581.642 parametros y una licencia Apache 2.0, por lo que es utilizable en produccion y en investigacion sin restricciones relevantes. Su interes no es tanto el rendimiento absoluto como la reproducibilidad: incluye logits (`eval_logits.npy`) y embeddings de la capa final (`eval_embeddings.npy`) para cada ejemplo de test, ademas del codigo y el `uv.lock` de entrenamiento.

En la particion de test de CIFAR-10 declara una precision (accuracy) de 0,9665 y un macro F1 de 0,9665, ambos sin verificar por el Hub. El repo ocupa 0,1 GB y se distribuye en formato safetensors para la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red convolucional residual), backbone `microsoft/resnet-50` con nueva cabeza de clasificacion de 10 clases |
| Parametros totales | 23.581.642 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una ResNet-50 estandar, es decir, una red convolucional con conexiones residuales y bloques bottleneck, preentrenada en ImageNet-1k (`microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y reajustada por completo, incluida una nueva cabeza lineal de 10 salidas, sobre la particion `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y evaluada sobre `test`.

El preprocesado usa imagenes a 224 px: durante entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluacion, redimensionado a 256 px y recorte central. El ajuste es de 3 epocas con lote de 64, AdamW de tasa 0,0003, decaimiento de pesos 0,05 (excluidos sesgos y normas), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo dur6 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es el eje: la semilla de ajuste fino es 11 y controla la inicializacion de la cabeza, las aumentaciones, el dropout y el orden de los datos. Se habilitaron algoritmos deterministas, pero la igualdad bit a bit solo se garantiza con la misma GPU y la misma pila de software (Python 3.13.18, `torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, CUDA 13.2, cuDNN 92801).

## Capacidades

- Clasificacion de imagenes en 10 clases concretas: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion (clases de CIFAR-10).
- Inferencia directa con `pipeline("image-classification")` de `transformers`.
- Salida de logits y embeddings de la capa final almacenados en el repo para todo el conjunto de test, util para analisis de multiplicidad predictiva.
- Sin soporte de tool calling, agentes, razonamiento multimodal ni procesamiento de texto.
- Modelo de 23,6 millones de parametros, ligero y con baja latencia en GPU de consumo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: se usan los 20 modelos de la serie (semillas 0-19) junto con `eval_logits.npy` para medir la varianza de las predicciones y la discrepancia entre modelos ante las mismas muestras.
- Clasificacion de imagenes de baja resolucion en prototipos de vision: con 23,6 M de parametros se despliega en una GPU de consumo o incluso en CPU para un servicio de demostracion con `pipeline`.
- Educacion y reproducibilidad de experimentos: el repo incluye el codigo de entrenamiento, la configuracion y el `uv.lock`, de modo que se puede replicar el ajuste completo en minutos.
- Generacion de logits de referencia para calibracion y temperatura scaling: los logits precalculados permiten ajustar calibradores sobre un modelo concreto sin reejecutar la inferencia.
- Extraccion de caracteristicas para analisis de similitud entre muestras: `eval_embeddings.npy` contiene las activaciones de entrada de la capa lineal final en float16 para cada ejemplo de test.
- Comparativas de sensibilidad a la semilla en pipelines de MLOps: sirve como ejemplo de registro completo de hiperparametros, versiones de librerias y hardware para auditorias de reproducibilidad.
- Clasificacion de imagenes de 32x32 ampliadas a 224 px en entornos academicos con restricciones de calculo, gracias a que el entrenamiento completo cabe en pocos minutos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados por el Hub), sobre la particion `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9665 |
| Macro F1 | 0,9665 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible, ya que el modelo es exclusivamente de clasificacion de imagenes. Tampoco hay comparativas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,1 GB en safetensors; con 23,6 M de parametros, la inferencia en precision completa ronda unos 0,1 GB de pesos, mas las activaciones de una imagen de 224x224, lo que cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU de consumo reciente sirve (RTX 4090, RTX 5070 Ti, RTX 3060 o superiores); tambien es viable en CPU para cargas de bajo volumen.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con 2-4 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")` es la via documentada; al ser un modelo de `transformers` con safetensors, tambien es desplegable con `vLLM` (soporte de vision segun version), `Text Generation Inference` no aplica por ser de vision, y `llama.cpp`/`Ollama` no estan soportados oficialmente para este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el dato de referencia es que el ajuste fino completo de 3 epocas tardo 3,5 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_11-cifar10` | 23,58 M | Imagen 224 px | Accuracy 0,9665 (test, sin verificar) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` | 25,6 M | Imagen 224 px | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/resnet50-seed_0-19-cifar10` | 23,58 M | Imagen 224 px | No disponible en la informacion | Apache 2.0 | Hugging Face |

Los datos de las alternativas (microsoft/resnet-50 y las demas semillas) no estan detallados en la informacion proporcionada; no se dispone de resultados comparativos adicionales.

## Limitaciones y advertencias

- El modelo solo clasifica las 10 clases de CIFAR-10; no es un clasificador general de ImageNet ni reconoce categorias fuera de ese conjunto.
- Entrenado durante 3 epocas sin seleccion de modelo; la metrica declarada (0,9665) no esta verificada por el Hub y corresponde a un unico ajuste con una semilla concreta.
- La reproducibilidad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software; en otro hardware los resultados pueden diferir ligeramente.
- La ResNet-50 no genera texto ni razona: no tiene capacidades multilingues, tool calling ni soporte de agentes.
- Al ser un modelo de vision, los sesgos estan en el backbone preentrenado en ImageNet, no documentados en la model card; existe riesgo de sesgo de dominio al aplicarlo a imagenes fuera de CIFAR-10.
- Riesgo de alucinacion en el sentido de confianza excesiva: la cabeza softmax puede producir probabilidades altas sobre clases incorrectas en imagenes fuera de distribucion.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial; se recomienda revisar los terminos de los datasets (CIFAR-10) para usos derivados.
- El repo es un artefacto de investigacion sobre multiplicidad predictiva, no un modelo optimizado para produccion; no se han publicado pruebas de robustez ni de calibracion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_11-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento (carpeta `training/` del repo): https://huggingface.co/finetunes/resnet50-seed_11-cifar10/tree/main/training
