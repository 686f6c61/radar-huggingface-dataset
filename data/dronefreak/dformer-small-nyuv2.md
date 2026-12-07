# dronefreak/dformer-small-nyuv2

## Resumen

DFormer-S es un modelo de segmentación semántica RGB-D desarrollado por el grupo VCIP (Nankai University) y publicado en ICLR 2024. El checkpoint aquí documentado, `dronefreak/dformer-small-nyuv2`, es un espejo no oficial que redistribuye los pesos oficiales sin modificarlos, empaquetados además en `model.safetensors` junto a un `config.json` descriptivo. El modelo resuelve la tarea de segmentación semántica de interiores combinando información de color (RGB) y profundidad (depth), prediciendo una máscara de clase por píxel sobre las 40 categorías de NYUv2.

La arquitectura DFormer propone un diseño específico para RGB-D que extrae y fusiona características de ambas modalidades, en lugar de tratar la profundidad como un canal adicional o mediante estrategias de fusión tardía. La variante Small cuenta con 18,8 millones de parámetros y un backbone encoder preentrenado en ImageNet-1K con profundidad, más una cabeza decodificadora ligera.

Es relevante para desarrolladores que trabajan en percepción de interiores, robótica móvil, realidad aumentada o análisis de escenas, porque ofrece un punto de partida compacto y con licencia permisiva (MIT) para segmentación densa con entrada RGB-D, con un mIoU reportado de 53,6 en NYUv2 a escala única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFormer (transformer específico para RGB-D, encoder + decoder ligero) |
| Parametros totales | 18.753.768 (18,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors/pth; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (copiar bit-exacta de los tensores del modelo), .pth original, .pth.tar para el encoder preentrenado |

## Arquitectura y entrenamiento

DFormer es un transformer diseñado específicamente para segmentación semántica RGB-D. En lugar de inyectar la profundidad como un cuarto canal o fusionar modalidades de forma tardía, la arquitectura aprende representaciones conjuntas de RGB y profundidad mediante bloques de atención adaptados a ambas entradas. El modelo se compone de un encoder preentrenado en ImageNet-1K con información de profundidad y una cabeza decodificadora ligera que produce la segmentación densa.

El checkpoint aquí publicado corresponde al entrenamiento sobre NYUv2, un dataset de escenas de interior con anotaciones semánticas densas (40 clases). El repositorio incluye el encoder DFormer-S preentrenado (`pretrained/DFormer_Small.pth.tar`) y el checkpoint final (`NYUv2_DFormer_Small.pth`), además de una copia en safetensors de los tensores del modelo, sin estado de optimizador. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de NYUv2, ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de visión de este tipo).

## Capacidades

- Segmentación semántica densa de escenas de interior a partir de pares RGB-D (40 clases de NYUv2).
- Fusión multimodal RGB + profundidad en una única arquitectura transformer.
- Predicción por píxel con salida de mapa de clases (pipeline `image-segmentation`).
- Encoder reutilizable preentrenado en ImageNet-1K con profundidad, útil como inicialización para otras tareas RGB-D.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- Sin capacidades multilingües ni de audio.
- No dispone de modo "thinking" ni etiquetas think (no aplica).

## Casos de uso

- Robótica móvil de interior: el modelo puede usarse para que un robot identifique suelo, paredes, muebles y obstáculos a partir de su cámara RGB-D, alimentando planificación de navegación y evitación de colisiones con mapas semánticos por píxel.
- Realidad aumentada y mixta: segmentar la escena en tiempo real permite anclar objetos virtuales sobre superficies reales (mesas, paredes, suelo) y aplicar oclusiones correctas aprovechando la profundidad.
- Análisis de escenas para domótica: clasificar estancias y objetos (sofá, cama, electrodomésticos) a partir de capturas RGB-D para automatizar rutinas o generar inventarios del hogar.
- Reconstrucción 3D semántica: combinar las predicciones por píxel con la nube de puntos de profundidad para etiquetar mallas o mapas 3D de interiores, útil en escaneo de edificios y gemelos digitales.
- Preprocesado para pipelines de visión: usar el encoder preentrenado como extractor de características RGB-D para tareas posteriores (detección, clasificación de escenas) mediante fine-tuning.
- Investigación y benchmarking: servir como baseline reproducible de segmentación RGB-D sobre NYUv2, con pesos oficiales y licencia MIT, para comparar nuevas arquitecturas.
- Asistencia a personas con discapacidad visual: generar descripciones semánticas de obstáculos y superficies en interiores a partir de la segmentación densa.

## Benchmarks y rendimiento

Los únicos datos reportados por los autores en la información disponible son:

| Metrica | Valor |
|---|---|
| mIoU (NYUv2, escala unica) | 53,6 |

No se han publicado en la información disponible resultados adicionales (por ejemplo, Pixel Accuracy, mAcc, FPS o comparativas numéricas con otros modelos). Para tablas completas y detalles de evaluación, consultar el repositorio oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 18,8 M de parámetros, los pesos en FP32 ocupan aproximadamente 75 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, incluyendo GTX 1650, RTX 3050, RTX 4060, etc.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes o alta resolución, una RTX 4090, A100 o H100 aceleran el throughput, aunque no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM; también es viable en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: el modelo se carga con el código oficial de DFormer (PyTorch) o mediante `safetensors.torch.load_file`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo). Para producción se recomienda exportar a ONNX o TensorRT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables (por ejemplo, variantes de segmentación RGB-D como CMX, CMNeXt o TokenFusion) que permitan una comparativa rigurosa. Se indica "no disponible".

| Modelo | Parametros | Contexto | mIoU NYUv2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFormer-S (este) | 18,8 M | no aplica | 53,6 | MIT | Hugging Face (espejo) |
| Alternativas RGB-D | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los oficiales, pero el mantenimiento y soporte dependen del autor del espejo, no de los autores originales.
- Modelo puramente visual: no procesa texto, no tiene capacidades de lenguaje y no debe evaluarse con métricas de LLM.
- Entrenado exclusivamente en NYUv2 (interiores): el rendimiento puede degradarse en escenas exteriores, iluminación atípica o sensores de profundidad distintos a los del dataset.
- Riesgo de sesgo hacia las 40 clases de NYUv2: objetos o categorías no presentes en el dataset no se segmentarán correctamente.
- Sensible a la calidad de la profundidad: entradas de profundidad ruidosas o de 8 bits (como en la demo) pueden reducir la precisión frente al ground truth.
- Licencia MIT: permisiva para uso comercial, pero conviene citar el trabajo original (Yin et al., ICLR 2024) y respetar las condiciones del repositorio oficial.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en producción; será necesario validar el rendimiento en el hardware y sensor concretos.
- Fecha de creación del repositorio (2026-11-22) posterior a la publicación del paper; verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/dformer-small-nyuv2
- Paper (arXiv): https://arxiv.org/abs/2309.09668
- Código oficial: https://github.com/VCIP-RGBD/DFormer
- Dataset NYUv2 (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
