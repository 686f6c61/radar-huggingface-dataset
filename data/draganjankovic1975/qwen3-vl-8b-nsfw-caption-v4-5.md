# draganjankovic1975/Qwen3-VL-8B-NSFW-Caption-V4.5

## Resumen

Qwen3-VL-8B-NSFW-Caption-V4.5 es un ajuste fino mediante LoRA del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, especializado en la generacion de descripciones de imagen extensas y detalladas, incluyendo contenido tanto SFW como NSFW. El modelo ha sido desarrollado por el usuario thesby (publicado originalmente en el repositorio monkeyslikebananas y re-subido a Hugging Face por draganjankovic1975) y resuelve el problema de la generacion de leyendas cortas y genericas en modelos vision-lenguaje genericos, ofreciendo parrafos de cientos de palabras que cubren sujeto, entorno, emociones, materiales e iluminacion.

El modelo parte de la arquitectura Qwen3-VL de 8.767 millones de parametros, con capacidades nativas de vision y video, y ha sido entrenado sobre aproximadamente 2 millones de pares imagen-texto que combinan datasets publicos de alta calidad con datos privados anotados especificamente para escenas SFW y NSFW. Es relevante para pipelines de anotacion automatica de contenido, moderacion, catalogacion de archivos multimedia y generacion de descripciones accesibles, donde la profundidad descriptiva y la cobertura de contenido adulto marcan la diferencia frente al modelo base.

La licencia es Apache 2.0, lo que permite uso comercial, aunque el contenido NSFW exige cumplimiento normativo local. El modelo se distribuye en formato safetensors (17,5 GB) y es compatible con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (vision-lenguaje) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, disenado para tareas image-text-to-text y con soporte de video mediante muestreo de fotogramas (fps=1). Sobre esta base se aplico un ajuste fino con LoRA empleando el framework unsloth, manteniendo los pesos del modelo base y anadiendo adaptadores especializados en descripcion detallada.

El entrenamiento utilizo aproximadamente 2 millones de pares imagen-texto, mezclando datasets publicos de alta calidad con un corpus privado anotado que cubre escenarios SFW y NSFW. La distribucion de datos busca mejorar la captura de detalles finos, la generacion de texto largo y la generalizacion entre tipos de contenido. El modelo fue ajustado con imagenes de hasta 800x800 pixeles, tamano recomendado para obtener el mejor rendimiento en inferencia.

## Capacidades

- Generacion de descripciones de imagen extensas (cientos de palabras) con detalle de sujeto, entorno, emociones, materiales, texturas e iluminacion.
- Cobertura de contenido SFW y NSFW, incluyendo escenas cotidianas y contenido adulto.
- Descripcion de video corto mediante extraccion de fotogramas a fps=1 insertados como imagenes en la conversacion.
- Comprension de imagenes y generacion de texto conversacional en chino e ingles.
- Capacidad de seguir instrucciones de prompt en ingles sin rechazo a describir imagenes (corregido en esta version V4.5).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Anotacion automatica de grandes volumenes de imagenes: el modelo genera descripciones ricas y etiquetas utiles para sistemas de busqueda, recomendacion y gestion de activos digitales, superando la profundidad de leyendas cortas.
- Moderacion y clasificacion de contenido: al cubrir SFW y NSFW, permite describir y catalogar material adulto para su filtrado, archivo o cumplimiento normativo en plataformas.
- Accesibilidad visual: generacion de descripciones detalladas para usuarios con discapacidad visual, con parrafos que recogen relaciones espaciales y atributos de los objetos.
- Analisis de contenido para archivos multimedia: catalogacion de bibliotecas de imagenes y videos con descripciones semanticas que facilitan la recuperacion por lenguaje natural.
- Generacion creativa asistida: produccion de descripciones base para guiones, storyboards, campanas publicitarias o narrativa a partir de referencias visuales.
- Descripcion de video corto: extraccion de fotogramas a fps=1 para resumir clips en texto detallado, util en monitorizacion o resumen de contenido audiovisual.
- Investigacion en vision-lenguaje: base para experimentos de captioning de dominio especifico y evaluacion de sesgos en descripcion de contenido sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma cualitativamente que la calidad de descripcion supera a gpt4.1-mini y se aproxima a gemini-2.5-flash, pero no se aportan metricas numericas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 con atencion flash.
- Cuantizacion a 8 bits o 4 bits permite reducir requisitos a rangos de 9-12 GB, aunque no se documentan cuantizaciones oficiales publicadas.
- Opciones de despliegue: transformers (compatible con Qwen3VLForConditionalGeneration), vLLM (recomendado por el autor para mejor rendimiento), llama.cpp y Ollama no documentados para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-NSFW-Caption-V4.5 | 8,77 B | no disponible | Captioning detallado SFW/NSFW | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,77 B | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-NSFW-Caption-V4-W8A16 (mismo autor) | ~7 B | no disponible | Captioning NSFW (generacion anterior) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo verificable entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: puede generar detalles inexistentes en la imagen, como ocurre con todos los modelos generativos.
- Sesgos de datos: los outputs pueden reflejar estereotipos sociales y culturales presentes en el corpus de entrenamiento (genero, raza, edad).
- Frontera SFW/NSFW ambigua: en imagenes limite, la clasificacion y descripcion pueden diferir de la expectativa humana.
- Contenido sensible: el modelo esta marcado como not-for-all-audiences; su uso con material NSFW exige cumplimiento estricto de la legislacion local y responsabilidad del usuario.
- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano no esta garantizado.
- Uso critico: no debe emplearse para decisiones de alta precision (medico, legal) sin revision humana.
- El autor planea mejorar la precision en descripcion de acciones humanas y video, y restaurar capacidades visuales generales de Qwen3-VL, lo que sugiere limitaciones actuales en esos aspectos.
- Es un re-upload de un modelo de terceros; la trazabilidad y soporte dependen del autor original.

## Enlaces

- Hugging Face (re-upload): https://huggingface.co/draganjankovic1975/Qwen3-VL-8B-NSFW-Caption-V4.5
- Modelo original: https://huggingface.co/monkeyslikebananas/Qwen3-VL-8B-NSFW-Caption-V4.5
- README en ingles: https://huggingface.co/thesby/Qwen3-VL-8B-NSFW-Caption-V4.5/blob/main/README_EN.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Script de inferencia vLLM (referencia del autor): https://huggingface.co/thesby/Qwen2.5-VL-7B-NSFW-Caption-V4-W8A16/blob/main/get_vlm_caption.py
- Discord del autor: https://discord.gg/x7MzSZ3Y9
