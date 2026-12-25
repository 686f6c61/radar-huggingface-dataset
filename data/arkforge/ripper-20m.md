# ArkForge/Ripper-20M

## Resumen

Ripper 20M es un modelo de decisión desarrollado por ArkForge que lee un mensaje de texto y responde preguntas estructuradas sobre él en una sola pasada. No es un modelo generativo al uso: funciona como un encoder que, dada una entrada, devuelve respuestas tipificadas (`choice`, `noul`, `score` y `span`) sin generar texto libre. Está construido a partir de `microsoft/MiniLM-L12-H384-uncased` como modelo base, con una arquitectura propia de 12 capas post-norm, 320 unidades ocultas, 10 cabezas de atención y FFN de 1024, totalizando aproximadamente 20 millones de parámetros.

Su relevancia radica en la eficiencia extrema: el autor lo entrenó íntegramente en un portátil con un coste inferior a 50 USD y dos semanas de trabajo, y publica una variante cuantizada a 4 bits de solo 11,45 MB que corre en CPU x86 y en WebAssembly dentro del navegador. Esto lo sitúa en la categoría de modelos de clasificación y extracción de información ultraligeros, pensados para tareas de enrutamiento, extracción de entidades y puntuación de sentimiento en entornos con recursos muy limitados.

La licencia Apache 2.0 y la inclusión de un paquete de entrenamiento permiten reentrenar y ajustar el modelo para casos de uso concretos, lo que lo convierte en una alternativa práctica frente a pipelines de clasificación basados en modelos grandes o en APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder post-norm, 12 capas, 320 unidades ocultas, 10 cabezas de atención (tamaño de cabeza 32), FFN 1024 |
| Parametros totales | ~20 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens para el mensaje + 256 tokens por pregunta |
| Tipos de cuantizacion | q4 (4 bits, 11,45 MB) y f32 (precisión completa, 80,19 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.bin` (variantes q4 y f32); repo de 0,1 GB con bundle de entrenamiento incluido |
| Vocabulario | 20.000 tokens |
| Backends de inferencia | PyTorch, NumPy y motor Rust nativo (x86-64-v3 con AVX2 + FMA) |

## Arquitectura y entrenamiento

Ripper 20M es un encoder transformer de 12 capas con normalización posterior, 320 dimensiones ocultas y 10 cabezas de atención de 32 dimensiones cada una, con una red feed-forward de 1024 unidades. Deriva de `microsoft/MiniLM-L12-H384-uncased`, pero incorpora una arquitectura personalizada orientada a responder preguntas estructuradas sobre un mensaje en una única pasada: el modelo procesa el mensaje (hasta 1024 tokens) y cada pregunta (hasta 256 tokens) y produce, para cada pregunta, una respuesta tipificada. Las preguntas no se ven entre sí, por lo que no hay razonamiento multi-turno ni encadenamiento entre ellas.

El autor indica que el ciclo completo, desde la construcción del dataset hasta el entrenamiento, se realizó en un único portátil en menos de dos semanas y con un coste inferior a 50 USD. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye un bundle de entrenamiento autocontenido y una variante f32 (80,19 MB) pensada para ajuste fino e inferencia en precisión completa, que comparte checkpoint, temperaturas y tokenizador con la variante q4 exportada.

Una innovación destacable es el motor de inferencia en Rust incluido en el repositorio, con CLI y ABI en C, que ejecuta el modelo q4 sin Python ni PyTorch. El motor está compilado para x86-64-v3 (AVX2 + FMA) en Linux, Windows y macOS Intel x86-64, y existe una demo en WebAssembly que ejecuta el modelo localmente en el navegador.

## Capacidades

- Respuesta a cuatro tipos de pregunta sobre un mensaje: `choice` (selección de una opción de una lista con probabilidades), `noul` (probabilidad de que una afirmación sea cierta), `score` (puntuación en niveles ordenados de 0 a 1) y `span` (extracción de un fragmento de texto del mensaje o ausencia de él).
- Procesamiento de todas las preguntas en una sola pasada, sin que las preguntas se condicionen entre sí.
- Extracción de spans con probabilidad de presencia, índices de token y offsets de carácter.
- Clasificación y puntuación de sentimiento, emoción, intención y urgencia.
- Enrutamiento de mensajes hacia opciones predefinidas (por ejemplo, selección de aplicación o categoría).
- Capacidades multilingües: únicamente inglés.
- No dispone de tool calling, function calling, modo thinking, visión, audio ni generación de texto libre.
- Ajuste fino y reentrenamiento soportados mediante el bundle de entrenamiento incluido.

## Casos de uso

- Enrutamiento de mensajes en atención al cliente: el modelo recibe el mensaje del usuario y responde preguntas de tipo `choice` para asignar el ticket a un departamento o a una aplicación concreta, con probabilidades por opción que permiten umbralizar y escalar a un humano cuando la confianza es baja.
- Extracción de entidades en formularios y reservas: mediante preguntas `span`, se extraen horas, fechas, nombres o números de mesa de mensajes como "Book a table for 4 at 7:30 on Friday", devolviendo el texto exacto y sus offsets de carácter para poblar campos estructurados.
- Análisis de sentimiento en tiempo real en el navegador: la variante q4 compilada a WebAssembly permite puntuar mensajes localmente en la pestaña del usuario, sin enviar datos a un servidor, usando preguntas `score` con niveles ordenados.
- Moderación y detección de urgencia: preguntas `noul` como "The message is urgent" devuelven una probabilidad calibrada que puede alimentar un sistema de priorización de colas o alertas.
- Clasificación de intención en asistentes de voz o chat: el modelo decide entre opciones como "music" o "restaurants" en una sola pasada, con latencia muy baja al ejecutarse en CPU sin GPU.
- Filtrado y etiquetado masivo de corpus: al ocupar 11,45 MB en q4 y ejecutarse en CPU, puede procesar grandes volúmenes de mensajes en pipelines de anotación automática, con la opción de reentrenarlo para dominios específicos.
- Despliegue en dispositivos edge y sistemas embebidos: el motor Rust sin dependencias de Python ni PyTorch permite integrar el modelo en binarios nativos para Linux, Windows o macOS Intel, con requisitos de memoria mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; la variante q4 ocupa 11,45 MB en disco y la f32 80,19 MB, con huella de memoria muy reducida al ejecutarse en CPU.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU x86-64-v3 (AVX2 + FMA) y WebAssembly.
- Cabe en cualquier CPU de consumo moderna con AVX2; no necesita GPU dedicada.
- Opciones de despliegue: backend PyTorch, backend NumPy, motor Rust nativo con CLI y ABI en C, y WebAssembly para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor destaca la eficiencia como objetivo principal del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripper 20M | ~20 M | 1024 tokens (mensaje) + 256 por pregunta | Respuesta estructurada a preguntas sobre un mensaje (choice, noul, score, span) | Apache 2.0 | Hugging Face, motor Rust, WebAssembly |
| microsoft/MiniLM-L12-H384-uncased | ~33 M | 512 tokens | Encoder general para embeddings y clasificación | MIT | Hugging Face |
| Modelos de clasificación tipo DistilBERT | ~66 M | 512 tokens | Clasificación de texto y extracción de spans | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos encoder de la misma familia y tamaño, ya que no se dispone de datos de benchmarks ni de otros modelos de decisión comparables en la información proporcionada. Frente a MiniLM, Ripper reduce el tamaño a ~20 M de parámetros, amplía el contexto del mensaje a 1024 tokens y añade un mecanismo de preguntas tipificadas en una sola pasada que MiniLM no ofrece de forma nativa.

## Limitaciones y advertencias

- Solo soporta inglés; no hay información sobre otros idiomas.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno, y las preguntas no se ven entre sí.
- El contexto está limitado a 1024 tokens para el mensaje y 256 tokens por pregunta; los mensajes más largos se truncan (el campo `truncated` lo indica).
- Riesgo de alucinación en el sentido de extracción incorrecta de spans o probabilidades mal calibradas en dominios alejados de los datos de entrenamiento; no se han publicado métricas de calibración.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos en producción.
- El backend Rust no soporta correcciones de prototipos en tiempo de ejecución (`protos=...`); para esas funciones hay que usar los backends `torch` o `numpy`.
- El motor Rust requiere compilación local con Cargo y está dirigido a x86-64-v3; no se distribuyen binarios precompilados.
- La licencia Apache 2.0 permite uso comercial, pero el autor ofrece servicios de consultoría y licencias especializadas a través de info@arkforge.net, lo que conviene revisar si se planea un despliegue comercial.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArkForge/Ripper-20M
- Demo en el navegador: https://huggingface.co/spaces/ArkForge/ripper-20m
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Contacto del autor: info@arkforge.net
