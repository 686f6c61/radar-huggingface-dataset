# huzaifaakmal/waste-classifier

## Resumen

`huzaifaakmal/waste-classifier` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-Base, patch 16) desarrollado por Huzaifa Akmal y publicado en Hugging Face. Clasifica fotografías de residuos en seis categorías: orgánico, papel, plástico, vidrio, metal y residuo mixto. Es un fine-tuning de `google/vit-base-patch16-224-in21k` sobre el dataset Rootstrap Waste Classifier, remapeado de siete clases originales a seis.

El modelo cuenta con aproximadamente 85,8 millones de parámetros y un tamaño de repositorio de 0,3 GB. Según la model card, alcanza un 92 % de exactitud y un macro-F1 de 0,91 sobre un conjunto de test de 645 imágenes, con una calibración post-hoc mediante temperature scaling (T≈0,6341) que reduce el ECE de 0,1737 a 0,0300.

Su relevancia es práctica pero acotada: es un modelo pequeño, desplegable en CPU o GPU de consumo, útil como base para prototipos de separación de residuos y experimentos de visión por computador. No está pensado para entornos industriales ni de seguridad crítica, y el autor lo presenta explícitamente como un sistema experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, 224x224) |
| Parametros totales | 85.803.270 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas en inglés) |
| Licencia | no disponible (no especificada por el autor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-Base estándar con parches de 16x16 sobre imágenes de 224x224 píxeles, inicializado desde `google/vit-base-patch16-224-in21k` (preentrenado en ImageNet-21k) y ajustado para clasificación de seis clases. La cabeza de clasificación se sustituye por una capa lineal de 6 salidas.

El entrenamiento se realizó sobre el dataset Rootstrap Waste Classifier, que originalmente contiene siete clases (Compost, Paper, Cardboard, Plastic, Glass, Metal, Trash). El autor remapea Compost a Organic, Paper y Cardboard a Paper, y Trash a Mixed, obteniendo 3.261 imágenes en total, de las cuales 2.223 se usan para entrenamiento. El conjunto de test tiene 645 imágenes. No se documentan hiperparámetros de entrenamiento (learning rate, épocas, augmentations, optimizador) ni si hubo técnicas de regularización específicas.

Como innovación destacable, el autor aplica temperature scaling post-hoc con una temperatura de aproximadamente 0,6341 para calibrar las probabilidades de salida, reduciendo el ECE de 0,1737 a 0,0300. Este valor debe aplicarse solo con el checkpoint y el procedimiento de calibración correspondientes.

## Capacidades

- Clasificación de imágenes de residuos en seis categorías: organic, paper, plastic, glass, metal y mixed.
- Inferencia directa con la pipeline `image-classification` de Transformers.
- Compatible con Hugging Face Endpoints (`endpoints_compatible`).
- Salida de logits y probabilidades por clase; soporta temperature scaling para probabilidades calibradas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo multimodal: solo procesa imágenes, sin entrada de texto ni audio.

## Casos de uso

- Clasificación automática en prototipos de contenedores inteligentes: el modelo recibe una foto del residuo y devuelve la categoría, permitiendo activar una compuerta o señalizar el contenedor correcto en un sistema de separación doméstico o educativo.
- Aplicaciones móviles de asistencia al reciclaje: integrado en una app que el usuario apunta con la cámara a un objeto y recibe la categoría de residuo, con verificación humana cuando la confianza es baja.
- Investigación en gestión de residuos: como baseline para comparar arquitecturas de visión en tareas de clasificación de residuos, dado su tamaño reducido y su reproducibilidad con Transformers.
- Docencia y demostraciones de visión por computador: ejemplo completo de fine-tuning de ViT con calibración de probabilidades, adecuado para cursos de deep learning.
- Etiquetado asistido de datasets: pre-anotar imágenes de residuos para acelerar la construcción de conjuntos de datos mayores, con revisión humana posterior.
- Sistemas de monitorización de flujos de residuos en entornos controlados: análisis de imágenes capturadas en cintas transportadoras de laboratorio o maquetas, siempre que las condiciones de iluminación y fondo se parezcan al dataset de entrenamiento.
- Evaluación de calibración en producción: el modelo incorpora un procedimiento documentado de temperature scaling, útil como caso de estudio para equipos que necesitan probabilidades fiables en clasificadores de visión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en test (645 imágenes) | 92 % |
| Macro-F1 en test | 0,91 |
| ECE antes de temperature scaling | 0,1737 |
| ECE después de temperature scaling | 0,0300 |
| Temperatura de calibración | ~0,6341 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos de clasificación de residuos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB para los pesos (85,8 M de parámetros) más overhead de activaciones; en la práctica, menos de 1 GB en GPU.
- En fp16/bf16: aproximadamente 0,17 GB de pesos, con uso total inferior a 0,5 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4070, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4 si se necesita procesar muchos lotes por segundo; para uso puntual, cualquier GPU consumer es suficiente.
- Opciones de despliegue: pipeline `image-classification` de Transformers, Hugging Face Inference Endpoints (el modelo es `endpoints_compatible`), TorchServe o un servidor FastAPI con PyTorch. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un ViT-Base, se espera latencia de milisegundos por imagen en GPU consumer y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huzaifaakmal/waste-classifier | 85,8 M | Imagen 224x224 | 92 % exactitud, 0,91 macro-F1 (test propio) | no disponible | Hugging Face |
| google/vit-base-patch16-224-in21k | 86 M | Imagen 224x224 | Preentrenado en ImageNet-21k; no específico de residuos | Apache 2.0 (según el modelo base) | Hugging Face |
| Modelos de clasificación de residuos basados en ResNet o EfficientNet | no disponible | Imagen variable | no disponible | no disponible | no disponible |

La comparativa directa con otros clasificadores de residuos no está disponible en la información proporcionada. El modelo base `google/vit-base-patch16-224-in21k` es el único comparable documentado, y no está especializado en residuos.

## Limitaciones y advertencias

- Entrenado y evaluado con un dataset pequeño (3.261 imágenes), por lo que el rendimiento puede degradarse en imágenes con iluminación, fondo, cámara o región geográfica distintas.
- Categorías visualmente similares pueden confundirse; el residuo mixto puede contener objetos de varias categorías y generar ambigüedad.
- La alta confianza del modelo no garantiza una predicción correcta.
- No debe usarse como único sistema de decisión en procesamiento industrial de residuos, identificación de residuos peligrosos, cumplimiento normativo ni gestión de residuos crítica para la seguridad.
- No identifica composición química, contaminación, sustancias peligrosas ni reciclabilidad real del objeto.
- Licencia no especificada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- El modelo es experimental y no ha sido validado en entornos operativos reales; se recomienda validación adicional, revisión de precisión/recall/F1 por clase y verificación humana en predicciones inciertas.
- El temperature scaling documentado solo es válido con el checkpoint y el procedimiento de calibración concretos; no debe reutilizarse con otros pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huzaifaakmal/waste-classifier
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/rootstrap-org/waste-classifier
- Paper: no disponible
- Demo: no disponible
