# Nanite-Labs/nanites-medieval-gemma4-e2b

## Resumen

Nanite-Labs/nanites-medieval-gemma4-e2b es un adaptador LoRA (QLoRA) sobre el modelo multimodal Gemma-4-E2B-it de Google, afinado por Nanite-Labs para interpretar a un letrado de la Inglaterra tardomedieval, concretamente un escritor de cartas del siglo XV. El modelo no pretende ser un asistente general, sino un personaje conversacional con registro y vocabulario de época, construido a partir de un corpus de cartas y textos anteriores a 1500 (Paston Letters, Chaucer, Gower, Langland, entre otros).

La relevancia práctica es doble: por un lado demuestra un flujo de trabajo de ajuste fino muy contenido en recursos (QLoRA 4 bits sobre una RTX 4070 Laptop de 8 GB de VRAM, con los embeddings por capa de Gemma-4 congelados en CPU); por otro, sirve como caso de estudio de especialización estilística con datos escasos (232 muestras de entrenamiento). El resultado es un modelo de 4.647.449.856 parámetros totales que solo ha ajustado las capas de lenguaje, descartando la torre de visión del modelo base.

Es importante subrayar que se distribuye únicamente como adaptador PEFT: para usarlo hay que cargar el modelo base y aplicar el adaptador, además de un parche específico para descargar los embeddings a CPU. No es un modelo autónomo ni un asistente de propósito general, y su conocimiento histórico es deliberadamente superficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-4), adaptador LoRA sobre capas lineales; sin torre de visión |
| Parametros totales | 4.647.449.856 (modelo base completo; el adaptador LoRA es una fracción) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max seq 512) |
| Tipos de cuantizacion | QLoRA NF4 en entrenamiento (base 4 bits); inferencia documentada en bfloat16 con base 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (codigo y modelo); datos de entrenamiento no redistribuidos |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Gemma-4-E2B-it, un transformer multimodal con embeddings por capa de entrada (`embed_tokens_per_layer`, matriz de 262144 x 8960) y capas con KV compartida (E2B/E4B), lo que obliga a usar `use_cache=True` en inferencia. El ajuste se realizó sobre un repack local de solo texto: se eliminó la torre de visión y se empaquetaron las 245 capas lineales del transformer en NF4. El adaptador LoRA tiene r=16, alpha 32 y se aplica a las proyecciones q, k, v, o, gate, up y down.

El entrenamiento usó QLoRA con transformers 5.5.0 y PEFT (LoraConfig estándar), con un bucle de entrenamiento propio porque `get_peft_model` de Unsloth no soporta esta arquitectura. Para caber en 8 GB de VRAM se congelaron los embeddings por capa en CPU con un forward parcheado y se desató el `lm_head` en GPU. Los datos son 50 pares semilla escritos a mano, unos 200 pares destilados por dos profesores locales (laguna-xs-2.1 y ornith) a partir de extractos del corpus, y 3 conversaciones multiturno; en total 232 muestras de entrenamiento y 25 de validación. Se entrenaron 2 épocas con batch 1, acumulación de gradiente 4, learning rate 2e-4 coseno y secuencia máxima de 512, con pérdida de entrenamiento de 14,2 a ~5,1 y pérdida de validación de 3,42.

## Capacidades

- Generación de texto conversacional en inglés con registro histórico (vocabulario como "thou", "hath", "groat", "staple", "good cousin").
- Roleplay de personaje: responde como un escritor de cartas del siglo XV a preguntas de un visitante moderno.
- Conversación multiturno mediante la plantilla de chat de Gemma-4 (modo no-thinking), con memoria de intercambios previos en contexto.
- Temáticas cubiertas: gestión de fincas, pleitos y tribunales señoriales, mercado de lana y comercio, guerra y monarquía, vida doméstica, matrimonios, enfermedades, clima y refranes.
- Generaciones cortas y controladas (1-3 frases), adecuadas para respuestas de personaje.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso más allá del hilo conversacional.
- No tiene capacidades de visión, a pesar de que el modelo base es multimodal (la torre de visión no se incluye ni se ajusta).
- Sin capacidades de audio.

## Casos de uso

- Prototipos de videojuegos y experiencias interactivas históricas: el modelo puede encarnar a un NPC del siglo XV que responde a los jugadores sobre cosechas, pleitos o la guerra en Francia, con un registro coherente y generaciones cortas que encajan en diálogos de ritmo rápido.
- Instalaciones museísticas y educativas: un visitante formula preguntas a un "corresponsal" medieval y recibe respuestas de 1-3 frases; el bajo coste de inferencia y el tamaño del adaptador facilitan desplegarlo en hardware modesto.
- Demostración de ajuste fino eficiente: sirve como ejemplo reproducible de QLoRA en 8 GB de VRAM con embeddings descargados a CPU, útil para talleres y cursos sobre PEFT.
- Generación de material de ambientación: escritores y diseñadores pueden obtener borradores de diálogo con vocabulario de época para novelas, guiones o juegos de rol de mesa.
- Investigación sobre estilo y registro: permite estudiar cómo un modelo pequeño generaliza un registro estilístico a partir de 232 muestras y qué anacronismos persisten.
- Chatbot temático para comunidades de historia y recreación: conversación multiturno sobre vida cotidiana y comercio medieval, siempre con la advertencia de que no es una fuente histórica fiable.
- Pruebas de evaluación de personajes: banco de pruebas para medir consistencia de personaje, deriva estilística y bucles en generaciones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de entrenamiento de 14,2 a aproximadamente 5,1 y pérdida de validación de 3,42 tras 2 épocas.

## Requisitos de hardware

- VRAM estimada: el autor reporta picos validados de aproximadamente 6,5 GB tanto en entrenamiento como en inferencia con el parche de embeddings en CPU y base en 4 bits.
- GPU de referencia: NVIDIA RTX 4070 Laptop con 8 GB de VRAM, hardware con el que se entrenó y validó.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti/3070/4060 Ti/4070, entre otras), siempre aplicando el parche de descarga de embeddings.
- GPU profesionales: A100, H100 o L40S permiten cargar el modelo sin el parche de CPU y con mayor holgura de contexto, aunque no hay cifras publicadas de throughput.
- Opciones de despliegue: transformers 5.5.0 + PEFT (ruta documentada), con `AutoModelForCausalLM.from_pretrained(base, device_map={"":0}, dtype=torch.bfloat16)`, parche de embeddings y `PeftModel.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la arquitectura Gemma-4 con embeddings por capa y KV compartida complica estos backends.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El adaptador pesa una fracción del repo de 9,4 GB; el grueso corresponde a los pesos del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanites-medieval-gemma4-e2b | 4.647.449.856 (base) + adaptador LoRA | no disponible | Roleplay histórico en inglés, solo texto | Apache 2.0 | Adaptador PEFT en Hugging Face |
| unsloth/gemma-4-E2B-it (base) | ~4.647 millones | no disponible | Asistente multimodal generalista | Gemma (terminos de Google) | Pesos completos en Hugging Face |
| Modelos de roleplay históricos de la comunidad | variable | variable | Personajes y estilo | variable | variable |

La comparación directa con otros adaptadores de roleplay histórico no está disponible en la información proporcionada. Frente a su base, este modelo sacrifica la torre de visión y la generalidad a cambio de un registro estilístico concreto; frente a modelos generalistas más grandes, gana en coste de despliegue y pierde en conocimiento factual y amplitud de idiomas.

## Limitaciones y advertencias

- Conocimiento del mundo superficial: los nombres, fechas, lugares y detalles legales son escritura creativa en registro histórico, no historia verificada.
- Anacronismos ocasionales documentados por el autor ("hold your horses", "audit", "business", "team"); recomienda regenerar para evitarlos.
- Generaciones cortas por diseño (1-3 frases); las respuestas largas pueden entrar en bucles.
- Sin capa de verificación factual ni guardarraíles: ofrece consejos de época con seguridad y no deben tomarse como válidos.
- Solo inglés; no hay soporte multilingüe documentado.
- Solo texto: la torre de visión del base no se incluye ni se ajusta.
- Requiere cargar el modelo base y aplicar un parche de embeddings en CPU; no es plug-and-play en backends estándar de inferencia.
- Licencia Apache 2.0 para código y modelo, pero los datos de entrenamiento no se redistribuyen; el corpus CEECS tiene licencia de investigación y los usuarios deben reobtener los datos por su cuenta.
- Entrenado con 232 muestras: riesgo alto de sobreajuste al estilo y baja cobertura de temas fuera del dominio.
- No apto para resolver cuestiones históricas reales ni para citarse como fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/nanites-medieval-gemma4-e2b
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Corpus of Early English Correspondence Sampler (Oxford Text Archive): no disponible enlace directo en la informacion proporcionada
- Paston Letters, Vol. 1 (Project Gutenberg 43348): https://www.gutenberg.org/ebooks/43348
- Chaucer, Canterbury Tales (Project Gutenberg 2383): https://www.gutenberg.org/ebooks/2383
- Gower, Confessio Amantis (Project Gutenberg 266): https://www.gutenberg.org/ebooks/266
- Langland, Piers Plowman (Project Gutenberg 436): https://www.gutenberg.org/ebooks/436
- Sir Gawayne and the Green Knight (Project Gutenberg 14568): https://www.gutenberg.org/ebooks/14568
- Lydgate, The Disguising at Hertford (Project Gutenberg 2878): https://www.gutenberg.org/ebooks/2878
- Lydgate, The Temple of Glass (Project Gutenberg 29552): https://www.gutenberg.org/ebooks/29552
- Hoccleve, Works (EETS 1897), escaneo en Internet Archive: no disponible enlace directo en la informacion proporcionada
