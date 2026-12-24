# gareeeb/bokbok

## Resumen

`gareeeb/bokbok` es una conversión independiente de varios modelos de síntesis de voz (text-to-speech) en inglés para su uso offline en dispositivos móviles y sistemas edge. El repositorio empaqueta los pesos de KittenML KittenTTS 2 (variantes `nano`, `pico` y `mini`) y de `hexgrad/Kokoro-82M`, reorganizados en ficheros `.ktw`, `.ktv` y `.ktf` para su consumo directo por parte de la librería en Rust `kitten-oxide`. No es un lanzamiento oficial de KittenML ni de hexgrad.

El objetivo del proyecto es ejecutar síntesis de voz completamente local en Android, iOS, CPU y ARM64, sin conexión de red y sin salir del dispositivo. Los modelos cubren únicamente inglés y ofrecen entre 4 y 28 voces predefinidas según la variante (nano y mini con 10-12 voces, pico con 4, Kokoro con las 28 voces inglesas de Kokoro 1.0).

El interés técnico reside en el empaquetado: el autor no ha reentrenado ni cuantizado los pesos, sino que ha reorganizado los tensores de 32 bits originales para que la librería los lea tal cual desde disco. El tamaño conjunto de ficheros por variante va de 55 MB (pico) a 364 MB (Kokoro), lo que permite despliegues móviles ligeros. La licencia Apache-2.0 y el soporte basado en Rust lo orientan a aplicaciones de accesibilidad, lectura de notificaciones y asistentes sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos de KittenTTS 2 y Kokoro-82M reorganizados; la model card no declara arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se menciona que sea MoE) |
| Longitud de contexto | no disponible (el modelo no emplea ventana de contexto de texto; la entrada es texto a sintetizar) |
| Tipos de cuantizacion | no disponible; la model card indica que los pesos son de 32 bits y que no se ha aplicado cuantizacion |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ktw`, `.ktv`, `.ktf` (formato propietario de `kitten-oxide`), descargables desde la carpeta `tts/`; también `SHA256SUMS` y `NOTICE.md` |

## Arquitectura y entrenamiento

No se proporciona en la model card información sobre la arquitectura interna ni sobre el proceso de entrenamiento. El autor indica explícitamente que "nothing was retrained or quantized": los pesos corresponden a los modelos originales de KittenML (KittenTTS 2 nano, pico y mini) y de hexgrad (Kokoro-82M), y simplemente se han reorganizado para que la librería `kitten-oxide` los use directamente desde disco.

El fichero `en_frontend.ktf` agrupa diccionarios y modelos pequeños que convierten texto inglés a fonemas; es el componente común a todas las variantes. La documentación menciona que los datos de texto proceden de varios proyectos con licencias Apache-2.0, MIT y BSD, detallados en `NOTICE.md`. No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés (text-to-speech) totalmente offline.
- Ejecución on-device sin conexión de red; los textos no salen del dispositivo.
- Soporte de CPU y ARM64, con ejecución por GPU opcional en Android para modelos de mayor tamaño.
- Voces predefinidas: 10-12 en nano y mini, 4 en pico y las 28 voces inglesas de Kokoro 1.0.
- Manejo de números, fechas y abreviaturas en texto (los ejemplos incluyen "On Dec. 22nd, 2026 at 3:45 pm, the price rose 12.5% to $1,299.99.").
- Integración mediante el crate Rust `kitten-oxide` y la herramienta de línea de comandos `kitten-say`.
- Uso desde aplicaciones Android e iOS (según la documentación de `kitten-oxide`).
- No se documentan capacidades de visión, audio de entrada, tool calling, agentes ni razonamiento multi-paso; no aplican a un modelo TTS.

## Casos de uso

- Lectura de notificaciones y mensajes en sistemas operativos móviles: al ejecutarse sobre CPU o ARM64 sin red, la aplicación puede sintetizar el contenido de una notificación sin enviar datos a un servidor.
- Aplicaciones de accesibilidad para personas con discapacidad visual: integración en apps Android o iOS que lean en voz alta listas, pantallas o correos usando las voces de nano o pico para reducir consumo de batería.
- Asistentes de voz offline: el modelo se ejecuta en el propio dispositivo gracias a `kitten-oxide`, por lo que basta con alimentar el texto a `KittenTts::synthesize` y reproducir el WAV resultante.
- Lectura de documentos con cifras, fechas y unidades: los ejemplos de la model card muestran que el frontend en inglés normaliza números y abreviaturas, adecuado para leer informes, precios o calendarios.
- Aplicaciones de aprendizaje de inglés o diccionarios con pronunciación local: las voces predefinidas permiten ofrecer pronunciación de palabras o frases sin descargar audio adicional.
- Sistemas embebidos o automoción con poca conectividad: desplegando nano (95 MB) o pico (55 MB) en CPU/ARM64 se obtiene aviso hablado en inglés para marcas, estados o mensajes de sistemas sin acceso a internet.
- Integración como paso de línea de comandos en scripts: con `kitten-say models/nano "texto" salida.wav` se automatiza la generación de avisos hablados en pipelines locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí menciona que `mini` y Kokoro consumen aproximadamente ocho veces más cómputo que `nano`, y enlaza a mediciones en `https://github.com/whyisitworking/kitten-oxide/blob/main/docs/results.md`, pero no se incluyen cifras concretas de rendimiento en la información proporcionada.

## Requisitos de hardware

- Tamaño de ficheros por variante: pico 55 MB, nano 95 MB, mini 355 MB, Kokoro 364 MB (la suma de los pesos y el frontend).
- VRAM/RAM estimada: no disponible; la documentación apunta a ejecución en CPU y ARM64, con GPU opcional en Android para mini y Kokoro.
- GPU recomendadas: no disponible. La model card solo señala que mini y Kokoro "on an Android phone they need the GPU to be fast enough", remitiendo a las mediciones del repositorio.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: crate `kitten-oxide` en Rust, herramienta `kitten-say` y uso embebido en aplicaciones Android e iOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que mini y Kokoro consumen unas ocho veces más cómputo que nano, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `gareeeb/bokbok` | no disponible | no aplica | inglés | Apache-2.0 | `.ktw`, `.ktv`, `.ktf` (solo `kitten-oxide`) |
| KittenTTS 2 (nano, pico, mini) | no disponible en la información | no aplica | inglés | Apache-2.0 | Pesos originales de KittenML |
| Kokoro-82M (`hexgrad/Kokoro-82M`) | 82M (ningún dato adicional en la información) | no aplica | inglés | Apache-2.0 | Pesos originales de hexgrad |

Comparación cualitativa: `gareeeb/bokbok` no aporta cambios en calidad respecto a los modelos de origen, dado que no se ha reentrenado ni cuantizado. Su diferencia es operativa: empaqueta cuatro variantes en un formato específico para inferencia offline en móvil con `kitten-oxide`. Frente a los modelos originales, la disponibilidad está restringida a esa librería: la model card indica que "These files work only with that library".

## Limitaciones y advertencias

- Solo inglés: el pipeline está limitado al idioma inglés; no se documenta soporte multilingüe.
- Las voces británicas de Kokoro ("eight British voices") leen con pronunciaciones americanas en esta conversión.
- Formato propietario: los ficheros `.ktw`, `.ktv` y `.ktf` solo funcionan con `kitten-oxide`; no son compatibles con otros runners TTS.
- Riesgo de alucinación no aplica como en LLM, pero el frontend de texto a fonemas puede generar pronunciaciones incorrectas en casos no cubiertos; la model card no detalla la cobertura del frontend.
- La model card advierte de que es una conversión independiente y no un lanzamiento oficial de KittenML ni hexgrad.
- Licencia Apache-2.0 para modelos y voces; los datos de texto provienen de proyectos Apache-2.0, MIT y BSD, y es responsabilidad del usuario distribuir `NOTICE.md` y la carpeta `licenses` con la aplicación.
- Requisitos de GPU no cuantificados: en Android, mini y Kokoro exigen una GPU "fast enough", sin umbral numérico en la información proporcionada.
- Sesgos conocidos en voces y pronunciación no documentados en la model card.
- Fecha del repositorio: creado el 22 de diciembre de 2026 y actualizado el 23 de diciembre de 2026; con 0 descargas y 0 likes, no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gareeeb/bokbok
- Repositorio `kitten-oxide`: https://github.com/whyisitworking/kitten-oxide
- Mediciones de rendimiento: https://github.com/whyisitworking/kitten-oxide/blob/main/docs/results.md
- Modelo base KittenML/kitten-tts-2-nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Modelo base KittenML/kitten-tts-2-pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- Modelo base KittenML/kitten-tts-2-mini: https://huggingface.co/KittenML/kitten-tts-2-mini
- Modelo base hexgrad/Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Muestra de audio (Eleanor, nano): https://huggingface.co/gareeeb/kitten-oxide/resolve/main/samples/nano-eleanor.mp3
- Muestra de audio (Otis, nano, numeros): https://huggingface.co/gareeeb/kitten-oxide/resolve/main/samples/nano-otis-numbers.mp3
- Muestra de audio (Grace, nano): https://huggingface.co/gareeeb/kitten-oxide/resolve/main/samples/nano-grace-read.mp3
- Muestra de audio (Eleanor, pico): https://huggingface.co/gareeeb/kitten-oxide/resolve/main/samples/pico-eleanor.mp3
- Ficheros de cuantizacion/verificacion de checksums: https://huggingface.co/gareeeb/kitten-oxide/blob/main/SHA256SUMS
- Aviso de licencias de datos: https://huggingface.co/gareeeb/kitten-oxide/blob/main/NOTICE.md
