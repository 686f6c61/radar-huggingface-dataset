# coder543/ming-3.0-tts-0.5b-glade

## Resumen

Ming 3.0 TTS 0.5B for Glade es una conversión y cuantización del modelo de síntesis de voz inclusionAI/Ming-3.0-tts-0.5B, publicada por el usuario coder543, orientada a la inferencia en Swift sobre Apple Silicon mediante el runtime Core AI y el Neural Engine. No se trata de un modelo nuevo ni de un reentrenamiento: es un artefacto de despliegue que reempaqueta los pesos originales en trece assets `.aimodel` y añade en Swift la preparación de texto, el muestreador flow original y la reconstrucción de forma de onda. El resultado es un sistema TTS completo que produce audio mono a 44,1 kHz sin necesidad de Python, tokenización previa ni fonemas aportados por el usuario.

El etiquetado "0.5B" hace referencia al backbone lingüístico denso, de 494 millones de parámetros. El checkpoint completo contiene 1.479.451.276 parámetros aprendidos (incluido el codificador de referencia acústica) y la ruta de síntesis emplea 1.060.189.452. La arquitectura combina un backbone de lenguaje transformer con agregación de audio, una red flow y un AudioVAE, todo ello ejecutado a través de Core AI.

Su relevancia es práctica: demuestra que un pipeline TTS de calidad con control de voz, emoción y siete idiomas puede ejecutarse íntegramente en un MacBook Air o un iPhone con latencias en tiempo real o superiores (RTFx de 1,48× a 5,00× según dispositivo y batching). La licencia MIT y la disponibilidad de los pesos en un snapshot único de 2,9 GB facilitan su integración en aplicaciones nativas de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje transformer denso + agregación de audio + red flow + AudioVAE, ejecutado sobre Core AI |
| Parametros totales | 1.479.451.276 (checkpoint completo); 1.060.189.452 en la ruta de síntesis |
| Parametros activos | No aplica (modelo denso); el backbone lingüístico tiene 494 M |
| Longitud de contexto | 512 posiciones de prompt/salida en el grafo de lenguaje; prefill en bloques de 32; AudioVAE con ventana causal nativa de 64 posiciones |
| Tipos de cuantizacion | FP16 para proyecciones y embeddings de lenguaje; INT8 con activaciones FP16 para flow, agregación y AudioVAE; `resources.f32` para proyecciones pequeñas y constantes de reconstrucción |
| Idiomas soportados | Chino, inglés, alemán, español, francés, coreano y japonés |
| Licencia | MIT |
| Formato de pesos | Assets `.aimodel` de Core AI (13 ficheros) más `resources.f32`; snapshot de repositorio de 2,9 GB |
| Frecuencia de muestreo de salida | 44,1 kHz mono |
| Plataforma | macOS 27 o iOS 27 (requiere Core AI) |

## Arquitectura y entrenamiento

El modelo no introduce entrenamiento adicional: es una conversión y cuantización del checkpoint de inclusionAI. La ruta de inferencia encadena un backbone lingüístico denso de 494 M de parámetros que produce representaciones de texto, una etapa de agregación de audio, una red flow que genera los latentes acústicos y un AudioVAE que reconstruye la forma de onda a 44,1 kHz. En esta versión, el backbone, la agregación, la red flow y el AudioVAE se ejecutan en Core AI, mientras que Swift implementa la preparación de texto, el muestreador flow original y la reconstrucción de la forma de onda.

Las decisiones de representación son explícitas: las proyecciones y embeddings de lenguaje conservan valores FP16 del checkpoint, con normalización acotada y una escala residual declarada de 1/8 para mantener la aritmética representable en FP16 sin alterar el contexto de atención previsto. La red flow, la agregación y el AudioVAE usan almacenamiento INT8 con activaciones FP16; el flow emplea proyecciones sin dividir y las demás familias de grafos usan reducciones de proyección a 256 canales. El muestreador EPSS de diez pasos del upstream se conserva con guía `conditional + 2 * (conditional - unconditional)`, sigma 0,25, temperatura 0 y sway -1; con temperatura cero se mantiene la inicialización gaussiana original y se consumen los mismos sorteos de ruido SDE. La reconstrucción usa una FFT inversa de 3.528 puntos, hop de 882 muestras y recorte de bordes en CPU. El backbone lingüístico se divide en seis assets de cuatro capas para reducir el tiempo de especialización del dispositivo, sin cambiar el contexto de atención.

## Capacidades

- Síntesis de voz a partir de texto plano en chino, inglés, alemán, español, francés, coreano y japonés, con salida mono a 44,1 kHz.
- Normalización de texto para chino e inglés mediante los transductores publicados por el autor original; los otros cinco idiomas usan el bypass de idioma explícito del upstream.
- Catálogo de voces integrado para chino e inglés, con controles de emoción y estilo de entrega.
- Tareas específicas adicionales del upstream: diseño de voz, instrucciones en lenguaje libre, sichuanés y cantonés.
- Condicionamiento acústico de voz a partir de audio de referencia y su transcripción, codificado una vez y reutilizable.
- Sesión TTS con peticiones ordenadas en modo offline y online; la salida online se entrega tras cada unidad de prosa completa, sin streaming de tramas latentes incompletas.
- Agrupación de prosa en límites de cláusula y párrafo, preservando numerales, puntuación y controles, con plegado de espacios en los prompts hablados.
- Batching de hasta cuatro carriles para trabajos independientes, manteniendo secuencialidad dentro de cada trabajo para conservar el flujo de números aleatorios.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de agente: es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectura por voz de artículos y documentación en aplicaciones iOS y macOS: el bundle acepta texto plano sin tokenización previa ni fonemas y agrupa la prosa por cláusulas, de modo que la app puede enviar párrafos completos y recibir audio a 44,1 kHz con pausas naturales entre párrafos.
- Asistentes de accesibilidad integrados en el sistema: al ejecutarse sobre Core AI y el Neural Engine con un footprint de 2,3 a 3,9 GB, puede incorporarse en un iPhone para lectura de pantalla en tiempo real sin depender de la nube.
- Audiolibros y contenido largo por lotes: con batching de cuatro carriles y RTFx de hasta 3,68× en un M3 MacBook Air, un Mac puede procesar varios capítulos en paralelo manteniendo el orden de salida.
- Doblaje y localización multilingüe: la cobertura de siete idiomas y el condicionamiento por audio de referencia permiten clonar una voz concreta y reutilizar su codificación acústica en cada fragmento, útil para generar versiones en varios idiomas de un mismo contenido.
- Interfaces conversacionales con salida incremental: el modo online entrega audio tras cada unidad de prosa completa, lo que permite empezar a reproducir mientras se sigue sintetizando el resto de la respuesta.
- Prototipado de productos de voz en Swift: al no requerir Python ni un servidor, el equipo puede iterar dentro de una app nativa usando `MingTTSModelBundle` y `MingTTSSynthesizer` y medir latencia real en el dispositivo objetivo.
- Generación de avisos y locuciones dinámicas: con temperatura 0 y un muestreador determinista, la misma entrada produce una salida estable, adecuada para sistemas de megafonía, notificaciones o navegación donde la consistencia importa.

## Benchmarks y rendimiento

Rendimiento medido por el autor con el runtime Glade de release, un calentamiento completo y tres pasadas medidas por configuración, sobre un pasaje de 60 palabras repetido cuatro veces con saltos de párrafo. Audio generado de 24,6 a 24,9 segundos; semilla 1895; sin condicionamiento de voz.

| Dispositivo | RTFx batch 1 | WPM batch 1 | Mejor RTFx medido | WPM | Batch |
|---|---:|---:|---:|---:|---:|
| M3 MacBook Air, 16 GB | 1,68× | 243 | 3,68× | 539 | 4 |
| iPhone Duo, A20 Pro | 2,26× | 326 | 5,00× | 729 | 4 |
| iPhone 15 Pro Max, A17 Pro | 1,48× | 214 | 3,21× | 468 | 4 |

RTFx es la duración del audio generado dividida entre el tiempo de generación; WPM mide el rendimiento de texto, no la velocidad de habla. No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de voz) en la información disponible.

## Requisitos de hardware

- Footprint máximo de proceso muestreado más el registro disjunto del ANE: 3,0 GB en Mac, 3,9 GB en iPhone Duo y 2,3 GB en iPhone 15 Pro Max (unidades decimales).
- Hardware validado: M3 MacBook Air con 16 GB, iPhone Duo con A20 Pro e iPhone 15 Pro Max con A17 Pro. El modelo depende del Neural Engine y de Core AI, por lo que requiere macOS 27 o iOS 27.
- No hay soporte documentado para GPU de sobremesa (A100, H100, RTX 4090) ni para CUDA; el artefacto está atado al ecosistema Apple.
- Opciones de despliegue: runtime Glade con `MingTTSModelBundle` y `MingTTSSynthesizer`, o la CLI `glade tts`; los pesos se descargan con `hf download` como un snapshot consistente.
- Latencia y throughput: RTFx de 1,48× a 2,26× con batch 1 y de 3,21× a 5,00× con batch 4; concurrencia de peticiones de uno, con fragmentación y batching internos de una sola petición de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| Ming 3.0 TTS 0.5B for Glade | 1.479 M totales (494 M backbone) | 512 posiciones | 7 | MIT | Apple Silicon (Core AI) |
| inclusionAI/Ming-3.0-tts-0.5B | 1.479 M totales (494 M backbone) | No disponible | 7 | No disponible en la información | Python / framework original |
| Otras alternativas TTS de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con otros modelos TTS de la misma categoría no está disponible en la información proporcionada. La diferencia documentada frente al modelo base es la cuantización (FP16/INT8), el empaquetado en assets `.aimodel` y la implementación en Swift del frontend y la reconstrucción.

## Limitaciones y advertencias

- Es una conversión y cuantización sin entrenamiento adicional: hereda los sesgos y limitaciones del checkpoint original de inclusionAI, que no se detallan en la información disponible.
- El condicionamiento por voz requiere audio de referencia y su transcripción; el repositorio no incluye ninguna grabación de voz.
- Solo chino e inglés disponen de normalizadores publicados; los otros cinco idiomas dependen del bypass de idioma explícito del upstream, lo que puede afectar a la normalización de números y símbolos.
- El contexto del grafo de lenguaje está limitado a 512 posiciones, con prefill en bloques de 32; las cláusulas largas deben dividirse para ajustarse al presupuesto del prompt.
- La salida online no transmite tramas latentes incompletas: la latencia inicial equivale a la síntesis de una unidad de prosa completa.
- Dependencia estricta de macOS 27 o iOS 27 y del Neural Engine; no hay ruta de despliegue en CUDA ni en servidores x86 documentada.
- El modelo está pensado para síntesis de voz: no admite tool calling, agentes ni razonamiento, por lo que no debe emplearse como sustituto de un LLM.
- Riesgo de alucinación acústica y de pronunciación incorrecta en texto ambiguo o fuera de dominio no cuantificado en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del checkpoint base de inclusionAI, no disponibles en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coder543/ming-3.0-tts-0.5b-glade
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
