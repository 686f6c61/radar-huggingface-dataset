# c1q/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado en el repositorio `c1q/Qwen3.8-27B` de Hugging Face bajo licencia Apache 2.0. Según la model card, se presenta como la generación más capaz de la familia de modelos abiertos Qwen, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y flujos agénticos de largo horizonte. El modelo es nativo multimodal (imagen y vídeo) y está diseñado para completar tareas complejas de múltiples pasos con mayor fiabilidad.

La arquitectura combina capas de atención lineal (Gated DeltaNet) con capas de atención con compuerta (Gated Attention) en un patrón híbrido: 16 bloques de la forma 3 × (Gated DeltaNet → FFN) seguidos de 1 × (Gated Attention → FFN), sumando 64 capas. El modelo tiene 27.781.427.952 parámetros totales según los pesos en safetensors, una dimensión oculta de 5120 y una dimensión intermedia de FFN de 17.408. El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000.

Es relevante ahora porque ofrece capacidades multimodales y de razonamiento de gama alta en un tamaño denso y desplegable (27B), con control flexible del modo de pensamiento (`reasoning_effort`, `preserve_thinking`) y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, y la model card incluye referencias a servicios y comparativas que no pueden verificarse de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 55,6 GB); compatible con Transformers, vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un codificador de visión añadido, lo que lo convierte en un modelo nativo de imagen-texto a texto. La parte lingüística usa un diseño híbrido poco habitual: 64 capas organizadas en 16 bloques, cada uno con tres subcapas de Gated DeltaNet (atención lineal) seguidas de una subcapa de Gated Attention (atención con compuerta). Las cabezas de atención lineal son 48 para V y 16 para QK con dimensión de cabeza 128; las cabezas de atención con compuerta son 24 para Q y 4 para KV con dimensión de cabeza 256 y dimensión de RoPE de 64. La dimensión oculta es 5120, el FFN tiene dimensión intermedia 17.408 y el embedding de tokens (con padding) es de 248.320. Incluye Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que puede habilitar decodificación especulativa.

Según la model card, el modelo ha pasado por preentrenamiento y postentrenamiento, pero no se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican los datos del entrenamiento multimodal (resolución de imagen, duración de vídeo, etc.). La innovación técnica destacable es la combinación de atención lineal Gated DeltaNet con atención con compuerta para reducir el coste del contexto largo, junto con el control flexible del razonamiento (`reasoning_effort`, `preserve_thinking`) y el soporte nativo de imagen y vídeo.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto y desactivable por petición.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retención del contexto de razonamiento histórico mediante `preserve_thinking`.
- Programación y tareas de terminal agénticas (la model card cita Terminal Bench 2.1 como referencia).
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Ejecución agéntica autónoma: planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con arneses y herramientas de desarrollo populares según la model card.
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible, aunque se mencionan "herramientas integradas oficiales" en el servicio alojado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de tareas de terminal y CI/CD: el modelo puede operar en entornos agénticos de línea de comandos, interpretar la salida de comandos y corregir errores en varios pasos, gracias a su planificación autónoma y manejo de retroalimentación del entorno.
- Análisis de documentos técnicos y diagramas STEM: al ser un modelo nativo de imagen-texto, puede extraer información de figuras, esquemas y documentos escaneados junto con el texto asociado, útil en investigación e ingeniería.
- Procesamiento de vídeos de larga duración: la model card declara soporte para vídeos de hasta una hora, lo que permite resumir reuniones, clases o grabaciones de incidencias y extraer acciones concretas.
- Asistencia a la programación en producción: con contexto de 262.144 tokens nativos puede trabajar sobre repositorios completos y mantener coherencia entre múltiples ficheros; la compatibilidad con vLLM y SGLang facilita el despliegue en pipelines internos.
- Investigación asistida: razonamiento de múltiples pasos con modo de pensamiento ajustable para tareas de análisis, revisión de literatura y síntesis de información a partir de fuentes mixtas (texto, imágenes).
- Agentes de atención al cliente con contexto largo: la ventana de 262.144 tokens permite mantener conversaciones multi-turno extensas y consultar documentación interna sin truncar el historial.
- Extracción de datos de formularios e imágenes: el pipeline image-text-to-text permite transcribir y estructurar información de capturas y documentos sin un OCR separado.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero en la información proporcionada solo se muestra la cabecera y la primera fila parcial (Terminal Bench 2.1, sin valores numéricos). No se dispone de los resultados completos ni de cifras verificables de MMLU, HumanEval, GSM8K u otros benchmarks.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir de los 27.781.427.952 parámetros y el repositorio de 55,6 GB en safetensors (probablemente BF16), la inferencia en BF16 requeriría del orden de 56 GB solo para pesos, más caché KV y activaciones; en cuantización de 8 bits bajaría a unos 28 GB y en 4 bits a unos 14 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue en BF16 encajaría en A100 80 GB, H100 80 GB o múltiples GPU de 48 GB; en cuantización baja podría caber en una RTX 4090 de 24 GB, sin garantía oficial.
- Cabe en GPU de consumo: no confirmado; previsiblemente solo con cuantización agresiva y dependiendo de la implementación.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card menciona varios modelos en su tabla comparativa, pero no se dispone de sus especificaciones completas en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativos, hasta 1.000.000 | Apache 2.0 | Hugging Face (repositorio `c1q/Qwen3.8-27B`) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | No disponible | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que impide validar su uso real por la comunidad.
- La model card incluye referencias a servicios (Qwen Cloud) y comparativas con modelos de terceros que no pueden verificarse de forma independiente; parte del contenido parece promocional.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- No se detallan los datos de entrenamiento (tokens, composición, alineación con RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinación.
- El modo de pensamiento está activado por defecto, lo que puede aumentar la latencia y el consumo de tokens si no se ajusta `reasoning_effort` o se desactiva.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de los componentes de visión y de cualquier dato de terceros que el autor no detalla.
- El contexto extensible hasta 1.000.000 de tokens se anuncia para la versión alojada en Qwen Cloud; no está claro que la extensión sea viable en el despliegue local con los pesos publicados.
- No hay información sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/c1q/Qwen3.8-27B
- Página del servicio alojado mencionada en la model card: https://www.qwencloud.com/models/qwen3.8-27b
- Qwen Cloud: https://www.qwencloud.com
