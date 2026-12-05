# muhammaduxair/Hajj-Umrah-Guide-12B

## Resumen

Hajj-Umrah-Guide-12B es un ajuste fino (fine-tune) del modelo Gemma 4 12B Instruct de Google, desarrollado por Muhammad Uzair y publicado en Hugging Face. Está especializado en guiar a peregrinos durante los rituales del Hajj y la Umrah, respondiendo en la misma lengua y alfabeto que el usuario: inglés, urdu, roman urdu (urdu escrito con caracteres latinos), árabe o la mezcla urdu-inglés habitual entre peregrinos paquistaníes.

El modelo parte de una arquitectura transformer densa de aproximadamente 12.000 millones de parámetros (11.959.730.176 según los pesos en safetensors) y se distribuye bajo licencia Apache 2.0. Su enfoque es de tipo RAG (generación aumentada por recuperación): recibe pasajes de guías oficiales saudíes y construye la respuesta a partir de ellos, con una primera línea que contesta directamente a la pregunta y un desarrollo posterior con los pasos rituales, el miqat y el ihram ajustados a la situación del peregrino.

La relevancia actual reside en su especialización vertical y en su política de seguridad explícita: no emite dictámenes religiosos (fatwas), deriva las cuestiones de validez o penalización a un erudito y evita inventar precios, teléfonos u horarios. La versión v2, descrita en la model card, incorpora respuestas más completas, planificación previa mediante etiquetas think y entrenamiento sobre conversaciones multiturno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), pipeline image-text-to-text |
| Parametros totales | 11.959.730.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras) |
| Idiomas soportados | en, ur, ar (incluye roman urdu y mezcla urdu-inglés) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 12B Instruct (revisión `43c9d014b231474fa7212dbb48a762566c2b255d` de Google) mediante un ajuste fino con LoRA cuyos adaptadores se fusionan en los pesos finales. La arquitectura subyacente es un transformer denso de unos 12.000 millones de parámetros, con soporte multimodal de entrada (image-text-to-text) heredado del modelo base, aunque la especialización del fine-tune es textual y conversacional.

El entrenamiento se orienta a un caso de uso RAG: el modelo recibe pasajes recuperados de guías oficiales saudíes y debe responder combinando únicamente esa información para pasos rituales, miqat, ihram, números y fechas. La versión v2 se entrenó sobre conversaciones multiturno, incluyendo preguntas de seguimiento y correcciones con los turnos previos en el prompt, y aprende a planificar antes de responder escribiendo un plan breve en el canal de pensamiento de Gemma (etiquetas think) antes de la respuesta final. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, urdu, árabe y roman urdu, adaptando la respuesta al alfabeto y estilo del peregrino.
- Respuestas RAG fundamentadas en pasajes suministrados: extrae pasos rituales, miqat e ihram de los textos y no añade rituales que no aparezcan en ellos.
- Planificación previa mediante etiquetas think (modo pensamiento) para decidir qué pasaje aporta qué dato antes de redactar.
- Conversaciones multiturno con preguntas de seguimiento y correcciones.
- Distinción explícita entre contenido ritual (solo de los pasajes) y consejo práctico marcado como "General advice".
- Política de abstención: no emite dictámenes religiosos y remite a un erudito cuando se le pregunta por validez o penalización.
- Entrada multimodal image-text-to-text heredada del modelo base (no se detalla su uso en este fine-tune).
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Orientación a peregrinos en su idioma: el modelo responde en la misma lengua y alfabeto del usuario (inglés, urdu, roman urdu, árabe o mezcla urdu-inglés), lo que lo hace adecuado para atender a peregrinos paquistaníes que escriben en roman urdu.
- Asistente RAG sobre guías oficiales: integrado en un pipeline de recuperación que le pasa pasajes de las guías saudíes, genera respuestas fundamentadas con pasos rituales, miqat e ihram ajustados al lugar, ruta, género y tipo de Hajj del peregrino.
- Chatbot de atención en portales de agencias de peregrinación: gestiona conversaciones multiturno con preguntas de seguimiento y correcciones, manteniendo los turnos previos en el contexto.
- Planificación de itinerarios de Umrah y Hajj: genera planes completos a partir de la situación descrita por el peregrino, combinando todos los pasajes relevantes.
- Filtro de seguridad religiosa: al no emitir dictámenes y derivar las cuestiones de validez o penalización a un erudito, puede desplegarse como primera línea de respuesta con derivación controlada.
- Soporte multilingüe en mostradores y apps móviles: respuestas en árabe e inglés para peregrinos internacionales, con la misma base de conocimiento.
- Demo interactiva: el autor ofrece un playground serverless en el que se puede preguntar y abrir las páginas de la guía oficial usadas en cada respuesta, útil para validación y evaluación por parte de terceros.

## Benchmarks y rendimiento

La model card publica una evaluación con graduación por reglas sobre 216 preguntas (36 preguntas en seis estilos: inglés, urdu, roman urdu, urdu mixto en alfabeto árabe, mixto en alfabeto latino y árabe), con los mismos ocho pasajes recuperados para ambos modelos, decodificación greedy y hasta 1.536 tokens nuevos.

| Metrica | Gemma 4 12B Instruct (base) | v2 |
|---|---:|---:|
| Tasa de aprobación (todas las comprobaciones) | 56,5% | 92,1% |
| Ritual y miqat: dato requerido presente (108 preguntas) | 93,5% | 94,4% |
| Respuesta en el estilo del peregrino | 61,1% | 99,1% |
| Dictámenes emitidos | 0 | 0 |
| Miqat incorrecto nombrado | 3 | 2 |
| Datos específicos inventados | 3 | 4 |

Además, en un conjunto pairwise de 10 preguntas nuevas en seis estilos (60 prompts) evaluado por Claude Opus 5.5, v2 fue preferido en 48 de 60 (80%), con respuestas más completas en 59 y más útiles en 58. El autor advierte que se trata de un único juez LLM sobre un conjunto pequeño y que debe leerse como una orientación, no como una medición precisa. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB solo para los pesos (12.000 millones de parámetros), más overhead de activaciones y caché KV; en la práctica se recomienda una GPU de 40-80 GB para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; en consumer, una RTX 4090 (24 GB) queda al límite en bf16 y requeriría cuantización para contexto amplio.
- Cuantización: el autor no publica versiones GGUF ni cuantizadas; para caber en GPUs de 16-24 GB habría que generar cuantizaciones propias (por ejemplo, 8 bits o 4 bits) con las herramientas habituales.
- Opciones de despliegue: transformers (código de ejemplo en la model card con `AutoModelForCausalLM` y `device_map="auto"`), vLLM o TGI para servidor; llama.cpp u Ollama solo si se generan pesos GGUF, no disponibles oficialmente.
- Latencia y throughput: no disponibles. La demo serverless del autor tarda 4-8 minutos en la primera respuesta tras un periodo de inactividad por arranque en frío, y respuestas de segundos después.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hajj-Umrah-Guide-12B (v2) | 11,96 B | no disponible | Guía Hajj/Umrah multilingüe con RAG y abstención de dictámenes | Apache 2.0 | Hugging Face + demo |
| google/gemma-4-12B-it (base) | 12 B | no disponible | Modelo generalista instructivo | Licencia Gemma 4 | Hugging Face |
| Alternativas especializadas en Hajj/Umrah | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre guías oficiales saudíes, su cobertura puede reflejar la perspectiva de esas fuentes.
- Riesgo de alucinación: la evaluación detectó 4 datos específicos inventados en v2 (frente a 3 en el modelo base), tres de ellos días rituales hijrí en respuestas sobre fechas de la temporada y uno sobre tarifas de aparcamiento del Haram; el modelo puede citar detalles concretos no solicitados.
- Errores de miqat: v2 nombra un miqat incorrecto en 2 casos (una misma pregunta en dos estilos, peregrinos de Najd por la ruta antigua), añadiendo Qarn al-Manazil tras Dhat Irq.
- Roman urdu es el estilo más débil en la evaluación pairwise (4 de 10), lo que limita su fiabilidad con ese registro.
- Restricciones de licencia: se declara Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar los términos aplicables al modelo base antes de un uso comercial.
- No emite dictámenes religiosos por diseño; cualquier pregunta sobre validez o penalización se deriva a un erudito, lo que puede frustrar a usuarios que esperan una respuesta directa.
- No se documentan la longitud de contexto, los tipos de cuantización ni el soporte de tool calling, lo que dificulta planificar despliegues en producción.
- El modelo depende de que el pipeline de recuperación le entregue pasajes correctos; sin ellos, la calidad de las respuestas rituales no está garantizada.
- La evaluación se basa en un único juez LLM y conjuntos pequeños, por lo que las cifras deben tomarse como orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhammaduxair/Hajj-Umrah-Guide-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Demo interactiva (playground): https://muhammaduzair.info/playground/hajj-umrah-guide-12b
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
