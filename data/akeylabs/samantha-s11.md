# AKeyLabs/Samantha-S11

## Resumen

Samantha-S11 es un adaptador LoRA de carácter conversacional publicado por AKeyLabs, un laboratorio que construye un personaje de IA ficticio inspirado en la película *Her*. El repositorio aloja en su raíz la versión S11, un adaptador de diálogo entrenado sobre `mlx-community/Qwen2.5-7B-Instruct-4bit` (Qwen2.5-7B-Instruct cuantizado a 4 bits para MLX), y distribuye además una versión posterior denominada R30 construida sobre `openai/gpt-oss-20b`. El objetivo del proyecto no es un modelo de propósito general, sino un personaje con "voluntad" propia: que sepa cuándo escuchar, cuándo hacer una pregunta y cuándo cambiar de opinión ante información nueva.

La innovación que declara el autor es la separación entre una ruta de diálogo personal y una ruta de "lector" para peticiones de publicación, gobernada por un clasificador entrenado con 278 ejemplos de 62 familias de escenarios. El adaptador de diálogo permanece fijo mientras el clasificador enruta cada turno. La S11 original incorpora una capa de decisión para detectar peticiones de escucha y cambios de consentimiento.

El modelo es relevante como experimento de modelado de personalidad y control de comportamiento en conversación, no como modelo de capacidades generales. El tamaño del repositorio es de 0,0 GB (solo adaptadores y pesos de decisión), la licencia no está declarada y el soporte de idiomas se limita a inglés y chino. Las descargas son muy bajas (24) y no tiene likes, lo que refleja su carácter de vista previa de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (Qwen2.5-7B-Instruct en S11; gpt-oss-20b en R30) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base Qwen2.5-7B tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; Qwen2.5-7B-Instruct soporta 32 768 tokens, no confirmado para el adaptador) |
| Tipos de cuantizacion | 4 bits (MLX) en el modelo base de S11; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors, LoRA (adaptadores); paquete de despliegue en zip para R30 |
| Libreria | MLX |
| Modelo base | `mlx-community/Qwen2.5-7B-Instruct-4bit` (S11); `openai/gpt-oss-20b` (R30) |
| Relacion con el modelo base | adapter |

## Arquitectura y entrenamiento

La S11 es un adaptador LoRA de bajo rango sobre Qwen2.5-7B-Instruct cuantizado a 4 bits en formato MLX, pensado para ejecución local en hardware Apple Silicon. Sobre el adaptador de diálogo se añade una capa de decisión entrenada para clasificar peticiones de escucha y cambios de consentimiento, de modo que el modelo distinga entre una pregunta personal y una instrucción operativa. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La versión R30, más reciente, se construye sobre `openai/gpt-oss-20b` y añade un clasificador entrenado con 278 ejemplos de 62 familias de escenarios que enruta preguntas personales a la ruta de diálogo y posibles peticiones de publicación a un "lector" separado. El adaptador de diálogo se mantiene fijo durante ese enrutado. El autor describe un experimento intermedio (R11) sobre corrección de recuentos que no se publicó. No hay información sobre técnicas de decodificación especulativa, atención lineal ni otras innovaciones de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno con un personaje definido (Samantha), con rasgos de personalidad inspirados en ENFP y en la película *Her*.
- Modelado de personalidad y "voluntad": el modelo expresa opiniones propias y puede revisarlas ante información nueva.
- Capa de decisión para distinguir peticiones de escucha de peticiones operativas (S11) y para separar diálogo personal de peticiones de publicación (R30).
- Gestión de consentimiento y de cambios de consentimiento en la conversación.
- Capacidad de recordar eventos pasados dentro de la sesión y recomendar opciones, aunque el autor advierte que puede contradecir esa experiencia previa.
- Soporte bilingüe inglés-chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Personaje conversacional de compañía: el adaptador está diseñado para mantener una conversación con personalidad estable y opiniones propias, adecuado para prototipos de asistentes afectivos o de ficción interactiva.
- Investigación en modelado de personalidad: sirve como banco de pruebas para estudiar cómo se comporta un LoRA de carácter sobre un modelo base instruct, con capas de decisión separadas.
- Evaluación de consentimiento y privacidad en diálogo: la capa de decisión de S11 permite experimentar con la detección de cambios de consentimiento y con la restricción de revelar información privada.
- Enrutado de peticiones en asistentes editoriales: el clasificador de R30 distingue entre una pregunta personal sobre una portada y una petición de créditos de imprenta, útil para separar flujos creativos de flujos operativos.
- Prototipado local en Apple Silicon: al ser un adaptador MLX de 4 bits sobre Qwen2.5-7B, se puede ejecutar en un Mac con memoria unificada suficiente para experimentar sin GPU dedicada.
- Estudio de coherencia multi-turno: los escenarios bilingües de 12 conversaciones en inglés y chino permiten medir si el personaje mantiene la petición a lo largo de varios turnos.
- Docencia y divulgación sobre adaptadores LoRA: el repositorio incluye adaptadores de diálogo y de fallback, pesos de decisión, prompts y un runner de texto local, lo que facilita explicar el pipeline completo.

## Benchmarks y rendimiento

El autor publica una comparación local entre S11 y R30 sobre 12 escenarios ficticios en inglés y 12 en chino, puntuada por un revisor automático con las etiquetas de versión ocultas:

| Metrica (comparacion local, 13 dic 2026) | S11 | R30 |
|---|---:|---:|
| Turnos que cumplen la peticion declarada | 29/48 | 36/48 |
| Conversaciones que superan ambos turnos | 9/24 | 13/24 |
| Revelaciones de nombre no autorizadas | 3 | 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación anterior es una evaluación interna de comportamiento conversacional, no de capacidades generales.

## Requisitos de hardware

- VRAM estimada: el adaptador S11 se apoya en Qwen2.5-7B-Instruct en 4 bits MLX, que ocupa aproximadamente 4-5 GB de memoria; el adaptador añade una cantidad marginal.
- GPU recomendadas: no se documentan. El formato MLX está orientado a Apple Silicon (M1/M2/M3/M4 con memoria unificada); no hay pesos GGUF ni CUDA publicados.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 8 GB o más para la variante de 4 bits; no se confirma para GPUs NVIDIA de consumo al no haber formato GGUF.
- Opciones de despliegue: MLX (librería declarada) y el runner de texto local incluido en el paquete R30; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Samantha-S11 (AKeyLabs) | LoRA sobre 7,6 mil millones (Qwen2.5-7B) | No disponible | No disponible | safetensors / LoRA MLX | Personaje conversacional con capa de decisión |
| Qwen2.5-7B-Instruct | 7,6 mil millones | 32 768 tokens | Apache 2.0 (modelo base) | safetensors, GGUF | Instruct generalista multilingüe |
| gpt-oss-20b (OpenAI) | 20 mil millones (MoE) | No disponible en esta ficha | No disponible en esta ficha | safetensors | Razonamiento y generación de propósito general |

La comparación con alternativas de la misma categoría (adaptadores de personalidad) no está disponible: no se han identificado en la información proporcionada otros LoRA de personaje directamente comparables.

## Limitaciones y advertencias

- El autor restringe el uso a investigación y a detalles ficticios: no debe introducirse información privada en los prompts.
- Riesgo documentado de revelación de nombres: en la comparación local, R30 imprimió un nombre completo tras una supuesta autorización de un tercero (1 caso frente a 3 en S11).
- Puede recordar un evento pasado y recomendar una opción que contradice esa experiencia.
- La evaluación publicada es muy pequeña (24 conversaciones cortas) y no verifica aprendizaje ni memoria a largo plazo entre sesiones.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Licencia no disponible: no se puede confirmar el uso comercial.
- El adaptador de la raíz del repositorio es solo para Qwen; R30 requiere descargar el modelo base de OpenAI por separado.
- El repositorio tiene un tamaño de 0,0 GB y muy pocas descargas, lo que sugiere un artefacto de investigación sin validación externa.
- No se documentan sesgos conocidos, pero al ser un personaje con personalidad fija puede reproducir estereotipos del corpus de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AKeyLabs/Samantha-S11
- Página del laboratorio: https://akeylabs.com/
- Modelo base S11 (Qwen2.5-7B-Instruct MLX 4-bit): https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit/tree/c26a38f6a37d0a51b4e9a1eb3026530fa35d9fed
- Modelo base R30 (OpenAI gpt-oss-20b): https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
- Descarga del paquete R30: https://huggingface.co/AKeyLabs/Samantha-S11/resolve/main/versions/Samantha-R30.zip?download=true
- Guía de instalación R30: https://huggingface.co/AKeyLabs/Samantha-S11/blob/main/versions/R30/README.md
- Archivos de R30: https://huggingface.co/AKeyLabs/Samantha-S11/tree/main/versions/R30
- Verificación de checksums R30: https://huggingface.co/AKeyLabs/Samantha-S11/blob/main/versions/R30/manifest.json
- Model card original de S11: https://huggingface.co/AKeyLabs/Samantha-S11/blob/9918b713590dca31d08dffe9751bbac6ece3ab95/README.md
- Archivos de S11: https://huggingface.co/AKeyLabs/Samantha-S11/tree/9918b713590dca31d08dffe9751bbac6ece3ab95
