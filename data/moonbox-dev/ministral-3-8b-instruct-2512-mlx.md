# moonbox-dev/Ministral-3-8B-Instruct-2512-MLX

## Resumen

Ministral 3 8B Instruct 2512 MLX es una compilación cuantizada en formato MLX del modelo Ministral 3 8B Instruct 2512 de Mistral AI, orientada a la ejecución local en Macs con Apple Silicon. El modelo base es un modelo multimodal de tipo image-text-to-text con 8.000 millones de parámetros aproximados (según la nomenclatura del nombre), entrenado para instrucciones y con soporte de visión. Esta compilación la mantiene el usuario moonbox-dev y no es una publicación oficial de Mistral AI.

El repositorio ofrece dos builds cuantizados, en 8 bits y 6 bits, cada uno como una carpeta completa y autónoma para la librería mlx-vlm: pesos en safetensors, `config.json`, tokenizador de Mistral, plantilla de chat y configuración de procesador. La cuantización en 8 bits reduce el modelo a unos 9,9 GB de pesos (frente a los ~16 GB del bf16 original) con una divergencia medida muy baja respecto al original (KL de 0,0007 nats y 98,0 % de acuerdo en top-1). La cuantización en 6 bits ocupa unos 7,75 GB con KL de 0,0033 nats y 95,7 % de acuerdo en top-1.

Su relevancia radica en que permite ejecutar un modelo de 8B con visión y modo instruct en portátiles y equipos de sobremesa Apple Silicon sin depender de la nube, con una pérdida de calidad cuantificada y documentada por el autor de la compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8B (segun nomenclatura del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits y 6 bits (builds MLX); el modelo base esta en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, sharded en 4 ficheros por build) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo multimodal de tipo image-text-to-text, con capacidad de visión, publicado por Mistral AI bajo la familia Ministral 3. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La compilación MLX sí documenta el proceso de cuantización: se generan dos builds (8 bits y 6 bits) y se mide la divergencia respecto al modelo bf16 original mediante KL divergence, acuerdo top-1 y perplejidad. Para 8 bits: KL 0,0007 nats (p95 0,0018), acuerdo top-1 del 98,0 %, perplejidad 15,37 frente a 15,38 del original. Para 6 bits: KL 0,0033 nats (p95 0,0087), acuerdo top-1 del 95,7 %, perplejidad 15,40 frente a 15,38. Cada build incluye pesos, configuración, tokenizador, plantilla de chat y ajustes de procesador para mlx-vlm.

## Capacidades

- Generación de texto e instrucciones en modo chat (modelo Instruct).
- Comprensión de imágenes y texto (pipeline image-text-to-text), con soporte de visión.
- Procesamiento multimodal: entrada de imagen junto con texto.
- Ejecución local en Apple Silicon mediante la librería mlx-vlm.
- Plantilla de chat incluida para conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Otras capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir una imagen y una pregunta en texto y responder en local gracias a la build MLX para mlx-vlm, sin enviar datos a servicios externos.
- Clasificación y descripción de imágenes en flujos de trabajo personales o de pequeña empresa: con 8B de parámetros y cuantización de 8 bits cabe en un Mac con 16 GB de memoria unificada, lo que permite procesar lotes de imágenes por la noche sin coste de API.
- Prototipado de aplicaciones de visión por computador: los desarrolladores pueden integrar el modelo en scripts Python con mlx-vlm para validar ideas de producto (por ejemplo, extracción de información de capturas o documentos) antes de pasar a modelos mayores.
- Análisis de documentos escaneados o capturas de pantalla: el pipeline image-text-to-text permite formular preguntas sobre el contenido visual de un documento y obtener respuestas en texto.
- Automatización de tareas de accesibilidad: generación de descripciones alternativas para imágenes en un catálogo o blog, ejecutándose en local en un equipo Apple Silicon.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de divergencia (KL, acuerdo top-1, perplejidad) para 8 y 6 bits, lo que permite a investigadores medir el impacto de la cuantización en tareas concretas antes de elegir un build.
- Uso educativo y de investigación: al estar bajo licencia Apache 2.0 y ejecutarse en hardware de consumo, es adecuado para experimentos académicos con modelos multimodales sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor de la compilación sí publica métricas de fidelidad de la cuantización respecto al modelo bf16 original:

| Build | KL (nats) | KL p95 | Acuerdo top-1 | Perplejidad (build vs original) |
|---|---|---|---|---|
| 8 bits | 0,0007 | 0,0018 | 98,0 % | 15,37 vs 15,38 |
| 6 bits | 0,0033 | 0,0087 | 95,7 % | 15,40 vs 15,38 |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~9,9 GB de pesos en la build de 8 bits y ~7,75 GB en la de 6 bits, más overhead de contexto y KV cache.
- Hardware objetivo: Macs con Apple Silicon (serie M). El repositorio está etiquetado con `apple-silicon`.
- Cabe en equipos de consumo Apple Silicon con 16 GB o más de memoria unificada; con 6 bits es más holgado en configuraciones de 16 GB.
- No está pensado para GPUs NVIDIA/AMD: la librería mlx-vlm es específica de Apple Silicon.
- Opciones de despliegue: mlx-vlm (librería indicada en la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para esta build.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Instruct 2512 MLX (esta ficha) | 8B | No disponible | Si | Apache 2.0 | Hugging Face, formato MLX para Apple Silicon |
| Ministral 3 8B Instruct 2512 (bf16 original) | 8B | No disponible | Si | Apache 2.0 | Hugging Face, pesos bf16 |
| Otras alternativas de 8B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a su versión cuantizada, ya que la información proporcionada no incluye datos de modelos competidores.

## Limitaciones y advertencias

- La compilación no es una publicación oficial de Mistral AI; el mantenimiento y la validez de los builds dependen de moonbox-dev.
- Solo funciona en Apple Silicon con la librería mlx-vlm; no es portable a GPUs NVIDIA/AMD sin reconversión.
- La cuantización introduce pérdida de calidad medible: en 6 bits el acuerdo top-1 baja al 95,7 % y la KL sube a 0,0033 nats; en tareas sensibles puede ser preferible la build de 8 bits o el bf16 original.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B; no se han publicado evaluaciones específicas de fiabilidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; conviene revisar también la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.
- En producción conviene verificar el hash sha256 de cada fichero (documentado en la model card) para garantizar la integridad de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/Ministral-3-8B-Instruct-2512-MLX
- Modelo base en Hugging Face: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper referenciado en los tags (arxiv:2601.08584): no disponible como enlace directo en la información proporcionada
