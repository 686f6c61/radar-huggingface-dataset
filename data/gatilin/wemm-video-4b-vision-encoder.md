# gatilin/wemm-video-4b-vision-encoder

## Resumen

WeMM-Video-4B Vision Encoder es un export de investigación publicado por el usuario gatilin que contiene exclusivamente el torre de visión del modelo multimodal tencent/WeMM-Video-4B. No se trata de un modelo completo, sino de un componente extraído: incluye los 297 tensores BF16 correspondientes a `model.visual.*`, es decir, el codificador visual de 24 capas, el embedder de parches de píxeles y el merger espacial, con un total de 333.514.240 parámetros. Quedan excluidos el codificador de audio, el modelo de lenguaje, el módulo de sincronización y la funcionalidad completa de chat audio-vídeo.

El interés de este artefacto es acotado pero técnico: permite reutilizar el torre visual de WeMM-Video-4B de forma aislada para extracción de características de imagen, investigación de representaciones visuales o verificación de pesos, sin arrastrar el resto del pipeline multimodal. La model card documenta que las claves, formas, dtype y valores de los tensores se han preservado respecto a la revisión `abcbb4422b76a2a673a9ca73de1f297ae663ae6a` del modelo original.

El modelo se publica bajo licencia Apache-2.0 heredada del upstream y se distribuye en formato safetensors con un tamaño de repositorio de 0,7 GB. No es un modelo generativo: su pipeline declarado es `image-feature-extraction` y no dispone de idiomas soportados ni de benchmarks de tarea publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (torre visual de 24 capas) con patch embedder y merger espacial, componente extraído de tencent/WeMM-Video-4B |
| Parametros totales | 333.514.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (297 tensores BF16) |

Datos adicionales de la arquitectura: 16 cabezas de atención, anchura oculta de 1024 y anchura de salida del merger de 2560.

## Arquitectura y entrenamiento

El componente es la torre visual de un modelo multimodal mayor, WeMM-Video-4B, de Tencent. Consta de 24 capas transformer con 16 cabezas de atención y dimensión oculta de 1024, precedidas por un embedder de parches de píxeles y seguidas por un merger espacial que proyecta a una anchura de 2560. El export conserva únicamente los tensores `model.visual.*` en BF16, manteniendo claves, formas y valores idénticos a la fuente fijada.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo etapas de alineación (RLHF/DPO) en la información proporcionada. La model card indica que el código original se verificó byte a byte contra la fuente de Hugging Face fijada y que los metadatos LFS de los shards coincidieron con el espejo oficial de WeChat-Vision en ModelScope; sin embargo, los shards completos de la fuente no se descargaron ni hashearon de forma independiente. La validación realizada consistió en dos imágenes reales de COCO redimensionadas a 224×224 (por debajo del mínimo del procesador original) que pasaron forwards visuales estrictos en FP32 sobre CPU, con coincidencia explícita de atención frente a SDPA en las capas primera, intermedia y final.

## Capacidades

- Extracción de características visuales a partir de imágenes, con salida de representaciones de anchura 2560 tras el merger espacial.
- Procesamiento de parches de imagen mediante el patch embedder incluido.
- Forward visual en FP32 sobre CPU validado con imágenes de 224×224.
- No incluye generación de texto, razonamiento, código ni matemáticas: el modelo de lenguaje está excluido del export.
- No incluye capacidades de audio ni de chat audio-vídeo.
- No incluye tool calling ni function calling.
- No incluye soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el componente no procesa texto).
- Capacidad especial: verificación de igualdad exacta de pesos frente a WePocket 4B, con 26 tensores exactamente iguales y 271 tensores de misma forma pero distintos; se trata de una prueba de igualdad de pesos, no de similitud de representaciones.

## Casos de uso

- Extracción de embeddings visuales para sistemas de búsqueda o recuperación de imágenes: el torre visual puede alimentar un índice vectorial con representaciones de 2560 dimensiones, útil en pipelines de búsqueda multimodal donde solo se necesita el codificador.
- Investigación de representaciones visuales: permite estudiar las activaciones de las 24 capas y del merger sin cargar el modelo multimodal completo, reduciendo el consumo de memoria y simplificando el análisis por capas.
- Verificación y auditoría de pesos: el export conserva claves, formas y valores, por lo que sirve para comprobar la integridad de un checkpoint frente a la fuente original o frente a otros exports como WePocket 4B.
- Prototipado de clasificadores o detectores sobre características congeladas: se puede congelar el torre y entrenar una cabeza ligera para tareas de visión específicas, aprovechando que el componente es pequeño (0,7 GB) y cabe en hardware modesto.
- Evaluación de preprocesado de imagen: al incluir `preprocessor_config.json` y `source_config.json`, permite probar resoluciones y normalizaciones distintas y medir su efecto en las características extraídas.
- Reproducibilidad de experimentos multimodales: al fijar una revisión concreta y validar forwards en CPU, facilita la replicación de experimentos que dependan del codificador visual de WeMM-Video-4B sin depender del resto del pipeline.
- Integración en pipelines de visión por componentes: en arquitecturas donde el codificador visual se combina con un LLM propio, este export proporciona la pieza visual de forma aislada y con licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta validaciones de integridad: forwards visuales en FP32 sobre CPU con dos imágenes COCO de 224×224 y coincidencia de atención explícita frente a SDPA en las capas primera, intermedia y final. No se aportan métricas de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el componente tiene 333.514.240 parámetros en BF16, lo que supone aproximadamente 0,67 GB de pesos; en FP32 serían unos 1,33 GB. La VRAM total dependerá del tamaño de lote y de la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre puede alojar los pesos; para lotes grandes o resoluciones altas se recomiendan GPUs con 8 GB o más, como RTX 3060, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna con 4 GB o más de VRAM, e incluso en CPU para inferencia en FP32, como se validó en la model card.
- Opciones de despliegue: al ser un componente extraído con código propio (`component.py` y `native_source/`), el despliegue requiere cargar los tensores con la implementación oficial incluida; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos completos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/wemm-video-4b-vision-encoder | 333.514.240 | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, 43 descargas |
| tencent/WeMM-Video-4B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo completo multimodal) |
| WePocket 4B | no disponible | no disponible | no disponible | no disponible | comparado en la model card: 26 tensores iguales y 271 distintos |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo completo: carece de modelo de lenguaje, codificador de audio, módulo de sincronización y chat audio-vídeo, por lo que no puede usarse para generación ni para tareas multimodales de extremo a extremo.
- La validación documentada se limita a dos imágenes COCO de 224×224 en FP32 sobre CPU; no se valida el rendimiento en vídeo, en tareas de lenguaje visual ni la calidad final de tarea.
- Los shards completos de la fuente no se descargaron ni hashearon de forma independiente; la verificación se apoya en metadatos LFS y en la comparación de payloads contra la caché del espejo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma, al no incluir componentes de texto.
- La licencia Apache-2.0 permite uso comercial, pero exige preservar la atribución y los avisos de la fuente original; se incluye el LICENSE original.
- El uso en producción requiere integrar el componente con el resto de un pipeline propio y validar el comportamiento en el dominio concreto, dado que no hay benchmarks de tarea publicados.
- El número de descargas (43) y de likes (0) es bajo, lo que sugiere poca validación comunitaria del export.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/wemm-video-4b-vision-encoder
- Modelo base: https://huggingface.co/tencent/WeMM-Video-4B
- Revisión fijada del modelo base: `abcbb4422b76a2a673a9ca73de1f297ae663ae6a`
