# DENLIAI/Notix-PMbase-19M

## Resumen

NOTEIX-PMbase-20M (publicado en el repositorio como `DENLIAI/Notix-PMbase-19M`) es un modelo de generación de música para piano que convierte descripciones textuales en inglés en archivos MIDI. Lo desarrolla DENLIAI y está construido como un transformer decoder-only de 19.494.912 parámetros (aproximadamente 19,5 M), con dimensión de embedding de 512, 6 capas, 8 cabezas de atención y dimensión feed-forward de 2048. La salida no es audio directo, sino tokens MIDI en representación REMI (vocabulario de 422 tokens) que después pueden renderizarse a WAV y MP3 con FluidSynth y FFmpeg.

El modelo está entrenado sobre el corpus MAESTRO v3.0.0 (`projectlosangeles/maestro-v3.0.0`), un conjunto de interpretaciones de piano clásico con alineación temporal. Su relevancia radica en que es un modelo muy pequeño (repo de 0,3 GB) que puede ejecutarse en Google Colab con una GPU Tesla T4 de 14,56 GB, e incluso en CPU, lo que lo hace útil como banco de pruebas para generación condicional de MIDI y para experimentar con muestreo Top-K/Top-P en un entorno de recursos limitados.

La ficha se publica el 26 de diciembre de 2026 con 0 descargas y 0 likes, y la model card advierte de que los checkpoints (`best_model.pt`, `latest.pt`) no incluyen el código de arquitectura ni el entorno de ejecución: es necesario aportar un módulo de carga compatible que definya las variables `model`, `tokenizer`, `char_to_id` y `DEVICE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 19.494.912 (aproximadamente 19,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 (contexto de entrenamiento); longitud máxima de secuencia 706; longitud máxima de texto 192 |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `float32` por defecto; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) para las descripciones textuales |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pt`, `latest.pt`) más `remi_tokenizer.json` |
| Dimension de embedding | 512 |
| Capas del transformer | 6 |
| Cabezas de atencion | 8 |
| Dimension feed-forward | 2048 |
| Tokenizador MIDI | REMI, vocabulario de 422 tokens |
| Rango de pitch | 21–109 |
| Resolucion de beat | 8 y 4 |
| Niveles de velocity | 32 |
| Rango de tempo | 40–250 BPM |
| Instrumento objetivo | Piano |
| Framework | PyTorch |
| Dataset de entrenamiento | MAESTRO v3.0.0 |
| Hardware de entrenamiento declarado | Google Colab, GPU Tesla T4, 14,56 GB |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only autorregresiva con 19.494.912 parámetros, dimensión de embedding 512, 6 capas de atención con 8 cabezas y dimensión feed-forward 2048. La entrada combina una descripción textual en inglés (hasta 192 tokens, codificada mediante un mapa de caracteres `char_to_id` reconstructible a partir del entrenamiento) con la secuencia de tokens MIDI; la salida se genera token a token en el espacio REMI, que codifica pitch (21–109), beat con resolución 8 y 4, velocity en 32 niveles, tempo en rango 40–250 BPM, compás (time signature), pedal de sustain y silencios (rest). El vocabulario REMI completo tiene 422 tokens.

El entrenamiento se realizó sobre MAESTRO v3.0.0, un dataset de interpretaciones de piano clásico con anotaciones MIDI y audio alineados. La model card no documenta el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO; tampoco describes innovaciones como decodificación especulativa o atención lineal. El único dato de cómputo aportado es que el entrenamiento se ejecutó en Google Colab con una GPU Tesla T4 de 14,56 GB. La model card insinúa que el checkpoint se guarda junto a un tokenizador REMI y una tabla de caracteres del texto, lo que indica una tokenización a nivel de carácter para la condición textual.

## Capacidades

- Generación de música de piano en formato MIDI a partir de descripciones textuales en inglés.
- Generación de melodías nuevas e independientes a partir de un prompt de texto.
- Control de creatividad y variabilidad mediante temperature, Top-K, Top-P, repetition penalty y bloqueo de n-gramas repetidos.
- Soporte de Top-K sampling y Top-P (nucleus sampling).
- Generación de varias versiones (por defecto 3 variaciones) para una misma descripción.
- Exportación de la salida a MIDI editable, conversión a WAV con FluidSynth y a MP3 con FFmpeg.
- Reproducción directa del audio dentro de Google Colab.
- Tokenización MIDI REMI con soporte de tempo, time signature, sustain pedal y silencios.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión ni audio más allá de la renderización MIDI.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- Prototipado de música de fondo para vídeo y juegos: el modelo genera MIDI a partir de prompts como "peaceful solo piano piece with soft dynamics", que se renderiza a WAV/MP3 en Colab y se usa como pista provisional.
- Educación musical y demostraciones de IA generativa: al ser un modelo de 19,5 M con código de carga sencillo y licencia MIT, sirve para enseñar cómo funciona un transformer autorregresivo condicionado por texto y un tokenizador REMI.
- Generación de variaciones de una idea musical: con `Number of Variations = 3` y los parámetros de muestreo (temperature 0,90, Top-K 40, Top-P 0,92), se producen varias propuestas comparables a partir del mismo prompt.
- Creación de datasets sintéticos de MIDI: se pueden generar piezas de piano etiquetadas por descripción textual para aumentar datos de entrenamiento en tareas de texto-a-MIDI.
- Integración en herramientas DAW para composición asistida: el MIDI exportado puede cargarse en una estación de trabajo de audio y editarse manualmente (cambiar compás, velocity, nota) manteniendo la estructura generada.
- Benchmarking y pruebas de inundación de cielos con recursos limitados: el modelo cabe en una GPU consumer y en CPU, lo que permite ejecutar experimentos de sampling y comparar configuraciones sin infraestructura de datacenter.
- Generación rápida de demos en entornos sin GPU: al poder ejecutarse en CPU con PyTorch, se puede lanzar en un portátil para obtener MIDI de prueba en segundos a minutos, limitado por la longitud máxima de 768 tokens de generación por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de música (por ejemplo, FAD, precision de notas o cobertura de pitch). Tampoco se documentan mediciones de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: con 19,5 M de parámetros en `float32`, el modelo ocupa en torno a 78 MB de pesos; la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de VRAM y también en CPU. El cuello de botella real será el tiempo de generación autorregresiva (hasta 768 tokens por pieza) y la renderización con FluidSynth.
- GPU recomendadas: el propio autor indica que se entrenó en una Tesla T4 con 14,56 GB. Para inferencia basta una GPU integrada o consumer; también funciona en A100, H100, RTX 4090, RTX 3090, RTX 3050 o inferior sin problemas de memoria. El modelo no requiere GPU dedicada.
- GPU consumer: cabe en cualquier consumer GPU (RTX serie 20/30/40, GTX serie 10, incluso iGPU); no hay limitación de memoria señalada.
- Opciones de despliegue: el flujo documentado es Google Colab con Python 3, PyTorch, `miditok==3.0.6`, `huggingface_hub`, FluidSynth, `fluid-soundfont-gm` y `ffmpeg`. No se documentan servidores de inferencia como vLLM, TGI, llama.cpp ni Ollama, ni conversión a GGUF. Al ser un modelo de PyTorch con tokenizador MIDI, no encaja en los servidores LLM estándar sin un adaptador específico.
- Latencia y throughput: no se han publicado datos. Dado el tamaño de 19,5 M, la generación de 768 tokens en una T4 o GPU consumer será de segundos; en CPU puede ser de decenas de segundos a pocos minutos por pieza, dependiendo del número de variaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Salida | Disponibilidad |
|---|---|---|---|---|---|
| NOTEIX-PMbase-20M (Denliai) | 19,5 M | 512 (706 secuencia máxima) | MIT | Texto (en) -> MIDI REMI -> audio vía FluidSynth | Hugging Face, PyTorch |
| Music Transformer (Google, referencia clásica) | No disponible en esta ficha | No disponible | No disponible | MIDI | Publicado como research code |
| MuseNet (OpenAI, referencia) | No disponible | No disponible | Propietaria | MIDI | No disponible como pesos abiertos |
| AIVA / servicios comerciales de piano | No disponible | No disponible | Propietaria | Audio | SaaS |

No se dispone en la información proporcionada de datos comparativos de parámetros, contexto y rendimiento de los modelos alternativos; la comparativa anterior se limita a señalar disponibilidad y licencia, sin métricas cuantitativas de calidad musical. Para una evaluación objetiva de benchmarks de música, habría que consultar fuentes externas a esta ficha.

## Limitaciones y advertencias

- La model card no reporta sesgos conocidos, pero el entrenamiento con MAESTRO v3.0.0 (piano clásico) sesga el modelo hacia estilos de piano clásicos e instrumental, con menor cobertura de otros géneros o instrumentos.
- Riesgo de alucinación: al ser un modelo autorregresivo de 19,5 M entrenado con MAESTRO, puede generar pasajes musicales repetitivos, estructuras armónicas incoherentes o progresiones no plausibles. La model card incluye mecanismos (repetition penalty 1.08, bloqueo de n-gramas) precisamente para mitigar la repetición.
- Limitaciones de contexto e idioma: el contexto es de 512 tokens (706 de secuencia máxima), lo que restringe la duración de las piezas; el texto de condición debe escribirse en inglés (hasta 192 caracteres/tokens) y no se documenta soporte de otros idiomas de prompt.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright y la atribución. Aun así, el dataset MAESTRO v3.0.0 tiene licencias propias (no detalladas en esta ficha) que conviene revisar antes de distribuir modelos derivados o datos.
- Caveat de producción: los checkpoints (`best_model.pt`, `latest.pt`) no incluyen el código de arquitectura ni el entorno; hay que aportar un módulo de carga compatible con las variables `model`, `tokenizer`, `char_to_id` y `DEVICE`. La model card enlaza además un repositorio distinto (`DENLIAI/Notix-PMbase-5M`) en el ejemplo de descarga, lo que puede causar confusión.
- La generación se limita a piano (target instrument: Piano) y a MIDI REMI; no produce audio directamente, por lo que una instalación funcional requiere FluidSynth, banco de sonidos GM y FFmpeg.
- La model card está redactada en persa e inglés; no hay documentación en castellano ni auditoría independiente del modelo.
- Con 0 descargas y 0 likes en el momento de la ficha, no hay retroalimentación de la comunidad ni validación externa de la calidad de las piezas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/DENLIAI/Notix-PMbase-19M
- Dataset de entrenamiento: https://huggingface.co/datasets/projectlosangeles/maestro-v3.0.0
- Librería de tokenización MIDI: https://huggingface.co/docs/hub/miditok (referencia a `miditok==3.0.6` citada en la model card)
- Repositorio citado en la model card (posible error de nombre): https://huggingface.co/DENLIAI/Notix-PMbase-5M
