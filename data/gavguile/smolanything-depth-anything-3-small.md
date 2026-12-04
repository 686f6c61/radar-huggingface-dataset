# GavGuile/smolanything-depth-anything-3-small

## Resumen

SmolAnything Depth Anything 3 Small es una versión comprimida del modelo Depth Anything 3 Small de ByteDance Seed, orientada a estimación de profundidad monocular. Lo publica GavGuile, autor del proyecto SmolAnything, y se distribuye como grafo ONNX de forma fija listo para inferencia con ONNX Runtime. No es un modelo nuevo entrenado desde cero, sino una poda estructurada del original: 25,8 millones de parámetros pasan a 18,5 millones (−28,1 %) y los MACs bajan de 37,6 G a 32,8 G (−12,8 %) para una entrada de 378×504.

La compresión se hizo sin reentrenamiento ni etiquetas: poda estructurada y sustituciones de bajo rango ajustadas por mínimos cuadrados ridge sobre imágenes de calibración sin anotar, con un LLM (Claude Opus 5.5) decidiendo qué recortar. Cada edición se aceptó solo si el error relativo de salida del modelo completo se mantenía por debajo del 1 % individual y del 3 % combinado. El resultado final se desvía un 0,56 % (L2 relativa del mapa de profundidad) respecto al original en imágenes de calibración reservadas.

La relevancia práctica está en el despliegue: el archivo ONNX pasa de 104,7 MB a 86,5 MB y la latencia mejora un 18,8 % en GPU (RTX 3070 Ti: 14,4 ms → 11,7 ms) y un 31,0 % en CPU (Ryzen 5 5600X: 252 ms → 174 ms), manteniendo la precisión en NYUv2 y DIODE. El precio es perder la entrada dinámica, las salidas de cámara (intrínsecos y extrínsecos) y la confianza, así que solo sirve para profundidad monocular de una vista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer DPT (Depth Anything 3 Small), codificador tipo ViT con cabeza de profundidad DPT; exportado a ONNX con forma fija |
| Parámetros totales | 18,5 M (original: 25,8 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija 1×1×3×378×504) |
| Tipos de cuantización | No disponible (el repo solo contiene el ONNX en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es Depth Anything 3 Small, un transformer de visión con codificador tipo DINOv2/ViT y cabeza de profundidad DPT que predice mapas de profundidad densos a partir de una imagen RGB. La versión de este repositorio no se ha entrenado: parte del export ONNX de `onnx-community/depth-anything-v3-small` y aplica compresión post-entrenamiento con SmolAnything. Las modificaciones incluyen reducir el par proyección/resize más profundo de la cabeza DPT de 384 a 32 canales ocultos, sustituir las proyecciones `projects.2`/`projects.3` y `layer3_rn` por factorizaciones de bajo rango, estrechar una unidad residual de fusión, reducir la anchura oculta de los MLP de los bloques tardíos del backbone (bloque 11 a 256 de 1536, bloque 10 a 512, bloques 8-9 a 1024), aplicar bajo rango a las proyecciones qkv y de salida de los bloques 10-11 y recortar los MLP de los bloques 0, 6 y 7. En total, 17 ediciones verificadas.

El ajuste de cada reemplazo se hizo en forma cerrada (mínimos cuadrados ridge) para reproducir las salidas de la capa original sobre imágenes de calibración sin etiquetas: las 795 imágenes de entrenamiento de NYUv2. La evaluación usó las 654 imágenes de test de NYUv2 con el protocolo Eigen (redimensionado a 480×640, recorte Eigen, profundidad en (0,001, 10] m y alineación de escala por mediana) y, como conjunto independiente, el conjunto de validación de DIODE (325 escenas interiores y 446 exteriores). Además de la compresión, se eliminó el decodificador de cámara (4,6 % de los parámetros), que solo servía para las salidas de pose, y se fijó la forma del grafo, lo que por sí solo aporta parte de la mejora de latencia (12,6 ms en GPU y 190 ms en CPU sin ninguna edición).

## Capacidades

- Estimación de profundidad monocular densa a partir de una única imagen RGB, con salida `predicted_depth` de forma 1×1×378×504.
- Entrada de forma fija: lote 1, una vista, 378 de alto y 504 de ancho; requiere redimensionar la imagen (lado mayor a 504, interpolación por área), redondear ambos lados a múltiplos de 14, escalar a [0, 1] y normalizar con media (0,485, 0,456, 0,406) y desviación (0,229, 0,224, 0,225) de ImageNet.
- Precisión mantenida frente al original en NYUv2 y DIODE, tanto en interiores como en exteriores.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingües ni de generación de texto.
- No ofrece salidas de confianza, intrínsecos ni extrínsecos de cámara (eliminadas respecto al original); uso limitado a una sola vista.

## Casos de uso

- Reconstrucción 3D en dispositivos de borde: al ejecutarse en ONNX Runtime con 174 ms por imagen en una CPU de escritorio (Ryzen 5 5600X), es viable en portátiles y mini-PC sin GPU para generar mapas de profundidad que alimenten nubes de puntos o mallas.
- Realidad aumentada móvil: la latencia de 11,7 ms en una RTX 3070 Ti y el tamaño de 86,5 MB permiten insertar objetos virtuales con oclusión correcta en tiempo real en aplicaciones de AR de escritorio o estaciones de trabajo.
- Preprocesado para pipelines de visión: sirve como etapa de profundidad en sistemas de segmentación, detección de obstáculos o síntesis de vistas, donde la forma fija 378×504 simplifica el batching y evita recompilaciones del grafo.
- Robótica de interior: la calibración con escenas interiores de NYUv2 y la validación en DIODE interior (AbsRel 0,11039) lo hacen adecuado para navegación de robots domésticos o drones en interiores, donde la profundidad métrica relativa es suficiente.
- Fotografía computacional: generación de mapas de profundidad para desenfoque sintético (bokeh), recorte de sujeto o efectos de paralaje en aplicaciones de edición, con la ventaja de un modelo pequeño que cabe en el cliente.
- Prototipado e investigación: al ser un ONNX de 86,5 MB con licencia Apache-2.0, es un banco de pruebas barato para comparar técnicas de compresión o para integrar estimación de profundidad en notebooks y entornos sin GPU dedicada.
- Análisis de escenas exteriores: aunque el protocolo de alineación en espacio de profundidad penaliza las métricas de DIODE exterior (AbsRel 0,42477), el modelo iguala al original en ese conjunto, por lo que sirve para tareas de exterior donde no se exija precisión métrica absoluta.

## Benchmarks y rendimiento

| Métrica | Original | Este modelo |
|---|---|---|
| Parámetros | 25,8 M | 18,5 M (−28,1 %) |
| MACs (378×504) | 37,6 G | 32,8 G (−12,8 %) |
| NYUv2 test AbsRel ↓ | 0,10712 | 0,10714 |
| NYUv2 test δ1 ↑ | 0,88207 | 0,88216 |
| DIODE val AbsRel ↓, interior / exterior | 0,10999 / 0,42684 | 0,11039 / 0,42477 |
| DIODE val δ1 ↑, interior / exterior | 0,87414 / 0,64284 | 0,87522 / 0,64149 |
| Latencia RTX 3070 Ti (ONNX Runtime, CUDA) | 14,4 ms | 11,7 ms (−18,8 %) |
| Latencia CPU Ryzen 5 5600X (ONNX Runtime) | 252 ms | 174 ms (−31,0 %) |
| Tamaño del archivo ONNX | 104,7 MB | 86,5 MB (−17,4 %) |

Las latencias son medianas con lote 1 y los modelos ejecutados de forma alterna. La desviación final respecto al original es del 0,56 % (L2 relativa del mapa de profundidad) en imágenes de calibración reservadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 18,5 M de parámetros y un grafo de 86,5 MB, la huella en memoria es de unos pocos cientos de MB incluyendo activaciones a 378×504.
- GPU recomendadas: RTX 3070 Ti medida (11,7 ms); cualquier GPU con soporte CUDA para ONNX Runtime debería funcionar, incluidas RTX 3060, RTX 4090, A100 y H100, aunque no se publican cifras para estas.
- Cabe en GPU de consumo: sí, con margen amplio; también funciona solo en CPU.
- Opciones de despliegue: ONNX Runtime con `CUDAExecutionProvider` o `CPUExecutionProvider`; el grafo de forma fija es compatible con optimizaciones de ORT y con despliegue en servidores sin GPU.
- Latencia y throughput: 11,7 ms por imagen en RTX 3070 Ti y 174 ms en CPU Ryzen 5 5600X, con lote 1; el throughput con lotes mayores no está documentado porque la entrada está fijada a lote 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolAnything Depth Anything 3 Small (este) | 18,5 M | Fija 378×504 | Apache-2.0 | ONNX | Poda post-entrenamiento, sin salidas de cámara |
| Depth Anything 3 Small (original) | 25,8 M | Dinámica | Apache-2.0 | ONNX (onnx-community) | Salidas de profundidad, confianza, intrínsecos y extrínsecos |
| Depth Anything 2 Small | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No se aportan datos comparativos |
| MiDaS Small | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No se aportan datos comparativos |

## Limitaciones y advertencias

- Forma de entrada fija: solo acepta lotes de 1, una vista y resolución 378×504; no admite imágenes dinámicas ni múltiples vistas como el original.
- Salidas eliminadas: no proporciona confianza, intrínsecos ni extrínsecos de cámara, por lo que no sirve para tareas de pose o calibración.
- Calibración en interiores: el ajuste se hizo con imágenes de NYUv2 (interiores); aunque se validó en DIODE exterior, el rendimiento en exteriores es notablemente peor (AbsRel 0,42477 en DIODE exterior) y además está influido por el protocolo de alineación en espacio de profundidad, distinto del usado en los papers de Depth Anything.
- Riesgo de alucinación geométrica: como todo modelo de profundidad monocular, puede producir mapas inconsistentes en superficies reflectantes, transparentes, texturas repetitivas o escenas con iluminación extrema.
- Sesgos del dataset: al derivar de NYUv2 y DIODE, hereda los sesgos de composición de escenas interiores y exteriores de esos conjuntos; no se documentan evaluaciones de equidad.
- Licencia Apache-2.0: permite uso comercial, pero el crédito de arquitectura y entrenamiento corresponde a ByteDance Seed; el repositorio solo contiene la versión comprimida.
- Sin garantías de soporte: es un proyecto independiente de un solo autor, no afiliado a Hugging Face ni a los autores de Depth Anything, con 30 descargas y ningún like en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GavGuile/smolanything-depth-anything-3-small
- Modelo base ONNX: https://huggingface.co/onnx-community/depth-anything-v3-small
- Repositorio SmolAnything: https://github.com/gavguile/SmolAnything
- Informe del estudio de compresión: https://github.com/gavguile/SmolAnything/blob/main/examples/depth_anything_v3/study/report.md
- Conjunto de datos DIODE: https://diode-dataset.org
