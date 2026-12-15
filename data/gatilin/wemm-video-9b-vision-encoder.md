# gatilin/wemm-video-9b-vision-encoder

## Resumen

`gatilin/wemm-video-9b-vision-encoder` es un export de investigación que extrae únicamente el componente visual (torre de visión) del modelo multimodal `tencent/WeMM-Video-9B`, publicado por el usuario `gatilin` en Hugging Face. No es un modelo completo: contiene solo los tensores `model.visual.*` del modelo original, es decir, la torre de visión de 27 capas, el embedder de parches de píxeles y el merger espacial, con 456.010.480 parámetros en BF16. Se excluyen explícitamente el codificador de audio, el modelo de lenguaje y las capacidades de chat audio-vídeo.

La relevancia de este export es de análisis e investigación: permite inspeccionar y reutilizar aisladamente el codificador visual de WeMM-Video-9B sin cargar el modelo completo de 9B parámetros. El autor documenta que los pesos visuales son byte-idénticos a los de Qwen3.5-9B y VGR-Searcher-9B en las revisiones comparadas, lo que convierte a este repo en una referencia útil para estudiar la diversidad de modelos multimodales construidos sobre una misma base visual.

El pipeline declarado es `image-feature-extraction` y la licencia es Apache-2.0, heredada del modelo original de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de visión tipo transformer (27 capas, 16 cabezas de atención, ancho oculto 1152) con pixel patch embedder y merger espacial |
| Parametros totales | 456.010.480 (solo componente visual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos exportados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (es un codificador visual, no genera texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (333 tensores BF16) |

## Arquitectura y entrenamiento

El componente exportado corresponde a `model.visual.*` de `tencent/WeMM-Video-9B`, revisión `c72d71171d1144f3b87195d2a349cea634e58e36`. Incluye una torre de visión de 27 capas con 16 cabezas de atención y ancho oculto de 1152, un embedder de parches de píxeles y un merger espacial cuya salida tiene anchura 4096 (la dimensión que alimentaría al modelo de lenguaje en el modelo completo). El export conserva claves, formas, dtype y valores de los tensores. Se excluyen el codificador de audio, el modelo de lenguaje, la sincronización y el chat audio-vídeo completo.

El autor indica que la torre de 9B tiene distinta anchura y profundidad que las torres de WeMM-Video 2B y 4B publicadas previamente: sus 297 nombres de tensor comunes tienen formas distintas respecto a 2B y hay 36 tensores adicionales. También documenta que, en las revisiones comparadas, los 333 tensores visuales correspondientes son byte-idénticos entre Qwen3.5-9B, VGR-Searcher-9B y WeMM-Video-9B, lo que sugiere un conjunto de pesos visuales compartido. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO en este export.

## Capacidades

- Extracción de características de imagen: el pipeline declarado es `image-feature-extraction`.
- Codificación visual con torre de 27 capas y merger espacial que produce representaciones de anchura 4096.
- Procesamiento de parches de píxeles mediante el pixel patch embedder incluido.
- Carga estricta de tensores visuales mediante `component.py`, que instancia la implementación oficial en `native_source/`.
- Configuración de preprocesado conservada en `preprocessor_config.json` y `source_config.json`.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de pensamiento.
- No incluye visión-lenguaje de extremo a extremo, audio ni chat audio-vídeo.

## Casos de uso

- Análisis de diversidad de modelos multimodales: comparar los pesos visuales de este export con los de Qwen3.5-9B y VGR-Searcher-9B para estudiar si comparten base visual y en qué difieren sus comportamientos de tarea, tal como documenta el autor en el análisis de tensores.
- Investigación de arquitecturas de codificadores visuales: inspeccionar la torre de 27 capas, el patch embedder y el merger espacial de forma aislada sin cargar el modelo completo de 9B parámetros.
- Extracción de features para pipelines de visión por computador: usar el codificador como extractor de representaciones de imagen de anchura 4096 en tareas downstream (clasificación, recuperación, clustering) cuando se necesite una torre visual preentrenada.
- Validación y auditoría de exports: reproducir las comprobaciones del autor (forwards FP32 en CPU con imágenes COCO redimensionadas a 224×224, comparación de atención explícita frente a SDPA en capas primera, media y final) para verificar la integridad del export.
- Base para experimentos de adaptación visual: congelar o afinar la torre visual exportada en tareas específicas de imagen, aprovechando que los pesos están en safetensors y la licencia Apache-2.0 permite uso comercial.
- Estudio de reutilización de componentes en modelos multimodales: analizar cómo un mismo conjunto de pesos visuales se integra en modelos con distintos objetivos (WeMM-Video, VGR-Searcher, Qwen3.5-9B) y qué implica para el diseño de sistemas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta validaciones de integridad: dos imágenes COCO reales redimensionadas a 224×224 (por debajo del mínimo del procesador original) pasaron forwards visuales estrictos en FP32 sobre CPU, y la atención explícita coincidió con SDPA en las capas primera, media y final. El propio autor advierte que esto no valida audio, rendimiento vídeo-lenguaje ni calidad de tarea de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16 para los 456 millones de parámetros (el tamaño del repo es de 0,9 GB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el export se validó en CPU en FP32, por lo que también es viable sin GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) con margen amplio.
- Opciones de despliegue: carga mediante `component.py` con la implementación oficial en `native_source/`; al ser safetensors, es compatible con librerías estándar de carga de tensores. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/wemm-video-9b-vision-encoder | 456 M (solo torre visual) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face |
| tencent/WeMM-Video-9B | 9B (modelo completo) | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (torre visual) | Pesos visuales byte-idénticos según el autor | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| VGR-Searcher-9B (torre visual) | Pesos visuales byte-idénticos según el autor | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa relevante es con el modelo completo `tencent/WeMM-Video-9B` (del que este export es un subconjunto) y con los modelos cuyos pesos visuales el autor identifica como byte-idénticos (Qwen3.5-9B y VGR-Searcher-9B). No se dispone de datos de rendimiento de ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: carece de modelo de lenguaje, codificador de audio, sincronización y chat audio-vídeo; no puede generar texto ni responder preguntas.
- El autor advierte explícitamente que las validaciones realizadas no validan audio, rendimiento vídeo-lenguaje ni calidad de tarea de extremo a extremo.
- Los forwards de validación se hicieron con imágenes de 224×224, por debajo del mínimo del procesador original; no se documenta el comportamiento con resoluciones de entrada estándar.
- No se han publicado benchmarks ni evaluaciones de calidad de las representaciones extraídas.
- Los pesos visuales son byte-idénticos a los de Qwen3.5-9B y VGR-Searcher-9B en las revisiones comparadas, lo que limita su valor como fuente independiente para análisis de diversidad; el propio autor lo señala.
- La torre de 9B tiene formas de tensor distintas a las de WeMM-Video 2B y 4B, por lo que no es intercambiable con esas versiones.
- La licencia Apache-2.0 permite uso comercial, pero debe preservarse la atribución y los avisos del modelo original de Tencent.
- El autor indica que los shards completos del código fuente no se descargaron ni hashearon de forma independiente; la verificación se hizo contra la caché de rangos del mirror de ModelScope.
- Riesgo de alucinación y sesgos: no aplica directamente al ser un codificador visual, pero no se documentan sesgos de las representaciones aprendidas.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/wemm-video-9b-vision-encoder
- Modelo base: https://huggingface.co/tencent/WeMM-Video-9B
- Análisis de comparación de tensores e imágenes emparejadas: https://huggingface.co/gatilin/ideogram-4.6-dev-dit/tree/main/attention_diagnostic/coco32_multimodel
