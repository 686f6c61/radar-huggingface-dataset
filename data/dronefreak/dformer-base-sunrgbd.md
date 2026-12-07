# dronefreak/dformer-base-sunrgbd

## Resumen

DFormer-B es un modelo de segmentación semántica RGB-D desarrollado por el grupo VCIP de la Universidad de Nankai (Bowen Yin, Xuying Zhang, Zhong-Yu Li, Li Liu, Ming-Ming Cheng y Qibin Hou) y publicado en ICLR 2024. Su objetivo es explotar conjuntamente la imagen RGB y el mapa de profundidad para asignar una clase semántica a cada píxel en escenas de interior, una tarea central en robótica móvil, realidad aumentada y comprensión de escenas. La innovación principal del trabajo es que, en lugar de usar un encoder RGB preentrenado y fusionar la profundidad de forma tardía, propone un encoder que aprende representaciones geométricas directamente a partir de la profundidad durante el preentrenamiento.

Este repositorio concreto (`dronefreak/dformer-base-sunrgbd`) es un espejo no oficial de los pesos originales, con los tensores sin modificar, más un fichero `config.json` y una copia en `safetensors`. El checkpoint corresponde a la variante base (29,5 millones de parámetros) afinada sobre SUN RGB-D, el benchmark de referencia de segmentación de interiores, y reporta un mIoU de 51,2 a escala única.

Es relevante para quien necesite un modelo compacto (por debajo de 30 M de parámetros) de segmentación RGB-D listo para integrar en pipelines de percepción con requisitos moderados de cómputo, y como referencia reproducible del estado del arte en representación geométrica para segmentación de interiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFormer-B (encoder RGB-D tipo transformer con decoder ligero) |
| Parametros totales | 29.529.925 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en fp32; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors`, `SUNRGBD_DFormer_Base.pth` (checkpoint original), `pretrained/DFormer_Base.pth.tar` (encoder preentrenado en ImageNet-1K con profundidad) |

## Arquitectura y entrenamiento

DFormer es un transformer de visión adaptado a entrada multimodal RGB-D. El encoder se preentrena en ImageNet-1K enriquecido con mapas de profundidad, de modo que aprende características geométricas desde el inicio en lugar de depender de un backbone RGB y una fusión posterior. Sobre ese encoder se acopla un decoder ligero que produce el mapa de segmentación denso. La variante B es la de menor tamaño de la familia y concentra 29,5 M de parámetros en total.

El checkpoint de este repositorio está afinado sobre SUN RGB-D, un dataset de escenas de interior con anotaciones densas de 37 clases semánticas (suelo, pared, techo, muebles, etc.). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino específicas más allá del entrenamiento supervisado estándar sobre las anotaciones del benchmark. El preentrenamiento del encoder con profundidad es la contribución técnica destacable del trabajo.

## Capacidades

- Segmentación semántica densa de escenas de interior a partir de pares RGB + profundidad.
- Fusión temprana de información geométrica y cromática mediante un encoder específicamente preentrenado con profundidad.
- Predicción por píxel sobre 37 clases de interior (suelo, pared, techo, mesa, silla, cama, sofá, ventana, puerta, etc.).
- Inferencia a escala única con un único checkpoint de 29,5 M de parámetros.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- No tiene capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Robótica móvil de interior: el modelo recibe el par RGB + profundidad de una cámara RGB-D (RealSense, Kinect) y devuelve un mapa semántico del entorno que alimenta la planificación de navegación y la evitación de obstáculos, aprovechando que distingue suelo transitable de paredes y muebles.
- Realidad aumentada y mixta: permite anclar objetos virtuales sobre superficies reales (mesas, suelos) segmentando la escena en tiempo real con un modelo de menos de 30 M de parámetros, apto para dispositivos con GPU integrada.
- Reconstrucción 3D semántica: combinando la predicción por fotograma con la pose de cámara se obtiene una nube de puntos etiquetada, útil para gemelos digitales de interiores y modelado BIM.
- Asistencia a personas con discapacidad visual: la segmentación densa de obstáculos y elementos del hogar puede convertirse en avisos de audio, gracias a la baja latencia esperable de un modelo de este tamaño.
- Automatización de inventario y logística de interiores: detección y delimitación de estanterías, cajas y mobiliario en almacenes mediante cámaras RGB-D montadas en robots o carretillas.
- Análisis de imágenes de interior para diseño y arquitectura: extracción de superficies y elementos (paredes, ventanas, suelos) para generar planos o estimar áreas automáticamente.
- Dataset curation y pseudoetiquetado: usar el modelo para preanotar grandes volúmenes de imágenes RGB-D de interior y reducir el coste de etiquetado manual, revisando después las predicciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| SUN RGB-D | mIoU (escala única) | 51,2 |

El dato procede de la model card, que lo atribuye a los autores originales. No se han publicado en la información disponible resultados adicionales (NYUv2, Cityscapes, etc.) ni comparativas numéricas con otros modelos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (29,5 M de parámetros, ~120 MB de pesos); el consumo real depende de la resolución de entrada y del tamaño de los mapas de activación.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (GTX 1060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con el código oficial de VCIP-RGBD/DFormer; exportación a ONNX o TensorRT posible pero no documentada por el autor; no hay soporte nativo en vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mIoU SUN RGB-D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFormer-B (este) | 29,5 M | RGB + profundidad | 51,2 | MIT | Hugging Face (espejo) + repo oficial |
| DFormer-S / DFormer-L | no disponible en la ficha | RGB + profundidad | no disponible | MIT | repo oficial VCIP-RGBD |
| Alternativas RGB-D clásicas (p. ej. CMX, TokenFusion) | no disponible | RGB + profundidad | no disponible | variable | repos propios |

No se dispone en la información proporcionada de cifras comparativas con otros modelos de segmentación RGB-D. Se recomienda consultar las tablas del paper original (arXiv:2309.09668) para una comparación rigurosa.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero el mantenimiento y el soporte dependen del autor del espejo, no del equipo de Nankai.
- Requiere entrada de profundidad real o estimada; sin mapa de profundidad el modelo no funciona como segmentador RGB puro.
- Entrenado exclusivamente en SUN RGB-D (escenas de interior); el rendimiento en exteriores, entornos industriales atípicos o dominios muy distintos puede degradarse notablemente.
- 37 clases cerradas: no reconoce categorías fuera de la taxonomía de SUN RGB-D.
- Riesgo de alucinación visual: puede asignar clases plausibles pero incorrectas en regiones ambiguas u ocluidas; conviene validar con métricas por clase en el dominio de despliegue.
- Sesgos potenciales derivados del dataset: sobrerrepresentación de ciertos tipos de habitación y estilos de mobiliario propios de los entornos capturados.
- Licencia MIT permite uso comercial, pero se recomienda citar el trabajo original y revisar la licencia de los datos de entrenamiento (SUN RGB-D tiene sus propias condiciones).
- No es un modelo generativo ni conversacional: no debe usarse para tareas de lenguaje, razonamiento o agentes.
- El fichero `pretrained/DFormer_Base.pth.tar` contiene argumentos de entrenamiento y debe cargarse con `weights_only=False`, lo que implica riesgos de seguridad si se carga código no confiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/dformer-base-sunrgbd
- Paper (arXiv): https://arxiv.org/abs/2309.09668
- Código oficial: https://github.com/VCIP-RGBD/DFormer
- Dataset espejo SUN RGB-D: https://huggingface.co/datasets/dronefreak/SUN-RGBD
- Dataset original SUN RGB-D: https://rgbd.cs.princeton.edu/
