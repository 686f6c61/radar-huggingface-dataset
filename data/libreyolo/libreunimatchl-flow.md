# LibreYOLO/LibreUniMatchl-flow

## Resumen

LibreUniMatchl-flow es un modelo de estimacion de flujo optico (optical flow) empaquetado para la libreria LibreYOLO. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red convolucional especializada en calcular el movimiento denso entre dos imagenes consecutivas, devolviendo un campo de vectores (dx, dy) por pixel. El modelo subyacente es GMFlow+ con refinamiento por regresion local (scale2, 6 pasos de refrefine), desarrollado originalmente por el grupo autonomousvision en el marco del proyecto UniMatch.

La relevancia de esta publicacion es practica: el autor (LibreYOLO) ha tomado el checkpoint oficial de UniMatch recomendado para datos del mundo real y lo ha reempaquetado en el esquema de checkpoints de LibreYOLO bajo la tarea `flow`. Los tensores aprendidos no se modifican; solo cambia el envoltorio de metadatos. Esto permite invocar el modelo con una API unificada de dos lineas y obtener directamente un objeto de flujo con conversion a representacion de color Middlebury.

Con 83 descargas y un tamano de repositorio practicamente nulo en la metadata de Hugging Face (0.0 GB reportados, probablemente por pesos alojados de forma externa o comprimida), se trata de un artefacto de nicho orientado a pipelines de vision por computador: video, odometria visual, interpolacion de frames y estereoscopia. No dispone de informacion sobre idiomas ni de benchmarks publicados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GMFlow+ (UniMatch) con scale2 y 6 pasos de regresion local (regrefine6) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT (interpretacion divulgada por LibreYOLO; ver advertencias) |
| Formato de pesos | checkpoint `.pt` en esquema LibreYOLO (tarea `flow`) |
| Entrada | par de imagenes (frame1, frame2) |
| Salida | tensor (H, W, 2) float32 con (dx, dy) en pixeles sobre el lienzo original |
| Resolucion de entrenamiento | 320x576 (segun nombre del checkpoint upstream) |
| Libreria | libreyolo |

## Arquitectura y entrenamiento

El modelo se basa en GMFlow, una arquitectura que reformula la estimacion de flujo optico como un problema de matching global entre caracteristicas densas extraidas de ambas imagenes. La variante GMFlow+ anade un modulo de refinamiento por regresion local iterativa; en este checkpoint concreto se aplican 6 pasos de refrefine sobre una piramide de dos escalas (scale2). Esto permite capturar tanto movimientos grandes (via matching global) como detalles finos (via refinamiento local).

El checkpoint upstream (`gmflow-scale2-regrefine6-mixdata-train320x576-4e7b215d.pth`) fue entrenado sobre el dataset mixto que el propio proyecto UniMatch recomienda para datos del mundo real, a una resolucion de 320x576. No se dispone de informacion detallada sobre el numero de tokens, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio). La innovacion tecnica destacable es la unificacion de flujo, estereo y profundidad en un mismo marco (paper TPAMI 2023), aunque este checkpoint concreto se usa solo para flujo. El reempaquetado por parte de LibreYOLO es puramente de metadatos: los tensores se almacenan sin cambios.

## Capacidades

- Estimacion de flujo optico denso entre pares de imagenes, con salida por pixel en pixeles sobre el lienzo original.
- Conversion integrada a representacion de color Middlebury mediante `r.flow.to_rgb()`.
- Manejo de movimientos grandes gracias al matching global de GMFlow.
- Refinamiento fino en 6 pasos de regresion local para bordes y detalles.
- Entrenado sobre datos mixtos, lo que favorece su uso en escenarios del mundo real frente a datasets sinteticos.
- Integracion con la API de LibreYOLO: carga con `LibreYOLO("LibreUniMatchl-flow.pt")` y paso de lista de frames.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla del par de imagenes de entrada.

## Casos de uso

- Interpolacion de frames en video: dado un par de frames consecutivos, el campo de flujo permite generar frames intermedios para aumentar la tasa de fotogramas en postproduccion o slow-motion.
- Odometria visual y SLAM: el flujo denso entre imagenes consecutivas alimenta estimadores de movimiento de camara en robots y vehiculos autonomos.
- Estabilizacion de video: el campo de flujo permite estimar y compensar el movimiento global de la camara frame a frame.
- Deteccion de movimiento y seguimiento: el flujo por pixel sirve para segmentar objetos en movimiento en escenas de vigilancia o analisis deportivo.
- Estereoscopia y profundidad: aunque este checkpoint se usa para flujo, la misma familia UniMatch cubre estereo; el flujo puede combinarse con disparidad para pipelines 3D.
- Compresion de video: los vectores de movimiento estimados pueden reutilizarse como predictores en codificadores de video.
- Analisis de deformacion en imagenes medicas o industriales: el flujo denso cuantifica desplazamientos entre dos capturas del mismo sujeto.
- Preprocesado para modelos de accion: el flujo optico es una entrada clasica en reconocimiento de acciones en video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una red convolucional de vision con piramide de dos escalas y 6 pasos de refinamiento, es esperable que quepa en GPUs de consumo, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible. Por la naturaleza del modelo (vision densa a resolucion 320x576), una RTX 4090 o superior ofrece margen amplio; GPUs de gama media podrian ser suficientes, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si, sin cifras oficiales.
- Opciones de despliegue: libreria `libreyolo` (API principal). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreUniMatchl-flow | GMFlow+ (UniMatch) | no disponible | no aplica | MIT (interpretacion) | Hugging Face (LibreYOLO) |
| RAFT | Flujo optico (convolucional recurrente) | no disponible | no aplica | BSD-3 (upstream) | GitHub oficial |
| FlowFormer | Flujo optico (transformer) | no disponible | no aplica | no disponible | GitHub oficial |
| GMFlow original | Flujo optico (matching global) | no disponible | no aplica | MIT | GitHub autonomousvision |

No se dispone de datos numericos de rendimiento para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La licencia MIT es una interpretacion divulgada por LibreYOLO, no confirmada por el publicador original (autonomousvision). El propio autor lo advierte en la model card; para uso comercial conviene verificar con el proyecto upstream.
- El modelo solo estima flujo optico; no genera texto, no razona y no soporta instrucciones.
- Al ser un reempaquetado de metadatos, cualquier limitacion del checkpoint upstream (resolucion de entrenamiento 320x576, sensibilidad a oclusiones, dependencia de textura) se hereda sin cambios.
- Riesgo de errores en regiones sin textura, oclusiones o movimientos muy grandes fuera del rango de entrenamiento.
- No hay informacion sobre sesgos, idiomas ni cuantizaciones soportadas.
- El tamano del repositorio reportado (0.0 GB) sugiere que los pesos pueden no estar incluidos directamente en el repo de Hugging Face; conviene verificar la descarga antes de integrarlo en produccion.
- No se han publicado benchmarks ni metricas de latencia; cualquier estimacion de rendimiento en produccion debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreUniMatchl-flow
- Repositorio LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Script de conversion: `weights/convert_unimatch_weights.py` en el repositorio LibreYOLO
- Upstream UniMatch: https://github.com/autonomousvision/unimatch
- Checkpoint original: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-mixdata-train320x576-4e7b215d.pth
- Paper: Xu, Zhang, Cai, Rezatofighi, Yu, Tao y Geiger, "Unifying Flow, Stereo and Depth Estimation", IEEE TPAMI 2023.
