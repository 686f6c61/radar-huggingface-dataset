# CastlePeak/AnySpaceTime

## Resumen

AnySpaceTime es un modelo de síntesis de vistas novedosas (novel view synthesis) en espacio-tiempo, desarrollado por CastlePeak en colaboración con investigadores académicos (Qingshan Li, Wenbo Li y otros). A diferencia de los modelos de visión generativa basados en transformers de lenguaje, AnySpaceTime es un sistema de visión por computador que genera una imagen objetivo en una pose de cámara y un instante temporal especificados, a partir de observaciones RGB calibradas y con marca de tiempo.

El modelo se construye sobre el encoder preentrenado LagerNVS (facebook/lagernvs_general_512) y añade una rama de base de movimiento (Motion Basis branch) que adapta las características espaciales al instante temporal solicitado, junto con un renderer adaptado mediante LoRA. Esto permite tres modos de operación: mantener el tiempo fijo y variar la cámara (secuencia bullet-time), mantener la cámara fija y variar el tiempo, o variar ambos simultáneamente.

Su relevancia actual radica en que resuelve la síntesis de vistas en escenas dinámicas de forma feed-forward (sin optimización por escena), lo que lo hace adecuado para pipelines de producción en vídeo, realidad aumentada y generación de contenido 4D. El adaptador se distribuye bajo licencia Apache-2.0, aunque el modelo base LagerNVS está sujeto a la FAIR Noncommercial Research License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder LagerNVS + rama Motion Basis + renderer con LoRA (adaptador sobre modelo base) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada fija de 8 imágenes RGB calibradas a 512 × 512) |
| Tipos de cuantización | no disponible (inferencia en BF16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 para el adaptador; FAIR Noncommercial Research License para el modelo base LagerNVS |
| Formato de pesos | PyTorch (.pt); adaptador de 705 MB y base de 4,41 GB |
| Tamaño del repositorio | 5,1 GB |
| Modelo base | facebook/lagernvs_general_512 |
| Relación con modelo base | adapter |

## Arquitectura y entrenamiento

AnySpaceTime es un modelo de síntesis de vistas novedosas en espacio-tiempo de tipo feed-forward. La arquitectura se compone de tres elementos: un encoder preentrenado LagerNVS que extrae características espaciales de las observaciones RGB calibradas; una rama Motion Basis que adapta esas características al instante temporal objetivo; y un renderer adaptado con LoRA que genera la vista solicitada. El adaptador se distribuye como un checkpoint de 705 MB que se combina con el checkpoint base de LagerNVS General 512 (4,41 GB).

El modelo espera exactamente 8 imágenes RGB de contexto calibradas a 512 × 512, cada una con una matriz de cámara a mundo OpenCV 4 × 4, intrínsecos de píxel [fx, fy, cx, cy] y un escalar de tiempo. Las consultas (queries) especifican la misma información de cámara y tiempo. Los tiempos de contexto y consulta deben normalizarse usando el mismo rango de referencia. Las consultas temporales dinámicas están pensadas para interpolación dentro del rango temporal de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de vistas novedosas en espacio-tiempo: genera una imagen objetivo en una pose de cámara y un instante temporal especificados.
- Modo bullet-time: mantiene el tiempo fijo y varía la cámara.
- Modo de variación temporal: mantiene la cámara fija y varía el tiempo.
- Modo combinado: varía simultáneamente cámara y tiempo.
- Interpolación temporal dentro del rango de referencia.
- Exportación de secuencias de vídeo (PNG por consulta y MP4 opcional con FFmpeg a 24 fps).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Producción de vídeo bullet-time: el modelo permite fijar el tiempo y generar una secuencia de cámaras alrededor de una escena dinámica, lo que resulta útil para efectos de cámara lenta y congelados en postproducción.
- Reconstrucción de escenas dinámicas para realidad aumentada: a partir de 8 observaciones calibradas, se pueden renderizar vistas intermedias en el tiempo para integrar objetos virtuales coherentes con el movimiento real.
- Generación de contenido 4D para entrenamiento de modelos: permite sintetizar vistas temporales adicionales de escenas capturadas, ampliando datasets de vídeo con poses de cámara novedosas.
- Telepresencia y captura volumétrica: con cámaras calibradas alrededor de una escena, el modelo renderiza el punto de vista de un usuario remoto en un instante concreto, sin necesidad de optimización por escena.
- Interpolación de fotogramas en vídeo: al variar el tiempo con cámara fija, el modelo puede generar fotogramas intermedios entre observaciones, útil para aumento de tasa de fotogramas.
- Prototipado de efectos visuales: los artistas pueden especificar consultas de cámara y tiempo en un archivo JSON y obtener renderizados por lotes, lo que agiliza la exploración de planos sin un pipeline de renderizado tradicional.
- Análisis de escenas deportivas o científicas: fijar el tiempo y orbitar la cámara permite revisar un instante crítico desde múltiples ángulos a partir de capturas calibradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo requiere una GPU NVIDIA con soporte BF16. Los checkpoints suman aproximadamente 5,1 GB, por lo que se estima un consumo de VRAM en el entorno de 6-10 GB en BF16, aunque no se confirma en la documentación.
- GPU recomendadas: no se especifican modelos concretos; se indica únicamente una GPU NVIDIA compatible con BF16.
- ¿Cabe en GPU de consumo? No confirmado. Por el tamaño de los checkpoints (5,1 GB) es plausible en GPUs de consumo con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: inferencia mediante el script `inference.py` del repositorio de GitHub (entorno Linux/CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (síntesis de vistas novedosas feed-forward), el modelo base LagerNVS sería el referente más directo, del que AnySpaceTime es un adaptador que añade la dimensión temporal.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AnySpaceTime | no disponible | 8 imágenes 512 × 512 | Apache-2.0 (adaptador) / FAIR Noncommercial (base) | Hugging Face |
| LagerNVS General 512 (base) | no disponible | no disponible | FAIR Noncommercial Research License | Hugging Face |
| Otros modelos de NVS dinámico | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador se distribuye bajo Apache-2.0, pero el modelo base LagerNVS está sujeto a la FAIR Noncommercial Research License, lo que restringe el uso comercial del conjunto.
- La entrada está fija a exactamente 8 imágenes RGB calibradas a 512 × 512; no se admite otro número de vistas ni otra resolución sin adaptación.
- Las consultas temporales dinámicas están pensadas para interpolación dentro del rango temporal de referencia; la extrapolación fuera de ese rango no está garantizada.
- Requiere calibración precisa de cámaras (matriz c2w e intrínsecos) y marcas de tiempo normalizadas con el mismo rango de referencia; errores de calibración degradan la calidad.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni tool calling.
- No se han publicado benchmarks que permitan evaluar su calidad frente a alternativas.
- Riesgo de artefactos en escenas con movimientos no representados en el rango temporal de referencia o con oclusiones complejas (caveat general de modelos de NVS, no confirmado en la documentación).
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/CastlePeak/AnySpaceTime
- Paper en arXiv: https://arxiv.org/abs/2612.04781
- Página del proyecto y demos: https://robotpeak.github.io/AnySpaceTime/
- Código e instrucciones de inferencia: https://github.com/RobotPeak/AnySpaceTime#inference
- Guía de instalación: https://github.com/RobotPeak/AnySpaceTime#installation
- Checkpoint del adaptador: https://huggingface.co/CastlePeak/AnySpaceTime/resolve/main/model.pt?download=true
- Checkpoint base LagerNVS: https://huggingface.co/CastlePeak/AnySpaceTime/resolve/main/lagernvs_general_512/model.pt?download=true
- Licencia del modelo base: https://huggingface.co/CastlePeak/AnySpaceTime/blob/main/lagernvs_general_512/LICENSE
