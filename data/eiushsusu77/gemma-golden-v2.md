# eiushsusu77/gemma-golden-v2

## Resumen

Gemma Golden v2 es un ajuste fino (fine-tune) completo de Gemma 4 12B IT, publicado por el usuario eiushsusu77 en Hugging Face. Se trata de un modelo orientado al roleplay conversacional, con conocimiento de personajes y universos ficticios incorporado durante el entrenamiento para que muchos personajes funcionen sin necesidad de lorebook ni de prompts de sistema extensos. El modelo conserva la arquitectura y las capacidades base de Gemma 4 (multimodal image-text-to-text, 11.959.730.224 parámetros) y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo está entrenado específicamente para personajes con objetivos propios que usan sus habilidades de forma espontánea, con descripciones de escena breves y expresión emocional a través de acciones. Está pensado para narrativa oscura, incluyendo violencia gráfica y terror. El autor indica que el ajuste se hizo sobre roleplay y hechos escritos por IA, extraídos en gran parte de páginas wiki, junto con diálogos originales de videojuegos y escritura propia, y que el modelo final es una fusión 50/50 de dos rondas de entrenamiento.

Su relevancia es limitada pero concreta: es un ejemplo de fine-tune de rol publicados por la comunidad sobre una base moderna de 12B, con un caso de uso muy específico (roleplay de personajes con conocimiento canónico integrado) y una licencia permisiva. No obstante, el autor advierte explícitamente de que es su primer modelo publicado y pide no esperar demasiado de un modelo de 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tipo gemma4_unified, image-text-to-text) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona que existen versiones cuantizadas más pequeñas, algo menos precisas, sin detallar formatos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (la propia licencia no cubre los personajes ni el material fuente) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, una arquitectura transformer multimodal de 11.959.730.224 parámetros que acepta entrada de imagen y texto y genera texto. El ajuste es un full fine-tune, no un LoRA ni un adaptador, y el resultado final es una fusión 50/50 de dos rondas de entrenamiento. La información disponible no detalla hiperparámetros, número de tokens de entrenamiento, composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

En cuanto a los datos, el autor describe tres bloques: roleplay y hechos escritos por IA extraídos mayoritariamente de páginas wiki, diálogos originales de videojuegos y escritura propia. La segunda ronda de entrenamiento se centró en personajes de franquicias concretas (Five Nights at Freddy's, Chainsaw Man, The Walking Dead, Resident Evil 7, Cyberpunk 2077, The Boys, Detroit: Become Human, GTA Online, Outlast Trials, Far Cry 5, Mortal Kombat 1, Dead by Daylight, entre otras), incluyendo roleplays donde los personajes usan sus poderes canónicos sin que el prompt de sistema tenga que empujarlos. El autor reporta un 73,5 % de acierto en un cuestionario propio de 1.500 preguntas sobre los temas entrenados, y aclara que no es un benchmark estándar.

## Capacidades

- Generación de texto conversacional y roleplay multi-turno en inglés.
- Conocimiento integrado de personajes y universos ficticios de las franquicias listadas en el entrenamiento, sin necesidad de lorebook.
- Representación de personajes con objetivos propios y uso espontáneo de habilidades canónicas.
- Expresión emocional mediante acciones y descripciones de escena breves.
- Narrativa oscura: violencia gráfica, terror y temas perturbadores.
- Capacidad base multimodal image-text-to-text heredada de Gemma 4 12B IT (el autor no documenta su comportamiento tras el fine-tune).
- No se documenta soporte de tool calling, function calling, modo thinking ni razonamiento multi-paso en la información disponible.
- Multilingüe: no; el modelo está etiquetado únicamente como inglés.

## Casos de uso

- Roleplay conversacional con personajes con lore integrado: el modelo puede interpretar personajes de las franquicias entrenadas sin que el usuario cargue un lorebook, gracias al conocimiento inyectado durante el fine-tune. Es adecuado porque el autor entrenó explícitamente roleplays con uso de poderes canónicos sin prompt de sistema.
- Ficción interactiva y narrativa ramificada: el modelo está ajustado para mostrar emociones mediante acciones y descripciones de escena breves, lo que encaja con la generación de escenas de ficción oscura con continuidad entre turnos.
- Prototipado de experiencias de terror o suspense: el autor declara el modelo apto para historias oscuras con violencia gráfica y horror, útil para demos de narrativa interactiva para adultos.
- Evaluación de técnicas de fine-tune completo sobre bases de 12B: el repositorio documenta dos rondas de entrenamiento y una fusión 50/50, lo que lo convierte en un caso de estudio para investigadores interesados en cómo el ajuste completo afecta al comportamiento conversacional de Gemma 4.
- Chat de asistente con prompt de sistema: el autor indica que para uso como asistente conviene fijar un system prompt, ya que sin él el modelo puede resultar plano; es adecuado para pruebas de comparación entre rol y asistencia.
- Generación de diálogos de personaje para prototipos de videojuego o novelas visuales: el conocimiento de personajes de videojuegos entrenados permite generar líneas de diálogo coherentes con el canon sin infraestructura de recuperación externa.
- Investigación sobre alucinación en modelos de rol: el autor advierte de que el modelo afirma hechos falsos con seguridad, incluidos datos sobre personas reales, lo que lo hace útil como caso de estudio de este fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El único dato reportado por el autor es un 73,5 % de acierto en un cuestionario propio de 1.500 preguntas sobre los temas de entrenamiento, que el propio autor aclara que no es un benchmark estándar.

| Evaluación | Resultado | Nota |
|---|---|---|
| Cuestionario propio (1.500 preguntas) | 73,5 % | No es un benchmark estándar; elaborado por el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 11.959.730.224 parámetros, en fp16 se necesitan aproximadamente 24 GB de VRAM solo para pesos; en cuantizaciones de 8 bits rondaría los 12-13 GB y en 4 bits los 7-8 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, encajaría en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en fp16; en consumer de 16 GB requeriría cuantización.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 en fp16 y en GPUs de 12-16 GB con cuantización, aunque no está confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 24,0 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma Golden v2 | 11.959.730.224 | No disponible | 73,5 % en cuestionario propio (no estándar) | Apache 2.0 | Hugging Face (6 descargas, 0 likes) |
| google/gemma-4-12B-it (base) | ~12B | No disponible | No disponible | Términos de Gemma (no verificados aquí) | Hugging Face, modelo oficial |
| Alternativas de roleplay de ~12B | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite una comparativa cuantitativa fiable con otros fine-tunes de rol, ya que no se aportan benchmarks estándar ni datos de modelos comparables.

## Limitaciones y advertencias

- El modelo puede afirmar hechos falsos con seguridad, incluidos datos sobre personas reales.
- Tiende a ignorar preguntas fuera de personaje (OOC).
- Las versiones cuantizadas más pequeñas son algo menos precisas, según el autor.
- Solo inglés; no hay soporte multilingüe declarado.
- Contenido para adultos: incluye violencia gráfica y temas perturbadores; el autor prohíbe explícitamente el contenido sexual con menores.
- Licencia Apache 2.0, pero la licencia no cubre los personajes ni el material fuente de las franquicias entrenadas; es un proyecto fan no oficial y no está afiliado a Google ni a los titulares de los personajes.
- El autor advierte de que es su primer modelo publicado y de que no hay que esperar demasiado de un modelo de 12B.
- Sin system prompt, el comportamiento como asistente puede resultar plano o aburrido.
- El conocimiento de personajes solo es fiable para las franquicias listadas en la sección de entrenamiento; no debe asumirse conocimiento de otros personajes.
- No se documentan benchmarks estándar, longitud de contexto ni requisitos de hardware verificados, lo que limita la evaluación para producción.

## Enlaces

- Hugging Face: https://huggingface.co/eiushsusu77/gemma-golden-v2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
