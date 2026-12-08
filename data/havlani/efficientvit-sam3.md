# havlani/efficientvit-sam3

## Resumen

EfficientViT-SAM3 es un modelo de segmentación de imágenes de 136,2 millones de parámetros que destila las capacidades de SAM 3 (860M parámetros) en una arquitectura EfficientViT mucho más compacta. Lo desarrollan Nicole Lipschitz, Arjun Melwani y Harshil Avlani (MIT), y se publica bajo licencia MIT. El modelo resuelve el problema del coste computacional de SAM 3 manteniendo los cinco modos de prompt que ofrece el modelo original: clics, cajas delimitadoras, texto en vocabulario abierto, ejemplares visuales de una caja y la funcionalidad "1-Click Find-All".

La innovación principal es que la destilación se realiza sin etiquetas humanas: no se emplean máscaras, cajas ni descripciones textuales anotadas manualmente durante el entrenamiento. El checkpoint se distribuye en BF16 con un tamaño de 261 MB y opera a una resolución de 1024×1024. Es relevante porque demuestra que es posible transferir las capacidades multimodales de un modelo de segmentación grande a un estudiante de 136M parámetros sin supervisión humana, lo que abarata el despliegue en entornos con recursos limitados.

La ficha se basa exclusivamente en la información disponible en la model card y el repositorio del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (modelo estudiante destilado de SAM 3) |
| Parametros totales | 136,2 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en BF16) |
| Idiomas soportados | no disponible (el prompt textual depende del codificador de texto de SAM 3) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), BF16, resolución 1024×1024 |

## Arquitectura y entrenamiento

El modelo es un estudiante EfficientViT de 136,2M de parámetros destilado a partir de SAM 3 (860M). EfficientViT es una familia de transformers de visión con atención lineal y bloques ligeros orientados a eficiencia computacional; el estudiante hereda los cinco modos de prompt del profesor: clics, cajas, texto en vocabulario abierto, ejemplares visuales de una caja y "1-Click Find-All". El checkpoint opera a 1024×1024 píxeles.

El entrenamiento se describe como destilación sin etiquetas ("label-free"): no se usan máscaras, cajas ni descripciones textuales anotadas por humanos. La model card no detalla el número de tokens de imagen, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). Tampoco se especifican innovaciones adicionales como decodificación especulativa. El código de reproducción está disponible en el repositorio de GitHub del autor.

## Capacidades

- Segmentación de imágenes en vocabulario abierto: permite segmentar objetos descritos mediante texto libre.
- Segmentación guiada por clics: el usuario indica puntos sobre el objeto de interés.
- Segmentación con cajas delimitadoras: se proporciona una caja y el modelo genera la máscara.
- Ejemplares visuales de una caja: segmentación por referencia visual a partir de una única caja de ejemplo.
- "1-Click Find-All": localización y segmentación de todas las instancias de una categoría con un solo clic.
- Segmentación multi-prompt: combinación de los cinco modos en un único modelo unificado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual más allá del vocabulario abierto heredado de SAM 3.

## Casos de uso

- Anotación semiautomática de datasets: el modo "1-Click Find-All" permite generar máscaras de todas las instancias de una clase con una sola interacción, reduciendo el coste de etiquetado manual en pipelines de visión por computador.
- Edición de imágenes y eliminación de fondos: la segmentación por clics o cajas permite aislar objetos concretos para su recorte o sustitución en herramientas de edición.
- Segmentación guiada por texto en catálogos: el vocabulario abierto permite localizar productos descritos textualmente ("camiseta roja", "zapato deportivo") sin entrenamiento específico por categoría.
- Robótica y manipulación: la segmentación por caja o clic sobre la imagen de una cámara permite identificar el objeto a agarrar en tiempo real, con un modelo de 136M que cabe en GPUs de gama media.
- Análisis de imágenes médicas o satelitales: la segmentación por ejemplar visual permite replicar la selección de una región de interés sobre imágenes nuevas sin reentrenamiento.
- Preprocesado en pipelines de visión: integrar el modelo como etapa de segmentación previa a clasificadores o detectores, aprovechando su bajo coste computacional frente a SAM 3 completo.
- Prototipado en investigación: al ser MIT y con código de reproducción, sirve como base para experimentos de destilación y eficiencia en segmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el tamaño (136,2M frente a 860M de SAM 3) y el formato del checkpoint, sin métricas de mIoU, latencia ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 136,2M de parámetros en BF16 el checkpoint ocupa 261 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; por tamaño, cabría en RTX 3060/4060 y superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint (261 MB en BF16), aunque la resolución 1024×1024 incrementa el uso de memoria de activaciones.
- Opciones de despliegue: el repositorio proporciona `reproduce.sh --demo` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientViT-SAM3 (este) | 136,2M | 1024×1024 | no disponible | MIT | Hugging Face + GitHub |
| SAM 3 | 860M | no disponible | no disponible | no disponible en la informacion | paper arXiv:2511.16719 |
| SAM 2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| EfficientViT-SAM (versiones previas) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a tamaño y licencia.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (mIoU, precisión de máscaras) que permitan validar la fidelidad de la destilación frente a SAM 3.
- Al ser un modelo destilado sin etiquetas humanas, puede heredar sesgos del profesor SAM 3 y presentar errores en categorías poco representadas.
- El prompt textual en vocabulario abierto depende del codificador de texto de SAM 3; no se documentan los idiomas soportados.
- La resolución fija de 1024×1024 puede limitar la segmentación de objetos muy pequeños o imágenes de muy alta resolución.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de SAM 3 y de los datos de destilación si se redistribuye el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No se documentan limitaciones específicas de sesgo, alucinación (no aplica a segmentación) ni restricciones de producción más allá de las anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/havlani/efficientvit-sam3
- Paper SAM 3: https://arxiv.org/abs/2511.16719
- Código y reproducción: https://github.com/HAvlani/sam3-efficientvit-distillation
