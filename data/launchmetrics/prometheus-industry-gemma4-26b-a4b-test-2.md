# Launchmetrics/Prometheus-industry-gemma4-26B-A4B-TEST-2

## Resumen

Prometheus-industry-gemma4-26B-A4B-TEST-2 es un ajuste fino (finetune) del modelo multimodal Gemma 4 26B A4B instruct de Google, publicado por Launchmetrics, empresa especializada en herramientas de medición de rendimiento de marca para los sectores de moda, lujo y belleza. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del modelo base, con aproximadamente 25.800 millones de parámetros totales y unos 4.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos dispersos de gran capacidad pero coste de inferencia contenido.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de un artefacto marcado explícitamente como "TEST" por su autor, con cero descargas y cero interacciones en el momento de la consulta, y una model card mínima que no documenta el dataset de ajuste fino, el procedimiento de entrenamiento ni los resultados obtenidos. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según declara el propio autor.

El modelo hereda la licencia Apache 2.0 del modelo base y está orientado a tareas de imagen-a-texto y generación de texto conversacional, con soporte declarado únicamente para inglés. Cualquier evaluación de su calidad real requeriría pruebas propias, ya que no se han publicado benchmarks ni detalles del proceso de especialización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), heredada de Gemma 4 26B A4B |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones (según la nomenclatura A4B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original; el modelo base admite cuantizaciones habituales vía Unsloth/GGUF, no documentadas aquí) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint unsloth/gemma-4-26B-A4B-it, que a su vez es una versión del Gemma 4 26B A4B instruct de Google. La arquitectura subyacente es un transformer con capas Mixture-of-Experts: el modelo contiene 25,8 mil millones de parámetros totales pero activa aproximadamente 4 mil millones por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, por lo que el modelo conserva la capacidad multimodal de entrada (imagen y texto) del modelo base.

El entrenamiento de ajuste fino se realizó con Unsloth y TRL, según la model card, que indica que el proceso fue "2x más rápido" gracias a Unsloth. No se especifica el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF o DPO, ni si se congelaron capas o se entrenaron adaptadores. Tampoco se documenta ninguna innovación técnica propia del ajuste. La información disponible sobre el entrenamiento es, por tanto, mínima.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct base.
- Procesamiento de entradas multimodal imagen-texto (pipeline image-text-to-text), con capacidad de describir o razonar sobre imágenes.
- Razonamiento y respuesta a instrucciones, asumiendo las capacidades del Gemma 4 26B A4B instruct original.
- Soporte de tool calling y function calling: no documentado en la model card; probablemente heredado del modelo base, pero no confirmado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base podría tener mayor cobertura.
- Modo thinking u otras capacidades especiales: no documentado.

## Casos de uso

- Análisis de imágenes de producto en moda y belleza: el modelo puede recibir una imagen de una prenda o campaña y generar texto descriptivo o clasificatorio, aprovechando su pipeline image-text-to-text y el contexto de especialización de Launchmetrics en el sector.
- Generación de descripciones de catálogo: dado que el ajuste proviene de una empresa de medición de marca en moda, es plausible su uso para redactar fichas de producto a partir de imágenes, aunque la ausencia de documentación impide confirmar la calidad.
- Asistencia conversacional en inglés para equipos internos: el modelo puede gestionar diálogos multi-turno en inglés, condicionado a la longitud de contexto del modelo base (no documentada).
- Prototipado de clasificación de contenido visual: útil en entornos de prueba para etiquetar imágenes de campañas o eventos, siempre que se valide su precisión con datos propios.
- Extracción de información de material visual: potencial uso en la identificación de elementos de branding en imágenes, alineado con el negocio de Launchmetrics.
- Experimentación en investigación: al ser un artefacto de prueba con licencia Apache 2.0, sirve como punto de partida para estudiar ajustes finos de Gemma 4 con Unsloth, sin garantías de robustez en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parámetros en safetensors (aproximadamente 51,6 GB en fp16/bf16), se necesitan al menos 52 GB de VRAM para cargar los pesos sin cuantizar, más memoria para el contexto y activaciones.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cuantización a 8 bits: aproximadamente 26 GB de VRAM, viable en una RTX 4090 (24 GB) solo con cuantización más agresiva o con offloading.
- Cuantización a 4 bits: aproximadamente 13-15 GB, cabe en RTX 4090, RTX 3090 y GPUs consumer de 16 GB o más, siempre que se genere el checkpoint cuantizado (no incluido en el repo).
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (etiqueta presente), y potencialmente vLLM o llama.cpp tras conversión, aunque no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prometheus-industry-gemma4-26B-A4B-TEST-2 | 25,8 B | ~4 B (MoE) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Gemma 4 26B A4B instruct (modelo base) | 25,8 B | ~4 B (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Modelos densos de ~27B (referencia genérica) | ~27 B | 27 B | variable | variable | variable |

La comparación se limita al modelo base, ya que no se dispone de datos de rendimiento del ajuste ni de alternativas documentadas en la información proporcionada. No se dispone de benchmarks comparativos.

## Limitaciones y advertencias

- Artefacto marcado como "TEST" por el autor: no hay garantía de calidad, estabilidad ni idoneidad para producción.
- Cero descargas y cero interacciones en Hugging Face: no existe validación por parte de la comunidad.
- Model card mínima: no se documenta el dataset de ajuste, el número de tokens, la metodología ni los resultados, lo que impide evaluar sesgos introducidos.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni evaluación, el riesgo es desconocido y potencialmente alto en dominios especializados.
- Idioma: solo se declara inglés, lo que limita su uso en castellano u otros idiomas sin evaluación adicional.
- Longitud de contexto no documentada: restringe la planificación de aplicaciones con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base de Google y de los datos de ajuste, no documentados.
- Sin información sobre el proceso de alineación (RLHF/DPO) del ajuste: el comportamiento conversacional puede diferir del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Launchmetrics/Prometheus-industry-gemma4-26B-A4B-TEST-2
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Launchmetrics (sitio corporativo): https://www.launchmetrics.com/
- Launchmetrics Korea: https://launchmetrics.kr/en
