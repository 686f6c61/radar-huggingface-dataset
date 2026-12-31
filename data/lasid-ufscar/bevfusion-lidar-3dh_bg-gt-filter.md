# LaSID-UFSCar/BEVFusion-LiDAR-3Dh_BG-GT-Filter

## Resumen

BEVFusion-LiDAR-3Dh_BG-GT-Filter es una variante del detector 3D BEVFusion entrenada solo con entrada LiDAR (sin rama de cámara) y asociada al repositorio `bg_gt_filter`, que implementa un filtrado de ground truth basado en fondo (background) durante el entrenamiento. Lo publica el laboratorio LaSID de la Universidad Federal de São Carlos (UFSCar, Brasil) y está orientado a detección de objetos 3D en nubes de puntos, evaluado sobre el dataset nuScenes.

El modelo resuelve la detección 3D de vehículos, peatones y otros objetos en entornos de conducción autónoma a partir únicamente de LiDAR, lo que reduce el coste de sensorización y la complejidad de calibración frente a los detectores multimodales cámara-LiDAR. El checkpoint ocupa 0,1 GB en el repositorio de Hugging Face, lo que sugiere pesos compactos o parciales, aunque el autor no detalla el número exacto de parámetros.

Es relevante ahora porque propone una receta de entrenamiento (filtrado de ground truth por fondo) que el autor reporta con 0,666 mAP y 0,702 NDS en nuScenes, cifras competitivas para un detector solo-LiDAR. La ficha se basa únicamente en los metadatos y la model card disponibles; los datos no declarados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEVFusion con rama LiDAR unicamente (Bird's-Eye-View fusion, backbone de nube de puntos sobre voxelizacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor no publica versiones cuantizadas; FP32/FP16 segun el framework) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible en la model card (pesos alojados en repositorio de 0,1 GB; el formato concreto no se especifica) |

## Arquitectura y entrenamiento

BEVFusion es una arquitectura de detección 3D que transforma las características de LiDAR (y, en su versión multimodal, también de cámara) a un espacio unificado Bird's-Eye-View antes de aplicar un cabezal de detección. Esta variante `LiDAR-3Dh_BG-GT-Filter` restringe la entrada a LiDAR, con lo que se elimina la rama de imagen y la necesidad de calibración cámara-LiDAR. El sufijo `BG-GT-Filter` remite a la contribución del repositorio `UFSCar-LaSID/bg_gt_filter`: un filtrado de las etiquetas ground truth basado en el fondo de la escena, que según el autor mejora la calidad de la supervisión durante el entrenamiento.

Los detalles concretos de entrenamiento (número de tokens o iteraciones, composición del dataset, uso de RLHF/DPO, aumento de datos, resoluciones de voxel, número exacto de parámetros o innovaciones de decodificación) no están disponibles en la información proporcionada. El modelo se evalúa sobre el dataset nuScenes, el benchmark estándar de detección 3D para conducción autónoma.

## Capacidades

- Detección de objetos 3D en nubes de puntos LiDAR (tarea `3D-Object-detection`).
- Predicción de cajas 3D con clase y orientación sobre escenas de conducción del dataset nuScenes.
- Operación solo-LiDAR: no requiere imágenes de cámara ni calibración multimodal.
- Integración con el pipeline de entrenamiento/evaluación del repositorio `bg_gt_filter` (filtrado de ground truth por fondo).
- No dispone de capacidad de generación de texto, razonamiento lingüístico, tool calling, agentes ni soporte multilingüe, al no ser un modelo de lenguaje.
- No se declaran capacidades de visión 2D, audio ni modo "thinking".

## Casos de uso

- Detección de obstáculos en vehículos autónomos con sensorización solo-LiDAR: el modelo procesa la nube de puntos y devuelve cajas 3D, evitando la calibración cámara-LiDAR y reduciendo el coste del stack de sensores.
- Percepción en robots móviles y AGV industriales: al operar únicamente con LiDAR, es adecuado para entornos con iluminación variable o sin cámara, donde la detección 3D basada en imagen falla.
- Investigación en recetas de entrenamiento: el checkpoint sirve como referencia para reproducir y comparar el efecto del filtrado de ground truth por fondo (`bg_gt_filter`) frente a un BEVFusion-LiDAR estándar.
- Generación de etiquetas automáticas a gran escala: las predicciones 3D pueden usarse para preetiquetar nubes de puntos en nuevos dominios antes de la revisión humana.
- Análisis de tráfico y conteo de objetos: procesando grabaciones LiDAR estáticas o móviles para inventariar vehículos y peatones en el espacio 3D.
- Módulo de seguridad en flotas de reparto: detección de peatones y ciclistas en la trayectoria del vehículo a partir de LiDAR, como capa redundante de percepción.
- Baseline para benchmarking académico en nuScenes: comparar variantes de detección 3D solo-LiDAR con métricas mAP y NDS reproducibles.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por un tercero; `verified: false`):

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| nuScenes | 3D-Object-detection | mAP | 0,666 |
| nuScenes | 3D-Object-detection | NDS | 0,702 |

No se han publicado en la información disponible resultados adicionales (por clase, mATE/mASE/mAOE, ni comparativas numéricas con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,1 GB, lo que sugiere que cabe con holgura en GPUs de consumo una vez cargado el modelo, aunque depende de la resolución de voxelización y del tamaño de batch.
- GPU recomendadas: no especificadas por el autor. Por la naturaleza de BEVFusion (backbone 3D con operaciones dispersas), se recomienda una GPU con soporte para kernels dispersos (CUDA) y al menos 8-16 GB de VRAM; modelos como A100, H100 o RTX 4090 son adecuados, pero no hay dato confirmado.
- Cabe en GPU de consumo: no hay confirmación oficial; por tamaño de pesos (0,1 GB) es plausible en RTX 3060/4090, sujeto a la memoria intermedia de las operaciones 3D.
- Opciones de despliegue: no se publican scripts de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector 3D); el despliegue se realiza mediante el repositorio `UFSCar-LaSID/bg_gt_filter` (framework de detección 3D, probablemente mmdetection3d con CUDA).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de cifras de alternativas comparables (por ejemplo, BEVFusion multimodal, CenterPoint, PointPillars o TransFusion en nuScenes). Se indica "no disponible" para una comparativa numérica fiable; el único punto de referencia es el propio resultado de 0,666 mAP / 0,702 NDS reportado por el autor.

| Modelo | Entrada | Parametros | Contexto | mAP (nuScenes) | NDS (nuScenes) | Licencia |
|---|---|---|---|---|---|---|
| BEVFusion-LiDAR-3Dh_BG-GT-Filter | Solo LiDAR | no disponible | no aplica | 0,666 | 0,702 | MIT |
| BEVFusion multimodal | LiDAR + camara | no disponible | no aplica | no disponible | no disponible | no disponible |
| CenterPoint | Solo LiDAR | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre nuScenes, hereda los sesgos de ese dataset (entornos urbanos de Singapur y Boston, clases y condiciones de iluminación limitadas).
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de falsos positivos/negativos en detección 3D, especialmente en objetos pequeños o parcialmente ocluidos.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje). La generalización a dominios fuera de nuScenes (otros países, densidades de LiDAR, sensores) no está validada.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia de nuScenes y de los datos de entrenamiento para el uso de los pesos.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados (`verified: false`); el checkpoint no incluye pipeline de despliegue ni versiones cuantizadas; el formato exacto de pesos y los requisitos de inferencia no están documentados en la model card, lo que exige seguir el repositorio de GitHub para reproducir.
- La model card indica explícitamente "Follow the instructions on the repository to use this model", por lo que sin el repositorio no es posible una puesta en marcha directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaSID-UFSCar/BEVFusion-LiDAR-3Dh_BG-GT-Filter
- Repositorio GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
- Paper (referencia en la model card): https://huggingface.co/papers/2612.45651
- arXiv asociado: arxiv:2612.45651
