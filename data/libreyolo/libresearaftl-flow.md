# LibreYOLO/LibreSEARAFTl-flow

## Resumen

LibreSEARAFTl-flow es un modelo de estimación de flujo óptico denso empaquetado por LibreYOLO a partir de SEA-RAFT L, el checkpoint grande de la familia SEA-RAFT (Simple, Efficient, Accurate RAFT) publicada por el Princeton Vision & Learning Lab en ECCV 2024. Dado un par de fotogramas consecutivos, el modelo predice un campo de desplazamiento denso desde el primer fotograma al segundo, junto con un mapa de confianza por píxel derivado de su formulación de incertidumbre mixture-of-Laplace.

El modelo no es un LLM ni un generador de texto: es una red de visión por computador para image-to-image, con pipeline `image-to-image` y librería `libreyolo`. Internamente usa codificadores ResNet34 y 12 iteraciones de refinamiento en la pasada directa (la variante L de SEA-RAFT se define como el checkpoint M ejecutado con 12 iteraciones en lugar de 4), por lo que comparte parámetros aprendidos con LibreSEARAFTm-flow y solo cambia el número de iteraciones de refinamiento.

Su relevancia práctica es doble: por un lado, ofrece un flujo óptico de calidad estado del arte con una licencia permisiva (BSD 3-Clause) y un empaquetado listo para usar desde Python con `libreyolo`; por otro, permite procesar vídeo en streaming fotograma a fotograma con resolución nativa y gestión automática de imágenes grandes. El repositorio ocupa 0,1 GB y acumula 74 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (RAFT con refinamiento iterativo), codificadores ResNet34, 12 iteraciones de refinamiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; procesa pares de fotogramas a resolución nativa, con downscale si el lado largo supera 960 px) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD 3-Clause |
| Formato de pesos | `.pt` (checkpoint con esquema de metadatos LibreYOLO); el original upstream es safetensors |

## Arquitectura y entrenamiento

SEA-RAFT es una evolución de RAFT (Recurrent All-Pairs Field Transforms) que simplifica y acelera el pipeline manteniendo precisión. La red extrae características de ambos fotogramas con codificadores ResNet34, construye un volumen de correlación y refina iterativamente el campo de flujo mediante un módulo recurrente; en esta variante L se ejecutan 12 iteraciones de refinamiento en lugar de las 4 de la configuración base. La salida incluye además una incertidumbre por píxel modelada como mezcla de distribuciones de Laplace, que se expone como mapa de confianza en [0, 1].

El checkpoint subyacente es `MemorySlices/Tartan-C-T-TSKH-spring540x960-M` (revisión `eb97ef34ba5d856c3fa2cdcd073150c057ac8b69`), derivado del repositorio `princeton-vl/SEA-RAFT` en el commit `9137517ba24e628442aec097d3afe71d03503b75`. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento más allá de la nomenclatura del checkpoint (Tartan-C, resolución 540x960, variante spring). Las modificaciones introducidas por LibreYOLO son exclusivamente de esquema de checkpoint: el fichero safetensors original almacena una única BatchNorm compartida por `bn3` y `downsample.1`, y el conversor la escribe bajo ambos nombres. Los parámetros aprendidos no cambian.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas: devuelve un tensor `(H, W, 2)` float32 con desplazamientos `(dx, dy)` en píxeles sobre el lienzo original.
- Mapa de confianza por píxel en [0, 1] derivado de la incertidumbre mixture-of-Laplace, útil para filtrar regiones oclusionadas o de baja textura.
- Procesamiento de vídeo en streaming: la API `model("clip.mp4", stream=True)` genera el flujo de t a t+1 para cada fotograma.
- Resolución nativa con padding a múltiplo de 8; downscale automático cuando el lado largo supera 960 px y reescalado posterior de los vectores de flujo.
- Visualización del flujo con rueda de color Middlebury mediante `r.flow.to_rgb()`.
- Entrada multimodal imagen-a-imagen (pares de fotogramas); no soporta texto, tool calling, agentes ni razonamiento multi-step.

## Casos de uso

- Estimación de movimiento en vídeo de vigilancia: el modelo calcula el flujo denso entre fotogramas consecutivos para detectar desplazamientos anómalos o tracking de objetos, aprovechando el modo streaming para procesar clips completos sin cargar todo en memoria.
- Estabilización y post-proceso de vídeo: los vectores de flujo permiten compensar movimiento de cámara o aplicar interpolación temporal entre fotogramas; la resolución nativa con padding a múltiplo de 8 evita artefactos de borde.
- Interpolación de frames y slow-motion: el campo de desplazamiento denso sirve como base para sintetizar fotogramas intermedios en pipelines de postproducción, con el mapa de confianza para descartar píxeles ocluidos.
- Análisis de movimiento en robótica y conducción autónoma: el flujo óptico alimenta módulos de odometría visual o detección de obstáculos en movimiento, donde la confianza por píxel permite ponderar la fiabilidad de cada región.
- Segmentación guiada por movimiento: el flujo denso se usa como característica para separar objetos en movimiento del fondo estático en tareas de vídeo-segmentación, integrándose en pipelines de `libreyolo`.
- Investigación en visión por computador: reproducción de resultados de SEA-RAFT con una API Python de alto nivel y licencia BSD 3-Clause, adecuada para experimentos académicos y benchmarks de flujo óptico (Sintel, KITTI).
- Procesamiento por lotes de pares de imágenes: la API acepta listas de rutas y devuelve resultados por lote, útil para evaluar datasets completos de flujo óptico sin escribir código de preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas (EPE, Fl-all, etc.) sobre Sintel, KITTI u otros datasets; solo referencia el paper de SEA-RAFT (ECCV 2024) como fuente del método.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo pesa 0,1 GB, lo que sugiere un modelo de tamaño moderado que probablemente quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. Por la arquitectura (ResNet34 con 12 iteraciones de refinamiento) es razonable esperar buen rendimiento en GPUs de gama media-alta, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repo (0,1 GB) apunta a que sí, pero no se especifica en la documentación.
- Opciones de despliegue: librería `libreyolo` (Python), con carga automática del checkpoint desde el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Iteraciones de refinamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreSEARAFTl-flow | no disponible | resolución nativa, downscale >960 px | 12 | BSD 3-Clause | Hugging Face (LibreYOLO) |
| LibreSEARAFTm-flow | mismos parámetros aprendidos | resolución nativa, downscale >960 px | 4 | BSD 3-Clause | Hugging Face (LibreYOLO) |
| SEA-RAFT L upstream | no disponible | resolución nativa | 12 | BSD 3-Clause | GitHub princeton-vl/SEA-RAFT |

La diferencia principal entre LibreSEARAFTl-flow y LibreSEARAFTm-flow es el número de iteraciones de refinamiento en la pasada directa (12 frente a 4), no los pesos. Frente al upstream de SEA-RAFT, el empaquetado de LibreYOLO añade esquema de metadatos, API de alto nivel y soporte de streaming de vídeo. No se dispone de datos de benchmarks para comparar numéricamente con RAFT original, FlowFormer u otros estimadores de flujo óptico.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no soporta tool calling, agentes ni razonamiento multi-step. Cualquier uso en esos contextos es inadecuado.
- El flujo óptico es sensible a oclusiones y regiones de baja textura; el mapa de confianza debe usarse para filtrar predicciones poco fiables en producción.
- Las imágenes con lado largo superior a 960 px se reescalan, lo que puede degradar la precisión en movimientos pequeños o de alta frecuencia espacial.
- No se documentan sesgos específicos del dataset de entrenamiento (Tartan-C), pero al ser un modelo de visión puede heredar sesgos de los datos sintéticos y reales usados en su entrenamiento.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de predicciones de flujo erróneas en escenas fuera de distribución (iluminación extrema, movimiento no rígido, texturas repetitivas).
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin endoso; es necesario conservar los ficheros `LICENSE` y `NOTICE` del repositorio.
- La información sobre cuantización, VRAM y rendimiento es escasa; antes de desplegar en producción conviene medir latencia y precisión en el hardware objetivo.
- El modelo se actualizó por última vez el 2026-11-11; verificar que la revisión usada coincide con la esperada.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreSEARAFTl-flow
- Modelo hermano (4 iteraciones): https://huggingface.co/LibreYOLO/LibreSEARAFTm-flow
- Checkpoint upstream: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-M
- Repositorio SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Repositorio LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Paper SEA-RAFT (ECCV 2024): https://arxiv.org/abs/2405.14793
