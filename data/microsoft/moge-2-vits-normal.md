# microsoft/moge-2-vits-normal

## Resumen

MoGe-2 (Microsoft MoGe 2) es un modelo de estimación de profundidad monocular desarrollado por Microsoft Research, distribuido en Hugging Face bajo el identificador `microsoft/moge-2-vits-normal`. Se trata de la variante "ViT-S normal" de la familia MoGe-2, construida sobre un backbone DINOv2-small (`facebook/dinov2-small`) afinado para la tarea de depth-estimation. El repositorio actúa como espejo de pesos preentrenados: el código fuente, la documentación y las instrucciones de uso residen en el repositorio oficial `microsoft/MoGe` en GitHub.

El modelo resuelve el problema de recuperar un mapa de profundidad denso a partir de una única imagen RGB, una tarea fundamental en reconstrucción 3D, realidad aumentada, robótica y generación de contenido. La relevancia de esta variante "normal" radica en su tamaño reducido (repo de 0,1 GB), lo que la hace apta para inferencia en GPU de gama media y para integración en pipelines donde el coste computacional es crítico. La arquitectura concreta, el número exacto de parámetros y la longitud de contexto no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone DINOv2-small, tarea depth-estimation) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | CC BY-NC-SA 4.0 (pesos); código MIT (DINOv2: Apache 2.0) |
| Formato de pesos | no disponible (repo de 0,1 GB; presumiblemente safetensors/PyTorch) |

## Arquitectura y entrenamiento

MoGe-2 se apoya en un backbone DINOv2-small (`facebook/dinov2-small`) afinado para estimación de profundidad monocular. DINOv2 es un transformer de visión auto-supervisado; la información disponible no detalla la cabeza de predicción ni si MoGe-2 emplea un decodificador específico, geometría de cámara o predicción de puntos 3D. Tampoco se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF/DPO (poco habituales en modelos de visión).

Los pesos se entrenaron sobre una mezcla de datasets públicos: Waymo Open Dataset, Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns, Mid-Air, SYNTHIA, ScanNet++ y Synscapes. Varios de estos datasets tienen términos no comerciales o solo de investigación, lo que condiciona el uso de los pesos. La model card no documenta innovaciones técnicas concretas (decodificación especulativa, attention lineal, etc.) para esta variante.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB.
- Pipeline declarado en Hugging Face: `depth-estimation`.
- Base de visión DINOv2-small, adecuada para extracción de características visuales.
- No se documentan capacidades de generación de texto, razonamiento, código ni matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües (el modelo no es lingüístico).
- No se documentan modos especiales (thinking mode, visión multi-imagen, audio).

## Casos de uso

- Reconstrucción 3D a partir de imágenes únicas: el modelo genera un mapa de profundidad denso que puede convertirse en nube de puntos para escenas de interior o exterior, aprovechando el entrenamiento en datasets como ARKitScenes y ScanNet++.
- Realidad aumentada en móvil: la variante "normal" y su tamaño reducido (repo de 0,1 GB) permiten estimar profundidad en tiempo casi real en dispositivos con GPU integrada, facilitando la oclusión correcta de objetos virtuales.
- Robótica y navegación: percepción de obstáculos y distancias relativas a partir de una cámara monocular, útil en drones o robots de bajo coste donde no hay sensor de profundidad dedicado.
- Generación de contenido y efectos visuales: creación de mapas de profundidad para técnicas de parallax, 2.5D, desenfoque de fondo o conversión de imagen a vídeo con movimiento de cámara.
- Etiquetado automático de datos: generación de pseudo-etiquetas de profundidad para preentrenar o aumentar otros modelos de visión, reduciendo la dependencia de sensores LiDAR.
- Control de calidad en visión por computador: verificación de coherencia geométrica en pipelines de captura (por ejemplo, detección de imágenes inconsistentes o mal alineadas) mediante la comparación de mapas de profundidad.
- Investigación académica en percepción monocular: uso como baseline o componente de comparación en estudios de depth-estimation, dado que el código es MIT y los pesos son accesibles para fines no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (0,1 GB) sugiere que los pesos caben holgadamente en GPU de gama media, pero no se confirma el pico de memoria en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada explícitamente; por el tamaño del repo (0,1 GB) es plausible que quepa en GPUs consumer como RTX 3060 o superiores, pero no hay dato oficial.
- Opciones de despliegue: no disponible (el código de referencia está en `microsoft/MoGe`; no se documenta integración con vLLM, llama.cpp, Ollama o TGI, que además no son aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el propio backbone `facebook/dinov2-small` es un modelo de visión comparable en tamaño, pero no es un modelo de depth-estimation. No se puede establecer una comparativa cuantitativa fiable con alternativas como Depth Anything o MiDaS sin datos en la fuente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| microsoft/moge-2-vits-normal | no disponible | no disponible | CC BY-NC-SA 4.0 | Hugging Face |
| facebook/dinov2-small (backbone) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de depth-estimation | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia de pesos CC BY-NC-SA 4.0: prohíbe el uso comercial, exige atribución y obliga a compartir bajo la misma licencia las obras derivadas.
- Los datos de entrenamiento incluyen datasets con términos no comerciales o solo de investigación (Waymo Open Dataset, Argoverse 2, ScanNet++, entre otros); el usuario debe revisar y cumplir dichos términos, que no quedan anulados por la licencia de los pesos.
- El código fuente es MIT, pero esa licencia no se aplica a los pesos; los módulos DINOv2 están sujetos a Apache 2.0.
- La model card no documenta sesgos, tasas de alucinación ni límites de contexto o idioma; no hay información sobre robustez ante dominios no vistos.
- Al ser un modelo de visión, no aplican consideraciones lingüísticas, pero sí las propias de depth-estimation (posibles artefactos en superficies reflectantes, texturas repetitivas o escenas fuera de distribución).
- Para producción comercial, la combinación de licencia no comercial de los pesos y de los datasets upstream supone un caveat importante que debe evaluarse legalmente antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-2-vits-normal
- Repositorio oficial de código: https://github.com/microsoft/MoGe
- Licencia del código: https://github.com/microsoft/MoGe/blob/main/LICENSE
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Términos de Waymo Open Dataset: https://waymo.com/open/terms
