# dronefreak/esanet-r34-nbt1d-sunrgbd-scenenet

## Resumen

ESANet (ResNet34-NBt1D) es una red neuronal convolucional para segmentación semántica de interiores a partir de pares RGB-D (imagen en color más mapa de profundidad). El modelo fue desarrollado por el grupo de Neuroinformática y Robótica Cognitiva de la TU Ilmenau (Daniel Seichter et al.) y presentado en el paper "Efficient RGB-D Semantic Segmentation for Indoor Scene Analysis" (ICRA 2021). Resuelve el problema de etiquetar píxel a píxel una escena interior en 37 clases semánticas, aprovechando la profundidad como modalidad complementaria a la imagen RGB.

Este repositorio concreto es un espejo no oficial publicado por el usuario `dronefreak` que redistribuye los pesos originales (alojados previamente en Google Drive) en formato `safetensors` junto con un `config.json`. Los pesos son idénticos a los oficiales y están pensados para cargarse con el código del repositorio TUI-NICR/ESANet. El checkpoint corresponde a la variante con preentrenamiento en SceneNet RGB-D y ajuste fino sobre SUN RGB-D.

Con 47 millones de parámetros y un peso de repositorio de 0,4 GB, es un modelo compacto y eficiente, orientado a robótica móvil y análisis de escenas en tiempo real más que a generación de lenguaje. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESANet: dos codificadores ResNet34-NBt1D (RGB y profundidad) con fusión por atención y decodificador tipo U-Net |
| Parametros totales | 47.000.056 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; admite FP32/FP16 estándar de PyTorch) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch `.pth` (`r34_NBt1D_scenenet.pth`), encoder ImageNet en `pretrained/imagenet_r34_NBt1D.pth` |

## Arquitectura y entrenamiento

ESANet es una arquitectura encoder-decoder completamente convolucional. Emplea dos codificadores independientes basados en ResNet34 con normalización por lotes y activación NBt1D (normalización por lotes seguida de activación tipo ReLU con pendiente), uno para la rama RGB y otro para la rama de profundidad. Las características de ambas ramas se combinan mediante un módulo de fusión basado en atención (SE-like) en varias resoluciones del decodificador, que reconstruye la máscara de segmentación a resolución completa. El diseño prioriza la eficiencia computacional para su uso en plataformas robóticas con recursos limitados.

El entrenamiento sigue una cadena de preentrenamiento en tres etapas: inicialización en ImageNet, preentrenamiento en SceneNet RGB-D (dataset sintético de interiores a gran escala) y ajuste fino supervisado sobre SUN RGB-D con 37 clases semánticas. La model card no detalla el número exacto de tokens, épocas ni la composición completa del dataset más allá de la referencia a SUN RGB-D; tampoco menciona RLHF/DPO, lo cual es esperable al no ser un modelo generativo de lenguaje.

## Capacidades

- Segmentación semántica densa de escenas de interior a partir de RGB y profundidad.
- Clasificación píxel a píxel en 37 clases (suelo, pared, silla, mesa, cama, etc.).
- Fusión multimodal RGB-D mediante atención, aprovechando la geometría de la escena.
- Inferencia eficiente apta para sistemas embebidos y robótica móvil.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la entrada RGB-D.

## Casos de uso

- Navegación de robots móviles en interiores: el modelo etiqueta suelo, obstáculos y mobiliario en tiempo real, proporcionando mapas semánticos que el planificador de trayectorias puede usar para evitar colisiones y distinguir zonas transitables.
- Asistencia a personas con discapacidad visual: un sistema portátil con cámara RGB-D puede emplear las predicciones para describir la escena (por ejemplo, "silla a la derecha, puerta al frente") con latencia baja gracias a los 47M de parámetros.
- Reconstrucción y modelado 3D de interiores: las máscaras semánticas por fotograma sirven para etiquetar nubes de puntos y separar superficies (paredes, suelo, techo) en pipelines de fotogrametría o escaneo doméstico.
- Domótica y hogar inteligente: un robot de servicio o una cámara fija puede usar la segmentación para identificar objetos y superficies y desencadenar acciones (por ejemplo, detectar que hay ropa en el suelo para activar un aspirador).
- Análisis de escenas para RA/VR: la segmentación densa permite oclusiones correctas y anclaje de objetos virtuales sobre superficies reales identificadas en la escena.
- Automatización en logística interior: en almacenes o entornos industriales ligeros, el modelo puede segmentar estanterías, cajas y zonas de paso para tareas de inventario visual o guiado de AGV.
- Investigación en percepción RGB-D: sirve como baseline reproducible para comparar nuevas arquitecturas de fusión multimodal sobre SUN RGB-D, ya que los pesos y el código de evaluación están disponibles públicamente.

## Benchmarks y rendimiento

La model card reporta un único resultado de los autores para este checkpoint:

| Metrica | Valor |
|---|---|
| mIoU (SUN RGB-D test) | 48,04 |

No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, GSM8K, MMLU, etc.), que además no aplican a un modelo de segmentación. Tampoco se detallan latencias o throughput numéricos en esta ficha; el README oficial de ESANet remite a tablas completas de velocidades de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, alrededor de 0,2 GB solo para pesos; con activaciones y entrada de resolución típica (por ejemplo, 480x640), el consumo total se mantiene por debajo de 1-2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También puede ejecutarse en CPU para prototipos, con mayor latencia.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 2060, RTX 3050 en adelante.
- Opciones de despliegue: PyTorch nativo con el código oficial de TUI-NICR/ESANet; exportación a ONNX o TensorRT posible pero no documentada oficialmente en esta ficha; no hay soporte nativo en vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el paper original enfatiza su eficiencia para robótica, pero no se incluyen cifras concretas aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU SUN RGB-D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESANet R34-NBt1D (este) | 47M | RGB-D | 48,04 | Apache-2.0 | Hugging Face (espejo) y GitHub oficial |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de otros modelos de segmentación RGB-D (por ejemplo, variantes de ESANet con otros backbones, o arquitecturas tipo SA-Gate, CMX o TokenFusion) para construir una comparativa rigurosa sin inventar cifras. Se recomienda consultar las tablas del paper original y del README oficial para comparaciones publicadas por los autores.

## Limitaciones y advertencias

- Es un espejo no oficial: aunque los pesos son idénticos a los originales, no está respaldado por los autores y podría desaparecer o cambiar sin aviso.
- Entrenado específicamente en escenas de interior (SUN RGB-D); el rendimiento en exteriores o dominios muy distintos puede degradarse notablemente.
- Requiere entrada de profundidad alineada con la imagen RGB; sin depth el modelo no puede usarse tal cual.
- 37 clases fijas: no detecta categorías fuera de ese conjunto y puede confundir clases visualmente similares.
- Riesgo de errores en superficies reflectantes, cristales, iluminación extrema o profundidad ruidosa, habituales en sensores RGB-D de consumo.
- Posibles sesgos derivados de la distribución del dataset SUN RGB-D (entornos domésticos y de oficina, principalmente de ciertas regiones).
- Licencia Apache-2.0 permite uso comercial, pero conviene citar a los autores originales según piden en el README.
- No es un modelo generativo: no debe emplearse para tareas de texto, razonamiento o diálogo.
- El `config.json` es un añadido del espejo y no forma parte del release oficial; verificar su contenido antes de confiar en él en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/esanet-r34-nbt1d-sunrgbd-scenenet
- Paper (arXiv): https://arxiv.org/abs/2011.06961
- Código oficial (GitHub): https://github.com/TUI-NICR/ESANet
- Resultados y pesos oficiales: https://github.com/TUI-NICR/ESANet#results--weights
- Dataset SUN RGB-D (espejo en el Hub): https://huggingface.co/datasets/dronefreak/SUN-RGBD
