# LaSID-UFSCar/CenterPoint-Voxel

## Resumen

CenterPoint-Voxel es un modelo de detección de objetos 3D sobre nubes de puntos LiDAR publicado por el grupo LaSID de la Universidad Federal de São Carlos (UFSCar) en Hugging Face. Pertenece a la familia CenterPoint, un enfoque de detección 3D *anchor-free* basado en la representación de la nube de puntos como vóxeles y en la predicción de mapas de calor (heatmaps) de centros de objeto, seguida de una etapa de refinamiento de cajas. El autor lo distribuye como pesos de un detector entrenado y evaluado sobre el conjunto de datos nuScenes.

El modelo aborda el problema de la detección 3D de objetos (vehículos, peatones, ciclistas y otros) en entornos de conducción autónoma a partir de datos LiDAR. Su relevancia radica en que la variante *voxel* de CenterPoint es una de las líneas base más utilizadas en la literatura de detección 3D por su buen equilibrio entre precisión y velocidad, y en que este repositorio se publica con licencia MIT, lo que facilita su reutilización en investigación y en prototipos comerciales.

La información pública disponible es escasa: el repositorio ocupa 0.0 GB (no contiene pesos visibles en el momento de la consulta), no declara pipeline ni idiomas, y la model card remite a un repositorio de GitHub y a un artículo de arXiv para el uso del modelo. El autor declara un rendimiento de 0.612 de mAP y 0.669 de NDS en nuScenes, métricas no verificadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector 3D *anchor-free* basado en vóxeles (CenterPoint-Voxel); backbone de nube de puntos y cabeza de detección con heatmaps de centro |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de nube de puntos LiDAR) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio indica 0.0 GB; remite al repositorio de GitHub para el uso) |

## Arquitectura y entrenamiento

CenterPoint-Voxel es un detector de objetos 3D que transforma la nube de puntos LiDAR en una rejilla regular de vóxeles y aplica un backbone convolucional 3D/2D para extraer características. Sobre esas características, la cabeza de detección predice mapas de calor de centros de objeto en el plano BEV (*bird's-eye view*), junto con regresiones de dimensiones, orientación y velocidad; posteriormente una etapa de refinamiento ajusta las cajas candidatas. El enfoque es *anchor-free* y de una sola etapa, lo que reduce la complejidad frente a detectores basados en anclas.

No se dispone de datos sobre el número de parámetros, la composición del conjunto de entrenamiento, el número de iteraciones ni sobre si se aplicó algún tipo de ajuste fino adicional (RLHF/DPO no aplica a un detector). Tampoco se detalla en la información proporcionada ninguna innovación técnica adicional más allá de la propia arquitectura CenterPoint-Voxel. La model card remite al repositorio de GitHub `UFSCar-LaSID/bg_gt_filter` y al artículo arXiv 2612.45651 para los detalles de entrenamiento y uso.

## Capacidades

- Detección de objetos 3D en nubes de puntos LiDAR (categorías de nuScenes, como vehículos, peatones, ciclistas y otros).
- Predicción de cajas 3D con posición, dimensiones, orientación y velocidad.
- Procesamiento de escenas LiDAR de vehículos autónomos en representación de vóxeles.
- Evaluación sobre el *benchmark* nuScenes con métricas mAP y NDS.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión 2D, tool calling ni agentes.
- No dispone de capacidades multilingües (modelo no lingüístico).
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Percepción en conducción autónoma: el detector puede integrarse en la pila de percepción de un vehículo para localizar y clasificar obstáculos en la nube de puntos LiDAR, aprovechando su evaluación sobre nuScenes, un conjunto orientado a escenas urbanas de conducción.
- Investigación académica en detección 3D: sirve como línea base reproducible para comparar nuevas propuestas de detección sobre nubes de puntos, dado que CenterPoint-Voxel es un método de referencia ampliamente citado.
- Prototipado de sistemas de mapeo y localización: las cajas 3D detectadas pueden alimentar módulos de seguimiento de objetos y estimación de velocidad en el plano BEV para tareas de mapeo semántico.
- Robótica móvil con LiDAR: en robots equipados con sensores LiDAR 3D, el modelo puede detectar personas y obstáculos en entornos estructurados, siempre que se adapte el entrenamiento al dominio del robot.
- Filtrado de anotaciones y control de calidad de datos: el repositorio de GitHub asociado (`bg_gt_filter`) sugiere el uso del detector para filtrar o validar etiquetas del *ground truth* en pipelines de anotación de datos LiDAR.
- Análisis de seguridad y simulación: en simuladores de tráfico o en la reconstrucción de escenas a partir de logs LiDAR, el detector permite extraer actores dinámicos y sus trayectorias para análisis posteriores.
- Evaluación comparativa de sensores: puede emplearse para medir la calidad de distintos LiDAR o configuraciones de montaje comparando la detección resultante sobre los mismos escenarios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el *model-index* de la model card (no verificados):

| Modelo | Tarea | Dataset | Métrica | Valor |
|---|---|---|---|---|
| CenterPoint-Voxel | 3D-Object-detection | nuScenes | mAP | 0.612 |
| CenterPoint-Voxel | 3D-Object-detection | nuScenes | NDS | 0.669 |

No se han publicado resultados de benchmarks adicionales en la información disponible. No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se indica el número de parámetros ni el tamaño de los pesos; el repositorio figura con 0.0 GB.
- GPU recomendadas: no disponible. Los detectores CenterPoint-Voxel suelen requerir GPU con soporte CUDA para el backbone de vóxeles, pero no se especifica ningún modelo concreto en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. La model card remite al repositorio de GitHub `UFSCar-LaSID/bg_gt_filter` para las instrucciones de uso; no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este tipo de detector).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas (parámetros, contexto, rendimiento, licencia y disponibilidad de otros detectores 3D). Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Los resultados de mAP (0.612) y NDS (0.669) están marcados como `verified: false`; deben considerarse cifras declaradas por el autor y no verificadas de forma independiente.
- El repositorio de Hugging Face ocupa 0.0 GB en el momento de la consulta, por lo que no se confirma que los pesos estén disponibles directamente en Hugging Face; el uso remite al repositorio de GitHub.
- No se documentan sesgos conocidos, pero al estar entrenado sobre nuScenes, el rendimiento puede degradarse fuera de la distribución de escenas, sensores y condiciones climáticas de ese conjunto.
- Riesgo de falsos positivos y negativos en objetos pequeños o dispersos (peatones, ciclistas) y en condiciones de oclusión o baja densidad de puntos, habitual en detectores LiDAR; no se aportan métricas por clase.
- Limitaciones de idioma: no aplica (modelo no lingüístico).
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantía; debe conservarse el aviso de copyright. Verificar además las licencias de los datasets y del código de terceros utilizados (nuScenes tiene sus propias condiciones de uso).
- Para producción: no se proporcionan datos de latencia, consumo de memoria, precisión por clase ni protocolo de evaluación, por lo que es necesario reproducir la evaluación antes de desplegar.
- No se dispone de información sobre el proceso de entrenamiento ni sobre posibles ajustes específicos del repositorio `bg_gt_filter`, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/LaSID-UFSCar/CenterPoint-Voxel
- Repositorio de GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
- Artículo (arXiv): https://huggingface.co/papers/2612.45651
