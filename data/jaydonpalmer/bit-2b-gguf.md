# Jaydonpalmer/Bit-2B-GGUF

## Resumen

Bit 2B es un ajuste fino de Qwen3.5-2B, el modelo de lenguaje de 1.942.653.248 parámetros desarrollado por el equipo Qwen de Alibaba bajo licencia Apache 2.0. El ajuste lo realiza Larpbase (con Nyx) para su aplicación Offline AI, y esta ficha cubre la distribución en formato GGUF publicada por Jaydonpalmer. El objetivo del modelo es distinto al de un LLM conversacional convencional: responde de inmediato sin emitir razonamiento intermedio, se detiene al terminar, gestiona preguntas de seguimiento y responde a partir de resultados web con citas en formato [1].

La relevancia de esta versión radica en su orientación a despliegue local y móvil: se distribuye únicamente en GGUF para llama.cpp, con cuantizaciones desde F16 hasta Q4_K_M (1,31 GB), y está entrenado para evitar el fallo típico de los modelos pequeños en conversación, que es repetirse o no terminar nunca. Según la model card, en una prueba de 40 preguntas abiertas con límite de 700 tokens, Bit 2B no se repitió ni quedó sin cerrar en ninguna (0/40), frente a 15/20 de Qwen3.5-2B en la prueba del propio entrenamiento.

El modelo está pensado para inglés y español, con una plantilla de chat derivada de la de Qwen en la que cada respuesta comienza con un bloque de etiquetas think vacío, de modo que el modelo no consume tokens en razonamiento explícito. Es, por tanto, una opción para asistentes offline de baja latencia más que para tareas de razonamiento complejo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles de atención no disponibles) |
| Parámetros totales | 1.942.653.248 (aprox. 1,88 mil millones según el propio modelo) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16, BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Inglés, español |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); no se distribuyen safetensors en este repo |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamaño del repo | 11,2 GB |
| Descargas | 1.386 |

## Arquitectura y entrenamiento

El modelo parte de los pesos congelados de Qwen3.5-2B en fp16 y aplica un LoRA de rango 64 con 62,5 millones de parámetros entrenables, que posteriormente se fusiona con la base. El entrenamiento se ejecutó sobre dos GPU Kaggle T4 y utilizó 43.323 ejemplos (9,7 millones de tokens), compuestos por 15.178 respuestas generadas por Qwen3.6-35B-A3B como profesor (preguntas generales, temas de Wikipedia, chat, código y problemas verbales de matemáticas), 14.000 ejemplos de respuesta a partir de resultados web construidos con SQuAD v2 y SQuAD-es v2, 6.252 seguimientos conversacionales procedentes de OpenAssistant oasst2 y del propio conjunto de preguntas de Bit, y 6.356 preguntas propias (significados de palabras de WordNet y Wikcionario en español, traducción inglés-español de MUSE, matemáticas, su nombre y charla trivial).

El proceso de curación incluye la eliminación de 1.043 respuestas de Wikipedia cuyos nombres y números no aparecían en el artículo, la conversión en ejemplos de "prefiero no adivinar" de los temas en los que el profesor se equivocó, y la eliminación de todas las respuestas que se repetían. La innovación principal no es arquitectónica sino de comportamiento: la plantilla de chat es la de Qwen salvo que cada respuesta empieza con un bloque de etiquetas think vacío, lo que fuerza al modelo a contestar sin cadena de razonamiento. La pérdida en tokens de respuesta sobre datos retenidos baja de 1,47 a 1,10 en chat inglés, de 1,61 a 1,10 en chat español, de 0,66 a 0,44 en código, de 0,61 a 0,18 en matemáticas, de 1,50 a 1,07 en Wikipedia y de 1,17 a 0,13 en resultados web.

## Capacidades

- Generación de texto conversacional en inglés y español, con respuestas directas sin razonamiento explícito.
- Gestión de preguntas de seguimiento dentro de una misma conversación.
- Respuesta fundamentada en resultados de búsqueda web, con citas en formato [1].
- Reconocimiento y rechazo de palabras inventadas mediante la frase "I don't know that word.".
- Autoconocimiento limitado: identifica su nombre (Bit 2B), su creador (Larpbase) y su tamaño (unos 1,88 mil millones de parámetros), y solo nombra su modelo base cuando se le pregunta explícitamente sobre qué está construido.
- Generación de código y resolución de problemas verbales de matemáticas, aunque con pérdidas de entrenamiento más altas que en chat.
- Traducción inglés-español, entrenada con datos de MUSE.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional offline en aplicaciones móviles: con la cuantización Q4_K_M (1,31 GB) cabe en la memoria de un teléfono de gama media-alta y responde sin depender de red, que es exactamente el escenario para el que se entrenó (aplicación Offline AI).
- Respuestas con citas sobre resultados de búsqueda: el modelo fue entrenado con 14.000 ejemplos de SQuAD y SQuAD-es y obtuvo 85 aciertos sobre 120 preguntas retenidas frente a 66 del base, por lo que encaja en un pipeline de recuperación aumentada (RAG) que le pase fragmentos web y espere citas [1].
- Chatbot de atención al cliente de baja latencia: al no emitir razonamiento intermedio y detenerse al terminar (mediana de 62 tokens en Q8_0 y 59 en Q4_K_M), reduce el tiempo hasta el primer token y el coste por respuesta en comparación con modelos que generan cadenas de pensamiento.
- Traducción y asistencia bilingüe inglés-español en entornos sin conectividad, por ejemplo en aplicaciones de viaje o atención presencial.
- Sustitución de modelos de 1B en dispositivos con más memoria: es el hermano mayor de Bit 1B, entrenado de la misma forma, y ofrece mejor calidad a costa de ser aproximadamente el doble de lento en teléfono.
- Prototipado y evaluación de pipelines llama.cpp: al distribuirse en cuatro cuantizaciones con el mismo comportamiento, permite comparar latencia y calidad entre Q8_0 y Q4_K_M sin cambiar de modelo.
- Filtrado de preguntas sin respuesta en asistentes de documentación: su comportamiento entrenado de "prefiero no adivinar" y de rechazo de términos inventados sirve para marcar consultas fuera de dominio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son pruebas internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K no aparecen):

| Prueba | Bit 2B Q8_0 | Bit 2B Q4_K_M | Qwen3.5-2B (base) |
|---|---|---|---|
| Se repite o no termina (40 preguntas abiertas, límite 700 tokens, llama.cpp b11700) | 0 / 40 | 0 / 40 | 15 / 20 (prueba del entrenamiento, transformers) |
| Longitud mediana de respuesta | 62 tokens | 59 tokens | No disponible |
| Aciertos respondiendo desde resultados web (120 preguntas retenidas) | 85 | No disponible | 66 |
| Menciona Qwen al preguntarle por sí mismo (55 respuestas) | 3 / 55 | 2 / 55 | No disponible |

Pérdida retenida por token de respuesta (Qwen3.5-2B → Bit 2B): chat inglés 1,47 → 1,10; chat español 1,61 → 1,10; código 0,66 → 0,44; matemáticas 0,61 → 0,18; Wikipedia 1,50 → 1,07; resultados web 1,17 → 0,13. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,3 GB para F16/BF16 (3,90 GB de pesos más overhead), unos 2,5 GB para Q8_0 (2,08 GB) y unos 1,7 GB para Q4_K_M (1,31 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M o Q8_0; para F16 conviene una GPU de 6 GB o más. En el extremo profesional, A100 o H100 lo ejecutan con holgura pero están sobredimensionadas para 2B parámetros.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en teléfonos, donde según la model card es aproximadamente el doble de lento que Bit 1B.
- Opciones de despliegue: llama.cpp (probado con la build b11700), y por extensión cualquier frontend compatible con GGUF como Ollama, LM Studio o llama-cpp-python. No se distribuyen pesos en safetensors, por lo que vLLM o TGI requerirían convertir el GGUF o partir del modelo base.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que F16 es más rápido que BF16 en teléfonos y que Q8_0 es más rápido que 16 bits con la mitad de tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bit 2B (este) | 1,94 B | No disponible | GGUF | Apache 2.0 | Ajustado para respuestas directas, citas web y rechazo de invenciones; sin tool calling documentado |
| Qwen3.5-2B (base) | 2 B aprox. | No disponible | Safetensors y otros | Apache 2.0 | Punto de partida; según el autor se repite o no termina en 15/20 preguntas y acierta 66/120 en respuestas web |
| Bit 1B | No disponible | No disponible | GGUF | Apache 2.0 | Hermano menor entrenado igual; más rápido en móvil, menor calidad |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de 2B parámetros: sin búsqueda web puede inventar hechos sobre personas poco conocidas, según reconoce el propio autor.
- Su conocimiento no va más allá del corte de entrenamiento de Qwen3.5-2B; no conoce noticias recientes.
- El ajuste está orientado a conversación breve: las respuestas medianas rondan los 60 tokens, lo que limita su uso para generación larga o documentos extensos.
- El soporte de tool calling y function calling no está documentado; no debe asumirse en producción.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas con ventanas largas.
- Solo cubre inglés y español; el rendimiento en otros idiomas no está evaluado.
- En teléfono es aproximadamente el doble de lento que Bit 1B, lo que puede ser relevante en dispositivos de gama baja.
- La licencia Apache 2.0 permite uso comercial, pero se heredan los sesgos y limitaciones del modelo base Qwen3.5-2B, no evaluados en esta ficha.
- Las cifras de rendimiento proceden de pruebas internas del autor con su propio motor y configuración de muestreo, no de evaluaciones independientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jaydonpalmer/Bit-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo hermano Bit 1B: https://huggingface.co/Jaydonpalmer/Bit-1B-GGUF
- llama.cpp (motor probado, build b11700): https://github.com/ggml-org/llama.cpp
