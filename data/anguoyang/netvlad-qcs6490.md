# anguoyang/netvlad-qcs6490

## Resumen

NetVLAD es una arquitectura de recuperación de imágenes basada en VGG16 que produce descriptores globales de 32.768 dimensiones, diseñada originalmente para tareas de localización visual (visual place recognition). El repositorio `anguoyang/netvlad-qcs6490` no contiene pesos ni artefactos compilados: es una ficha de medición que publica por primera vez el rendimiento de NetVLAD en el SoC Qualcomm QCS6490 montado en el kit Dragonwing RB3 Gen 2 Vision Kit.

La relevancia de esta publicación es acotada pero concreta: el autor documenta que no existía entrada de rendimiento para NetVLAD en el `perf.yaml` de `qai-hub-models` 0.66.0, y aporta un dato reproducible de 218,9 ms de inferencia estimada para una entrada de 1×3×480×640 con runtime QNN y precisión fp32 sin cuantización explícita. El modelo ONNX exportado ocupa 59.130.549 bytes.

Se trata, por tanto, de un artefacto de benchmarking para el ecosistema Qualcomm AI Hub orientado a despliegues en el borde (edge), no de un modelo de lenguaje ni de un modelo generativo. No hay información sobre licencia propia del repositorio, idiomas ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NetVLAD sobre backbone VGG16 (recuperación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 1×3×480×640) |
| Tipos de cuantizacion | fp32 (ONNX); compilación con opciones por defecto de AI Hub, sin cuantización explícita |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | no disponible en el repositorio; el modelo upstream NetVLAD es MIT |
| Formato de pesos | no se publican pesos; el artefacto de referencia es un ONNX de 59.130.549 bytes |
| Dimension del descriptor de salida | 32.768 |
| Dispositivo objetivo | Dragonwing RB3 Gen 2 Vision Kit (Qualcomm QCS6490) |
| Runtime | QNN |
| Tiempo de inferencia estimado | 218,9 ms (218.883 µs) |

## Arquitectura y entrenamiento

NetVLAD combina un extractor de características convolucional (VGG16 en esta variante) con una capa de agregación VLAD diferenciable que agrupa los descriptores locales en un vector global de dimensión fija. En esta implementación el descriptor resultante tiene 32.768 dimensiones, lo que lo hace adecuado para búsqueda por similitud en índices vectoriales. La definición del modelo procede del paquete `qai-hub-models` 0.66.0, desde el cual se exportó el grafo ONNX.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo etapas de ajuste fino o destilación en esta variante concreta. El proceso documentado se limita a la exportación a ONNX y a la compilación y perfilado mediante la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), con identificadores de job `j5781q3vp` (compilación) y `jp426z08g` (perfilado). La cifra publicada corresponde a `execution_summary.estimated_inference_time`, es decir, una estimación por grafo y no una latencia extremo a extremo de aplicación.

## Capacidades

- Extracción de descriptores globales de imagen de 32.768 dimensiones para recuperación visual.
- Reconocimiento de lugares (visual place recognition) y localización visual.
- Búsqueda de imágenes por similitud mediante comparación de descriptores.
- Base para pipelines de reidentificación visual y navegación asistida por cámara.
- Ejecución en hardware de borde Qualcomm vía runtime QNN.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües, de generación de texto ni de audio.
- No se documenta modo thinking ni capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Localización visual en robótica móvil: el descriptor de 32.768 dimensiones permite comparar la imagen actual de la cámara contra una base de datos de referencias para estimar la posición en interiores o entornos GPS-denied, con 218,9 ms por fotograma en el QCS6490.
- Reconstrucción de trayectorias y cierre de bucle en SLAM: los descriptores globales sirven para detectar revisitas y corregir la deriva acumulada, aprovechando que el modelo cabe en un SoC de bajo consumo.
- Búsqueda visual en dispositivos sin conectividad: al ejecutarse íntegramente en el borde con QNN, permite indexar y consultar catálogos de imágenes localmente sin enviar datos a la nube.
- Inspección industrial asistida por cámara: comparación de imágenes de referencia de piezas contra capturas en línea para detectar desviaciones, con latencia por debajo de un cuarto de segundo.
- Vigilancia y monitorización de recintos: emparejamiento de vistas de una misma ubicación entre cámaras distintas para tareas de correlación espacial.
- Prototipado y selección de hardware: el dato de 218,9 ms sirve como referencia para decidir si el QCS6490 cumple el presupuesto temporal de un pipeline de recuperación antes de invertir en integración.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tiempo de inferencia estimado | 218,9 ms (218.883 µs) | 1×3×480×640, QNN, fp32, QCS6490 |
| Tamano del ONNX | 59.130.549 bytes | Exportado desde `qai-hub-models` 0.66.0 |
| Dimension del descriptor | 32.768 | Salida 1×32.768 |

No se han publicado resultados de benchmarks de calidad (recall@N, mAP, precisión de localización) en la información disponible. La única métrica publicada es el tiempo de inferencia estimado por grafo.

## Requisitos de hardware

- Hardware de referencia: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490.
- Runtime: QNN (Qualcomm Neural Network), compilado mediante Qualcomm AI Hub.
- Memoria: no disponible; el ONNX de referencia ocupa 59.130.549 bytes en fp32, lo que da una cota inferior aproximada del orden de decenas de MB para los pesos.
- GPU de escritorio: no aplica; el modelo está orientado a aceleradores Hexagon/DSP y GPU Adreno del SoC.
- Cabe en hardware de borde de gama media; no se documenta despliegue en GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: Qualcomm AI Hub (compilación y perfilado), runtime QNN en el dispositivo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput estimado: aproximadamente 4,6 inferencias por segundo en el QCS6490 según el dato de 218,9 ms por grafo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Salida | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NetVLAD (esta ficha) | VGG16 + VLAD | Descriptor 32.768-d | Imagen 480×640 | Upstream MIT; repositorio sin licencia declarada | Solo métricas, sin pesos |
| NetVLAD original (upstream) | VGG16 + VLAD | Descriptor 32.768-d | Imagen variable | MIT | Pesos públicos en el repositorio original |
| Otras variantes de recuperación visual en `qai-hub-models` | no disponible | no disponible | no disponible | no disponible | Incluidas en el paquete 0.66.0 |

No se dispone de datos de rendimiento de modelos alternativos en el mismo hardware dentro de la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de latencia o calidad.

## Limitaciones y advertencias

- El repositorio no publica pesos ni artefactos compilados: solo números medidos y metodología. No es directamente utilizable para inferencia.
- La cifra de 218,9 ms es una estimación por grafo (`estimated_inference_time`), no una latencia extremo a extremo de aplicación; el rendimiento real en producción será distinto.
- No hay licencia declarada en el repositorio; para uso comercial debe verificarse la licencia del modelo upstream (MIT) y de los artefactos derivados.
- No se documentan sesgos, pero al ser un modelo de visión entrenado sobre datasets de lugares, puede degradarse en entornos visualmente distintos a los de entrenamiento.
- No hay información sobre robustez ante cambios de iluminación, oclusión o condiciones meteorológicas.
- El descriptor de 32.768 dimensiones impone un coste de almacenamiento y búsqueda elevado en índices vectoriales a gran escala.
- El modelo está ligado a la toolchain de Qualcomm AI Hub; la reproducibilidad depende de la versión 0.66.0 de `qai-hub-models` y de las opciones de compilación por defecto.
- No apto para tareas de generación de texto, razonamiento, código ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/netvlad-qcs6490
- Colección qcs-model-zoo: https://huggingface.co/collections/anguoyang/qcs-model-zoo-6af6783416f932ebae149279
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
