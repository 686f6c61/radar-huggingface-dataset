# dronefreak/dformer-base-nyuv2

## Resumen

DFormer-B es un modelo de segmentación semántica RGB-D diseñado para la comprensión de escenas de interior. Lo desarrollan Bowen Yin, Xuying Zhang, Zhong-Yu Li, Li Liu, Ming-Ming Cheng y Qibin Hou, del grupo VCIP de la Universidad de Nankai, y se presentó en el paper "DFormer: Rethinking RGBD Representation Learning for Semantic Segmentation" (ICLR 2024). El repositorio analizado es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos originales sin modificar, añadiendo una copia en `safetensors` y un `config.json`.

El modelo resuelve un problema concreto: aprovechar la información de profundidad junto con la imagen RGB para asignar una clase semántica a cada píxel en escenas interiores (suelo, pared, mesa, silla, etc.). Frente a los enfoques que tratan la profundidad como un canal adicional o que aplican backbones preentrenados en ImageNet RGB, DFormer propone un encoder específico RGB-D preentrenado en ImageNet-1K con profundidad, lo que según los autores mejora la representación conjunta de ambas modalidades.

Con 29,5 millones de parámetros y un checkpoint de menos de 1 GB, es un modelo compacto orientado a inferencia, no a generación de texto. Alcanza un mIoU de 55,6 en NYUv2 a escala única, según reportan los autores. Su relevancia práctica está en robótica, navegación asistida y análisis de interiores, donde la segmentación densa con profundidad es una tarea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFormer (DFormer-B), encoder RGB-D con decoder ligero para segmentación semántica |
| Parametros totales | 29.531.464 (29,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (original) y `safetensors` (copia de pesos) |

## Arquitectura y entrenamiento

DFormer es un transformer específicamente diseñado para RGB-D, no un backbone RGB al que se le añade profundidad. El encoder se preentrena en ImageNet-1K con información de profundidad, y sobre él se monta un decoder ligero para la segmentación densa. El checkpoint de este repositorio corresponde a la variante DFormer-B afinada para NYUv2, con 29,5 M de parámetros totales.

El entrenamiento se realiza sobre NYUv2, un dataset de escenas interiores con pares RGB-profundidad y anotaciones semánticas por píxel. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en segmentación). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal; la contribución principal del paper es el diseño del encoder RGB-D preentrenado. El repositorio incluye además el encoder preentrenado en `pretrained/DFormer_Base.pth.tar`, cuyo `.pth.tar` almacena argumentos de entrenamiento y requiere cargarse con `weights_only=False`.

## Capacidades

- Segmentación semántica densa por píxel sobre imágenes RGB-D de escenas de interior.
- Fusión de modalidad RGB y profundidad en un único encoder preentrenado conjuntamente.
- Predicción de clases de interior (suelo, pared, techo, muebles, objetos domésticos) según la taxonomía de NYUv2.
- Inferencia a escala única con un mIoU reportado de 55,6 en NYUv2.
- Modelo compacto (29,5 M de parámetros) apto para despliegue en entornos con recursos limitados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni otras capacidades multimodales más allá de RGB-D.

## Casos de uso

- Robótica móvil de interior: el modelo proporciona un mapa semántico denso por píxel a partir del par RGB-profundidad de la cámara, útil para que un robot distinga suelo transitable, obstáculos y mobiliario durante la navegación.
- Navegación asistida para personas con discapacidad visual: con la profundidad de un sensor tipo RGB-D, el modelo puede etiquetar la escena y alimentar avisos sobre obstáculos o superficies, gracias a su bajo coste computacional.
- Análisis de escenas domésticas: inventariado automático de estancias (suelo, pared, mesa, silla) a partir de capturas RGB-D, adecuado por su entrenamiento específico en NYUv2.
- Reconstrucción y modelado 3D de interiores: la segmentación por píxel sirve como paso previo para etiquetar mallas o nubes de puntos generadas a partir de la profundidad.
- Realidad aumentada en interiores: el modelo permite identificar superficies y objetos para anclar contenido virtual, aprovechando que procesa RGB y profundidad de forma conjunta.
- Automatización de inspección en interiores: detección de elementos de una estancia en flujos de captura con cámaras RGB-D, con un modelo de 29,5 M de parámetros que cabe en GPUs modestas.
- Investigación en segmentación RGB-D: sirve como baseline reproducible al redistribuir los pesos originales en `safetensors` junto con el encoder preentrenado.

## Benchmarks y rendimiento

| Benchmark | Metrica | DFormer-B (NYUv2) |
|---|---|---|
| NYUv2 | mIoU (escala única) | 55,6 |

Los datos proceden de lo reportado por los autores en la model card. No se han publicado en la información disponible resultados adicionales (por ejemplo, otras escalas, otros datasets o comparativas numéricas con modelos alternativos).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa menos de 1 GB y el modelo tiene 29,5 M de parámetros, por lo que la inferencia en FP32 requiere del orden de 1-2 GB de VRAM, incluyendo activaciones para resoluciones típicas de NYUv2 (640x480).
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura. Para lotes grandes o alta resolución conviene una GPU con más memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con al menos 2-4 GB de VRAM.
- Opciones de despliegue: el código oficial (https://github.com/VCIP-RGBD/DFormer) basado en PyTorch; los pesos pueden cargarse con `safetensors.torch.load_file` o con el `.pth` original. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables (por ejemplo, otras arquitecturas de segmentación RGB-D evaluadas en NYUv2) que permitan una comparación rigurosa de parámetros, contexto y rendimiento. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero el mantenimiento y el soporte dependen del autor del mirror, no de los autores originales.
- Entrenado específicamente en NYUv2: su taxonomía de clases y su dominio (escenas de interior) limitan la generalización a otros entornos sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- Riesgo de degradación ante condiciones de iluminación, sensores o resoluciones distintas de las del dataset de entrenamiento.
- Posibles sesgos derivados de la distribución de NYUv2 (tipo de viviendas, objetos y geografía representados).
- La licencia MIT proviene del repositorio oficial; conviene verificar los términos de los datasets y del código original antes de un uso comercial.
- El encoder preentrenado en `pretrained/` requiere `weights_only=False` al cargarse, lo que implica confiar en el archivo; conviene auditar su procedencia en producción.
- No se documentan cuantizaciones oficiales ni garantías de precisión tras convertir a otros formatos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/dronefreak/dformer-base-nyuv2
- Paper (arXiv): https://arxiv.org/abs/2309.09668
- Código oficial: https://github.com/VCIP-RGBD/DFormer
- Dataset mirror en el Hub: https://huggingface.co/datasets/dronefreak/NYUv2
