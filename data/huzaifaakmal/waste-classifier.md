# huzaifaakmal/waste-classifier

## Resumen

Waste Classifier es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-Base, Patch16) desarrollado por Huzaifa Akmal. Se trata de un ajuste fino del modelo preentrenado `google/vit-base-patch16-224-in21k` orientado a clasificar residuos en seis categorías: orgánico, papel, plástico, vidrio, metal y residuo mixto. El modelo resuelve un problema concreto de visión por computador aplicada a la gestión de residuos, permitiendo automatizar la segregación de desechos a partir de una imagen.

El modelo cuenta con aproximadamente 85,8 millones de parámetros (ViT-Base) y se distribuye en formato safetensors a través de Hugging Face, con un tamaño de repositorio de 0,3 GB. Según la model card, alcanza un 92 % de precisión en el conjunto de test (645 imágenes) y un macro-F1 de 0,91, con una calibración mejorada mediante temperature scaling que reduce el ECE de 0,1737 a 0,0300. Es relevante ahora como ejemplo práctico de ajuste fino de ViT para tareas de clasificación medioambiental, aunque su licencia no está especificada y su validación en entornos reales es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, Patch16) |
| Parametros totales | 85.803.270 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Vision Transformer (ViT-Base, Patch16), que divide la imagen de entrada en parches de 16x16 píxeles y los procesa como una secuencia de tokens mediante mecanismos de autoatención. Se parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k`, entrenado en ImageNet-21k, y se realiza un ajuste fino supervisado sobre el dataset Rootstrap Waste Classifier.

El dataset original contiene siete categorías (Compost, Paper, Cardboard, Plastic, Glass, Metal, Trash) que se remapean a seis categorías objetivo: Compost pasa a Organic, Cardboard se fusiona con Paper, y Trash pasa a Mixed. El conjunto resultante contiene 3.261 imágenes, de las cuales 2.223 se usan para entrenamiento y 645 para test. No se especifican en la información disponible el número de épocas, la tasa de aprendizaje, el optimizador ni si se emplearon técnicas de aumento de datos. Tampoco se menciona el uso de RLHF/DPO (no aplica en clasificación de imágenes). La innovación técnica destacable es la aplicación de temperature scaling post-hoc con una temperatura de aproximadamente 0,6341 para mejorar la calibración de las probabilidades.

## Capacidades

- Clasificación de imágenes de residuos en seis categorías: orgánico, papel, plástico, vidrio, metal y residuo mixto.
- Generación de probabilidades por clase mediante softmax sobre los logits.
- Calibración de probabilidades mediante temperature scaling (temperatura ~0,6341) para obtener estimaciones más fiables.
- Integración con la librería Transformers de Hugging Face mediante `AutoModelForImageClassification` y `AutoImageProcessor`.
- Compatible con el pipeline `image-classification`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de visión).

## Casos de uso

- Clasificación automática de residuos en prototipos de contenedores inteligentes: el modelo recibe una imagen capturada por una cámara y devuelve la categoría del residuo, permitiendo accionar un mecanismo de separación. Es adecuado por su precisión del 92 % en el conjunto de test y su tamaño manejable (85,8 M de parámetros) para despliegue en dispositivos con recursos limitados.
- Aplicaciones móviles de asistencia al reciclaje: el modelo puede integrarse en una app que, a partir de una foto tomada por el usuario, indique en qué categoría clasificar el objeto. La calibración mediante temperature scaling permite mostrar niveles de confianza más fiables al usuario.
- Investigación en gestión de residuos: el modelo sirve como línea base para experimentos de clasificación de residuos, permitiendo comparar resultados con otras arquitecturas o datasets. Su disponibilidad en Hugging Face facilita la reproducibilidad.
- Educación y demostraciones de visión por computador: al estar basado en ViT-Base y ser fácil de cargar con Transformers, es útil para enseñar ajuste fino de modelos de visión y evaluación con métricas como macro-F1 y ECE.
- Sistemas de clasificación en entornos controlados (laboratorio, planta piloto): el modelo puede clasificar imágenes de residuos en condiciones de iluminación y fondo consistentes, con verificación humana para predicciones de baja confianza.
- Análisis de imágenes para estudios de sostenibilidad: permite etiquetar automáticamente conjuntos de imágenes de residuos para análisis estadísticos sobre composición de desechos, siempre que se valide previamente en el dominio objetivo.
- Integración en pipelines de procesamiento por lotes: mediante el pipeline `image-classification` de Transformers, se pueden clasificar grandes volúmenes de imágenes de forma offline para generar inventarios de residuos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Precision en test (645 imagenes) | 92 % |
| Macro-F1 | 0,91 |
| ECE antes de temperature scaling | 0,1737 |
| ECE despues de temperature scaling | 0,0300 |
| Temperatura de calibracion | ~0,6341 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de clasificación de imágenes y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 350 MB en fp32 (85,8 M de parámetros x 4 bytes), o unos 175 MB en fp16. Con overhead de activaciones y procesador de imágenes, el consumo real es inferior a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona en GPUs de consumo como GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU con latencia aceptable para inferencia individual.
- Opciones de despliegue: Transformers con PyTorch, pipeline `image-classification` de Hugging Face, endpoints de Hugging Face (compatible), exportación a ONNX (no documentada pero viable), TorchScript. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un ViT-Base en GPU moderna se espera una latencia de decenas de milisegundos por imagen, pero no hay datos confirmados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Como referencia cualitativa, se puede comparar con el modelo base del que deriva y con alternativas genéricas de clasificación de imágenes:

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huzaifaakmal/waste-classifier | 85,8 M | Imagen 224x224 | 92 % accuracy, 0,91 macro-F1 (test propio) | No disponible | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Imagen 224x224 | Preentrenado en ImageNet-21k (no específico de residuos) | Apache 2.0 (según modelo base) | Hugging Face |
| ResNet-50 (referencia genérica) | ~25,6 M | Imagen 224x224 | Depende del ajuste fino | Varía | Amplia disponibilidad |

No se conocen otros modelos específicos de clasificación de residuos con datos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento es relativamente pequeño (3.261 imágenes) y puede no representar la diversidad real de residuos en distintas regiones geográficas, condiciones de iluminación, fondos o cámaras.
- Riesgo de alucinación: en clasificación de imágenes, el equivalente es la confusión entre categorías visualmente similares (por ejemplo, papel y cartón, o residuos mixtos que contienen objetos de varias categorías). Una alta confianza no garantiza una predicción correcta.
- Limitaciones de contexto o idioma: no aplica idioma, pero el rendimiento puede degradarse en imágenes que difieran sustancialmente del conjunto de entrenamiento.
- Restricciones de licencia para uso comercial: la licencia no está especificada en la información disponible, por lo que no se puede garantizar su uso comercial sin consultar al autor.
- Caveats para producción: el modelo no debe usarse como único sistema de decisión en procesamiento industrial de residuos, identificación de residuos peligrosos, cumplimiento normativo ni gestión de residuos crítica para la seguridad. No está diseñado para identificar composición química, contaminación, sustancias peligrosas ni reciclabilidad. Se recomienda validar en datasets adicionales, revisar precisión/recall/F1 por clase y aplicar verificación humana en predicciones inciertas. La temperatura de calibración (0,6341) solo debe usarse con el checkpoint correspondiente.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos del Hub, con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huzaifaakmal/waste-classifier
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/rootstrap-org/waste-classifier
- Paper: no disponible
- Demo: no disponible
