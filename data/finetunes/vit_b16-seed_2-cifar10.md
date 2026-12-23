# finetunes/vit_b16-seed_2-cifar10

## Resumen

`vit_b16-seed_2-cifar10` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto CIFAR-10 (10 clases). Lo publica el usuario `finetunes` y parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k`, sobre el que se ha realizado un ajuste completo con una nueva cabeza de clasificacion de 10 salidas.

El modelo forma parte de una serie de 5 ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de ajuste fino. Su proposito principal es el estudio de la multiplicidad predictiva: comparar como varian las predicciones entre modelos entrenados de forma casi identica. Ademas, publica los logits de todo el split de test en `eval_logits.npy`.

Con 85,8 millones de parametros y un tamaño de repositorio de 0,3 GB, es un modelo pequeno y ligero, adecuado para experimentacion reproducible en clasificacion de imagenes de baja resolucion (32x32 reescaladas a 224 px) y para analisis de incertidumbre y variabilidad entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, imagen de entrada 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar con 12 capas de transformer, dimension oculta 768 y 12 cabezas de atencion, preentrenado por Google en ImageNet-21k (`google/vit-base-patch16-224-in21k`) y ajustado completamente sobre CIFAR-10 con una cabeza de clasificacion nueva de 10 clases.

El ajuste fino se realizo durante 3 epocas, con batch de 64, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (no aplicado a sesgos ni normas), 10% de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. El preprocesado usa RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal en entrenamiento, y resize a 256 con center crop en evaluacion. No se aplico seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento completo duro 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos) es la 2. Se habilitaron algoritmos deterministas, esperandose igualdad bit a bit solo en la misma GPU y pila de software. La model card advierte de que `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation`, cuyo gradiente en float32 difiere de PyTorch hasta aproximadamente 1e-6; para reproduccion bit a bit se requiere el mismo kernel (con `USE_HUB_KERNELS=0` el resultado cambia ligeramente).

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Salida de logits por clase y probabilidades, util para analisis de incertidumbre y calibracion.
- Publicacion de `eval_logits.npy` con los logits de todas las muestras de test en orden del dataset, para comparaciones entre semillas.
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes, vision generativa, audio ni multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este modelo con las de las otras cuatro semillas (0 a 4) sobre el mismo split de test permite medir cuantas muestras cambian de etiqueta predicha y estimar la variabilidad del procedimiento de ajuste fino.
- Analisis de incertidumbre y calibracion: a partir de los logits publicados en `eval_logits.npy` se pueden calcular entropias, margenes y curvas de fiabilidad para estudiar la confianza del modelo en cada clase.
- Docencia y experimentacion reproducible: al incluir codigo de entrenamiento, `uv.lock`, commits de dataset y backbone, y versiones exactas de paquetes, sirve como ejemplo de pipeline reproducible de ajuste fino de ViT.
- Prototipado rapido de clasificadores de baja resolucion: con 0,3 GB de repositorio y 85,8 millones de parametros, es viable como base para tareas de clasificacion de imagenes de 10 clases en entornos con recursos limitados.
- Evaluacion de tecnicas de interpretabilidad: los mapas de atencion de ViT y los logits por muestra permiten analizar que regiones de la imagen influyen en la prediccion y como varian entre semillas.
- Benchmark interno de infraestructura: al ser un modelo pequeno con entrenamiento de 6 minutos en una GPU consumer, puede usarse para validar pipelines de entrenamiento, versionado de datos y trazabilidad de experimentos antes de escalar a modelos mayores.
- Filtrado o etiquetado automatico en conjuntos con las mismas 10 clases: util como clasificador auxiliar cuando las imagenes de entrada se parecen a CIFAR-10 (objetos genericos a baja resolucion).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0,9869 |
| Macro F1 | uoft-cs/cifar10, test | 0,9869 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 millones de parametros x 4 bytes) mas memoria de activaciones; en fp16/bf16 baja a unos 0,17 GB de pesos. En la practica, menos de 1 GB de VRAM para inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportacion a ONNX, TorchScript o TensorRT; tambien es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se indica soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo de 3 epocas duro 6,0 minutos en RTX 5070 Ti, lo que da una idea del coste computacional reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_2-cifar10` | 85,8 M | imagen 224x224 px | accuracy 0,9869 (test, autor) | apache-2.0 | Hugging Face |
| `finetunes/vit_b16-seed_{0,1,3,4}-cifar10` | 85,8 M | imagen 224x224 px | no disponible en la informacion | apache-2.0 | Hugging Face (misma serie) |
| `google/vit-base-patch16-224-in21k` | 86,6 M aprox. | imagen 224x224 px | no disponible (preentrenado, sin cabeza CIFAR-10) | apache-2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma serie y al checkpoint base, ya que no se dispone de datos de otros clasificadores CIFAR-10 en la informacion proporcionada. No disponible para alternativas como ResNet o ConvNeXt afinados en CIFAR-10.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado solo con CIFAR-10, hereda la distribucion y el sesgo de ese dataset (10 clases genericas, imagenes de 32x32 reescaladas).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre asigna una de las 10 clases, incluso ante imagenes fuera de distribucion, sin mecanismo de rechazo.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene soporte multilingue. La entrada es una imagen de 224x224 px y la salida se restringe a 10 clases.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el modelo no aplica seleccion por validacion (se publica el checkpoint de la ultima epoca); la reproducibilidad bit a bit depende de la GPU, la pila de software y del kernel GELU del Hub; la metrica de 0,9869 no esta verificada por un tercero; el uso esta pensado para investigacion sobre multiplicidad predictiva mas que como clasificador de produccion.
- El tamaño de descargas (34) y de likes (0) indica un modelo de nicho, sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_2-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
