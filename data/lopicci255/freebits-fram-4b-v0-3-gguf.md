# lopicci255/FreeBits-FRAM-4B-v0.3-GGUF

## Resumen

FreeBits FRAM 4B v0.3 es un ajuste fino mediante LoRA del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario lopicci255 y orientado a tareas de asistente de investigación para la redacción de FreeBits. Su función principal es seleccionar herramientas de búsqueda, leer extractos archivados y extraer hechos estructurados en JSON, preservando matices como "up to" y distinguiendo resultados de búsqueda de evidencia recuperada. El modelo se distribuye como GGUF cuantizado en Q6_K, lo que permite ejecutarlo localmente con llama.cpp sin necesidad de un adaptador separado.

Con 4.022.468.096 parámetros (aproximadamente 4B) y una ventana de contexto configurada en 8.192 tokens durante la evaluación, el modelo está pensado para flujos de extracción de información y tool calling en inglés e italiano. Su relevancia radica en que demuestra cómo un ajuste fino pequeño y específico (LoRA de rango 32 sobre 12.800 conversaciones sintéticas) puede mejorar drásticamente el rendimiento en una tarea acotada frente al modelo base: 97,5% frente a 43,125% en el conjunto de evaluación del autor.

La ficha se basa únicamente en la información publicada en el repositorio de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuración de evaluación; contexto de entrenamiento 4.096 |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | Inglés (en), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3.306.260.864 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y se ha ajustado mediante LoRA con Unsloth Studio. El adaptador del paso 400 (de una ejecución de 800 pasos) se fusionó en el modelo y posteriormente se cuantizó a Q6_K. La arquitectura subyacente es la de un transformer de Qwen3, aunque la model card no detalla capas, dimensiones ni mecanismos de atención específicos.

El entrenamiento utilizó 12.800 conversaciones sintéticas, con un tamaño de lote efectivo de 16, contexto de 4.096 tokens y rango LoRA de 32. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales. La innovación destacable es el enfoque en preservar calificadores y distinguir resultados de búsqueda de evidencia recuperada, además de la integración de tool calling nativo de Qwen3 mediante la plantilla Jinja de llama.cpp.

## Capacidades

- Generación de texto y extracción de información estructurada en JSON.
- Tool calling / function calling nativo (cuatro funciones definidas en `tools.json` que la aplicación debe implementar).
- Selección automática de herramientas de búsqueda y lectura de extractos archivados.
- Preservación de matices y calificadores en la extracción de hechos.
- Distinción entre resultados de búsqueda y evidencia recuperada.
- Soporte multilingüe limitado a inglés e italiano.
- Capacidad de razonamiento multi-paso orientada a flujos de investigación.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Extracción de hechos estructurados en redacciones: el modelo recibe extractos de noticias y devuelve JSON con campos como versión y rendimiento, preservando calificadores ("up to 42 Gbps"), adecuado para pipelines de verificación factual.
- Asistente de investigación con tool calling: selecciona funciones de búsqueda y lectura de archivo, integrándose en aplicaciones que implementan las cuatro funciones definidas y validan argumentos.
- Normalización de información técnica: convierte texto libre en objetos JSON con tipos consistentes, útil para alimentar bases de datos o sistemas de monitorización.
- Procesamiento bilingüe inglés-italiano: gestiona consultas y extracciones en ambos idiomas, adecuado para equipos editoriales con contenido en esas lenguas.
- Automatización de resúmenes verificables: distingue evidencia recuperada de resultados de búsqueda, reduciendo afirmaciones no respaldadas en flujos de curación de contenido.
- Evaluación de calidad de fuentes: el modelo puede señalar afirmaciones no soportadas por el extracto, como se observa en su comportamiento en las pruebas del autor.
- Integración en servidores locales con llama.cpp: despliegue en `llama-server` con `--jinja` para exponer la API de tool calling en entornos controlados.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 160 casos sintéticos retenidos (20 familias de tareas), con resultados simulados y sin herramientas en vivo:

| Modelo | Italiano | Inglés | Total |
|---|---:|---:|---:|
| Qwen3-4B-Instruct-2507 original | 36/80 | 33/80 | 69/160 (43,125%) |
| FreeBits FRAM CK400 | 79/80 | 77/80 | 156/160 (97,5%) |

Ambos modelos superaron 68 casos; FRAM solo superó 88, el original solo 1 y ambos fallaron 3. FRAM omitió una afirmación no soportada en tres comparaciones en inglés y usó una URL en lugar de la cadena de búsqueda solicitada en un caso en italiano. Además, se menciona una suite de regresión de 96 casos usada para selección de checkpoint y refinamiento de prompt, con resultado final 96/96 como dato de desarrollo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q6_K ocupa 3.306.260.864 bytes (aproximadamente 3,3 GB), por lo que se necesita al menos ~4 GB de VRAM para cargar el modelo, más overhead de contexto (8.192 tokens) y runtime.
- GPU recomendadas: no se especifican en la model card; por tamaño, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: sí, en cualquier GPU con 6 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), y por formato GGUF es compatible con Ollama y otros runtimes basados en llama.cpp. No se menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La evaluación usó temperatura 0, top_k 20, top_p 0,95, semilla 3407, max_tokens 2048, selección automática de herramientas y streaming desactivado, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento en la suite del autor |
|---|---|---|---|---:|---|
| FreeBits FRAM 4B v0.3 | 4,02B | 8.192 (evaluación) | Apache 2.0 | GGUF Q6_K | 156/160 (97,5%) |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible en esta ficha | Apache 2.0 | Safetensors / GGUF | 69/160 (43,125%) |
| Alternativas de ~4B con tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa documentada es frente a su modelo base. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: el autor señala que FRAM omitió una afirmación no soportada en tres casos en inglés y usó una URL en lugar de la cadena de búsqueda en un caso en italiano; la fiabilidad en investigación en vivo no está medida.
- Limitaciones de contexto: el entrenamiento usó contexto de 4.096 tokens; la evaluación, 8.192. No se garantiza comportamiento más allá de esa ventana.
- Limitaciones de idioma: solo inglés e italiano; no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la aplicación debe implementar control de acceso, presupuestos de peticiones y permisos de publicación; el autor advierte explícitamente de no conceder derechos de publicación basándose en la salida del modelo.
- Caveats para producción: el material recuperado debe tratarse como no confiable; los resultados de evaluación son sintéticos y comparten estructura con los datos de entrenamiento, por lo que no miden capacidades generales no relacionadas; el conjunto de regresión de 96 casos es un resultado de desarrollo, no una validación independiente.
- El modelo está diseñado para un dominio acotado (asistente de redacción FreeBits) y su rendimiento fuera de ese dominio no está evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lopicci255/FreeBits-FRAM-4B-v0.3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
