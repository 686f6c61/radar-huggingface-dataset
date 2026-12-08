# 10X-Technologies/lyric-voice-v1-hi

## Resumen

Lyric Voice — Hindi es un modelo de síntesis de voz (text-to-speech) monolingüe en hindi, desarrollado por 10X Technologies y publicado en Hugging Face. Convierte texto en Devanagari en audio de 24 kHz con una única voz predefinida llamada "Ahana". El modelo está pensado explícitamente para inferencia en dispositivo (on-device), es decir, ejecución en CPU sin necesidad de GPU, lo que lo hace adecuado para aplicaciones móviles y entornos con recursos limitados.

Técnicamente se apoya en la arquitectura Kyutai Pocket TTS: un transformer causal que genera el habla fotograma a fotograma (frames de 80 ms), con una cabeza de muestreo por flujo (flow sampling head) y el códec de audio Mimi. El modelo total suma 336,1 millones de parámetros, de los cuales 316,0 M corresponden a la parte entrenada y 20,1 M al códec Mimi. El backbone tiene 24 capas, anchura 1024 y 16 cabezas de atención (302,1 M de parámetros), más una cabeza de flujo de 9,8 M y un embedding de texto de 4,1 M.

Es relevante ahora porque cubre un hueco poco atendido: TTS de calidad para hindi que funciona sin GPU y con un peso de repositorio de solo 1,3 GB. El autor indica que fue entrenado con más de 5.000 horas de audio de habla en los idiomas de la familia Lyric Voice, y que existe una variante más pequeña (Lyric Lite, 418 MB) con mayor velocidad. La licencia es la Lyric Community License, que conviene revisar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: transformer causal con generación por frames de 80 ms, flow sampling head y códec Mimi |
| Parámetros totales | 336.068.290 (316,0 M entrenados + 20,1 M del códec Mimi) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo corre en CPU sin cuantización declarada) |
| Idiomas soportados | hindi (monolingüe) |
| Licencia | Lyric Community License (license_name: lyric-community-license) |
| Formato de pesos | safetensors |
| Frecuencia de salida | 24 kHz |
| Voces | una sola voz, "Ahana" |
| Modelo base | kyutai/pocket-tts |
| Desglose de parámetros | Backbone 302,1 M (24 capas, width 1024, 16 cabezas); flow head 9,8 M; text embedding 4,1 M |
| Tamaño del repositorio | 1,3 GB |
| Requisitos de ejecución | Python 3.10+ y la librería Pocket TTS (instalada desde GitHub) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kyutai Pocket TTS, un diseño orientado a la eficiencia en inferencia. Se trata de un transformer causal que genera el audio de forma autorregresiva, un frame de 80 ms cada vez, en lugar de predecir la forma de onda completa de golpe. La salida del transformer se convierte en audio mediante una flow sampling head de 9,8 M de parámetros y el códec neuronal Mimi, que aporta 20,1 M de parámetros y comprime la señal de audio en tokens discretos. El backbone de 24 capas con anchura 1024 y 16 cabezas de atención concentra la mayor parte de la capacidad (302,1 M), y el texto se proyecta con un embedding de 4,1 M de parámetros.

Según la model card, el entrenamiento se realizó sobre más de 5.000 horas de datos de habla repartidos entre los idiomas de la familia Lyric Voice, aunque no se detalla la composición exacta del corpus ni el reparto por idioma. No se documenta el uso de RLHF, DPO ni otras etapas de alineación, ni el número de tokens de texto empleados. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal; la innovación principal declarada es el propio diseño compacto de Pocket TTS, que permite ejecutar el modelo en CPU y en dispositivos de gama baja.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura Devanagari, con salida de audio a 24 kHz.
- Generación de habla natural y clara con una única voz femenina predefinida ("Ahana"), incluida en el repositorio como `voices/ahana.wav`.
- Manejo de palabras inglesas cuando se escriben en Devanagari (code-switching limitado a la transliteración).
- Adecuado para frases cortas, conversación cotidiana y narración de formato largo, según los ejemplos de la model card (5 s, 15 s y 45 s).
- Inferencia en CPU sin GPU, con carga inicial de aproximadamente 1,3 GB de pesos.
- No soporta clonación de voz: el modelo ignora otras indicaciones de hablante.
- No soporta números en dígitos ni inglés en alfabeto latino.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo exclusivamente de TTS.

## Casos de uso

- Lectura de contenidos en hindi para aplicaciones móviles: el modelo corre en CPU y pesa 1,3 GB, por lo que puede integrarse en apps Android o de escritorio para leer noticias, artículos o mensajes sin depender de la nube.
- Asistentes de voz para usuarios hindi: dado que genera audio a 24 kHz con prosodia de lectura clara, sirve para respuestas habladas de asistentes, siempre que el texto se normalice a Devanagari y los números se escriban como palabras.
- Accesibilidad para personas con discapacidad visual: conversión de texto en hindi a audio para lectores de pantalla, con la ventaja de que la inferencia local evita enviar contenido a servidores externos.
- Audiolibros y narración de formato largo: los ejemplos de la model card incluyen un fragmento de 45 s de narración; el modelo puede encadenar fragmentos de texto con pausas naturales, aunque conviene dividir frases largas por comas.
- Aprendizaje de hindi: generación de pronunciación de referencia para estudiantes, con la limitación de que solo hay una voz y no admite ajuste de estilo.
- Prototipado de productos de voz sin infraestructura GPU: al ejecutarse en CPU, permite validar flujos de TTS en entornos de desarrollo modestos antes de escalar a modelos mayores.
- Sistemas de anuncios o avisos automatizados en hindi: lectura de mensajes cortos (recordatorios, alertas) en dispositivos empotrados, donde el coste de una GPU es inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas objetivas como MOS, WER de transcripción inversa ni comparaciones numéricas con otros modelos. Solo menciona que la variante Lyric Lite (418 MB) "iguala o supera la precisión de Lyric Voice en nuestras pruebas" y que corre 3,2 veces más rápido que tiempo real en un smartphone Android de gama baja, sin aportar cifras concretas de Lyric Voice.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo está diseñado para ejecutarse sin GPU. En caso de cargarlo en GPU, los 336 M de parámetros en fp32 ocuparían aproximadamente 1,3 GB de VRAM, aunque no se documenta soporte GPU explícito.
- GPU recomendadas: no disponibles; la model card indica ejecución en CPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño (1,3 GB de pesos), pero el flujo oficial es CPU.
- Opciones de despliegue: script `inference.py` incluido en el repositorio, con la librería Pocket TTS instalada desde GitHub; requiere Python 3.10 o superior y `huggingface_hub` para la descarga.
- Latencia y throughput: no disponibles para Lyric Voice. La model card solo aporta el dato de Lyric Lite (3,2× más rápido que tiempo real en un Android de gama baja).
- Almacenamiento: 1,3 GB de pesos más dependencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Ejecución |
|---|---|---|---|---|---|
| Lyric Voice — Hindi (este) | 336,1 M | Hindi | no disponible | Lyric Community License | CPU, on-device |
| Lyric Lite — Hindi (mismo autor) | no disponible (418 MB) | Hindi | no disponible | Lyric Community License | CPU, 3,2× tiempo real en Android de gama baja |
| Kyutai Pocket TTS (modelo base) | no disponible | Multilingüe (según base) | no disponible | no disponible | CPU |
| Lyric Voice — Telugu/Tamil/Malayalam/Kannada | misma familia | Otros idiomas del sur de la India | no disponible | Lyric Community License | CPU, on-device |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Una sola voz: no admite clonación ni cambio de hablante; el modelo ignora otras indicaciones de voz distintas de "Ahana".
- Números en dígitos no soportados: deben escribirse como palabras.
- Inglés en alfabeto latino no soportado; solo funciona si se translitera a Devanagari.
- Frases largas sin comas pueden perder palabras; se recomienda dividir en pausas naturales.
- Errores ocasionales: primer sonido suave, palabras mal pronunciadas o palabras repetidas en pasajes largos.
- Las preguntas presentan una tasa de error superior a otros tipos de frase.
- Prosodia de lectura, no conversacional: puede sonar menos natural en diálogos.
- Licencia Lyric Community License: es una licencia "other", no estándar; hay que revisar sus términos antes de uso comercial o redistribución.
- Monolingüe: no cubre otros idiomas ni variantes del hindi más allá de lo entrenado.
- Sin datos de benchmarks publicados: la evaluación de calidad debe hacerse con pruebas propias.
- Proyecto de equipo pequeño (dos personas) en versión V1: posible menor madurez y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10X-Technologies/lyric-voice-v1-hi
- Variante compacta Lyric Lite — Hindi: https://huggingface.co/10X-Technologies/lyric-lite-tts-hi
- Lyric Voice — Telugu: https://huggingface.co/10X-Technologies/lyric-voice-tts-te
- Lyric Voice — Tamil: https://huggingface.co/10X-Technologies/lyric-voice-tts-ta
- Lyric Voice — Malayalam: https://huggingface.co/10X-Technologies/lyric-voice-tts-ml
- Lyric Voice — Kannada: https://huggingface.co/10X-Technologies/lyric-voice-tts-kn
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Muestras de audio: https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples
- Licencia: https://huggingface.co/10X-Technologies/lyric-voice-v1-hi/blob/main/LICENSE
