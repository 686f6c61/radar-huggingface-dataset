# g-oQ/Muse-Glimmer-1.5-30B-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-oQ8e es una cuantización de precisión mixta del modelo base Muse-Glimmer-1.5-30B (publicado por meta-models), generada por el usuario g-oQ mediante la herramienta oQ de oMLX v0.8.7. El checkpoint está empaquetado en formato MLX, pensado para ejecución en Apple Silicon, y combina capas en 8 bits afines con grupo de 64 y capas conservadas en BF16.

El modelo base es un modelo multimodal de 30B de parámetros (29,777B lógicos en esta cuantización), con un componente de lenguaje de 27,855B y un componente de visión de 1,922B. La cuantización logra un promedio efectivo de 8,984 bits por peso, con un 93,541% de los pesos en 8 bits y un 6,459% en BF16, lo que reduce el almacenamiento total a 31,144 GiB (33,441 GB) frente a los ~60 GB que ocuparía el modelo en BF16.

Su relevancia radica en que permite desplegar un modelo multimodal de 30B en equipos con memoria unificada de 32-64 GB (Mac Studio, MacBook Pro de gama alta) con una pérdida de precisión mínima, ya que la mayor parte de los pesos mantiene 8 bits y solo una fracción pequeña se preserva en BF16. La información pública disponible sobre el modelo base y esta cuantización es muy limitada: no se detallan licencia, idiomas, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de lenguaje y componente de visión) |
| Parametros totales | 29,777B lógicos (27,855B lenguaje + 1,922B visión) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: 8 bits afines con grupo de 64 (93,541% de pesos) + BF16 (6,459%); promedio efectivo 8,984 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Tamano del repositorio | 33,441 GB / 31,144 GiB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Herramienta de cuantizacion | oQ (oMLX v0.8.7) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la documentación disponible. La model card de la cuantización confirma que el modelo es multimodal: el desglose de almacenamiento distingue un componente de lenguaje (27,855B parámetros lógicos, 27,564 GiB en disco) y un componente de visión (1,922B parámetros lógicos, 3,580 GiB en disco). No se especifica si el componente de lenguaje es un transformer denso, un MoE o una arquitectura híbrida.

Tampoco hay datos sobre el proceso de entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación. La única información técnica disponible se refiere al proceso de cuantización: oQ aplica cuantización de precisión mixta con cuantización afín de 8 bits y grupo de 64 a la mayoría de las matrices, dejando un 6,459% de los pesos (1,923B) en BF16, presumiblemente capas sensibles a la cuantización. El checkpoint fue re-cuantizado el 2026-12-20 con oMLX v0.8.7.

## Capacidades

- Generación de texto y razonamiento: el componente de lenguaje de 27,855B parámetros soporta tareas generativas estándar, aunque no hay documentación específica de sus capacidades.
- Procesamiento de visión: el componente de visión de 1,922B parámetros indica soporte multimodal (imagen + texto), aunque no se detallan tareas concretas (VQA, OCR, captioning, etc.).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: el formato MLX y el tamaño de 31,144 GiB permiten ejecutar el modelo en Mac Studio con 64 GB de memoria unificada o MacBook Pro con 48-64 GB, usando la librería `mlx` o `mlx-lm` para tareas de generación de texto e imagen a texto sin depender de la nube.
- Prototipado de aplicaciones de visión por computador: el componente de visión de 1,922B parámetros permite experimentar con pipelines de descripción de imágenes, respuesta a preguntas visuales o extracción de información de documentos en entornos de desarrollo locales.
- Evaluación de cuantizaciones: este checkpoint sirve como referencia para comparar el impacto de la cuantización oQ de 8 bits frente al modelo base en BF16, midiendo degradación en tareas de lenguaje y visión.
- Investigación en eficiencia de memoria: el desglose de bits por componente (lenguaje vs. visión) permite estudiar qué partes del modelo son más sensibles a la cuantización y diseñar esquemas de precisión mixta más agresivos.
- Despliegue en entornos con restricciones de memoria: para aplicaciones que requieren un modelo de 30B multimodal pero solo disponen de 32-48 GB de memoria unificada, esta cuantización reduce el espacio a 31,144 GiB con una pérdida mínima de precisión (8,984 bits/peso promedio).
- Generación de código y asistencia técnica local: si el modelo base tiene capacidades de código (no confirmadas), la cuantización permitiría usarlo como asistente de programación en local con MLX, integrado en editores o scripts de línea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~31,144 GiB solo para los pesos; con overhead de KV cache y activaciones, se recomienda un mínimo de 36-40 GB de memoria unificada para contexto corto y 48-64 GB para contextos más largos (la longitud de contexto no está documentada).
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Ultra, M3 Ultra, M4 Max con 48-64 GB o más). El formato MLX no está pensado para GPUs NVIDIA/AMD.
- ¿Cabe en GPU consumer? En Apple Silicon de gama alta sí (Mac Studio 64 GB, MacBook Pro 48-64 GB). En GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe en este formato; requeriría una cuantización GGUF de 4-5 bits para caber en 24 GB.
- Opciones de despliegue: librería `mlx` y `mlx-lm` (Apple), servidores compatibles con MLX como `mlx_lm.server`. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base Muse-Glimmer-1.5-30B ni sobre sus alternativas directas para establecer una comparativa fiable. Como referencia estructural, esta cuantización se puede comparar con otras cuantizaciones del mismo modelo base (por ejemplo, versiones de 4 o 6 bits de oQ o de otras herramientas), pero no se han encontrado datos publicados de esas variantes.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ8e (este) | 29,777B lógicos | no disponible | no disponible | MLX (safetensors) | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | no disponible | no disponible | Hugging Face (meta-models) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no cuantificado; al ser un modelo generativo de 30B, es esperable un riesgo de alucinación similar al de otros modelos de su tamaño, pero no hay datos publicados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas o idiomas específicos.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información proporcionada; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) y la del propio checkpoint.
- Compatibilidad de plataforma: el formato MLX solo funciona en Apple Silicon; no se puede ejecutar en GPUs NVIDIA/AMD sin conversión a otro formato (GGUF, safetensors estándar).
- Madurez del checkpoint: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-20); no hay evidencia de validación por parte de la comunidad.
- Cuantización: aunque el promedio de 8,984 bits/peso es alto, el 6,459% de los pesos en BF16 y el 93,541% en 8 bits pueden introducir degradaciones menores en tareas sensibles a la precisión numérica; no se han publicado evaluaciones comparativas frente al modelo base.
- Fecha de creación futura: el checkpoint está fechado en 2026-12-20, lo que puede indicar una fecha de sistema errónea o un artefacto de publicación; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/g-oQ/Muse-Glimmer-1.5-30B-oQ8e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
