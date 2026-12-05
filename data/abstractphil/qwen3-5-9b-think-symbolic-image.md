# AbstractPhil/qwen3.5-9b-think-symbolic-image

## Resumen

Lucia v1.2 es un adaptador LoRA sobre el modelo multimodal Qwen3.5-9B, desarrollado por AbstractPhil, que transforma una imagen en una "lectura" estructurada: una cadena corta de pensamientos en lenguaje natural (con pasos nombrados como `see`, `relate`, `mood`), seguida de formulaciones concretas (caption, prompt, etiquetas, crítica), y finalmente preguntas que un observador cuidadoso aún se haría, cada una con su respuesta y el criterio que la resuelve. El adaptador está orientado a captioning fotográfico, análisis visual con razonamiento explícito y generación de prompts a partir de imágenes.

Técnicamente es un adaptador PEFT (LoRA) entrenado sobre Qwen3.5-9B, un transformer multimodal de 9.000 millones de parámetros con capacidades de visión. El adaptador añade un comportamiento específico de "cadena de pensamiento visual simbólica" sin modificar sustancialmente el modelo base en tareas ordinarias, gracias a un segundo objetivo de entrenamiento que mantiene las predicciones del adaptador cerca de las del modelo base en peticiones que no son de lectura de imagen.

La versión 1.2 se entrenó con 91.138 filas (casi diez veces las 9.261 de la v1.1) en una sola pasada de 10.137 pasos. Los datos provienen de lecturas de fotografías DOCCI y COCO 2017, obras de la National Gallery of Art y especificaciones dibujadas, generadas por modelos de OpenAI, Google y DeepSeek y filtradas por revisión a ciegas. Es relevante ahora porque combina razonamiento visual estructurado con licencia Apache-2.0 y un tamaño (9B) desplegable en hardware de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9.000 millones (modelo base); adaptador LoRA de tamaño reducido (repo de 1,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el procesador del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer multimodal con torre de visión y decodificador de lenguaje. El LoRA se entrena con un objetivo principal de generación de lecturas estructuradas (cadena de pensamientos con pasos nombrados, formulaciones y preguntas con respuesta) y un segundo objetivo que ancla las predicciones del adaptador a las del modelo base en peticiones ordinarias que Qwen3.5-9B respondió por sí mismo. Este anclaje preserva el comportamiento general del base: en peticiones ordinarias retenidas, el adaptador responde ninguna en el formato de lectura, frente a 157 de 328 de la versión 1 (entrenada sin ese objetivo).

Los datos de entrenamiento son 91.138 filas: la parte Apache-2.0 de la release 5 del dataset `thought-symbolic-image-recaptioned` (95.481 filas), menos 3.718 filas de fotografías COCO 2017 bajo otras licencias, 609 filas de imágenes retenidas y 16 filas sin almacén. Las lecturas cubren fotografías DOCCI y COCO 2017, obras de la National Gallery of Art y especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revisión a ciegas; 30.250 son "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados sobre filas de Claude. El entrenamiento fue de una sola pasada (10.137 pasos), frente a las dos pasadas de la v1.1 (2.102 pasos).

Una innovación destacable es la supresión de lettering en la mirada cercana: de 300 imágenes retenidas con texto legible, en 245 no se detectó nombre, crédito ni dirección web; en esas 245, la mirada cercana del adaptador nombra una palabra visible en 50 casos, frente a 226 del modelo base en descripción libre, y 97 en la mirada larga. Preguntada directamente por el lettering, acierta tanto como el base (0,91 frente a 0,91).

## Capacidades

- Lectura estructurada de imágenes: genera una cadena de pensamientos con pasos nombrados (`see`, `name`, `place`, `count`, `relate`, `form`, `light`, `colour`, `mood`, `mean`, `intend`, `story`, `compare`, `change`, `check`, `say`).
- Generación de caption, prompt, etiquetas y crítica a partir de una imagen, con profundidad variable (mirada rápida de 1-2 pensamientos, cercana de 3-5, larga de 6-10).
- Formulación de preguntas de seguimiento con respuesta y criterio de resolución (`[record]`, `[chain]`, `[unknown]`).
- Razonamiento visual en inglés con cadena de pensamiento explícita.
- Capacidades heredadas del base Qwen3.5-9B: generación de texto, razonamiento, código y matemáticas (no específicamente entrenadas por el adaptador).
- Soporte de tool calling y function calling: heredado del base, no documentado en la model card del adaptador.
- Capacidades multilingües: limitadas al inglés en el adaptador; el base puede tener otras, no documentadas aquí.

## Casos de uso

- Catalogación automática de archivos fotográficos: el adaptador genera caption, etiquetas y prompt descriptivo de cada imagen, adecuado para bibliotecas de patrimonio (National Gallery of Art) y fotografía de calle (COCO, DOCCI), con salida estructurada fácil de indexar.
- Generación de prompts para modelos texto-a-imagen: la línea `prompt` produce descripciones densas y separadas por comas que pueden alimentar pipelines de difusión a partir de una imagen de referencia.
- Accesibilidad y descripción para lectores de pantalla: la cadena `see`/`relate`/`mood` ofrece descripciones progresivas y contextualizadas, más ricas que un caption plano, para usuarios con discapacidad visual.
- Análisis crítico de imágenes en flujos editoriales: la línea `critique` y las preguntas de seguimiento permiten revisar encuadre, iluminación y composición en herramientas de fotografía.
- Anotación de datasets de visión: las preguntas con respuesta `[record]`/`[chain]`/`[unknown]` sirven para generar pares pregunta-respuesta supervisados sobre imágenes, útiles para entrenar o evaluar modelos VQA.
- Revisión de especificaciones dibujadas: el adaptador fue entrenado con especificaciones dibujadas y puede leer diagramas técnicos sin lettering, útil en documentación de ingeniería.
- Moderación de contenido visual con razonamiento explícito: la cadena de pensamiento permite auditar por qué el modelo describe lo que describe, facilitando la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye métricas internas de entrenamiento y evaluación cualitativa: 91.138 filas, 10.137 pasos, una pasada; en peticiones ordinarias retenidas el adaptador responde 0 de 328 en formato de lectura (frente a 157 de la v1); en lettering, 50 de 245 en mirada cercana y 97 de 245 en mirada larga, frente a 226 del base en descripción libre. No hay MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 1,3 GB al modelo base; el base Qwen3.5-9B en precisión completa requiere aproximadamente 18-20 GB, en cuantización de 8 bits unos 10-12 GB y en 4 bits unos 6-8 GB (estimaciones orientativas, no publicadas en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en precisión completa o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en precisión completa o cuantizado; en RTX 3090 (24 GB) igualmente; en GPUs de 16 GB solo con cuantización agresiva.
- Opciones de despliegue: transformers 5 o superior con peft 0.18 o superior (requisito explícito de la model card); vLLM y TGI no documentados para este adaptador; llama.cpp/Ollama no aplicables directamente al ser un adaptador PEFT sobre un base multimodal.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de inferencia: thinking desactivado (el 9B piensa por defecto), decodificación greedy, sin system prompt (el formato de la fila está aprendido; un turno de sistema no entrenado provoca sobreescritura).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Lucia v1.2 (este) | 9B + LoRA | no disponible | Apache-2.0 | Lectura visual estructurada con CoT | Hugging Face (adaptador) |
| Lucia 4B v1.2 | 4B + LoRA | no disponible | Apache-2.0 | Misma receta a menor escala | Hugging Face |
| qwen3.5-9b-think-symbolic-image-nc | 9B + LoRA | no disponible | CC BY-NC-SA 4.0 | Versión no comercial (v1.1-nc) | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | Apache-2.0 | Multimodal generalista | Hugging Face |

La comparativa con otros adaptadores de captioning o VQA de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se documenta soporte multilingüe en el adaptador.
- Riesgo de alucinación en la descripción de imágenes: aunque el formato `[unknown]` marca lo no resuelto, el modelo puede afirmar detalles no presentes en la imagen.
- Supresión de lettering: si bien reduce la fuga de nombres y créditos, también puede omitir texto relevante; preguntado directamente acierta al nivel del base (0,91), pero no lo supera.
- Requiere configuración específica de inferencia: thinking desactivado, greedy, sin system prompt; desviarse de esto degrada la calidad y provoca sobreescritura del formato.
- Dependencia de versiones concretas: transformers 5 y peft 0.18 o superior; versiones anteriores pueden no cargar el adaptador correctamente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado; el adaptador hereda las restricciones del base.
- Este repositorio es un registro de investigación; la release oficial está en `AbstractPowered/lora-qwen3.5-9b-think-symbolic-image`, lo que puede implicar diferencias de mantenimiento.
- Sesgos no documentados: no se detallan sesgos de género, raza o cultura en la model card; los datasets de origen (COCO, DOCCI, National Gallery) pueden introducir sesgos de composición y temática.
- Sin benchmarks públicos: no hay evidencia cuantitativa de rendimiento frente a alternativas en MMLU, VQA u otras tareas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/qwen3.5-9b-think-symbolic-image
- Release oficial: https://huggingface.co/AbstractPowered/lora-qwen3.5-9b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Hermano no comercial: https://huggingface.co/AbstractPhil/qwen3.5-9b-think-symbolic-image-nc
- Versión 4B: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
- Dataset recaptioned: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Release 5 del dataset: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Imagen de ejemplo COCO 376084: https://cocodataset.org/#explore?id=376084
