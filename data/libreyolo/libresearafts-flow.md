# LibreYOLO/LibreSEARAFTs-flow

## Resumen

LibreSEARAFTs-flow es un modelo de estimación de flujo óptico (optical flow) empaquetado para su uso dentro del ecosistema LibreYOLO. Se trata de una adaptación del modelo SEA-RAFT S, desarrollado por el Princeton Vision & Learning Lab y publicado en el paper "SEA-RAFT: Simple, Efficient, Accurate RAFT for Optical Flow" (ECCV 2024). El modelo recibe dos fotogramas consecutivos y predice un campo de desplazamiento denso desde el primero hacia el segundo, junto con un mapa de confianza por píxel derivado de su incertidumbre de mezcla de Laplace.

La relevancia de este reempaquetado es práctica: permite cargar un checkpoint de flujo óptico de referencia mediante la misma API unificada de LibreYOLO, sin necesidad de gestionar el código original de SEA-RAFT. El modelo opera a resolución nativa de los fotogramas (con padding a múltiplo de 8) y reescala automáticamente cuando el lado largo supera los 960 px. No es un modelo generativo de texto ni un LLM: es un modelo de visión por computador image-to-image, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

El checkpoint deriva del modelo Tartan-C-T-TSKH-spring540x960-S de MemorySlices, entrenado sobre el dataset TartanAir, y conserva los pesos aprendidos sin modificar; las únicas alteraciones son de esquema de metadatos del formato LibreYOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT S (RAFT con encoders ResNet18, 4 iteraciones de refinamiento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato .pt) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | BSD 3-Clause |
| Formato de pesos | .pt (checkpoint LibreYOLO, derivado de safetensors original) |
| Tarea | Estimación de flujo óptico denso (image-to-image) |
| Resolución de entrada | nativa, padded a múltiplo de 8; downscale si lado largo > 960 px |
| Salida | Campo de flujo (H, W, 2) float32 + confianza (H, W) en [0, 1] |
| Iteraciones de refinamiento | 4 |

## Arquitectura y entrenamiento

SEA-RAFT es una variante simplificada y más eficiente de la familia RAFT (Recurrent All-Pairs Field Transforms) para estimación de flujo óptico. Emplea dos encoders ResNet18 (uno por fotograma) para extraer características, construye un volumen de correlación y aplica un módulo recurrente de refinamiento que itera cuatro veces para producir el campo de flujo final. La innovación principal de SEA-RAFT frente a RAFT original es la incorporación de una pérdida de mezcla de Laplace (mixture-of-Laplace) que modela la incertidumbre del flujo y de la cual se deriva el mapa de confianza por píxel que expone este reempaquetado.

El checkpoint concreto corresponde a la variante "S" entrenada sobre TartanAir (Tartan-C-T-TSKH-spring540x960-S), un dataset sintético de entornos diversos con ground truth de flujo denso. No se dispone de información detallada en la model card sobre el número exacto de tokens/pares de fotogramas de entrenamiento, la composición completa del dataset ni si hubo etapas de ajuste fino adicionales. El reempaquetado de LibreYOLO no modifica los parámetros aprendidos: solo añade metadatos de esquema y duplica el BatchNorm compartido entre `bn3` y `downsample.1` bajo ambos nombres.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas consecutivos, con vectores (dx, dy) en píxeles sobre el lienzo original.
- Predicción de confianza por píxel en el rango [0, 1] derivada de la incertidumbre de mezcla de Laplace (1 = mayor certeza).
- Procesamiento de vídeo en streaming: flujo de t a t+1 para cada fotograma de un clip mediante `model("clip.mp4", stream=True)`.
- Manejo automático de resolución: padding a múltiplo de 8 y downscale con reescalado de vectores cuando el lado largo supera 960 px.
- Visualización del flujo con la rueda de color Middlebury mediante `r.flow.to_rgb()`.
- Integración con la API unificada de LibreYOLO (`LibreYOLO("LibreSEARAFTs-flow.pt")`), con descarga automática desde el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Estabilización de vídeo: estimar el flujo entre fotogramas consecutivos para calcular el movimiento global de cámara y aplicar compensación, aprovechando el mapa de confianza para descartar regiones ocluidas o de baja textura.
- Interpolación de fotogramas (frame interpolation): usar el flujo directo e inverso entre dos fotogramas para sintetizar fotogramas intermedios en postproducción o reproducción a mayor tasa.
- Seguimiento de objetos y puntos: propagar puntos de interés entre fotogramas usando el campo de flujo denso, útil en pipelines de tracking cuando no se dispone de detectores específicos.
- Análisis de movimiento en vídeo de vigilancia: cuantificar dirección e intensidad del movimiento por regiones para detección de anomalías o conteo de tráfico, con la confianza como filtro de fiabilidad.
- Odometría visual y robótica: estimar desplazamiento relativo entre imágenes consecutivas de una cámara como entrada a un sistema de SLAM o navegación, dado el bajo coste del modelo S con ResNet18.
- Preprocesado para modelos de vídeo: generar mapas de flujo como característica auxiliar para tareas downstream (segmentación de vídeo, predicción de movimiento, compresión).
- Evaluación y benchmarking de flujo óptico: servir como referencia reproducible de SEA-RAFT S sobre TartanAir dentro de experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas (EPE, Fl-all, etc.) ni comparaciones cuantitativas; el paper de SEA-RAFT (arXiv:2405.14793) contiene los resultados originales del método, pero no se reproducen aquí al no estar incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al tratarse de un modelo con dos encoders ResNet18 y resolución de entrada limitada a 960 px en el lado largo, la huella es moderada y cabe holgadamente en GPUs de consumo, aunque no se proporcionan cifras exactas.
- GPU recomendadas: cualquier GPU con soporte CUDA; una RTX 3060/4060 o superior debería ser suficiente para inferencia en tiempo real o casi real a 960 px. Para lotes grandes o vídeo de alta resolución, se recomiendan A100/H100 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con al menos 4-8 GB de VRAM, aunque el dato exacto no está confirmado en la información disponible.
- Opciones de despliegue: la vía documentada es la librería `libreyolo` (Python). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El diseño con 4 iteraciones de refinamiento y ResNet18 sugiere un coste bajo por par de fotogramas, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreSEARAFTs-flow | SEA-RAFT S, ResNet18, 4 iteraciones | no disponible | hasta 960 px lado largo | BSD 3-Clause | Hugging Face (LibreYOLO) |
| SEA-RAFT (original) | SEA-RAFT, variantes S/M/L | no disponible | configurable | BSD 3-Clause | GitHub princeton-vl/SEA-RAFT |
| RAFT (original) | RAFT, ResNet + GRU recurrente | no disponible | configurable | BSD 3-Clause | GitHub princeton-vl/RAFT |
| FlowFormer | Transformer para flujo óptico | no disponible | configurable | no disponible | GitHub |

La comparativa se limita a alternativas de la misma categoría (flujo óptico denso); no se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en flujo óptico: no genera texto, no razona, no responde preguntas ni procesa lenguaje natural.
- Entrenado sobre TartanAir (dataset sintético): puede presentar degradación en dominios visuales muy distintos (imágenes médicas, satelitales, condiciones de iluminación extremas) sin ajuste fino.
- El downscale automático a 960 px en el lado largo puede perder movimiento fino en escenas de alta resolución; los vectores se reescalan, pero la precisión en detalles pequeños puede resentirse.
- El mapa de confianza es una estimación probabilística, no una garantía; regiones ocluidas o sin textura pueden mostrar confianza engañosa.
- Licencia BSD 3-Clause: permite uso comercial y modificación, pero exige conservar el aviso de copyright y la cláusula de no endorsamiento; revisar los archivos LICENSE y NOTICE del repositorio.
- Repositorio con 0 likes y 69 descargas en el momento de la consulta: ecosistema pequeño, menor probabilidad de soporte comunitario o corrección de errores.
- Tamaño del repo reportado como 0.0 GB, lo que puede indicar metadatos incompletos o pesos almacenados de forma externa; verificar la integridad de la descarga antes de usarlo en producción.
- No se documentan sesgos específicos ni evaluaciones de robustez; en aplicaciones críticas conviene validar con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreSEARAFTs-flow
- Repositorio de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Paper SEA-RAFT (ECCV 2024): https://arxiv.org/abs/2405.14793
- Repositorio original SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Checkpoint de origen (MemorySlices/Tartan-C-T-TSKH-spring540x960-S): https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-S
- Repositorio original RAFT: https://github.com/princeton-vl/RAFT
