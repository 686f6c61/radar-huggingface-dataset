# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw es un checkpoint cuantizado del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización hardware-neutral que permite ejecutar el modelo en GPUs de consumo con 24 GiB de VRAM, como la NVIDIA RTX 3090 (sm_86).

El checkpoint ocupa 21,95 GB con una tasa efectiva de 5,50 bits por peso (bpw) y está dimensionado para un presupuesto de 24 GiB de VRAM con KV cache en q8 y una ventana de contexto objetivo de 32k tokens. El modelo base tiene 30.000 millones de parámetros y soporta la tarea image-text-to-text (entrada de imagen y texto, salida de texto), lo que lo sitúa en la categoría de modelos de visión-lenguaje.

Su relevancia radica en que demuestra la portabilidad de formatos de cuantización alternativos a GGUF o AWQ: el mismo archivo `.fitq` funciona en CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal sin reconversión específica por arquitectura. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura interna no especificados) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k (objetivo de conversion; contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 5,50 bpw, KV cache q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`.fitq`), hardware-neutral |

## Arquitectura y entrenamiento

La arquitectura interna del modelo base no está documentada en la información disponible. Se conoce únicamente que el pipeline es image-text-to-text, lo que implica un modelo multimodal con codificador de imagen y decodificador de lenguaje, aunque no se especifica si emplea atención estándar, atención lineal u otra variante, ni el número de capas o cabezas de atención.

El proceso de cuantización es el elemento técnico destacable: FITQ 1.0 (Fewest-Instruction Trellis Quantization) es un formato determinista y hardware-neutral que asigna los bits según el presupuesto de VRAM, la longitud de contexto y el tipo de KV cache, en lugar de fijar una cuantización por arquitectura de GPU. La conversión se realizó en un servidor con hasta seis Tesla V100-SXM2 (sm_70) mediante un fork público de Volta del proyecto FITQ. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text): el modelo acepta imágenes como entrada junto con texto.
- Razonamiento multimodal sobre contenido visual, aunque no se detallan capacidades específicas de visión (OCR, detección, etc.).
- Ventana de contexto de 32k tokens, adecuada para conversaciones largas y documentos extensos.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingües: no disponibles.
- El modelo base se presenta como "uncensored", lo que implica ausencia de filtros de contenido en la generación, aunque no se detalla el alcance de dicha ausencia.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede recibir capturas de pantalla, diagramas o páginas escaneadas junto con preguntas en texto y generar respuestas, aprovechando la ventana de 32k tokens para incluir contexto extenso.
- Asistentes conversacionales multimodales: en una aplicación de chat que permite adjuntar imágenes, el modelo gestiona turnos múltiples manteniendo el contexto visual y textual dentro de los 32k tokens.
- Descripción y etiquetado de imágenes en pipelines de datos: integrado en un proceso batch que genera descripciones o metadatos para catálogos de imágenes, usando la cuantización de 5,5 bpw para reducir el coste de inferencia.
- Investigación sobre cuantización y formatos portables: el checkpoint sirve como caso de estudio para evaluar FITQ 1.0 frente a GGUF o AWQ en tareas multimodales, dado que el mismo archivo funciona en múltiples arquitecturas CUDA y Metal.
- Despliegue en estaciones de trabajo con una sola GPU: con 24 GiB de VRAM (RTX 3090 o similar), un equipo individual puede ejecutar un modelo de 30B multimodal sin infraestructura de servidor.
- Prototipado de aplicaciones de accesibilidad: generación de descripciones textuales de imágenes para usuarios con discapacidad visual, ejecutándose localmente en hardware de consumo.
- Evaluación de contenido sin filtros en entornos controlados: el carácter "uncensored" del modelo base lo hace útil para investigación sobre sesgos y seguridad en modelos de lenguaje, siempre que se apliquen las salvaguardas correspondientes en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB (presupuesto objetivo de la conversión), con KV cache en q8 y contexto de 32k tokens.
- GPU recomendadas: NVIDIA RTX 3090 (sm_86, referencia del autor); compatible con CUDA sm_70 (V100), sm_80 (A100), sm_86, sm_89 (RTX 40), sm_90 (H100), sm_100, sm_120 (RTX 50) y Apple Metal.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB y modelos con 24 GiB o más; no cabe en GPUs de 16 GB o menos sin reducir contexto o cuantización adicional.
- Opciones de despliegue: runtime FITQ (librería `fitq`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw | 30B | 32k (objetivo) | FITQ 1.0, 5,5 bpw | Apache 2.0 | Hardware-neutral; 24 GiB VRAM; multimodal |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base sin cuantizar; requisitos de VRAM superiores |
| Alternativas multimodales de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo base es "uncensored": pueden generarse contenidos sensibles o inapropiados sin filtros, lo que exige salvaguardas adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación para este checkpoint ni para el modelo base.
- La cuantización a 5,5 bpw introduce pérdida de precisión respecto al modelo base; no se documenta la degradación medida en tareas multimodales.
- Contexto máximo real del modelo base no confirmado: los 32k son el objetivo de la conversión, no necesariamente el límite nativo.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano u otros idiomas.
- El formato FITQ requiere un runtime específico; no es directamente compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita su integración en infraestructuras existentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" puede implicar obligaciones adicionales según la jurisdicción y el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
