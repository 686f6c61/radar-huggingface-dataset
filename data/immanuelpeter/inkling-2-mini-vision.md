# immanuelpeter/Inkling-2-Mini-Vision

## Resumen

Inkling-2-Mini-Vision es un paquete de pesos que extrae la torre de visión (vision tower) y el proyector del modelo multimodal Inkling 2 Mini, desarrollado por Thinking Machines. El repositorio lo publica el usuario immanuelpeter y su función es aislar el codificador de percepción visual para poder reutilizarlo como extractor de características de imagen, sin necesidad de cargar el modelo lingüístico completo. Está pensado para tareas de image-feature-extraction y como componente de percepción en pipelines multimodales.

La torre se inicializó a partir de PE-Lang L de Meta (un ViT con patch size 14 y resolución 448 en su versión original) y posteriormente se coentrenó junto al modelo de lenguaje de Inkling 2 Mini, por lo que sus pesos difieren tanto de PE-Lang L como de la variante Inkling-2-Small-Vision. El paquete incluye únicamente 422 tensores repartidos entre la torre y el proyector, con un total de 292.041.728 parámetros y un peso de repositorio de 0,6 GB en safetensors.

Su relevancia actual radica en que permite reutilizar el codificador visual de un modelo multimodal moderno de forma aislada y con licencia Apache-2.0, lo que facilita integrarlo en sistemas propios de búsqueda visual, indexación o preprocesado multimodal sin arrastrar el coste computacional del decodificador de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (timm) con 2D RoPE, exact GELU y LayerScale; torre + proyector |
| Parametros totales | 292.041.728 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución nativa de 640 px según la model card |
| Tipos de cuantizacion | no disponible (pesos exportados en BF16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors y projector.safetensors) |

## Arquitectura y entrenamiento

La torre consta de 23 bloques transformer con dimensión oculta de 1024, 16 cabezas de atención, patch size de 20 y RoPE bidimensional, con activación GELU exacta y LayerScale. Tras la torre se aplica una compresión de tokens mediante agrupación espacial 2x2 (sin parámetros aprendidos) que reduce la secuencia a 4096 dimensiones por token fusionado. El proyector es un MLP sin sesgos compuesto por `Linear(4096, 4096)`, GELU exacto y `Linear(4096, 2304)`. A 640 px de resolución, la torre produce 1024 tokens de 1024 dimensiones, que se fusionan en 256 tokens de 4096 dimensiones y se proyectan a 256 tokens de 2304 dimensiones.

El entrenamiento consistió en un coentrenamiento de la torre junto al modelo de lenguaje Inkling 2 Mini, partiendo de los pesos de PE-Lang L de Meta. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card documenta una verificación de paridad que compara los 422 tensores con el modelo padre fijado mediante `torch.equal`, confirma que difieren de PE-Lang L y de Inkling 2 Small, y valida las salidas de forward contra la referencia de vLLM.

## Capacidades

- Extracción de características de imagen (image-feature-extraction) mediante la torre ViT.
- Generación de embeddings visuales fusionados y proyectados a 2304 dimensiones, listos para alimentar un decodificador multimodal.
- Codificación de parches con RoPE 2D, adecuada para imágenes de resolución variable hasta la resolución nativa de 640 px.
- Compresión espacial 2x2 que reduce el número de tokens sin parámetros adicionales.
- Integración como componente de percepción en arquitecturas visión-lenguaje.
- No incluye generación de texto, razonamiento, código, matemáticas ni tool calling: es exclusivamente un codificador visual.
- No dispone de capacidades multilingües ni de agentes.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: los embeddings de 2304 dimensiones por token fusionado permiten indexar imágenes en un motor vectorial y recuperar vecinos por similitud, reutilizando solo la torre y el proyector.
- Preprocesado para pipelines visión-lenguaje: el paquete entrega exactamente la representación que espera el decodificador de Inkling 2 Mini, por lo que sirve para reconstruir o depurar la rama visual de ese modelo en entornos propios.
- Clasificación y etiquetado de imágenes por transferencia: congelando la torre y entrenando una cabeza lineal sobre los 256 tokens proyectados se obtiene un clasificador ligero para dominios específicos.
- Detección de duplicados y near-duplicates en catálogos: la comparación de embeddings permite agrupar imágenes casi idénticas en lotes grandes sin coste de decodificador.
- Moderación de contenido visual: extracción de características para alimentar clasificadores de contenido sensible en un pipeline de revisión previa.
- Investigación en interpretabilidad multimodal: al aislar la torre y el proyector con paridad verificada frente al modelo padre, se pueden estudiar las representaciones visuales sin cargar el modelo completo.
- Extracción de características por lotes en servidores modestos: con 292 M de parámetros y 0,6 GB de pesos, la torre cabe en una GPU de consumo y permite procesar lotes de imágenes con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 292 M de parámetros ocupan aproximadamente 0,6 GB de pesos, más activaciones; en la práctica cabe holgadamente en 4-8 GB de VRAM según el tamaño del lote y la resolución.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; para lotes grandes o mayor resolución, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, incluso con cuantización a FP16 o BF16.
- Opciones de despliegue: timm para carga directa de la torre, vLLM para la referencia de forward del modelo multimodal, y exportación a ONNX o TensorRT para servir la extracción de características.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Vision | 292 M | 640 px nativo | Extraccion de caracteristicas visuales | Apache-2.0 | Hugging Face (este repo) |
| PE-Lang L (Meta) | no disponible en la informacion | 448 px en su version timm | Vision backbone | no disponible en la informacion | Hugging Face (facebook/vit_pe_lang_large_patch14_448_timm) |
| Inkling-2-Small-Vision | no disponible en la informacion | no disponible | Extraccion de caracteristicas visuales | no disponible en la informacion | Hugging Face (immanuelpeter/Inkling-2-Small-Vision) |

## Limitaciones y advertencias

- Es exclusivamente un codificador visual: no genera texto ni razona; su uso requiere un decodificador o una cabeza de tarea aguas abajo.
- La resolución nativa documentada es de 640 px; usarlo a resoluciones muy distintas puede degradar la calidad de las características.
- No se documentan sesgos del dataset de coentrenamiento ni evaluación de robustez ante dominios visuales distintos del original.
- Riesgo de alucinación no aplica directamente al no generar texto, pero los embeddings pueden producir falsos positivos en tareas de recuperación o clasificación.
- La licencia Apache-2.0 se hereda de la model card del modelo fuente; conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de un uso comercial.
- El repositorio tiene muy poca tracción (202 descargas y 1 like en el momento de la consulta), por lo que la validación comunitaria es escasa.
- La paridad se verificó contra el modelo padre fijado y la referencia de vLLM, pero no se publican métricas de calidad en tareas downstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/Inkling-2-Mini-Vision
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- PE-Lang L de Meta: https://huggingface.co/facebook/vit_pe_lang_large_patch14_448_timm
- Inkling-2-Small-Vision: https://huggingface.co/immanuelpeter/Inkling-2-Small-Vision
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/pe.py
- Script de exportación: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/pe.py
- Referencia de forward en vLLM: https://github.com/vllm-project/vllm/pull/67325
