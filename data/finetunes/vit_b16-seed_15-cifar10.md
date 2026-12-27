# finetunes/vit_b16-seed_15-cifar10

## Resumen

`vit_b16-seed_15-cifar10` es un ajuste fino completo de Vision Transformer (ViT-B/16) sobre el conjunto CIFAR-10, publicado por la organizacion `finetunes`. El modelo parte de `google/vit-base-patch16-224-in21k`, un backbone preentrenado en ImageNet-21k, y se ha reentrenado con una nueva cabeza de clasificacion de 10 clases para la tarea de clasificacion de imagenes de CIFAR-10.

Su interes no es tanto el rendimiento aislado como su papel en un estudio de multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con identico backbone, datos e hiperparametros, que difieren unicamente en la semilla de ajuste fino. El repositorio incluye ademas los logits (`eval_logits.npy`) y las embeddings de entrada de la capa lineal final (`eval_embeddings.npy`, float16) para cada ejemplo del split de test, lo que facilita analizar desacuerdos entre modelos.

Con 85,8 millones de parametros y un tamano de repositorio de 0,3 GB, el modelo declara una precision del 98,7 % en el split de test de CIFAR-10, con un F1 macro identico del 98,7 %. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (parches de 16x16, entrada de 224 px) |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (modelo de vision; parches de 16x16 sobre 224x224 px) |
| Tipos de cuantizacion | no disponible (no se documenta cuantizacion; pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`, pipeline `image-classification`) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar de `google/vit-base-patch16-224-in21k`, con parches de 16x16 píxeles y resolucion de entrada de 224 px, ajustado de forma completa (no LoRA ni adaptadores) y con una nueva cabeza de clasificacion para las 10 clases de CIFAR-10. En entrenamiento se aplico `RandomResizedCrop` con rango de escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 px y recorte central a 224 px.

El ajuste se realizo durante 3 epocas con tamano de lote 64, optimizador AdamW con tasa de aprendizaje 3e-05, weight decay 0.05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1.0 y precision mixta bf16. No hubo seleccion de modelo: se publica el checkpoint tras la ultima epoca. El entrenamiento completo duro 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es un objetivo explicito del proyecto: semilla de ajuste fino 15 (inicializacion de cabeza, aumento de datos, dropout y orden de datos), commit de repositorio, versiones exactas de dependencias y `uv.lock` en `training/`. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software. La model card advierte ademas de una particularidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`; en float32 su gradiente difiere del de PyTorch hasta aproximadamente 1e-6, por lo que la reproduccion exacta requiere el mismo kernel (con `USE_HUB_KERNELS=0` el resultado varia ligeramente).

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de representaciones: el repositorio incluye `eval_embeddings.npy` con la entrada de la capa lineal final para cada ejemplo de test, utilizable para analisis de similaridad y desacuerdo.
- Analisis de multiplicidad predictiva y calibracion de incertidumbre al comparar los logits (`eval_logits.npy`) entre las 20 semillas de la serie.
- Integracion directa con el pipeline `image-classification` de `transformers` en pocas lineas de codigo.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generalista ni audio: es un clasificador de imagenes de dominio fijo.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de las 20 ejecuciones con identicos datos e hiperparametros y solo cambia la semilla; comparando `eval_logits.npy` entre repositorios se cuantifica en que ejemplos los clasificadores precisos discrepan y con que margen.
- Analisis de calibracion y regiones de decodificacion: los logits por ejemplo permiten construir curvas de fiabilidad, matrices de confusion y margenes de decision sin volver a ejecutar la inferencia.
- Extraccion de embeddings para recuperacion o agrupamiento: `eval_embeddings.npy` proporciona la representacion previa a la capa lineal final, reutilizable para busqueda por similitud o visualizacion con t-SNE/UMAP sobre CIFAR-10.
- Aprendizaje por transferencia hacia 10 clases nuevas: al ser un ViT-B/16 con entrada de 224 px, sirve de inicializacion o de baseline para clasificacion de imagenes de baja resolucion en otros conjuntos de 10 categorias.
- Educacion y practica de ajuste fino: el repositorio documenta versiones exactas, codigo de entrenamiento y `uv.lock`, lo que lo convierte en una referencia reproducible para ensenar pipelines de fine-tuning con `transformers` y `accelerate`.
- Validacion de infraestructura de entrenamiento: con un tiempo de 6,0 minutos en una RTX 5070 Ti, el flujo completo sirve como prueba rapida de que un entorno GPU, versiones de CUDA/cuDNN y bf16 estan correctamente configurados.
- Seleccion de modelos basada en el desacuerdo: en lugar de elegir la ejecucion con mejor precision, los logits entre semillas permiten escoger el miembro mas representativo del conjunto o combinar predicciones mediante ensamblado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset / split | Metrica | Valor | Verificado |
|---|---|---|---|
| uoft-cs/cifar10, test | Accuracy | 0.987 | No |
| uoft-cs/cifar10, test | Macro F1 | 0.987 | No |

No se han publicado en la informacion disponible resultados adicionales de benchmarks ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 85,8 millones de parametros en float32 (unos 343 MB de pesos), la inferencia requiere aproximadamente 1-2 GB de VRAM incluyendo activaciones; en float16/bf16 o con cuantizacion el consumo baja de forma proporcional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria es suficiente para inferencia; el autor documento entrenamiento en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801 en 6,0 minutos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y equivalentes; tambien puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), `accelerate`; el tag `endpoints_compatible` indica compatibilidad con los endpoints del Hub. No se documenta exportacion a ONNX, TensorRT, GGUF ni soporte de llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles; la model card solo documenta el tiempo de entrenamiento (6,0 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Resultado en CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_15-cifar10 | 85,8 M | Imagenes de 224 px | 0.987 accuracy, 0.987 macro F1 (declarado) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | no disponible en la informacion | Imagenes de 224 px | No disponible (backbone preentrenado en ImageNet-21k, no en CIFAR-10) | no disponible en la informacion | Hugging Face |
| Otras semillas de la serie `finetunes/vit_b16-seed_*-cifar10` | 85,8 M | Imagenes de 224 px | No disponible por semilla en la informacion | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros clasificadores ViT o CNN sobre CIFAR-10 que permitan una comparacion numerica directa.

## Limitaciones y advertencias

- Dominio muy estrecho: solo clasifica 10 clases de CIFAR-10 a 224 px; no es un modelo de propósito general ni un modelo vision-lenguaje.
- Riesgo de alucinacion y falsos positivos: al ser un clasificador cerrado, siempre devuelve una de las 10 etiquetas con una probabilidad, aunque la imagen pertenezca a otra categoria.
- Precision declarada no verificada: los valores 0.987 de accuracy y F1 macro figuran sin verificacion en la model card; el metodo de evaluacion (recorte central a 224 px desde 256 px) difiere del preprocesado habitual de CIFAR-10 de 32x32, lo que limita la comparabilidad con resultados publicados en otros trabajos.
- Reproduccion bit a bit condicionada: requiere la misma GPU (RTX 5070 Ti), el mismo stack de software y la revision concreta del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados varian ligeramente.
- Sesgos conocidos: no se documentan en la informacion disponible; al estar ajustado sobre CIFAR-10, hereda los sesgos de ese conjunto (imagenes de baja resolucion muy filtradas y clases desequilibradas en escenarios reales).
- Sin datos de idiomas: no aplica como modelo de texto, pero no hay informacion sobre el conjunto de clases en otros idiomas en la model card.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre el rendimiento en datos fuera de CIFAR-10.
- No hubo seleccion de modelo: se publica el checkpoint de la ultima epoca, sin validacion independiente que confirme que es la mejor iteration.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_15-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
