# gatheluck/dinov3-7b-sun-rgbd-probes

## Resumen

`gatheluck/dinov3-7b-sun-rgbd-probes` es un conjunto de sondas (*probes*) de segmentación de imágenes construidas sobre el modelo de visión `facebook/dinov3-vit7b16-pretrain-lvd1689m` (DINOv3, ViT de 7B parámetros con parche de 16x16). El autor, `gatheluck`, publica estas sondas evaluadas sobre el conjunto de datos SUN RGB-D, un benchmark clásico de segmentación semántica y de profundidad en interiores.

El modelo no es un generador de texto ni un modelo de lenguaje: es un artefacto de visión por computador orientado a la tarea `image-segmentation`. Su relevancia radica en que permite evaluar y reutilizar las representaciones congeladas de DINOv3 (un backbone de referencia en visión autosupervisada) mediante cabezales ligeros entrenados sobre SUN RGB-D, sin necesidad de reentrenar el backbone completo.

La ficha se basa únicamente en la información disponible en la model card de Hugging Face; el repositorio figura con tamaño 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face para descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv3, parche 16x16, con sondas de segmentación |
| Parametros totales | 7B en el backbone DINOv3 (tamaño de las sondas no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | dinov3 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | no disponible |
| Pipeline | image-segmentation |
| Modelo base | facebook/dinov3-vit7b16-pretrain-lvd1689m |
| Dataset de evaluación | SUN RGB-D |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El backbone es DINOv3 en su variante ViT-7B con parche de 16x16, preentrenado por Meta con el método DINOv3 sobre el corpus LVD-1689M (1.689 millones de imágenes). DINOv3 es un modelo de visión autosupervisado que produce representaciones densas de alta calidad, adecuadas para tareas downstream como segmentación, profundidad o detección tras un ajuste ligero.

Sobre ese backbone congelado, el autor entrena sondas (*probes*) específicas para segmentación sobre SUN RGB-D, un dataset de escenas de interior con anotaciones RGB-D. No se dispone de información sobre el número de épocas, la composición exacta del conjunto de entrenamiento, el tipo de cabezal (lineal, MLP, decoder) ni si se aplicó algún tipo de ajuste fino parcial. Tampoco hay datos sobre técnicas de aumento de datos o funciones de pérdida empleadas.

## Capacidades

- Segmentación de imágenes en escenas de interior (SUN RGB-D).
- Extracción de representaciones visuales densas mediante el backbone DINOv3 ViT-7B.
- Evaluación de la calidad de las características de DINOv3 en tareas de segmentación semántica.
- No soporta generación de texto, razonamiento lingüístico, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento (*thinking mode*), visión multimodal con texto ni audio.

## Casos de uso

- Segmentación semántica de escenas de interior: el modelo puede etiquetar píxeles de imágenes RGB-D de habitaciones, oficinas o espacios domésticos, aprovechando las sondas entrenadas sobre SUN RGB-D para separar clases como suelo, pared, muebles o electrodomésticos.
- Investigación en representaciones visuales: sirve como referencia para comparar la calidad de las características de DINOv3 ViT-7B frente a otros backbones (CLIP, SigLIP, ViT clásicos) en tareas de segmentación densa.
- Prototipado de sistemas de robótica indoor: la segmentación de escenas de interior es un paso previo habitual en navegación y manipulación; las sondas permiten obtener máscaras sin entrenar un decoder desde cero.
- Evaluación de modelos fundacionales de visión: el artefacto permite reproducir métricas sobre SUN RGB-D para validar si DINOv3 ViT-7B mejora respecto a versiones menores (ViT-S, ViT-B, ViT-L) en segmentación.
- Análisis de imágenes de realidad aumentada: la segmentación de superficies y objetos en interiores facilita la oclusión y la inserción de elementos virtuales.
- Generación de datasets sintéticos etiquetados: las máscaras producidas pueden usarse para preetiquetar imágenes de interior antes de una revisión humana, reduciendo el coste de anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un backbone ViT de 7B parámetros en precisión FP16 requiere del orden de 14 GB solo para pesos, más activaciones y memoria del cabezal de segmentación; en cuantización de 8 bits o 4 bits el requisito se reduce aproximadamente a la mitad o a un cuarto, respectivamente, aunque no se confirma que existan pesos cuantizados publicados.
- GPU recomendadas: no disponible. Por tamaño del backbone, serían necesarias GPUs de centro de datos (A100 40/80 GB, H100) para inferencia en FP16 sin técnicas de ahorro de memoria; en GPUs de consumo (RTX 4090 24 GB) podría caber en FP16 con batch pequeño, aunque no está confirmado.
- Cabe en GPU de consumo: no confirmado; potencialmente en RTX 4090 o RTX 3090 con cuantización o *offloading*, pero no hay datos publicados.
- Opciones de despliegue: no disponible. Al ser un modelo de visión basado en PyTorch/Transformers, podría cargarse con la librería `transformers` o `timm` si el repositorio incluye los ficheros de configuración y pesos, pero no se especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-sun-rgbd-probes | 7B (backbone) | no aplica | Segmentación de imágenes | dinov3 (other) | Gated en Hugging Face |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | 7B | no aplica | Backbone visual autosupervisado | dinov3 | Público en Hugging Face |
| facebook/dinov2-vit-giant | ~1.1B | no aplica | Backbone visual autosupervisado | Apache 2.0 / CC-BY-NC (según variante) | Público en Hugging Face |
| google/siglip-so400m-patch14-384 | ~0.9B | no aplica | Visión-lenguaje (contrastivo) | Apache 2.0 | Público en Hugging Face |

La comparativa se limita a backbones visuales de propósito general, ya que no se dispone de información sobre otras sondas de segmentación específicas para SUN RGB-D publicadas por el mismo autor u otros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al estar entrenado sobre SUN RGB-D, el modelo puede estar sesgado hacia escenas de interior y clases presentes en ese dataset, con peor generalización a exteriores u otras distribuciones.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de segmentaciones incorrectas o clases mal asignadas en imágenes fuera de la distribución de SUN RGB-D.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingües; su ámbito es exclusivamente visual.
- Restricciones de licencia: la licencia `dinov3` (etiquetada como "other") puede imponer condiciones específicas de uso, incluido el uso comercial; es necesario revisar los términos exactos antes de desplegarlo en producción. El acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face.
- Caveats para producción: el repositorio figura con tamaño 0.0 GB, 0 descargas y 0 likes, lo que sugiere que los pesos pueden no estar publicados o que el artefacto es meramente referencial. No se dispone de información sobre el formato de pesos, la configuración de inferencia ni métricas de calidad, por lo que no se recomienda su uso en producción sin validación previa.
- El tamaño de las sondas y su arquitectura interna no están documentados, lo que dificulta estimar requisitos de memoria y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-sun-rgbd-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Repositorio DINOv3 (Meta): no disponible en la información proporcionada
- Paper DINOv3: no disponible en la información proporcionada
- Dataset SUN RGB-D: no disponible en la información proporcionada
