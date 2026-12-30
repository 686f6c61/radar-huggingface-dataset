# gareeeb/bokbok

## Resumen

Bokbok es una conversión independiente de modelos de texto a voz (TTS) en inglés diseñada para ejecutarse de forma totalmente offline en dispositivos móviles (Android e iOS) mediante la librería Bokbok, escrita en Rust y con bindings para Swift, Kotlin y C. Se apoya en los pesos de KittenML KittenTTS 2 (nano, pico y mini), de hexgrad Kokoro-82M y de Resemble AI Chatterbox Nano, reempaquetados en archivos propietarios del formato `.ktw` / `.ktv` / `.ktf` / `.cbv` que la librería lee directamente desde disco.

El objetivo es claro y práctico: llevar síntesis de voz neuronal a la CPU o GPU de un teléfono sin conexión a red, con huellas de almacenamiento reducidas que van desde 55 MB (pico) hasta 494 MB (Chatterbox Nano). No se ha reentrenado ni cuantizado el modelo en la conversión: se conservan los pesos originales en 32 bits reordenados para acceso directo, con la excepción de Chatterbox Nano, cuyas matrices del modelo de lenguaje están en enteros de 8 bits y la mayoría de pesos de la parte acústica en coma flotante de 16 bits.

Su relevancia radica en habilitar TTS local de calidad razonable en apps móviles con licencias permisivas (Apache-2.0 y MIT) y sin dependencias de red, lo que reduce la latencia y protege la privacidad del texto que se sintetiza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (los modelos base son TTS neuronales de KittenML, hexgrad y Resemble AI); conversión para inferencia directa desde disco con la librería Bokbok |
| Parámetros totales | No disponibles por variante; tamaños en disco: nano 95 MB, pico 55 MB, mini 355 MB, Kokoro 364 MB, Chatterbox Nano 494 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos originales en 32 bits reordenados; en Chatterbox Nano, matrices del LM en int8 y mayoría de pesos acústicos en fp16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (nano, pico, mini y Kokoro); MIT para Chatterbox Nano (© 2025 Resemble AI) |
| Formato de pesos | `.ktw`, `.ktv`, `.ktf`, `.cbv` (formato propietario de Bokbok); requiere la librería Bokbok |
| Pipeline | text-to-speech |
| Repositorio | 1.3 GB |
| Voces | nano: 10 (Eleanor, Martha, Serena, Iris, Grace, Edith, Otis, Vincent, Max, Danny); pico: 4 (Eleanor, Edith, Otis, Frank); mini: 11 (añade Diana); Kokoro: 28 voces en inglés; Chatterbox Nano: voz propia |

## Arquitectura y entrenamiento

Los modelos subyacentes son modelos neuronales de TTS cuyos detalles de arquitectura no se especifican en la información disponible. La contribución de esta ficha no es el entrenamiento sino la conversión: los pesos 32-bit de KittenML (nano, pico, mini) y hexgrad Kokoro-82M se han reordenado para que la librería Bokbok los use directamente desde disco sin cargarlos íntegramente en memoria. El archivo `en_frontend.ktf` agrupa los diccionarios y pequeños modelos que convierten texto en inglés a fonemas.

Para Chatterbox Nano (Resemble AI), la conversión mantiene las matrices del modelo de lenguaje en enteros de 8 bits y la mayoría de pesos de la parte acústica en coma flotante de 16 bits; su salida de voz incluye una marca de agua de Resemble AI salvo que se desactive. No se indica que se haya realizado reentrenamiento, ajuste fino ni RLHF/DPO en esta conversión.

## Capacidades

- Síntesis de voz en inglés totalmente offline, sin acceso a red, ejecutándose en el propio dispositivo.
- Ejecución en CPU y ARM64, con soporte GPU en Android para mini y Kokoro.
- Múltiples voces predefinidas por variante: entre 4 y 28 según el modelo seleccionado.
- Manejo de contenido numérico y fechas en la entrada (ejemplos en la model card de números, porcentajes y horas).
- Manejo de texto con abreviaturas y puntuación (ejemplo "Dr. Smith" en las muestras).
- Empaquetado en formato optimizado para lectura directa desde disco en dispositivos con almacenamiento limitado.
- Integración mediante bibliotecas para Swift, Kotlin, Rust y C, además de la utilidad de línea de comandos `bokbok-say`.
- En Chatterbox Nano, marca de agua opcional en la voz generada.
- No se han documentado capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura de notificaciones y mensajes en apps móviles: usando la variante nano (95 MB), la app puede convertir texto de notificaciones en voz sin conexión y sin enviar contenido al servidor, aprovechando la ejecución en CPU en ARM64.
- Audiolibros y lectura de artículos en desplazamientos: mini o Kokoro (355–364 MB) ofrecen más voces (11 y 28 respectivamente) y permiten sesiones largas en dispositivos con GPU en Android; requieren aproximadamente ocho veces más cómputo que nano, por lo que la elección depende del hardware del terminal.
- Accesibilidad para personas con discapacidad visual: la ejecución local y offline garantiza disponibilidad sin cobertura y evita dependencias de servicios en la nube para la lectura en voz alta de pantallas.
- Asistentes por voz integrados en apps nativas: la librería expone APIs para Swift y Kotlin, y el comando `bokbok-say` permite prototipar rápidamente el pipeline completo en local.
- Sistemas embebidos y dispositivos de borde con recursos ajustados: pico (55 MB) ocupa un espacio mínimo y es adecuado para hardware con limitaciones de almacenamiento y memoria, siempre que la calidad de las cuatro voces disponibles sea suficiente.
- Generación de anuncios y avisos en aplicaciones de transporte o comercio: nano permite reproducir importes, porcentajes y fechas con pronunciación razonable según las muestras publicadas, sin conexión al servidor.
- Privacidad en procesamiento de texto sensible: al no requerir red, el texto que se recita (mensajes médicos, documentos personales) nunca abandona el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento requerido por variante: pico 55 MB, nano 95 MB, mini 355 MB, Kokoro 364 MB, Chatterbox Nano 494 MB.
- CPU: ARM64 en dispositivos móviles (Android e iOS), con la librería Bokbok compilada en Rust y bindings nativos.
- GPU: mini y Kokoro se ejecutan en Android e «necesitan la GPU para ser lo bastante rápidos» según la model card; Chatterbox Nano «prácticamente necesita la GPU». nano y pico son las opciones orientadas a ejecución en CPU.
- Coste computacional relativo: mini y Kokoro consumen aproximadamente ocho veces más cómputo que nano.
- Latencia y throughput concretos: no disponibles en la información; la model card remite a las mediciones publicadas en el repositorio (`docs/results.md`).
- Opciones de despliegue: librería Bokbok (Rust, Swift, Kotlin, C) y el comando de línea de comandos `bokbok-say`. No se mencionan servidores como vLLM, TGI, llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Voces | Licencia | Contexto |
|---|---|---|---|---|
| Bokbok (pico) | 55 MB | 4 | Apache-2.0 | No disponible |
| Bokbok (nano) | 95 MB | 10 | Apache-2.0 | No disponible |
| Bokbok (mini) | 355 MB | 11 | Apache-2.0 | No disponible |
| Bokbok (Kokoro) | 364 MB | 28 | Apache-2.0 | No disponible |
| Bokbok (Chatterbox Nano) | 494 MB | Voz propia | MIT | No disponible |

Comparación con modelos alternativos externos de la misma categoría (por ejemplo, KittenTTS 2 original, Kokoro-82M original, Piper o Coqui XTTS): no disponible en la información proporcionada. Los modelos base (KittenTTS 2 nano/pico/mini, Kokoro-82M y Chatterbox Nano) son los predecesores directos de esta conversión.

## Limitaciones y advertencias

- Solo idioma inglés; no se ha documentado soporte multilingüe.
- El formato de pesos es propietario de Bokbok (`.ktw`, `.ktv`, `.ktf`, `.cbv`): estos archivos solo funcionan con la librería Bokbok y no son interoperables con otros frameworks TTS.
- En Kokoro, las ocho voces británicas utilizan pronunciaciones estadounidenses según la model card.
- mini y Kokoro son aproximadamente ocho veces más costosos en cómputo que nano y en Android requieren GPU para ser rápidos; Chatterbox Nano prácticamente exige GPU.
- Chatterbox Nano incluye una marca de agua de Resemble AI en el audio generado salvo que se desactive explícitamente.
- No se ha retrenado ni ajustado el modelo; la calidad heredada de los modelos base queda fuera del control de esta conversión.
- Riesgo de errores en la pronunciación de nombres propios, siglas o vocabulario fuera del dominio entrenado; no hay evaluación publicada en benchmarks.
- Licencias: Apache-2.0 para los modelos KittenML y Kokoro, MIT para Chatterbox Nano; los datos de texto provienen de varios proyectos con licencias Apache-2.0, MIT y BSD. Es obligatorio incluir `NOTICE.md` y la carpeta `licenses` junto con la aplicación, según la model card.
- Este paquete es una conversión independiente de gareeeb y no una versión oficial de KittenML, hexgrad ni Resemble AI.
- Riesgo de alucinación o artefactos acústicos en TTS no cuantificable sin mediciones publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gareeeb/bokbok
- Librería Bokbok: https://github.com/whyisitworking/bokbok
- Mediciones de rendimiento: https://github.com/whyisitworking/bokbok/blob/main/docs/results.md
- KittenTTS 2 nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- KittenTTS 2 pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- KittenTTS 2 mini: https://huggingface.co/KittenML/kitten-tts-2-mini
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Chatterbox Nano: https://huggingface.co/ResembleAI/chatterbox-nano
- Muestras de audio: https://huggingface.co/gareeeb/bokbok/resolve/main/samples/nano-eleanor.mp3
