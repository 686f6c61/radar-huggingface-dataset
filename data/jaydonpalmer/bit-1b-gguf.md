# Jaydonpalmer/Bit-1B-GGUF

## Resumen

Bit 1B es un ajuste fino del modelo Qwen3.5-0.8B desarrollado por Larpbase (con la colaboración de Nyx) para su aplicación Offline AI. El modelo está diseñado para funcionar íntegramente en el dispositivo, sin conexión a internet, y su objetivo principal es corregir los principales defectos del modelo base en entornos conversacionales: la tendencia a entrar en bucles de razonamiento interminables y la verbosidad excesiva. Bit 1B responde de forma directa, sin activar el modo de pensamiento, y termina sus respuestas de manera controlada.

La arquitectura subyacente es la del transformer denso de Qwen3.5-0.8B, con aproximadamente 772 millones de parámetros totales (752.393.024 en el modelo de lenguaje según la model card). El ajuste se realizó mediante LoRA de rango 64 (40,9 millones de parámetros entrenables, fusionados posteriormente) sobre 58.473 ejemplos que suman 11,6 millones de tokens. El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace compatible con llama.cpp y adecuado para despliegue en dispositivos móviles y entornos con recursos limitados.

Su relevancia actual radica en que demuestra que un modelo de menos de mil millones de parámetros puede ofrecer respuestas concisas y funcionales para asistentes offline, con soporte bilingüe inglés-español, citación de fuentes web y gestión de seguimientos conversacionales. La licencia Apache 2.0 facilita su integración comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3.5-0.8B) |
| Parametros totales | 772.845.888 (752.393.024 en el modelo de lenguaje) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (834 MB), Q4_K_M (542 MB) |
| Idiomas soportados | Inglés, español |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de la familia Qwen. El ajuste se realizó mediante LoRA con rango 64, generando 40,9 millones de parámetros entrenables que posteriormente se fusionaron en los pesos base. El entrenamiento se llevó a cabo en dos GPUs Kaggle T4 y utilizó un total de 58.473 ejemplos (11,6 millones de tokens), compuestos por: 15.178 respuestas generadas por Qwen3.6-35B-A3B sobre preguntas generales, temas de Wikipedia, chat, código y problemas verbales (tras eliminar 1.043 respuestas de Wikipedia cuyos nombres y cifras no aparecían en el artículo); 14.000 ejemplos de resultados web construidos a partir de SQuAD v2 y SQuAD-es v2; 6.252 seguimientos conversacionales procedentes de OpenAssistant oasst2 y del propio conjunto de preguntas de Bit; y 6.356 preguntas propias del modelo (significados de palabras de WordNet y Wikcionario en español, traducción inglés-español de MUSE, matemáticas), además de su nombre y conversación trivial.

La innovación técnica más destacable es la modificación de la plantilla de chat de Qwen: cada respuesta comienza siempre con un bloque think vacío, lo que fuerza al modelo a omitir el razonamiento extendido y responder directamente. Además, se eliminaron del conjunto de entrenamiento las respuestas que se repetían, lo que redujo drásticamente la tendencia al bucle. El modelo está entrenado para citar fuentes web con marcadores tipo [1] y para responder "I don't know that word." ante palabras inventadas.

## Capacidades

- Generación de texto conversacional directa, sin modo de razonamiento extendido (el bloque think se emite vacío).
- Respuestas concisas: mediana de 57 tokens frente a los 567 del modelo base en el conjunto de prueba del autor.
- Gestión de seguimientos conversacionales multi-turno.
- Citación de resultados web mediante marcadores numéricos tipo [1].
- Reconocimiento de palabras inventadas y respuesta controlada ante ellas.
- Identificación como "Bit 1B, made by Larpbase" ante preguntas sobre su identidad, nombrando su modelo base solo cuando se le pregunta explícitamente sobre ello.
- Capacidades bilingües inglés-español, incluyendo tareas de traducción.
- Razonamiento matemático básico y resolución de problemas verbales.
- Generación de código (entrenado con ejemplos de código de Qwen3.6-35B-A3B).

## Casos de uso

- Asistentes offline en aplicaciones móviles: el modelo cabe en 542 MB (Q4_K_M) o 834 MB (Q8_0), lo que permite integrarlo en apps sin conexión con latencia baja y sin dependencia de servidores externos.
- Atención al cliente automatizada en dispositivos: gestiona conversaciones multi-turno y seguimientos, con respuestas concisas que evitan los bucles del modelo base, adecuado para interfaces de chat en entornos con recursos limitados.
- Respuestas aumentadas con búsqueda web: el modelo está entrenado para citar resultados web con marcadores [1], lo que lo hace útil en asistentes que combinan recuperación de información con generación.
- Traducción inglés-español en el dispositivo: entrenado con datos de MUSE, puede realizar traducciones básicas sin conexión en aplicaciones de viaje o comunicación.
- Procesamiento de lenguaje natural en entornos embebidos: al ejecutarse con llama.cpp, puede desplegarse en dispositivos con poca memoria (Raspberry Pi, móviles de gama media) para tareas de clasificación, extracción o generación breve.
- Educación y consulta de definiciones: entrenado con significados de WordNet y Wikcionario en español, puede responder preguntas sobre vocabulario y definiciones, además de resolver problemas matemáticos básicos.
- Prototipado rápido de agentes conversacionales: la licencia Apache 2.0 y el formato GGUF permiten experimentar con asistentes personalizados sin costes de licencia ni infraestructura cloud.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la evaluación interna del autor en la app Offline AI (llama.cpp b11700, temperatura 0.7, top-p 0.95, min-p 0.05, 40 preguntas abiertas con límite de 700 tokens):

| Métrica | Qwen3.5-0.8B | Bit 1B Q8_0 | Bit 1B Q4_K_M |
|---|---|---|---|
| Se repite o no termina | 13 / 40 | 0 / 40 | 0 / 40 |
| Longitud mediana de respuesta | 567 tokens | 57 tokens | 57 tokens |

En preguntas sobre su identidad (55 respuestas en total), las respuestas que mencionan Qwen pasaron de 34/55 en la versión 1 (Q8_0) a 1/55 en Q8_0 y 3/55 en Q4_K_M de la versión 2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q8_0 (834 MB de pesos) y unos 700 MB para Q4_K_M (542 MB de pesos), más el overhead del contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo está pensado para ejecución en CPU y dispositivos móviles.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 3050, RTX 4090) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp (probado con la versión b11700), Ollama, y cualquier runtime compatible con GGUF. Los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido y la ausencia de modo de razonamiento sugieren latencias bajas en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bit 1B | 772,8 M | No disponible | Apache 2.0 | GGUF | Ajuste de Qwen3.5-0.8B, respuestas directas sin razonamiento |
| Qwen3.5-0.8B | ~800 M | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo base; tiende a bucles y respuestas largas |
| Bit 2B | No disponible | No disponible | No disponible | GGUF | Versión mayor del mismo autor, recomendada para dispositivos con más espacio |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de 0,8B: sin búsqueda web puede inventar hechos sobre personas poco conocidas y eventos recientes (el autor señala que se equivoca con la fecha de lanzamiento de GTA 6).
- Frecuentemente se equivoca al indicar su propio número de parámetros (el autor confirma que tiene 752.393.024 en el modelo de lenguaje).
- Riesgo de alucinación inherente a su tamaño; el autor recomienda verificar cualquier información importante.
- El contexto máximo no está documentado, lo que limita la planificación de despliegues con ventanas largas.
- Soporte limitado a inglés y español; no se garantiza un rendimiento adecuado en otros idiomas.
- Aunque la licencia es Apache 2.0, el modelo se distribuye solo en GGUF, lo que restringe su uso a runtimes compatibles con este formato.
- El ajuste está orientado a la app Offline AI; su comportamiento fuera de ese entorno (plantilla de chat modificada con bloque think vacío) puede requerir adaptaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaydonpalmer/Bit-1B-GGUF
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Bit 2B (versión mayor recomendada por el autor): https://huggingface.co/Jaydonpalmer/Bit-2B-GGUF
