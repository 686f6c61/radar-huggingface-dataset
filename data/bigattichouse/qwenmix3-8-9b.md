# bigattichouse/QwenMix3.8-9B

## Resumen

QwenMix3.8-9B es un modelo multimodal (image-text-to-text) de tipo fine-tune creado por el usuario bigattichouse a partir de Qwen/Qwen3.5-9B. Está orientado a tareas de razonamiento, razonamiento matemático, generación de código y conversación con capacidad de esfuerzo de razonamiento (reasoning-effort), combinando datos de destilación y datasets públicos de matemáticas, código y function calling.

El modelo tiene 9.653.104.368 parámetros de pesos según los metadatos del Hub y se distribuye en formato transformers/safetensors bajo licencia Apache 2.0. Su relevancia principal es que muestra un caso de destilación y mezcla de datasets sobre la base Qwen3.5-9B, con soporte declarado para tool calling y pipelines multimodales.

El acceso está restringido (gated) en Hugging Face y requiere aceptar las condiciones del repositorio antes de descargar. El repositorio ocupa 19,3 GB y está declarado únicamente para inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (familia qwen3_5), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en la información proporcionada (pesos safetensors en precisión completa; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B como base y se presenta como un fine-tune destilado (tags "distillation", "reasoning" y "reasoning-effort"). Por los tags de pipeline (image-text-to-text) cabe inferir una arquitectura multimodal compatible con la familia Qwen3.5, pero no se aportan detalles específicos sobre tipo de atención, número de capas, cabezas, dimensión oculta ni mecanismos de visión.

Los datasets declarados en las etiquetas abarcan conversación general (OpenAssistant/oasst2), preferencias (nvidia/HelpSteer3), razonamiento matemático (nvidia/OpenMathReasoning, open-r1/OpenR1-Math-220k, openai/gsm8k), razonamiento de código (nvidia/OpenCodeReasoning, deepmind/code_contests, codeparrot/apps, bigcode/self-oss-instruct-sc2-exec-filter-50k) y function calling (Salesforce/xlam-function-calling-60k). También se referencia el artículo arXiv:2405.07987, aunque no se detalla en la información proporcionada el uso concreto de dicho artículo. No se publican cifras de tokens de entrenamiento, número de épocas, ni si se aplicó RLHF, DPO u otro método de alineación preferencial.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modos de esfuerzo de razonamiento (reasoning-effort) según las etiquetas del repositorio; si la model card menciona etiquetas think, se gestionan internamente.
- Razonamiento matemático (entrenado con datasets de matemáticas y GSM8K).
- Generación y razonamiento de código.
- Soporte de tool calling / function calling (dataset XLAM).
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), con salida de texto.
- Capacidad de agente de un paso con uso de herramientas; soporte multi-paso no está documentado en la información proporcionada.
- Multilingüismo limitado declarado al inglés.

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo puede mantener conversaciones multi-turno para resolver consultas, con el modo de esfuerzo de razonamiento activado para casos complejos; el contexto máximo debe verificarse antes de desplegar porque no está documentado.
- Asistentes de programación: integración en editores o pipelines CI/CD para generar parches y sugerencias de código, apoyándose en el entrenamiento con datasets como self-oss-instruct y code_contests.
- Automatización con herramientas (tool calling): el modelo puede orquestar llamadas a APIs estructuradas usando el formato de function calling aprendido de XLAM, adecuado para agentes que consultan catálogos, calendarios o bases de datos.
- Resolución guiada de problemas matemáticos: explicar paso a paso problemas de tipo GSM8K y generar soluciones verificables, útil en plataformas educativas en inglés.
- Análisis de documentos con captura de pantalla: al ser image-text-to-text, se puede usar para extraer información de capturas de interfaces o tablas simples y responder preguntas en inglés.
- Evaluación de razonamiento en investigación: modelo pequeño (9,65B) para estudiar el efecto del esfuerzo de razonamiento y la destilación sobre Qwen3.5-9B en entornos controlados.
- Prototipado de asistentes multimodales ligeros: despliegue en entornos con GPU de gama alta de consumidor usando vLLM o TGI para validar flujos imagen-texto antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 18-20 GB solo para pesos (9,65B × 2 bytes), más memoria para el contexto y la torre de visión; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para producción y contexto largo; RTX 4090 24 GB para inferencia en bf16 con contexto moderado.
- GPU de consumidor: cabe en RTX 4090 (24 GB) en bf16; en GPUs de 12-16 GB no cabrá en precisión completa sin cuantización externa, y no se listan cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (tag endpoints_compatible); vLLM o TGI son opciones razonables para servidor, aunque no se confirma compatibilidad explícita en la información proporcionada. llama.cpp/Ollama no están declarados, ya que no se publican GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwenMix3.8-9B (este) | 9,65B | No disponible | Imagen-texto → texto | Apache 2.0 | Gated en HF, 324 descargas |
| Qwen/Qwen3.5-9B (base) | 9B (clase) | No disponible en la información | Multimodal según familia | Según repositorio base, no disponible | Público en HF |
| Otros modelos 9-10B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de más modelos comparables en la información proporcionada; la única comparación rigurosa posible es con la base Qwen/Qwen3.5-9B, sobre la que este modelo aplica un fine-tune de mezcla de datasets de razonamiento, código y function calling.

## Limitaciones y advertencias

- Riesgo de alucinación estándar en modelos conversacionales; no se han publicado evaluaciones de fidelidad.
- Idioma declarado únicamente inglés: el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea degradado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que complica automatizaciones y reproducibilidad.
- Sin datos sobre longitud de contexto, precisión, cuantizaciones o rendimiento real: cualquier decisión de producción debe validarse con pruebas propias.
- Procedencia de terceros (usuario individual bigattichouse) sobre la base Qwen: no hay garantías de soporte, mantenimiento ni auditoría del proceso de destilación.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de las condiciones de la base Qwen y de los datasets utilizados (algunos como HelpSteer3, OpenMathReasoning o XLAM tienen sus propias licencias y términos).
- No se documentan ajustes de seguridad, filtros de contenido ni alineación preferencial; conviene aplicar moderación propia en aplicaciones expuestas.
- El artículo arXiv referenciado (2405.07987) no se detalla en la información y no se puede atribuir su metodología al entrenamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/bigattichouse/QwenMix3.8-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper referenciado en los tags: https://arxiv.org/abs/2405.07987
