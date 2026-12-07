# dronefreak/dformer-tiny-sunrgbd

## Resumen

DFormer-T es un modelo de segmentación semántica RGB-D (imagen en color más mapa de profundidad) desarrollado por el grupo VCIP de la Universidad de Nankai (Bowen Yin, Xuying Zhang, Zhong-Yu Li, Li Liu, Ming-Ming Cheng y Qibin Hou) y publicado en ICLR 2024. Este repositorio concreto, `dronefreak/dformer-tiny-sunrgbd`, es un espejo no oficial creado por un tercero que redistribuye los pesos originales sin modificarlos y los empaqueta en formato `safetensors` junto con un `config.json`. Resuelve el problema de la comprensión de escenas interiores a nivel de píxel combinando información geométrica (profundidad) con información aparente (RGB), lo que permite distinguir superficies con apariencia similar pero distinta estructura tridimensional.

La variante "Tiny" es la más pequeña de la familia DFormer, con 6.007.221 parámetros totales (aproximadamente 6,0 M) y un tamaño de repositorio de 0,2 GB. Está entrenada específicamente sobre el conjunto de datos SUN RGB-D para segmentación semántica de interiores y reporta un mIoU de 48,8 a escala única. Su relevancia radica en que ofrece un modelo de segmentación RGB-D muy ligero, con licencia MIT y pesos ya convertidos a `safetensors`, lo que facilita su integración en pipelines de robótica, realidad aumentada o análisis de escenas interiores sin depender del formato `.pth` original de PyTorch.

Es importante subrayar que no se trata de un modelo de lenguaje ni de un transformer generativo: es una red puramente visual de segmentación densa. Por tanto, no dispone de capacidades de generación de texto, razonamiento, código, tool calling ni conversación. Su ficha debe interpretarse en la categoría de visión por computador, no en la de modelos fundacionales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFormer (DFormer-T / variante Tiny), encoder RGB-D preentrenado en ImageNet-1K con profundidad más cabecera de decodificación ligera |
| Parametros totales | 6.007.221 (aproximadamente 6,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; al ser un modelo de 6 M de parámetros, la cuantización es poco relevante) |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`), `.pth` original (`SUNRGBD_DFormer_Tiny.pth`) y `.pth.tar` del encoder preentrenado (`pretrained/DFormer_Tiny.pth.tar`) |

## Arquitectura y entrenamiento

DFormer (Depth-aware Transformer) propone un diseño de transformer específico para RGB-D en el que la rama de profundidad no se limita a concatenarse con la rama RGB, sino que se utiliza para modular la extracción de características aparentes. La variante Tiny emplea un encoder RGB-D preentrenado sobre ImageNet-1K enriquecido con información de profundidad, seguido de una cabecera de decodificación ligera que produce el mapa de segmentación semántica denso. El repositorio incluye el encoder preentrenado bajo `pretrained/`, cuyo `.pth.tar` almacena argumentos de entrenamiento y debe cargarse con `weights_only=False`.

El checkpoint de este repositorio está entrenado sobre el espejo de SUN RGB-D (`dronefreak/SUN-RGBD`) y reporta un mIoU de 48,8 a escala única según los autores. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF/DPO (no aplicables en un modelo de segmentación). La innovación técnica principal es el uso explícito de la profundidad como señal de representación en el encoder, en lugar de tratarla como un canal adicional trivial.

## Capacidades

- Segmentación semántica densa de escenas interiores a partir de pares RGB-D (imagen en color más mapa de profundidad de 8 bits).
- Comprensión de escenas interiores (*indoor scene understanding*) a nivel de píxel, distinguiendo categorías como suelo, pared, techo, muebles y objetos.
- Fusión multimodal RGB más profundidad para desambiguar regiones con apariencia similar pero geometría distinta.
- Inferencia sobre imágenes individuales o flujos de vídeo (la model card incluye una demo con superposición de predicciones por fotograma y precisión por píxel frente a la verdad de referencia).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje natural).
- No dispone de modo *thinking*, visión generativa, audio ni otras capacidades especiales más allá de la segmentación.

## Casos de uso

- Robótica móvil interior: el modelo puede segmentar el suelo, paredes y obstáculos a partir del par RGB-D de la cámara del robot, permitiendo planificación de navegación y evitación de colisiones con solo 6 M de parámetros, lo que cabe en el cómputo de un sistema embebido.
- Realidad aumentada y mixta: la segmentación densa de superficies interiores permite anclar objetos virtuales sobre planos reales (mesas, suelos) y ocluir correctamente elementos virtuales tras muebles, usando la profundidad como señal de desambiguación.
- Análisis de escenas para domótica: identificar estancias y tipos de mobiliario en imágenes de cámaras domésticas para automatizar la iluminación o la climatización por zona, aprovechando la licencia MIT para uso comercial.
- Digitalización y modelado 3D de interiores: generar máscaras semánticas que etiqueten cada píxel del par RGB-D antes de un pipeline de reconstrucción de malla, facilitando la separación de paredes, suelo y objetos.
- Asistencia a personas con discapacidad visual: un sistema portátil con cámara RGB-D puede usar el modelo para describir la estructura de la escena (obstáculos, escalones, muebles) en tiempo real, dado su reducido coste computacional.
- Preprocesado en pipelines de visión industrial o de inspección: segmentar regiones de interés en entornos controlados con iluminación variable, donde la profundidad aporta robustez frente a cambios de color.
- Docencia e investigación en segmentación RGB-D: al ser un checkpoint pequeño y con licencia permisiva, sirve como línea base reproducible para comparar arquitecturas o para experimentar con el encoder preentrenado incluido.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mIoU en SUN RGB-D (escala única) | 48,8 |

El único dato de benchmark publicado en la información disponible es el mIoU de 48,8 reportado por los autores para la variante Tiny sobre SUN RGB-D. No se proporcionan resultados de otros conjuntos de datos ni comparativas numéricas con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, del orden de pocos cientos de MB para el modelo en precisión completa (6 M de parámetros ocupan aproximadamente 24 MB en FP32), más el espacio de activaciones de las imágenes de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090 o A100 están sobredimensionadas para este modelo. Una GPU de gama de entrada o incluso CPU son viables.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU y en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el repositorio está pensado para usarse con el código oficial de DFormer (https://github.com/VCIP-RGBD/DFormer) cargando `SUNRGBD_DFormer_Tiny.pth` o `model.safetensors` mediante `safetensors.torch.load_file`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación visual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU SUN RGB-D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFormer-T (este) | 6,0 M | RGB-D | 48,8 (escala única) | MIT | Hugging Face (espejo) y repo oficial |
| Otras variantes DFormer (S/B/L) | no disponible | RGB-D | no disponible en la información | MIT | Repo oficial |
| Alternativas RGB-D de la literatura | no disponible | RGB-D | no disponible en la información | no disponible | no disponible |

No se dispone en la información proporcionada de datos numéricos de modelos comparables alternativos (por ejemplo, variantes de la propia familia DFormer o arquitecturas RGB-D de otros autores) que permitan una comparativa rigurosa. Se recomienda consultar las tablas completas del repositorio oficial para obtener dichas cifras.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero el mantenimiento y la trazabilidad dependen de un tercero; para producción conviene validar contra el release oficial.
- Modelo puramente de visión: no procesa texto, no genera lenguaje y no admite instrucciones en lenguaje natural.
- Entrenado exclusivamente sobre SUN RGB-D, un dataset de escenas interiores; el rendimiento fuera de ese dominio (exteriores, imágenes aéreas, otros sensores de profundidad) no está garantizado ni documentado.
- Riesgo de degradación si la profundidad de entrada no sigue el formato esperado (8 bits según la demo); es necesario respetar el preprocesado del código oficial.
- Riesgo de alucinación en sentido figurado: puede asignar categorías erróneas en regiones ambiguas u ocluidas, con la consiguiente propagación de errores en pipelines posteriores.
- Sesgos potenciales derivados de la composición de SUN RGB-D (entornos y objetos sobrerrepresentados), no cuantificados en la información disponible.
- Licencia MIT permisiva para uso comercial, heredada del repositorio oficial; aun así, debe citarse el trabajo original (Yin et al., ICLR 2024) y respetarse cualquier condición adicional del repositorio oficial.
- El encoder preentrenado `pretrained/DFormer_Tiny.pth.tar` requiere cargarse con `weights_only=False`, lo que implica un riesgo de seguridad si el fichero no procede de una fuente fiable.
- No se documentan cuantizaciones oficiales ni métricas de latencia/throughput, por lo que las estimaciones de despliegue deben validarse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/dformer-tiny-sunrgbd
- Paper (arXiv): https://arxiv.org/abs/2309.09668
- Código oficial: https://github.com/VCIP-RGBD/DFormer
- Dataset espejo en Hugging Face: https://huggingface.co/datasets/dronefreak/SUN-RGBD
- Demo (vídeo en el repositorio): https://huggingface.co/dronefreak/dformer-tiny-sunrgbd/resolve/main/assets/demo_banner.mp4
- Póster de la demo: https://huggingface.co/dronefreak/dformer-tiny-sunrgbd/resolve/main/assets/demo_banner_poster.jpg
