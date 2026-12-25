# artha-agastya/mango-pest-classifier

## Resumen

`mango-pest-classifier` es un modelo de clasificación de imágenes basado en un Vision Transformer (ViT-Base, 85,8 millones de parámetros) afinado por I Made Artha Agastya sobre el modelo preentrenado `google/vit-base-patch16-224-in21k`. Su tarea es identificar plagas agrícolas en hojas y frutos de mango a partir de imágenes RGB reales capturadas en condiciones de iluminación tropical variable.

El modelo se plantea como una línea base reproducible para clasificación visual específica de dominio y como punto de partida para destilación de conocimiento hacia dispositivos de borde (escáneres de campo móviles, drones, pasarelas de agricultura inteligente). Está entrenado sobre el Mango Pest Dataset publicado en Mendeley Data, con 38 clases y un desequilibrio de cola larga entre ellas.

Su relevancia actual es doble: por un lado, cubre un nicho agronómico concreto con licencia Apache 2.0, lo que permite uso comercial sin restricciones de licencia; por otro, su tamaño (85,8 M de parámetros) lo hace viable en GPU de consumo y en despliegues de borde tras cuantización. El repositorio de Hugging Face ocupa 4,1 GB y acumula 136 descargas desde su publicación en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, parches de 16x16, resolución de entrada 224x224) |
| Parametros totales | 85.810.960 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen única) |
| Tipos de cuantizacion | no disponible (el autor menciona servicios externos de cuantización INT8/ONNX, no versiones publicadas en el repo) |
| Idiomas soportados | no disponible (modelo visual, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-224-in21k`, un ViT-Base preentrenado por Google con parches de 16x16 píxeles y resolución de 224x224 sobre el conjunto ImageNet-21k. Sobre esa base se ha realizado un ajuste fino supervisado para clasificación de imágenes con 38 clases de plagas de mango, según declara el autor en la model card. La imagen se procesa con el `AutoImageProcessor` estándar del modelo base y se obtienen logits por clase mediante la cabeza de clasificación.

El conjunto de entrenamiento es el Mango Pest Dataset publicado en Mendeley Data (DOI: 10.17632/94jf97jzc8.1), compuesto por imágenes RGB reales de hojas y frutos bajo iluminación tropical variable. La model card no detalla el número de tokens ni de imágenes, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos durante el ajuste fino; sí menciona que el trabajo forma parte de investigaciones revisadas por pares sobre aumento de datos y destilación de conocimiento para computación de borde. No se documenta el uso de RLHF, DPO ni preferencias humanas, algo esperable en un clasificador visual.

## Capacidades

- Clasificación de imágenes RGB de hojas y frutos de mango en 38 clases de plagas.
- Salida de probabilidades por clase (logits + softmax), con la API estándar de `transformers` para `image-classification`.
- Integración con el pipeline `image-classification` de Hugging Face y con el endpoint de inferencia del Hub (etiqueta `endpoints_compatible`).
- Compatible con procesadores de imagen estándar de ViT (`AutoImageProcessor`) a resolución 224x224.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador puro.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- **Escaneo de campo en móvil o tableta**: el modelo cabe en una GPU de consumo y, tras cuantización a INT8/ONNX, puede ejecutarse en un dispositivo de borde. Un agricultor fotografía una hoja sospechosa y obtiene la clase de plaga con probabilidad, lo que acelera la decisión de tratamiento.
- **Punto de partida para destilación hacia modelos de borde**: el propio autor plantea el modelo como línea base para destilación de conocimiento hacia CNN ligeras o ViT reducidos que corran en drones o pasarelas agrícolas de bajo consumo.
- **Línea base en evaluación cruzada de datasets**: sirve para comparar el rendimiento de clasificadores específicos frente a modelos genéricos de ImageNet en el dominio de plagas tropicales, con métricas reproducibles de accuracy y Macro F1.
- **Pre-filtrado en pipelines de inspección de cultivos**: integrado en un sistema de visión artificial que recibe imágenes de trampas o cámaras fijas, el modelo descarta las imágenes sanas y eleva a revisión humana solo las que presentan probabilidad alta de plaga, reduciendo la carga de etiquetado manual.
- **Prototipado académico y tesis**: al estar en `transformers` con un `Quickstart` de PyTorch documentado, permite reproducir el ajuste fino y extenderlo a nuevas clases de plagas o a otros cultivos con datos propios.
- **Sistemas de alerta temprana en cooperativas agrícolas**: combinado con un backend que agregue predicciones por parcela, permite detectar brotes de una plaga concreta y avisar a los agricultores antes de que se extienda.
- **Generación de datasets etiquetados asistida**: usando el modelo como etiquetador débil sobre imágenes nuevas, se pueden preetiquetar lotes y revisar manualmente los casos de baja confianza para acelerar la construcción de datasets propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente), evaluados sobre el split de validación del Mango Pest Dataset a 224x224:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8544 (85,44 %) |
| Macro F1 | 0,8753 (87,53 %) |
| Validation Loss | 0,7637 |

No se han publicado otros resultados de benchmarks (por ejemplo, comparativas con otros clasificadores) en la información disponible. El autor marca los resultados como `verified: false`.

## Requisitos de hardware

- **VRAM estimada para inferencia**: alrededor de 350 MB en float32 para los 85,8 M de parámetros, más el overhead de activaciones y del procesador de imagen; en la práctica, menos de 1 GB en FP32 y del orden de 200-400 MB en FP16 o INT8.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. En CPU también es viable para lotes pequeños.
- **GPU de consumo**: sí cabe holgadamente en cualquier GPU de consumo moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en dispositivos de borde tipo Jetson Nano tras cuantización.
- **Opciones de despliegue**: `transformers` con PyTorch (documentado por el autor), exportación a ONNX (mencionada por el autor para borde), TensorRT o cuantización INT8. No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no aplican a clasificadores de imagen.
- **Latencia y throughput**: no disponibles en la información proporcionada. Por el tamaño del modelo, en GPU moderna se espera latencia de milisegundos por imagen y throughput de cientos de imágenes por segundo en batch, pero son estimaciones no verificadas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, cualquier ViT-Base afinado para clasificación de imágenes (por ejemplo, modelos derivados de `google/vit-base-patch16-224-in21k` disponibles en el Hub) compartiría los mismos 85,8 M de parámetros y contexto 224x224; y alternativas CNN como ResNet-50 tendrían menos parámetros (unos 25 M) pero también menos capacidad expresiva. No obstante, no hay en la información disponible benchmarks que permitan comparar el rendimiento de `mango-pest-classifier` con otras alternativas concretas.

## Limitaciones y advertencias

- **Desequilibrio de clases**: el autor advierte de un desequilibrio de cola larga entre las 38 clases, por lo que las clases raras pueden tener un rendimiento notablemente inferior a la media; el Macro F1 (87,53 %) es ligeramente superior a la accuracy (85,44 %), lo que sugiere buen comportamiento en clases minoritarias, pero no elimina el riesgo.
- **Fuente única de datos**: el entrenamiento se realizó con un único dataset público (Mendeley Data), por lo que la generalización a otras condiciones de iluminación, cámaras, fondos o variedades de mango no está validada.
- **Riesgo de alucinación**: como clasificador visual, no "alucina" texto, pero puede asignar una clase con confianza alta a imágenes fuera de distribución (hojas de otros cultivos, imágenes borrosas). Es recomendable incluir un umbral de confianza y una clase "desconocida" en producción.
- **Verificación de licencias de las imágenes**: el autor recomienda verificar la licencia de las imágenes originales antes de uso comercial o de producción.
- **No verificado**: los resultados de benchmark están marcados como `verified: false` por el propio autor.
- **Licencia del modelo**: Apache 2.0, permisiva para uso comercial, siempre que se cumpla con las obligaciones de atribución. Las restricciones de las imágenes de entrenamiento son un asunto separado que debe verificarse.
- **Ausencia de datos**: no hay información sobre cuantizaciones publicadas, latencia medida ni compatibilidad con herramientas de despliegue específicas; el autor menciona servicios externos de cuantización INT8/ONNX que no forman parte del repositorio público.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/artha-agastya/mango-pest-classifier)
- [Modelo base: google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)
- [Mendeley Data — Mango Pest Dataset (DOI: 10.17632/94jf97jzc8.1)](https://doi.org/10.17632/94jf97jzc8.1)
