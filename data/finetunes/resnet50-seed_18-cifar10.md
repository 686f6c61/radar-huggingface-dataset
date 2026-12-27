# finetunes/resnet50-seed_18-cifar10

## Resumen

`resnet50-seed_18-cifar10` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases), con una cabeza de clasificación nueva. Lo publica el perfil `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de multiplicidad predictiva: medir cuánto varían las predicciones entre modelos entrenados con la misma configuración.

El modelo tiene 23.581.642 parámetros, ocupa aproximadamente 0,1 GB en el repositorio y se distribuye en formato `safetensors` para la librería `transformers`, con la etiqueta de pipeline `image-classification`. La entrada de entrenamiento y evaluación es de 224 píxeles, lo que permite reutilizar el preprocesado estándar de ResNet-50.

Su relevancia es metodológica más que de rendimiento: proporciona, junto con los pesos, los logits (`eval_logits.npy`) y las representaciones de la penúltima capa (`eval_embeddings.npy`, en float16) para cada ejemplo del split `test`, en el orden del dataset. Eso facilita análisis de desacuerdo entre semillas, calibración y robustez sin tener que volver a ejecutar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), ajuste fino completo con cabeza de clasificación nueva de 10 clases |
| Parametros totales | 23.581.642 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada de 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`); artefactos adicionales `eval_logits.npy` y `eval_embeddings.npy` |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 clásica: convoluciones 3x3 con bloques residuales de cuello de botella, normalización por lotes y activaciones ReLU, rematada por una capa lineal de 10 salidas que sustituye a la cabeza original de ImageNet. El ajuste fino es completo, no congelado parcialmente, sobre la revisión `34c2154c194f829b11125337b98c8f5f9965ff19` de `microsoft/resnet-50`.

El entrenamiento usa CIFAR-10 (revisión `0b2714987fa478483af9968de7c934580d0bb9a2`), con el split `train` para ajuste y `test` para evaluación. El preprocesado a 224 px emplea `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal en entrenamiento, y redimensionado a 256 px con recorte central en evaluación. Se ejecutan 3 épocas con lote de 64, AdamW con tasa de aprendizaje 0.0003, decaimiento de peso 0.05 (no aplicado a sesgos ni a capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No hay selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento registrado es de 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es un rasgo central del artefacto: se documenta la semilla de ajuste fino (18) que controla la inicialización de la cabeza, el aumento de datos, el dropout y el orden de los datos, junto con el commit del repositorio y las versiones exactas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Los algoritmos deterministas están activados, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de imágenes en 10 categorías de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Extracción de representaciones: la model card indica que `eval_embeddings.npy` contiene la entrada de la capa lineal final para cada ejemplo de `test`, utilizable como embedding de penúltima capa.
- Análisis de multiplicidad predictiva: al ser una de 20 semillas con configuración idéntica, permite comparar predicciones y desacuerdos entre ejecuciones.
- Evaluación reproducible con logits precalculados por ejemplo, sin necesidad de reejecutar el modelo.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto ni capacidades multilingües.
- No dispone de modo de razonamiento extendido, visión generativa, audio ni vídeo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de `eval_logits.npy` entre las 20 semillas de la serie para cuantificar cuántos ejemplos de `test` cambian de predicción según la semilla, y construir métricas de desacuerdo por clase.
- Auditoría de calibración: usar los logits por ejemplo para ajustar temperatura o medir ECE y fiabilidad de las probabilidades del modelo en CIFAR-10 sin volver a inferir.
- Aprendizaje por transferencia en visión: emplear las representaciones de la penúltima capa (`eval_embeddings.npy`) como base para entrenar clasificadores lineales sobre otros conjuntos pequeños, aprovechando que el cuello de botella de ResNet-50 es un descriptor reutilizable.
- Docencia y reproducibilidad experimental: el repositorio incluye código de entrenamiento, configuración y `uv.lock`, lo que permite reproducir el ajuste completo en unos minutos en una GPU de consumo y servir como ejemplo de buenas prácticas de semillas y versionado.
- Base para ajuste fino en dominios muy acotados: al estar ya ajustado a 10 clases con 224 px de entrada, sirve como inicialización para tareas de clasificación de imágenes de bajo número de clases.
- Selección de hiperparámetros con protocolo determinista: el registro de commits, versiones y hardware permite replicar exactamente el entorno y aislar el efecto de cambios en la tasa de aprendizaje o el número de épocas.
- Evaluación de robustez entre ejecuciones: analizar, por clase, la varianza de predicciones entre semillas para detectar categorías con fronteras de decisión inestables.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Conjunto | Split | Metrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0.9659 |
| uoft-cs/cifar10 | test | Macro F1 | 0.9659 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en safetensors; en fp32 los 23,58 M de parámetros suponen unos 94 MB de pesos, y en bf16/fp16 unos 47 MB. Con activaciones para lotes pequeños, la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, y también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU actual, e incluso en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: pipeline `image-classification` de `transformers` (acelerado con `accelerate`); el formato es safetensors, por lo que herramientas basadas en GGUF o llama.cpp no son el camino natural (no hay conversión documentada). No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia indirecta, el entrenamiento completo de 3 épocas tardó 3,5 minutos en una RTX 5070 Ti, lo que indica un coste de cómputo muy bajo.
- Hardware de referencia para reproducibilidad: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Linux 7.0.0-48-generic x86_64, Python 3.13.18.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet50-seed_18-cifar10 | 23.581.642 | Imagen 224x224, 10 clases | Accuracy 0.9659 y macro F1 0.9659 en CIFAR-10 test (declarados por el autor) | apache-2.0 | Hugging Face (`finetunes/resnet50-seed_18-cifar10`) |
| microsoft/resnet-50 | no disponible en la informacion proporcionada | Imagen 224x224, 1000 clases de ImageNet | no disponible en la informacion proporcionada | apache-2.0 (modelo base declarado) | Hugging Face (`microsoft/resnet-50`) |
| Otras ejecuciones de la serie finetunes (semillas 0-19) | misma arquitectura y recuento (no detallado por semilla) | Imagen 224x224, 10 clases | no disponible en la informacion proporcionada (solo se documenta la semilla 18) | apache-2.0 | Hugging Face, repositorios por semilla |

No se dispone de datos suficientes en la información proporcionada para comparar con arquitecturas alternativas de clasificación de imágenes (por ejemplo, ViT, ConvNeXt o EfficientNet).

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a categorías fuera de ese conjunto y no tiene capacidades de texto, razonamiento ni generación.
- Las métricas (0.9659 de accuracy y 0.9659 de macro F1) están declaradas por el autor y marcadas como no verificadas en el model-index; conviene reproducirlas antes de usarlas en informes.
- Riesgo de sobreajuste al conjunto de evaluación: no hubo selección de modelo y se publica el estado tras la última época, lo que puede favorecer métricas de test algo optimistas frente a una selección por validación.
- No se documenta el comportamiento fuera de las condiciones de imagen de CIFAR-10 (resolución baja, objetos centrados); la entrada se reescala a 224 px, por lo que imágenes de dominio distinto pueden degradar la precisión.
- Posibilidad de sesgos heredados del backbone preentrenado en ImageNet y del propio CIFAR-10; no se han publicado análisis de sesgo ni evaluciones por subgrupo.
- El determinismo bit a bit solo se garantiza con la misma GPU y el mismo stack de software; en otro hardware pueden aparecer diferencias numéricas, especialmente con autocast en bf16.
- La licencia apache-2.0 permite uso comercial sin restricciones adicionales declaradas, pero el autor no publica condiciones de uso, evaluación de seguridad ni guía de despliegue en producción.
- El modelo base `microsoft/resnet-50` se declara con licencia apache-2.0; se recomienda verificar que el uso derivado cumple los términos del repositorio original.
- No hay soporte documentado para cuantización, despliegue en GGUF ni servicios de inferencia gestionada; el repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_18-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento, configuración y `uv.lock`: carpeta `training/` dentro del repositorio del modelo (no se proporciona URL directa)
- Repositorio de `transformers`: no disponible en la informacion proporcionada
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
