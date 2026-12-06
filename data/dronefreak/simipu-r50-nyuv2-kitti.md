# dronefreak/simipu-r50-nyuv2-kitti

## Resumen

SimIPU R50 NYUv2 KITTI es un modelo de estimación de profundidad monocular basado en una red ResNet-50 preentrenada con el método SimIPU sobre el conjunto de datos KITTI y afinada posteriormente sobre NYUv2. Lo desarrolla el equipo de Zhenyu Li et al. en el marco del Monocular-Depth-Estimation-Toolbox, y esta ficha concreta es un espejo no oficial publicado por el usuario dronefreak en Hugging Face que redistribuye los pesos originales sin modificaciones, añadiendo una copia en formato safetensors y un config.json.

El modelo resuelve la tarea de predecir un mapa de profundidad denso a partir de una única imagen RGB. Su interés técnico radica en que el encoder ResNet-50 no parte de un preentrenamiento supervisado con ImageNet, sino de un preentrenamiento autosupervisado con SimIPU que combina imágenes 2D y nubes de puntos 3D para aprender representaciones con conciencia espacial. Esto lo convierte en una pieza útil para estudiar y comparar estrategias de inicialización de encoders en pipelines de estimación de profundidad.

Con 77,8 millones de parámetros y un tamaño de repositorio de 1,2 GB, es un modelo compacto y ligero, pensado para investigación y evaluación más que para despliegues de producción a gran escala. La relevancia actual del espejo es facilitar el acceso a los pesos en formatos modernos (safetensors) y con metadatos estructurados, manteniendo la licencia Apache-2.0 del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con cabeza de profundidad (Monocular-Depth-Estimation-Toolbox), preentrenamiento SimIPU sobre KITTI |
| Parametros totales | 77.823.809 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional de tipo ResNet-50 como encoder, seguida de una cabeza de estimación de profundidad propia del Monocular-Depth-Estimation-Toolbox. El encoder se inicializa con pesos preentrenados de forma autosupervisada mediante SimIPU, un método que aprende representaciones visuales con conciencia espacial combinando imágenes 2D con nubes de puntos 3D, sin necesidad de anotaciones de profundidad. Posteriormente, el modelo completo se afina de forma supervisada sobre NYUv2 durante 24 épocas.

El espejo recoge el checkpoint original `simipu_kitti_50e_nyu.pth` y una copia bit-exacta de los tensores del `state_dict` en `model.safetensors`, sin estado del optimizador. No hay información disponible sobre el número exacto de tokens de imagen, la composición detallada del dataset de preentrenamiento ni sobre el uso de RLHF o DPO, ya que no se trata de un modelo generativo de lenguaje. La innovación técnica destacable es el propio esquema de preentrenamiento SimIPU frente a la inicialización supervisada clásica con ImageNet.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB.
- Predicción de mapas de profundidad con recorte tipo Eigen, orientada a evaluación sobre NYUv2.
- Comparación de estrategias de inicialización de encoder (sin preentrenamiento, ImageNet supervisado, SimIPU sobre KITTI, SimIPU sobre Waymo).
- Inferencia sobre escenas interiores (NYUv2) y, por el preentrenamiento, con representaciones espaciales transferibles a escenas de conducción (KITTI).
- Integración con el código oficial del Monocular-Depth-Estimation-Toolbox para entrenamiento y evaluación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en preentrenamiento autosupervisado: sirve como punto de comparación directo frente a un ResNet-50 inicializado con ImageNet para medir el impacto de SimIPU en la calidad de la profundidad estimada.
- Reconstrucción 3D de interiores: a partir de una imagen de una habitación se obtiene un mapa de profundidad que puede alimentar pipelines de reconstrucción de escena o realidad aumentada.
- Navegación de robots en interiores: el modelo proporciona profundidad densa por fotograma para planificación de trayectorias en entornos tipo NYUv2.
- Evaluación reproducible de baselines: al estar los pesos en safetensors y con config.json, se puede integrar en scripts de evaluación automática del toolbox sin depender del formato .pth original.
- Docencia y formación: modelo ligero (77,8 M de parámetros) adecuado para explicar arquitecturas encoder-decoder de profundidad y estrategias de preentrenamiento.
- Prototipado de percepción en conducción: aunque afinado en NYUv2, el preentrenamiento sobre KITTI permite explorar la transferencia a escenas de carretera en fases tempranas de un proyecto.
- Análisis de calidad de datos de profundidad: útil para comparar predicciones frente a ground-truth en conjuntos propios y detectar sesgos del encoder.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Abs Rel (NYUv2, con flip) | 0.178 |

No se han publicado en la información disponible otros resultados de benchmarks (RMSE, delta1, etc.) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precisión completa (FP32), dado el tamaño de 77,8 M de parámetros; menos de 1 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante).
- Opciones de despliegue: PyTorch nativo con el código del Monocular-Depth-Estimation-Toolbox; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Abs Rel (NYUv2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimIPU R50 NYUv2 KITTI (este) | 77,8 M | no aplica | 0.178 (+flip) | Apache-2.0 | Hugging Face (espejo) |
| ResNet-50 con inicialización ImageNet (misma cabeza) | ~77,8 M | no aplica | no disponible en esta ficha | Apache-2.0 | Monocular-Depth-Estimation-Toolbox |
| SimIPU R50 preentrenado en Waymo (misma cabeza) | ~77,8 M | no aplica | no disponible en esta ficha | Apache-2.0 | Monocular-Depth-Estimation-Toolbox |

No se dispone de datos numéricos de los modelos alternativos en la información proporcionada; la comparativa se limita a la categoría y procedencia.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero la publicación no está respaldada por los autores originales.
- Modelo especializado en profundidad monocular; no genera texto ni mantiene conversaciones.
- Entrenado y evaluado sobre NYUv2 (interiores) con preentrenamiento en KITTI; el rendimiento fuera de esos dominios no está caracterizado.
- Riesgo de sesgos y errores en escenas con iluminación adversa, superficies reflectantes o texturas repetitivas, habitual en estimación de profundidad monocular.
- No hay información disponible sobre cuantizaciones ni sobre latencia en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene citar el trabajo original (SimIPU, AAAI 2022) y el toolbox.
- No se documentan limitaciones idiomáticas porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/simipu-r50-nyuv2-kitti
- Paper SimIPU (arXiv): https://arxiv.org/abs/2112.04680
- Repositorio oficial del toolbox: https://github.com/zhyever/Monocular-Depth-Estimation-Toolbox
- Dataset NYUv2 (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
