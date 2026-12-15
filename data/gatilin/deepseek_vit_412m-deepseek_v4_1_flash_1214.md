# gatilin/deepseek_vit_412m.deepseek_v4_1_flash_1214

## Resumen

Este repositorio contiene el componente visual (ViT) y el aligner extraídos de forma no oficial del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario `gatilin`. Se trata de un encoder de visión de 411.842.560 parámetros (259 tensores) más cuatro tensores `aligner.*` originales, empaquetado para su uso con la librería `timm` como extractor de características de imagen. No incluye pesos de lenguaje, Engram ni DSpark.

El modelo resuelve un problema muy concreto: permitir a desarrolladores e investigadores reutilizar el backbone visual de DeepSeek-V4.1-Flash-1214 de forma aislada, sin cargar el VLM completo. Es relevante porque facilita la experimentación con el encoder visual en tareas de extracción de características, búsqueda por similitud o pipelines multimodales propios, aunque no reproduce el razonamiento multimodal del modelo original.

La extracción se realizó desde la revisión `1589ebaad349c28fa53ee02584ff0b48c1728522` del modelo base, con pesos almacenados en BF16 y validación numérica frente a la implementación upstream (error máximo absoluto de 9,76e-07 en características del backbone y 1,07e-06 en la salida del aligner sobre una imagen real redimensionada). Es un componente de investigación, no un lanzamiento oficial de DeepSeek ni de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con aligner asociado, compatible con timm |
| Parametros totales | 411.842.560 (backbone visual, 259 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa imágenes, no texto) |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16; el modelo timm por defecto usa FP32) |
| Idiomas soportados | no disponible (componente visual, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` para timm; `vision_and_aligner.safetensors` con `vision.*` y `aligner.*` originales) |

## Arquitectura y entrenamiento

El componente es un Vision Transformer de 411.842.560 parámetros con 259 tensores, extraído del modelo base DeepSeek-V4.1-Flash-1214. La conversión renombra las claves de atención visual y MLP al formato timm y reformatea la proyección de parches de `[1024, 588]` a `[1024, 3, 14, 14]`. Los valores de los tensores BF16 se preservan sin modificación; no se realizó ningún entrenamiento adicional durante la extracción.

La dimensión de salida del embedding es 1024 y, según el ejemplo de la model card, a una entrada de 546×546 las características tienen forma `[1, 39, 39, 1024]`. El transform de timm usa un lienzo fijo que puede diferir del procesador adaptativo original del modelo base; el repositorio incluye `image_processor.py` con la referencia upstream. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens de imagen ni si hubo etapas de alineación específicas más allá de los cuatro tensores `aligner.*` incluidos.

## Capacidades

- Extracción de características de imagen mediante backbone ViT compatible con timm (`model(x)` devuelve un embedding de dimensión 1024; `forward_features(x)` devuelve el mapa de características).
- Generación de embeddings de imagen para tareas de similitud, recuperación o clasificación con cabezas posteriores.
- Uso del aligner original (`aligner.*`) para proyectos que necesiten replicar la proyección del componente visual del modelo base.
- Integración directa con el ecosistema timm mediante `timm.create_model('hf-hub:...', pretrained=True)`.
- No incluye capacidades de lenguaje, razonamiento, tool calling, agentes ni generación de texto: es exclusivamente un componente visual.
- No incluye el procesador adaptativo original; el transform de timm aplica un lienzo fijo.

## Casos de uso

- Búsqueda y recuperación de imágenes por similitud: usar el embedding de 1024 dimensiones como vector de índice en un motor vectorial (FAISS, Milvus) para búsqueda visual en catálogos o archivos fotográficos.
- Clasificación de imágenes con cabezas personalizadas: congelar el backbone ViT y entrenar un clasificador ligero encima para dominios específicos (control de calidad industrial, triaje médico de imagen, moderación de contenido).
- Extracción de características para pipelines de visión clásica: sustituir extractores tipo ResNet o CLIP por este ViT cuando se quiera evaluar el backbone de DeepSeek en tareas de detección o segmentación con frameworks que consuman mapas de características `[B, H, W, C]`.
- Investigación de reproducibilidad de VLM: comparar las características del backbone extraído con las del modelo completo para estudiar cómo contribuye el encoder visual al rendimiento multimodal de DeepSeek-V4.1-Flash-1214.
- Destilación o adaptación de modelos visuales: emplear el ViT como profesor o inicialización para modelos más pequeños en tareas de visión, aprovechando que es un componente aislado y ligero (repo de 1,8 GB).
- Prototipado de sistemas multimodales propios: combinar este encoder con un LLM externo y el aligner incluido para construir un pipeline multimodal casero sin depender del VLM completo.
- Validación de conversiones: usar los scripts `validate_vision.py` y `smoke_vision.py` como referencia para verificar extracciones de componentes de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comprobaciones de validación numérica: sobre una imagen real de COCO128 redimensionada a 126×126 con lienzo fijo reducido, el error absoluto máximo fue 9,76e-07 para las características del backbone y 1,07e-06 para la salida del aligner en CPU FP32. Un smoke test sintético a 546×546 produjo características y embeddings finitos. Estas pruebas no evalúan el VLM completo, el preprocesado adaptativo ni el rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él. Como referencia orientativa, un backbone de ~412M parámetros en BF16 ocuparía del orden de 0,8 GB de pesos, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible. Al ser un ViT de tamaño medio, cabría en GPUs de consumo como RTX 3090 o RTX 4090 en FP16/BF16, pero no hay datos publicados de latencia ni throughput.
- Cabe en consumer GPU: previsiblemente sí en GPUs con 8 GB o más en BF16/FP16, aunque no está verificado en la información disponible.
- Opciones de despliegue: timm (vía `hf-hub`), PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder visual aislado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros encoders visuales (como ViT-L/14 de CLIP, SigLIP o DINOv2) ni datos de rendimiento que permitan una comparación rigurosa. El único punto de comparación mencionado es la release anterior 1017 del mismo componente, donde 20 de 20 rangos de bytes muestreados difirieron, sin que ello constituya una evaluación de rendimiento.

## Limitaciones y advertencias

- Es una extracción no oficial: no es un lanzamiento de DeepSeek ni de timm, y el autor lo declara explícitamente.
- No incluye pesos de lenguaje, Engram ni DSpark; el backbone aislado no reproduce el razonamiento multimodal del modelo completo.
- El transform de timm usa un lienzo fijo y puede diferir del procesador adaptativo original; hay que revisar `image_processor.py` si se necesita fidelidad al preprocesado upstream.
- La validación numérica se hizo con cuatro entradas sintéticas y una imagen real redimensionada a 126×126, no con el procesador adaptativo original; no se evaluó el rendimiento en tareas.
- Los shards originales completos no se descargaron ni hashearon de forma independiente; solo se verificaron rangos de bytes seleccionados frente al espejo de ModelScope.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia MIT, con el `LICENSE` upstream incluido; conviene revisar las condiciones del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- Riesgo de alucinación y sesgos: no aplica directamente al ser un encoder visual, pero los sesgos del dataset de entrenamiento original del modelo base no están documentados en esta información.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/deepseek_vit_412m.deepseek_v4_1_flash_1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
