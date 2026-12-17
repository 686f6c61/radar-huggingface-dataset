# CrisC4/vit-frijol

## Resumen

`CrisC4/vit-frijol` es un clasificador de imágenes basado en Vision Transformer (ViT) entrenado para detectar enfermedades en hojas de fríjol. Desarrollado por CrisC4 (Cristian Camilo Cardenas Carvajal) en el contexto de un curso de iniciación a la inteligencia artificial, el modelo parte del checkpoint `google/vit-base-patch16-224-in21k` y se afina sobre el conjunto de datos público `AI-Lab-Makerere/beans`.

El modelo resuelve una tarea de clasificación de imagen en tres clases: hoja sana, mancha angular (*angular_leaf_spot*) y roya (*bean_rust*). Con 85,8 millones de parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors, es un modelo ligero y desplegable en hardware modesto.

Su relevancia es limitada pero clara: ofrece una referencia reproducible y de código abierto para visión por computador aplicada a agricultura, útil como base para prototipos de diagnóstico foliar, aunque su alcance se restringe estrictamente al fríjol y a tres clases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224, preentrenado en ImageNet-21k) |
| Parámetros totales | 85.800.963 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-Base estándar con parches de 16x16 y resolución de entrada de 224x224, inicializado desde `google/vit-base-patch16-224-in21k` y afinado para clasificación de imágenes en tres clases. La cabeza de clasificación sustituye a la original de ImageNet-21k.

El entrenamiento se realizó durante 3 épocas con una tasa de aprendizaje de 2e-4 sobre el conjunto `AI-Lab-Makerere/beans`, compuesto por 1.295 imágenes (1.034 de entrenamiento, 133 de validación y 128 de prueba) repartidas entre las clases *angular_leaf_spot*, *bean_rust* y *healthy*. El entrenamiento se ejecutó en Google Colab con una GPU T4. No se documentan técnicas de aumento de datos, regularización ni ajuste fino diferencial por capas.

## Capacidades

- Clasificación de imágenes de hojas de fríjol en tres categorías: hoja sana, mancha angular y roya.
- Inferencia sobre imágenes RGB de 224x224 píxeles.
- Salida de probabilidades por clase (logits) apta para umbralización y análisis de confianza.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión general más allá de la clasificación foliar.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- **Diagnóstico foliar en campo con aplicación móvil**: el modelo puede integrarse en una app que capture una foto de una hoja de fríjol y devuelva la clase predicha, sirviendo como primera criba para el agricultor antes de consultar a un agrónomo.
- **Sistema de alerta temprana en parcelas monitorizadas**: combinado con cámaras fijas o drones de bajo coste, permite detectar focos de roya o mancha angular en fases iniciales y priorizar inspecciones humanas.
- **Herramienta educativa en cursos de visión por computador**: al estar construido sobre ViT-Base y un dataset público pequeño, es un ejemplo didáctico reproducible para enseñar ajuste fino de transformers de visión.
- **Etiquetado asistido de imágenes agrícolas**: puede preclasificar lotes de fotos para acelerar la anotación manual en proyectos de mayor escala, con revisión humana posterior.
- **Investigación en agricultura de precisión**: sirve como línea base (baseline) para comparar arquitecturas o estrategias de aumento de datos en clasificación de enfermedades foliares.
- **Integración en cuadernos de campo digitales**: permite adjuntar a cada registro de parcela una predicción automática de estado sanitario de la hoja, generando histórico para análisis posteriores.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Validación | Exactitud | 1,000000 (épocas 2 y 3) |
| Prueba | Exactitud | 0,96875 (96,88 %) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB para los pesos, más overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA T4 de Colab, lo que indica que el ajuste fino es viable en GPUs de gama media.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: `transformers` (PyTorch), exportación a ONNX, TorchScript o TensorFlow; también es posible servirlo con TorchServe o FastAPI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrisC4/vit-frijol | 85,8 M | Imagen 224x224 | 96,88 % exactitud en prueba (3 clases) | no disponible | Hugging Face |
| google/vit-base-patch16-224-in21k | 86 M | Imagen 224x224 | Preentrenado en ImageNet-21k (no específico de fríjol) | Apache 2.0 (según el modelo base) | Hugging Face |
| Modelos específicos de clasificación foliar (p. ej. PlantVillage-based) | variable | Imagen variable | variable | variable | Hugging Face / repositorios académicos |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el modelo base `google/vit-base-patch16-224-in21k` es el referente directo por ser su punto de partida.

## Limitaciones y advertencias

- **Alcance restringido**: solo clasifica hojas de fríjol en tres clases; no debe usarse para otros cultivos, plagas u otras enfermedades.
- **Riesgo de alucinación visual**: puede fallar con fotos borrosas, mal iluminadas, muy lejanas o con síntomas mezclados.
- **Variabilidad biológica**: puede degradarse con variedades de fríjol distintas a las del conjunto de entrenamiento.
- **Exactitud en validación sospechosamente alta**: el 100 % en validación con solo 133 imágenes sugiere posible sobreajuste o un conjunto de validación poco representativo; la exactitud en prueba (96,88 %) es la referencia más fiable.
- **Dataset pequeño**: 1.295 imágenes en total limitan la generalización a condiciones reales de campo.
- **No sustituye a un agrónomo**: un error de clasificación puede derivar en tratamientos equivocados o tardíos.
- **Licencia no especificada**: no se indica la licencia, por lo que el uso comercial queda en un limbo legal que conviene aclarar antes de producción.
- **Sin información sobre sesgos**: no se documentan sesgos conocidos ni evaluación por subgrupos.

## Enlaces

- Hugging Face: https://huggingface.co/CrisC4/vit-frijol
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
