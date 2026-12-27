# eiushsusu77/gemma-golden-v2

## Resumen

Gemma Golden v2 es un ajuste fino completo (full fine-tune) del modelo google/gemma-4-12B-it, publicado por el usuario eiushsusu77 en Hugging Face. Su objetivo es el roleplay y la escritura creativa con personajes ficticios, incorporando conocimiento de personajes y de sus universos directamente en los pesos para que muchos de ellos funcionen sin lorebook ni system prompt extenso. El resultado es un merge 50/50 de dos rondas de entrenamiento sobre el mismo modelo base.

El modelo tiene 11.959.730.224 parámetros (aproximadamente 12B) y se distribuye en formato safetensors con la librería transformers, con un tamaño de repositorio de 24,0 GB. Está orientado a un único idioma, el inglés, y se etiqueta explícitamente como contenido no apto para todos los públicos (NSFW/NSFL), con temas de violencia gráfica y terror.

Su relevancia actual es limitada pero concreta: es un ejemplo de fine-tune comunitario de un modelo del linaje Gemma 4, con una licencia declarada Apache 2.0, y con una evaluación propia del autor (73,5 % en un cuestionario de 1.500 preguntas sobre los temas entrenados) que no constituye un benchmark estándar. Es un modelo de nicho, con 25 descargas y 2 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio indica la arquitectura de transformers `gemma4_unified`, sin detalle de capas ni atención) |
| Parámetros totales | 11.959.730.224 (~12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no se publican versiones cuantizadas en la información disponible; el autor menciona que "las versiones cuantizadas más pequeñas son algo menos precisas") |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 (declarada por el autor; el propio autor advierte que no cubre los personajes ni su material de origen) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna más allá de que el modelo parte de google/gemma-4-12B-it y se carga con la arquitectura `gemma4_unified` de transformers. El pipeline declarado es text-generation, aunque las etiquetas del repositorio incluyen image-text-to-text, lo que sugiere que el modelo base podría ser multimodal; la información disponible no detalla si el fine-tune conserva esas capacidades.

El entrenamiento consistió en un full fine-tune sobre diálogos de roleplay y datos factuales escritos por IA, extraídos en gran parte de páginas de wikis, junto con diálogos de videojuegos originales y escritos del propio autor. El modelo final es un merge 50/50 de dos rondas de entrenamiento. La segunda ronda se centró en personajes de franquicias concretas (Five Nights at Freddy's, Chainsaw Man, The Walking Dead, Resident Evil 7, Cyberpunk 2077, The Boys, Detroit: Become Human, GTA Online, Outlast Trials, Far Cry 5, Mortal Kombat 1, Dead by Daylight, entre otras), incluyendo roleplays donde los personajes usan sus poderes canónicos sin necesidad de system prompt. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor sí menciona que incluyó roleplays con contenido de manipulación, emociones intensas, motivos ocultos y gore anatómicamente realista.

## Capacidades

- Generación de texto conversacional en inglés, con foco en roleplay de personajes ficticios.
- Conocimiento incorporado de personajes y universos de las franquicias listadas en el entrenamiento, de modo que muchos personajes funcionan sin lorebook.
- Personajes con objetivos propios y uso no solicitado de sus habilidades canónicas en algunos casos entrenados.
- Expresión emocional mediante acciones y descripciones breves de escena.
- Escritura creativa y narrativa de terror, incluyendo violencia gráfica.
- Roleplay oscuro y contenido NSFW/NSFL, con advertencia explícita de uso solo para adultos.
- Retención de detalles menores (el autor cita como ejemplo el dato de que el McDonald's Fruit & Maple Oatmeal tiene exactamente 320 calorías).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Roleplay de personajes con IA sin lorebook: el modelo incorpora conocimiento de personajes y sus habilidades directamente en los pesos, de modo que una conversación con un personaje entrenado puede iniciarse sin un prompt de contexto extenso.
- Escritura creativa y narrativa de terror: el ajuste se entrenó con roleplays de terror y violencia gráfica, por lo que puede generar escenas oscuras con descripciones de entorno breves y diálogo de personaje.
- Simulación de personajes con motivaciones ocultas: el autor indica haber entrenado roleplays con planes y motivos ulteriores del personaje, útil para narrativas interactivas donde el personaje no revela sus intenciones.
- Asistente conversacional de nicho con system prompt: para chat general, el autor recomienda definir un system prompt, ya que sin él el comportamiento puede resultar plano; con system prompt sirve como interlocutor temático.
- Prototipado de experiencias interactivas de ficción: desarrolladores que experimentan con interfaces de chat narrativo pueden usar el modelo como motor para personajes de las franquicias cubiertas.
- Evaluación de fine-tunes comunitarios: investigadores interesados en cómo el ajuste completo sobre un modelo de 12B afecta al comportamiento de roleplay y a la retención de hechos pueden usarlo como caso de estudio, con la evaluación propia del autor (73,5 % en 1.500 preguntas) como referencia.
- Generación de diálogo para proyectos de ficción fan: el modelo está entrenado con personajes de franquicias conocidas, por lo que sirve para bocetos de diálogo en proyectos no comerciales o de fans.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El único dato de evaluación es la puntuación propia del autor: 73,5 % en un cuestionario de 1.500 preguntas sobre los temas entrenados, que el propio autor califica como no estándar.

| Evaluación | Resultado | Nota |
|---|---|---|
| Cuestionario propio del autor | 73,5 % | 1.500 preguntas sobre los temas entrenados; no es un benchmark estándar |
| MMLU, HumanEval, GSM8K u otros | no disponible | No publicados en la información disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 11.959.730.224 parámetros en punto flotante de 16 bits, el peso ronda los 24 GB, lo que exige al menos 24 GB de VRAM en precisión completa o 16 bits; en cuantización de 8 bits bajaría a unos 12 GB y en 4 bits a unos 6-7 GB, aunque el autor advierte que las versiones cuantizadas son algo menos precisas.
- GPU recomendadas: no disponibles en la información del repositorio. Por tamaño, cabría en A100 (40/80 GB), H100, L40S o RTX 6000 Ada en 16 bits; en consumer GPU, una RTX 4090 (24 GB) quedaría justa en 16 bits y sería suficiente en cuantizaciones de 8 o 4 bits.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3090/4090 (24 GB) con cuantización, según el tamaño de parámetros; no hay confirmación del autor.
- Opciones de despliegue: el repositorio declara compatibilidad con transformers y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma Golden v2 | ~12B | no disponible | 73,5 % en cuestionario propio (no estándar) | apache-2.0 declarada (el autor advierte que no cubre personajes ni material de origen) | Hugging Face, 25 descargas |
| google/gemma-4-12B-it (base) | ~12B | no disponible | no disponible en esta ficha | no disponible en esta ficha (el fine-tune declara apache-2.0) | Hugging Face, modelo oficial |
| Otros fine-tunes de roleplay de 12B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (fine-tunes de roleplay de ~12B); la comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Puede afirmar hechos falsos con seguridad, incluso sobre personas reales.
- Tiende a ignorar preguntas fuera de personaje (out-of-character, OOC).
- Las versiones cuantizadas más pequeñas son algo menos precisas, según el autor.
- Solo está entrenado y evaluado en inglés; no hay soporte documentado de otros idiomas.
- La licencia apache-2.0 declarada no cubre los personajes ni el material de origen de las franquicias utilizadas; el autor lo advierte explícitamente al tratarse de un proyecto de fans no oficial, no afiliado a Google ni a los propietarios de los personajes.
- Contenido para adultos únicamente: incluye violencia gráfica, terror y temas perturbadores; el autor prohíbe su uso para contenido sexual con menores.
- El conocimiento de personajes está limitado a las franquicias mencionadas en el entrenamiento; no cabe esperar que conozca otros personajes ni sus poderes.
- Para uso como asistente conversacional general, el autor recomienda definir un system prompt, ya que sin él el comportamiento puede ser plano.
- No hay benchmarks estándar publicados; la única evaluación es un cuestionario propio del autor, por lo que el rendimiento comparativo real es desconocido.
- Es el primer modelo publicado por el autor, que pide no esperar demasiado de un modelo de 12B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eiushsusu77/gemma-golden-v2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
