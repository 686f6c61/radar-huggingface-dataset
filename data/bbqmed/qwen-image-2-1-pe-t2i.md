# bbqmed/Qwen-Image-2.1-PE-T2I

## Resumen

Qwen-Image-2.1-PE-T2I es un modelo de reescritura de prompts (prompt rewriting) para el generador de imagenes Qwen-Image-2.1, desarrollado por el equipo Qwen (Alibaba). Se trata de un Qwen3.5-VL de 9B parametros afinado para transformar una peticion breve de imagen, en cualquier idioma, en un prompt detallado en ingles junto con una relacion de aspecto recomendada, en formato JSON. El modelo esta publicado bajo el espacio `bbqmed` en Hugging Face, con un tamano de repositorio de 18,8 GB.

El modelo resuelve un problema concreto de los pipelines de generacion de imagenes: los prompts cortos o ambiguos producen resultados pobres. Esta pieza intermedia expande la intencion del usuario y sugiere dimensiones de renderizado, lo que mejora la fidelidad del resultado final. Su relevancia actual radica en que forma parte del ecosistema Qwen-Image-2.1, un modelo unificado de generacion y edicion de imagenes de 7B parametros (32 capas DiT single-stream) que soporta transparencia nativa (RGBA), hasta 10 imagenes de referencia y edicion localizada.

La arquitectura base es Qwen3.5-VL (vision-language), con soporte de modo thinking mediante etiquetas think, y salida estructurada en JSON con los campos `rewritten_prompt` y `wh_ratio`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-VL (vision-language transformer), afinado para reescritura de prompts |
| Parametros totales | 9B (segun la model card: "Qwen3.5-VL 9B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card indica que acepta peticiones "en cualquier idioma") |
| Licencia | qwen-research (Qwen Research License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-VL de 9B parametros, un modelo vision-language de la familia Qwen, y ha sido afinado especificamente para la tarea de reescritura de prompts de texto a imagen. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El modelo genera una respuesta con dos fases: primero un bloque de razonamiento delimitado por etiquetas think (activado con `enable_thinking=True` en la plantilla de chat) y despues un objeto JSON con `rewritten_prompt` (prompt expandido en ingles) y `wh_ratio` (relacion de aspecto recomendada, con valores como "1:1", "4:3", "3:4", "3:2", "2:3", "16:9" o "9:16"). La model card recomienda `max_new_tokens=16256`, `temperature=1.0`, `top_p=0.95` y `top_k=20` para la generacion.

El modelo complementario Qwen-Image-2.1, al que sirve este reescritor, emplea una arquitectura DiT single-stream de 32 capas con atencion de granularidad mixta y reutilizacion de cache KV de prefijo, lo que reduce el coste computacional de la generacion.

## Capacidades

- Reescritura de prompts: convierte peticiones breves en prompts detallados en ingles para generacion de imagenes.
- Multilingue: acepta peticiones de entrada en cualquier idioma y las traduce/expande al ingles.
- Razonamiento con modo thinking: genera un bloque de razonamiento previo a la respuesta final (etiquetas think).
- Salida estructurada: devuelve JSON con `rewritten_prompt` y `wh_ratio`.
- Recomendacion de relacion de aspecto: sugiere dimensiones de renderizado compatibles con Qwen-Image-2.1 (por ejemplo, 2048x2048 para 1:1, 2752x1536 para 16:9).
- Integracion con Diffusers: el prompt reescrito se pasa directamente a `QwenImage21Pipeline`.
- Capacidades vision-language heredadas de Qwen3.5-VL: no detalladas en la model card para esta variante afinada.

## Casos de uso

- Generacion de imagenes de alta calidad a partir de descripciones cortas: el modelo expande una peticion como "un perro en la playa" en un prompt detallado con iluminacion, composicion y estilo, mejorando el resultado del pipeline de difusion.
- Pipelines de texto a imagen en produccion: se integra como etapa previa a `QwenImage21Pipeline`, normalizando las entradas de usuario antes de la generacion y fijando la relacion de aspecto de forma automatica.
- Aplicaciones multilingues: usuarios que escriben en espanol, chino u otros idiomas obtienen un prompt en ingles optimizado para el generador, sin necesidad de traducir manualmente.
- Automatizacion de catalogos y marketing: generacion masiva de imagenes de producto a partir de descripciones breves, con relaciones de aspecto estandarizadas (por ejemplo, 16:9 para banners, 1:1 para redes sociales).
- Herramientas de edicion de imagenes asistida: el prompt reescrito y la relacion de aspecto alimentan flujos de edicion de Qwen-Image-2.1 con hasta 10 imagenes de referencia.
- Sistemas de generacion de contenido para diseno grafico: recomendacion automatica de formato (vertical, horizontal, cuadrado) segun la intencion del usuario.
- Investigacion en prompt engineering: estudio de como la expansion de prompts afecta a la fidelidad y estetica de los modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 9B parametros en bfloat16, la estimacion orientativa ronda los 18-20 GB de VRAM (pesos mas overhead de activaciones y cache KV); el repositorio ocupa 18,8 GB.
- GPU recomendadas: no especificadas en la model card. Por tamano, encajan GPUs de 24 GB o mas (RTX 4090, A6000) y GPUs de datacenter (A100, H100).
- Cabe en consumer GPU: si, en GPUs de 24 GB o superiores con bfloat16; en GPUs de menor VRAM requeriria cuantizacion, no documentada.
- Opciones de despliegue: Transformers (`transformers>=5.4.0`, `torch>=2.4.0`, `accelerate`) segun la model card; integracion con Diffusers para el modelo generador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo se relaciona con su base Qwen3.5-VL 9B y con el generador Qwen-Image-2.1 (7B parametros en el componente visual, 32 capas DiT single-stream), pero no hay benchmarks publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar el Qwen Research License Agreement antes de desplegar en produccion.
- Riesgo de alucinacion: al ser un modelo generativo de lenguaje, puede inventar detalles en el prompt reescrito que no estaban en la peticion original.
- Dependencia del modelo generador: el prompt reescrito esta optimizado para Qwen-Image-2.1; su uso con otros generadores puede no ofrecer las mismas ventajas.
- Idiomas: la model card no detalla la lista de idiomas soportados, aunque afirma aceptar peticiones en cualquier idioma.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que dificulta planificar entradas largas.
- Modelo poco validado por la comunidad: el repositorio tiene 2 descargas y 0 likes en el momento de la consulta.
- Salida JSON: el consumo del resultado requiere parsear el bloque posterior a las etiquetas think; un fallo de formato puede romper el pipeline.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/bbqmed/Qwen-Image-2.1-PE-T2I
- Hugging Face (modelo original Qwen): https://huggingface.co/Qwen/Qwen-Image-2.1
- Hugging Face (prompt rewriter original): https://huggingface.co/Qwen/Qwen-Image-2.1-PE-T2I
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog: https://qwen.ai/blog?id=qwen-image-2.1
- Demo: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord: https://discord.gg/CV4E9rpNSD
- Licencia: https://huggingface.co/bbqmed/Qwen-Image-2.1-PE-T2I/blob/main/LICENSE
