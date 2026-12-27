# gareeeb/bokbok

## Resumen

Bokbok es un paquete de conversión de modelos de síntesis de voz (text-to-speech) en inglés pensados para ejecutarse íntegramente en el dispositivo (offline), orientado a móviles iOS y Android mediante la librería Bokbok, escrita en Rust y con bindings para Swift, Kotlin, Rust y C. No es un modelo entrenado desde cero, sino una redistribución de los pesos de KittenML (KittenTTS 2 en sus variantes nano, pico y mini) y de hexgrad (Kokoro-82M), reorganizados en un formato propio (`.ktw`, `.ktv`, `.ktf`) que la librería lee directamente desde disco.

El autor es el usuario de Hugging Face `gareeeb`, y se trata de una conversión independiente no publicada por KittenML ni por hexgrad. La relevancia actual reside en que ofrece cuatro variantes con tamaños muy distintos (55 MB, 95 MB, 355 MB y 364 MB), lo que permite elegir entre un modelo ultraligero que corre en CPU ARM64 y variantes de mayor calidad que requieren GPU en Android o un dispositivo con más recursos.

Los pesos originales son de 32 bits y no se han recuantizado ni reentrenado; el cambio consiste únicamente en reordenar los tensores para permitir la carga directa desde disco. El modelo solo funciona con la librería Bokbok, no con otros runtimes de TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos originales de KittenTTS 2 y Kokoro-82M, sin arquitectura detallada en la model card) |
| Parametros totales | no disponible; tamaños de fichero por variante: nano 95 MB, pico 55 MB, mini 355 MB, kokoro 364 MB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en TTS) |
| Tipos de cuantizacion | ninguno: los pesos se mantienen en 32 bits, sin cuantizar |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ktw` (pesos), `.ktv` (voces), `.ktf` (frontend de texto), formato propio de Bokbok |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo. Bokbok redistribuye los pesos de 32 bits originales de tres variantes de KittenTTS 2 (nano, pico y mini) y de Kokoro-82M, reordenados para su lectura directa desde disco por parte de la librería. No se ha realizado ningún reentrenamiento ni cuantización.

El fichero `en_frontend.ktf` agrupa diccionarios y pequeños modelos que convierten texto en inglés en representaciones fonéticas (el frontend de texto a sonidos). El frontend es compartido por las cuatro variantes. La model card indica que mini y Kokoro consumen aproximadamente ocho veces más cómputo que nano. No se dispone de información sobre los datos de entrenamiento originales ni sobre uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés completamente offline, sin conexión de red.
- Ejecución en el propio dispositivo: CPU ARM64 en el caso de nano; GPU en Android para mini y Kokoro según las mediciones del proyecto.
- Cuatro variantes con distintos equilibrios de calidad y tamaño:
  - nano (95 MB): 10 voces (Eleanor, Martha, Serena, Iris, Grace, Edith, Otis, Vincent, Max, Danny).
  - pico (55 MB): 4 voces (Eleanor, Edith, Otis, Frank).
  - mini (355 MB): 11 voces (Eleanor, Martha, Serena, Iris, Grace, Edith, Diana, Otis, Vincent, Max, Danny).
  - kokoro (364 MB): las 28 voces inglesas de Kokoro 1.0, empezando por `af_heart`.
- Manejo de números y formatos especiales en el texto de entrada (fechas, horas, porcentajes, importes), según los ejemplos de la model card.
- Integración mediante API para Swift, Kotlin, Rust y C, además de la herramienta de línea de comandos `bokbok-say`.
- No soporta tool calling, razonamiento multi-paso, visión ni audio de entrada; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Lectura en voz alta de notificaciones y mensajes en aplicaciones móviles: con la variante nano (95 MB) el modelo se ejecuta en CPU ARM64 sin red, de modo que el contenido del usuario no abandona el dispositivo.
- Accesibilidad para personas con discapacidad visual: integración en apps iOS y Android que leen pantallas o documentos en inglés con voces seleccionables entre las 4 a 28 disponibles según variante.
- Asistentes de voz embebidos con requisitos de privacidad estrictos: pico (55 MB) permite incluir síntesis de voz en apps de bajo presupuesto de almacenamiento y sin dependencia de servicios en la nube.
- Narración de contenido dentro de apps de lectura o aprendizaje de idiomas: mini (355 MB) y kokoro (364 MB) ofrecen más voces y mayor fidelidad cuando el dispositivo tiene GPU capaz.
- Generación de avisos y respuestas habladas en sistemas embebidos o vehículos: la naturaleza offline y el formato ligero permiten desplegar nano o pico en hardware limitado sin conectividad.
- Evaluación y prototipado rápido de voces: la model card incluye muestras de audio (nano y pico en voces Eleanor, Otis y Grace) para comparar calidad antes de integrar la variante definitiva.
- Herramientas de línea de comandos para convertir texto a WAV en local: `bokbok-say models/nano "Hello there." hello.wav` permite automatizar la generación de locuciones en pipelines sin servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona mediciones de rendimiento en Android en el repositorio del proyecto (`docs/results.md`), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: no se especifica memoria necesaria, solo tamaños de fichero (pico 55 MB, nano 95 MB, mini 355 MB, kokoro 364 MB). Es razonable esperar consumos del orden de estos tamaños más las estructuras de ejecución, pero la información no lo confirma.
- CPU: nano puede ejecutarse en CPU ARM64, según las etiquetas y la descripción del proyecto.
- GPU: mini y Kokoro necesitan una GPU lo bastante rápida en Android; la model card no detalla modelos de GPU concretos.
- GPU de escritorio: no hay datos sobre compatibilidad con A100, H100 ni RTX 4090; el proyecto está orientado a móviles.
- Opciones de despliegue: exclusivamente la librería Bokbok (Swift, Kotlin, Rust y C), ya sea embebida en la app o mediante la CLI `bokbok-say`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se indica que mini y Kokoro requieren aproximadamente 8 veces más cómputo que nano; no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Formato / uso | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bokbok (este paquete) | `.ktw`/`.ktv`/`.ktf`, solo librería Bokbok | 55 MB (pico) a 364 MB (kokoro) | inglés | Apache-2.0 | Hugging Face: `gareeeb/bokbok` |
| KittenTTS 2 (KittenML) | Pesos originales | no disponible en la informacion | inglés (según la model card de Bokbok) | Apache-2.0 | Hugging Face: `KittenML/kitten-tts-2-nano/pico/mini` |
| Kokoro-82M (hexgrad) | Pesos originales | 82M parámetros (364 MB convertidos) | inglés (28 voces en esta conversión) | Apache-2.0 | Hugging Face: `hexgrad/Kokoro-82M` |

Los tres comparten origen de pesos y licencia; la diferencia de Bokbok es la conversión para ejecución offline en dispositivos móviles a través de su librería propia. No hay benchmark comparativo disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con la librería Bokbok; los ficheros no son compatibles con otros runtimes de TTS.
- Idiomas: únicamente inglés. En Kokoro, las ocho voces británicas leen pronunciaciones americanas, según la model card.
- Sin cuantización: los pesos están en 32 bits, por lo que el tamaño de las variantes mini y kokoro (355–364 MB) es el mínimo disponible en este formato.
- El proyecto es una conversión independiente de `gareeeb`; no está respaldado oficialmente por KittenML ni por hexgrad y tiene 0 descargas y 0 likes en el momento de la consulta.
- Requisitos de cómputo: mini y Kokoro necesitan aproximadamente 8 veces más cómputo que nano; en Android requieren GPU para ser suficientemente rápidos.
- Obligaciones de licencia: aunque los modelos son Apache-2.0, los datos de texto provienen de varios proyectos con licencias Apache-2.0, MIT y BSD. Es necesario distribuir `NOTICE.md` y la carpeta `licenses` junto con la aplicación.
- Riesgo de alucinación: no aplica en el sentido habitual, al ser un modelo de TTS; no obstante, puede haber errores de pronunciación en textos fuera de dominio o en inglés no estándar, sin datos publicados al respecto.
- No hay información sobre sesgos de las voces ni sobre rendimiento para textos numéricos complejos más allá de los ejemplos de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/gareeeb/bokbok
- Repositorio del proyecto Bokbok: https://github.com/whyisitworking/bokbok
- Mediciones de rendimiento: https://github.com/whyisitworking/bokbok/blob/main/docs/results.md
- Modelo base KittenTTS 2 nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Modelo base KittenTTS 2 pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- Modelo base KittenTTS 2 mini: https://huggingface.co/KittenML/kitten-tts-2-mini
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Sumas de verificación: https://huggingface.co/gareeeb/bokbok/blob/main/SHA256SUMS
- Aviso de licencias de datos: https://huggingface.co/gareeeb/bokbok/blob/main/NOTICE.md
