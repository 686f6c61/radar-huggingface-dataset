# Jaydonpalmer/Bit-1B-GGUF

## Resumen

Bit 1B (GGUF) es un ajuste fino del modelo Qwen3.5-0.8B, desarrollado por el equipo de Qwen en Alibaba (licencia Apache 2.0), llevado a cabo por Larpbase con Nyx para la aplicación Offline AI. Se distribuye en formato GGUF cuantizado para su uso con llama.cpp en entornos sin conexión y en dispositivos móviles. El modelo base cuenta con 772.845.888 parámetros totales (según los pesos en safetensors del modelo original; la model card indica 752.393.024 en el modelo de lenguaje, dato que el propio autor reconoce como discrepancia).

El objetivo del ajuste es corregir los principales defectos del modelo base en un contexto de asistente conversacional: eliminar las respuestas que se repiten o no terminan nunca, acortar la longitud de las respuestas y forzar que el modelo conteste de inmediato sin activar el modo de razonamiento del modelo base. Para ello se entrenó un LoRA de rango 64 (40,9 millones de parámetros entrenables, fusionados posteriormente) sobre 57.571 ejemplos y 11,5 millones de tokens.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parámetros, cuantizado a 542 MB en Q4_K_M, puede ofrecer un comportamiento de asistente fiable (cero respuestas repetidas o infinitas frente a 13 de 40 del modelo base) en inglés y español, con soporte de citas de resultados web y conversaciones multi-turno, todo ello ejecutable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B) |
| Parametros totales | 772.845.888 (safetensors); 752.393.024 en el modelo de lenguaje segun la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (834 MB, recomendada) y Q4_K_M (542 MB) |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3.5-0.8B. El ajuste se realizó mediante LoRA de rango 64 con 40,9 millones de parámetros entrenables, que posteriormente se fusionaron en los pesos finales. El entrenamiento se ejecutó en dos GPUs Kaggle T4 sobre un total de 57.571 ejemplos (11,5 millones de tokens), distribuidos en cuatro bloques: 15.178 respuestas generadas por Qwen3.6-35B-A3B (preguntas generales, temas de Wikipedia, chat, código y problemas verbales, tras descartar 1.043 respuestas de Wikipedia cuyos nombres y cifras no aparecían en el artículo), 14.000 ejemplos de resultados web construidos a partir de SQuAD v2 y SQuAD-es v2, 6.252 ejemplos de seguimiento (follow-ups) procedentes de OpenAssistant oasst2 y del propio conjunto de preguntas de Bit, y 6.356 preguntas propias de Bit (significados de palabras de WordNet y Wikcionario español, traducción inglés-español de MUSE, matemáticas, su nombre y conversación trivial).

La innovación principal es de comportamiento más que de arquitectura: se eliminaron del conjunto de entrenamiento las respuestas que se repetían, y la plantilla de chat es la de Qwen con una modificación clave: cada respuesta comienza con un bloque vacío de etiquetas think, lo que fuerza al modelo a no iniciar razonamiento explícito y a contestar de forma directa. Además, el modelo está entrenado para detenerse al terminar, gestionar preguntas de seguimiento, responder a partir de resultados web con citas en estilo [1] y responder "I don't know that word." ante palabras inventadas.

## Capacidades

- Generación de texto conversacional en inglés y español, con respuestas directas y sin modo de razonamiento activado.
- Respuestas de longitud controlada: mediana de 59-60 tokens frente a 567 del modelo base, con cero respuestas repetidas o sin terminar en la prueba de 40 preguntas.
- Gestión de conversaciones multi-turno y preguntas de seguimiento (follow-ups).
- Respuesta basada en resultados web con citas numeradas en estilo [1].
- Rechazo explícito de palabras inventadas ("I don't know that word.").
- Definiciones de palabras y traducción inglés-español (entrenado con WordNet, Wikcionario y MUSE).
- Matemáticas básicas y problemas verbales (entrenado con ejemplos de Qwen3.6-35B-A3B).
- Generación de código (incluido en el conjunto de entrenamiento de respuestas generales).
- No se menciona soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistentes conversacionales sin conexión en aplicaciones móviles: con 542 MB en Q4_K_M y 834 MB en Q8_0, el modelo cabe en el almacenamiento de un teléfono y se ejecuta con llama.cpp, lo que permite un asistente que funciona sin red y responde de inmediato sin modo de razonamiento.
- Respuesta a preguntas con resultados de búsqueda web: el modelo está entrenado para responder a partir de fragmentos web y citar las fuentes con referencias [1], lo que lo hace adecuado para un asistente que integra un motor de búsqueda y necesita atribuir la información.
- Atención al cliente automatizada de bajo coste: su capacidad de gestionar follow-ups y de detenerse al terminar, con una mediana de 59 tokens por respuesta, encaja en flujos de soporte donde se prioriza la brevedad y la latencia baja sobre la profundidad.
- Traducción y consultas léxicas inglés-español: entrenado con MUSE y Wikcionario, puede usarse para traducción directa de frases y para definiciones de palabras en ambos idiomas, por ejemplo en una app de aprendizaje de idiomas offline.
- Asistente educativo para matemáticas básicas: los ejemplos de problemas verbales del conjunto de entrenamiento permiten usarlo como tutor de operaciones sencillas en entornos sin conectividad, como aulas o dispositivos de bajo coste.
- Prototipado e investigación de ajustes finos: al ser un modelo de 0,8B con licencia Apache 2.0 y formato GGUF, sirve como base barata para experimentar con LoRA, plantillas de chat y evaluación de comportamiento en hardware de consumo (dos T4 o una GPU consumer).
- Generación de código en entornos locales: el conjunto de entrenamiento incluye ejemplos de código, por lo que puede emplearse para autocompletado o generación de fragmentos sencillos en un IDE con inferencia local.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son la prueba del autor en el motor de la app Offline AI (llama.cpp b11700) con muestreo por defecto (temperatura 0,7, top-p 0,95, min-p 0,05), sobre 40 preguntas abiertas con límite de 700 tokens:

| Metrica | Qwen3.5-0.8B | Bit 1B Q8_0 | Bit 1B Q4_K_M |
|---|---|---|---|
| Se repite o no termina | 13 / 40 | 0 / 40 | 0 / 40 |
| Longitud mediana de respuesta | 567 tokens | 59 tokens | 60 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q8_0 (834 MB de pesos) y unos 0,7 GB para Q4_K_M (542 MB), más la memoria del contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en dos Kaggle T4, lo que confirma que el ajuste cabe en GPUs de gama media-baja. Para inferencia, una RTX 3060 o superior ofrece margen sobrado; también funciona en A100/H100 aunque el modelo no las aprovecha.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU y dispositivos móviles gracias al formato GGUF.
- Opciones de despliegue: llama.cpp (versión b11700 probada por el autor), Ollama y cualquier runtime compatible con GGUF. Los tags del repositorio indican compatibilidad con endpoints, pero no se detalla la integración con vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bit 1B (GGUF) | 772,8 M | No disponible | Apache 2.0 | GGUF | Ajuste conversacional de Qwen3.5-0.8B, sin modo de razonamiento, citas web |
| Qwen3.5-0.8B | ~0,8 B | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo base; en la prueba del autor se repite o no termina en 13 de 40 preguntas |
| Qwen3.6-35B-A3B | 35 B (MoE) | No disponible | No disponible | No disponible | Usado como generador de respuestas de entrenamiento; mucho mayor y no comparable en hardware |
| Otros GGUF de menos de 1B | No disponible | No disponible | No disponible | GGUF | No se dispone de datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo de 0,8B: sin búsqueda web puede inventar hechos sobre personas poco conocidas y eventos recientes, según advierte el propio autor.
- El modelo se equivoca en su propio recuento de parámetros (la model card indica 752.393.024 en el modelo de lenguaje, mientras que los safetensors del base registran 772.845.888); no debe usarse como fuente fiable de datos sobre sí mismo.
- Longitud de contexto no especificada: no hay garantía documentada sobre ventanas largas, lo que limita su uso en documentos extensos.
- Solo cubre inglés y español; no se ha evaluado su comportamiento en otros idiomas.
- Sin datos publicados de benchmarks estándar ni de sesgos: no se puede cuantificar su rendimiento en tareas de razonamiento, código o matemáticas más allá de la prueba de 40 preguntas del autor.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene verificar las condiciones del modelo base y de los datos de entrenamiento (SQuAD, OpenAssistant, WordNet, MUSE) para producción.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026: es un modelo reciente y sin validación independiente por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaydonpalmer/Bit-1B-GGUF
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- SQuAD v2 (dataset de entrenamiento): https://rajpurkar.github.io/SQuAD-explorer/
- OpenAssistant oasst2 (dataset de entrenamiento): https://huggingface.co/datasets/OpenAssistant/oasst2
- MUSE ( embeddings multilingues para traduccion): https://github.com/facebookresearch/MUSE
- WordNet: https://wordnet.princeton.edu/
