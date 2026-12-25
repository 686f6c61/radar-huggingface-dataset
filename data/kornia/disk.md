# kornia/disk

## Resumen

DISK (Deep Image Feature Learning with Policy Gradient) es un modelo de visión por computador para la detección y descripción de características locales diseñado para tareas de emparejamiento de imágenes (image matching). Lo desarrolla el laboratorio CVLab de la EPFL y el autor de este repositorio en Hugging Face es kornia, que publica los pesos preentrenados para su integración mediante `kornia.feature.DISK`.

El modelo aborda el problema clásico de la estimación de homografías y correspondencias visuales: en lugar de usar detectores heurísticos (SIFT, ORB) con descriptores independientes, DISK aprende de forma conjunta la detección de keypoints y la generación de descriptores de 128 dimensiones mediante policy gradient, sin necesidad de etiquetas de keypoints supervisadas.

Es relevante porque es una alternativa moderna, entrenada end-to-end y con licencia MIT permisiva, integrada directamente en la librería Kornia. Publicado en NeurIPS 2020, permite ejecutar detección y descripción de características sobre GPU con un backbone U-Net y pesos de varios tipos de supervisión (profundidad o geometría epipolar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (CNN encoder-decoder) con policy gradient |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (visión por computador) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

DISK utiliza un backbone tipo U-Net que produce, de forma densa (por píxel), un heatmap de probabilidad de keypoints y descriptores locales de 128 dimensiones. A diferencia de los detectores supervisados clásicos, la detección se aprende mediante policy gradient, muestreando keypoints desde la distribución de probabilidad predicha y optimizando la calidad del emparejamiento resultante. Esta formulación evita la necesidad de anotaciones de keypoints y permite entrenar la detección y la descripción de forma diferenciable end-to-end.

El repositorio incluye dos variantes de pesos según el tipo de supervisión durante el entrenamiento: `depth-save.pth` (supervisión con mapas de profundidad) y `epipolar-save.pth` (supervisión con geometría epipolar). El autor indica que el modelo se presentó en NeurIPS 2020.

## Capacidades

- Detección densa de keypoints en imágenes mediante heatmaps de probabilidad.
- Generación de descriptores locales de 128 dimensiones por píxel candidato.
- Emparejamiento de imágenes (image matching) mediante correspondencias entre keypoints.
- Estimación de geometría (homografía, matriz fundamental, geometría epipolar) a partir de las correspondencias.
- Integración directa con Kornia mediante `kornia.feature.DISK`.
- Ejecución sobre GPU con PyTorch.
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Estimación de homografía y registro de imágenes: usar DISK para extraer keypoints y descriptores en dos imágenes y calcular la transformación entre ellas; adecuado por su detección densa y descriptores de 128 dimensiones pensados para correspondencias robustas.
- Reconstrucción 3D y Structure-from-Motion (SfM): extraer correspondencias fiables entre múltiples vistas como etapa previa a la triangulación y el bundle adjustment; el modelo aporta emparejamientos densos y diferenciables.
- SLAM visual y odometría: alimentar el pipeline de seguimiento de cámaras con keypoints y descriptores por frame para estimar el movimiento relativo entre imágenes consecutivas.
- Panorámica y stitching de imágenes: alinear fotografías solapadas mediante correspondencias de DISK antes de aplicar el blending; útil por su robustez ante cambios de punto de vista si la supervisión epipolar fue usada en el entrenamiento.
- Registro de imágenes médicas o satelitales: emparejar imágenes multimodales o con cambios temporales moderados usando descriptores locales aprendidos.
- Integración en pipelines de visión con Kornia: incorporar `kornia.feature.DISK` como capa diferenciable dentro de redes o modelos de visión entrenados con PyTorch, por ejemplo para aprendizaje de estimación de pose.
- Evaluación comparativa y benchmarking de feature matching: usar los pesos publicados como baseline reproducible frente a SIFT, ORB y SuperPoint en tareas de matching y localización visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un U-Net convolucional, la huella de memoria es moderada, aunque depende de la resolución de la imagen de entrada.
- GPU recomendadas: no se especifican en la información disponible; por la naturaleza del modelo, funcionaría en GPU consumer como RTX 3060/4090 con suficiente VRAM para la resolución deseada.
- Cabe en GPU consumer: sí, según la naturaleza del U-Net y la ausencia de pesos cuantizados publicados; no se indica cifra exacta.
- Opciones de despliegue: PyTorch con la librería Kornia (`kornia.feature.DISK`); no se indican exportaciones a ONNX, TensorRT, vLLM ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Descriptores | Licencia | Disponibilidad |
|---|---|---|---|---|
| kornia/disk (DISK) | U-Net + policy gradient | 128-dim por píxel | MIT | Pesos `.pth` en HF y repo cvlab-epfl/disk |
| SuperPoint | CNN self-supervised | 256-dim | no disponible en esta ficha | Repositorios públicos PyTorch |
| SIFT | Algoritmo clásico (no aprendido) | 128-dim | dominio público/patente histórica | OpenCV, scikit-image |
| ORB | Algoritmo clásico | Binario (256-bit) | licencia permisiva habitual | OpenCV |

No se dispone de datos de rendimiento cuantitativos comparados en la información disponible.

## Limitaciones y advertencias

- No se han publicado curvas de rendimiento ni benchmarks en la información proporcionada; conviene verificar resultados frente a SIFT/SuperPoint antes de adoptarlo en producción.
- El repo de Hugging Face figura con 0 descargas y 0 likes y un tamaño de 0.0 GB; los pesos podrían no estar subidos o no ser accesibles a través de ese repositorio, verificando el enlace antes de usarlo.
- Al ser un modelo de visión, no soporta texto, idiomas, tool calling ni razonamiento simbólico.
- Riesgo de alucinación no aplica como en LLMs, pero sí puede producir correspondencias incorrectas (falsos positivos) en escenas con textura repetitiva, oclusiones severas o cambios extremos de iluminación.
- La calidad del emparejamiento depende del tipo de supervisión de los pesos (`depth-save.pth` o `epipolar-save.pth`); es necesario elegir el checkpoint adecuado para la tarea.
- No se especifican parámetros totales ni huella de memoria, por lo que la planificación de recursos en producción requiere medirlos empíricamente.
- Licencia MIT: permisiva para uso comercial, sin restricción conocida, pero conviene revisar los términos originales del repo CVLab EPFL si se reutilizan de forma extendida.

## Enlaces

- Hugging Face: https://huggingface.co/kornia/disk
- Repository original: https://github.com/cvlab-epfl/disk
- Documentación Kornia DISK: https://kornia.readthedocs.io/en/latest/feature.html
- Paper (NeurIPS 2020): Tyszkiewicz, Fua y Trulls, "DISK: Learning local features with policy gradient", Advances in Neural Information Processing Systems, vol. 33, pp. 14254-14265.
