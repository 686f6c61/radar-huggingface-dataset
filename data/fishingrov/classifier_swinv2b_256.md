# FishingROV/classifier_swinv2b_256

## Resumen

FishingROV/classifier_swinv2b_256 es un clasificador de imágenes basado en Swin Transformer V2-B, publicado por el proyecto independiente FishingROV. El modelo resuelve una tarea de clasificación de 5 clases sobre recortes cuadrados de vídeo submarino para identificar vieiras (Pecten maximus) y otras categorías asociadas: muerta, king, queen, encajada y "no es una vieira". Forma parte de un pipeline de detección -> recorte -> clasificación pensado para su ejecución en una GPU RTX 3090, donde un detector YOLO propone regiones de interés y este clasificador decide la categoría de cada recorte.

El modelo parte de pesos Swin Transformer V2 preentrenados en ImageNet y se afina sobre el conjunto DS-CLS224, derivado del dataset público de Harlow, Ovchinnikova y James (Zenodo, 2023) sobre identificación de vieiras en hábitats marinos naturales. Los recortes son cuadrados, centrados en cajas anotadas por humanos, con padding si es necesario y redimensionados a 224 píxeles; los negativos se muestrean lejos de las cajas ground truth y no se aplica aumento de datos. La partición entre entrenamiento y validación es disjunta por estación de muestreo.

Es relevante ahora por dos motivos: por un lado, ejemplifica el uso de vision transformers en biología marina aplicada y monitorización pesquera; por otro, el autor ha retirado explícitamente las métricas antes publicadas en la model card, reconociendo que se midieron sobre conjuntos con pocos fotogramas de fondo vacío o sobre recortes que no reflejan fotogramas completos de campaña. El estado actual es el de un resultado de investigación provisional, no una herramienta validada de evaluación de stock.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (SwinV2-B), vision transformer jerárquico con atención por ventanas desplazadas |
| Parámetros totales | no disponible (SwinV2-B tiene del orden de 88 M en su configuración estándar, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT para los pesos (cambiada desde CC BY 4.0 el 6 de diciembre de 2026); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch con pickle) y TorchScript; los lanzamientos más recientes del proyecto usan safetensors y ONNX |

## Arquitectura y entrenamiento

SwinV2-B es un transformer de visión jerárquico que construye representaciones a múltiples escalas mediante bloques de atención por ventanas desplazadas. El modelo se inicializa desde pesos Swin Transformer V2 preentrenados en ImageNet (Liu et al., 2022) y se afina para una cabeza de clasificación de 5 clases sobre recortes de 224x224 píxeles. El entrenamiento usa el conjunto DS-CLS224, generado a partir del dataset público de vieiras en Zenodo: el split de entrenamiento corresponde a las estaciones de los ficheros "Training" y el de validación a las estaciones de los ficheros "Test", de forma disjunta por estación para evitar fuga de información entre splits.

Los recortes se construyen centrados en las cajas anotadas por humanos, con padding cuando es necesario, y los negativos se muestrean alejados de las cajas ground truth. No se aplica aumento de datos. Las clases se adaptaron a cinco categorías: dead, king, queen, recessed y not a scallop. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset, uso de RLHF/DPO (no aplica en clasificación de imágenes) ni innovaciones técnicas adicionales más allá del propio fine-tuning del backbone.

## Capacidades

- Clasificación de imágenes en 5 clases sobre recortes cuadrados de 224x224: dead, king, queen, recessed y not a scallop.
- Identificación de vieiras (Pecten maximus) en imágenes de vídeo submarino de arrastre vertical (drop-down video).
- Discriminación de negativos (fondo marino sin vieira) mediante la clase "not a scallop" y negativos muestreados.
- Integración en pipelines de detección -> recorte -> clasificación: el modelo está pensado para consumir las regiones de interés generadas por un detector YOLO.
- No realiza detección de objetos por sí mismo; es exclusivamente un clasificador de recortes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio; es un modelo puramente visual.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Monitorización de poblaciones de vieira en campañas de vídeo submarino: el clasificador se aplicaría sobre los recortes generados por un detector para contar y categorizar individuos por fotograma, alimentando índices de abundancia relativos. Es adecuado porque la tarea de 5 clases cubre las categorías de interés para evaluación pesquera (king, queen, muerta, encajada).
- Preetiquetado asistido en anotación de nuevos surveys: el modelo puede proponer una clase para cada recorte y un humano la revisa, reduciendo el coste de anotación manual en estudios de biología marina. El autor insiste en tratar cualquier salida como propuesta a verificar.
- Investigación en visión por computador aplicada a hábitats marinos: sirve como baseline reproducible de SwinV2-B afinado sobre el dataset público de Harlow et al., útil para comparar arquitecturas o estrategias de muestreo de negativos.
- Clasificación de recortes en pipelines embarcados o de laboratorio con GPU de consumo: al ser un SwinV2-B de tamaño moderado, puede ejecutarse en una RTX 3090 junto al detector, como en el pipeline original del autor.
- Filtrado de falsos positivos del detector: la clase "not a scallop" permite descartar recortes que el detector propuso pero que no corresponden a vieiras, mejorando la precisión del conteo final.
- Docencia y divulgación sobre aplicaciones de deep learning en pesca y conservación: el modelo y su dataset de origen son públicos y permiten reproducir un caso completo de clasificación fine-grained en un dominio científico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card retira explícitamente las métricas anteriores porque se midieron sobre conjuntos con pocos fotogramas de fondo vacío o sobre recortes que no reflejan fotogramas completos de campaña. El autor remite a fishingrov.com para el resumen actual del proyecto, donde se indica una puntuación de detección (F1) de aproximadamente la mitad sobre imágenes de test reservadas, incluyendo fondo vacío. No se ofrecen cifras por clase ni comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un SwinV2-B a 224x224 en fp32 se sitúa típicamente en el rango de 1-2 GB, y en fp16 aproximadamente la mitad, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: el pipeline original del autor se ejecuta en una RTX 3090; cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/3070/3080/3090, RTX 4060/4070/4080/4090 y equivalentes, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: al ser un modelo timm, puede servirse con PyTorch directamente, con TorchScript, o exportarse a ONNX; los lanzamientos más recientes del proyecto usan safetensors y ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores de vieiras ni con otros backbones afinados sobre el mismo dataset. Como referencia cualitativa, el propio proyecto cita el trabajo de Harlow et al. (2025, PLOS ONE) sobre identificación de vieiras con redes neuronales, que constituye el antecedente metodológico, pero no se aportan métricas comparativas en esta ficha.

## Limitaciones y advertencias

- Modelo provisional de investigación: el autor lo describe como salida de investigación no validada para evaluación de stock ni para surveys.
- Métricas retiradas: las puntuaciones anteriores se han retirado por problemas de representatividad del conjunto de evaluación; no deben citarse como rendimiento del modelo.
- Generalización desconocida: entrenado solo sobre la distribución del survey de St Andrews; no se conoce su comportamiento en otras zonas, cámaras o condiciones de iluminación.
- Clase king más débil: el propio autor advierte confusión en casos límite para la clase king.
- Solo clasificación de recortes: no realiza detección end-to-end; depende de un detector previo para generar las regiones de interés.
- Riesgo de falsos positivos y negativos en el conteo: al tratar cualquier salida como propuesta a revisar, no debe usarse de forma autónoma en decisiones de gestión pesquera.
- Formato de pesos con pickle: los ficheros `.pt` y TorchScript usan pickle de Python y pueden ejecutar código al cargarse; deben cargarse solo desde el repositorio oficial. Los lanzamientos más recientes del proyecto usan safetensors y ONNX.
- Licencia de los pesos MIT, pero los datos de entrenamiento son CC BY 4.0: cualquier reutilización debe mantener la atribución a Harlow, Ovchinnikova y James, y al proyecto de origen de las imágenes (NatureScot, Marine Scotland).
- Incertidumbre sobre los pesos ImageNet: los términos de ImageNet son para uso de investigación y no está claro si se transfieren a los pesos afinados; conviene revisarlos para uso comercial.
- Sin aumento de datos en el entrenamiento, lo que puede limitar la robustez ante variaciones de iluminación, turbidez o ángulo de cámara.
- El modelo no es una colaboración ni está avalado por los autores del dataset, sus instituciones, NatureScot ni Marine Scotland.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/classifier_swinv2b_256
- Sitio del proyecto FishingROV: https://fishingrov.com
- Dataset de origen (Zenodo): https://doi.org/10.5281/zenodo.10156830
- Artículo PLOS ONE (Harlow et al., 2025): https://doi.org/10.1371/journal.pone.0327824
- Publicación sobre el proyecto de survey (Pasco et al., 2021): https://doi.org/10.7489/12365-1
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
