# islomov/gapi-uz-gapiring-nano-v1

## Resumen

Gapiring Nano v1 es un modelo de síntesis de voz (text-to-speech) para uzbeko desarrollado por el autor islomov dentro del proyecto Gapiring. Con solo 4,8 millones de parámetros (4.770.959) y un único archivo ONNX de 30,7 MB en float32, está diseñado para entornos sin GPU, sin servidor y sin conexión: placas de un solo chip, kioscos, terminales, navegadores web y aplicaciones móviles.

El modelo genera voz femenina (`f1`) en tono neutro a 24 kHz mono, con una velocidad de aproximadamente 50 veces el tiempo real en un hilo de CPU y más de 100 veces en cuatro hilos (medido en un Intel Core i5-13600KF con onnxruntime 1.23.2 sobre 243 s de habla). En navegador, una frase de 5,7 s se sintetiza en unos 0,2 s mediante WebAssembly en un solo hilo.

Su relevancia radica en cubrir el hueco de TTS uzbeko de bajos recursos: la mayoría de sistemas de voz de calidad requieren GPU y modelos de cientos de millones de parámetros, mientras que este modelo cabe en un repositorio de tamaño despreciable y se ejecuta en hardware muy limitado con licencia CC BY 4.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para TTS exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | 4,8 M (4.770.959) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 512 tokens y 32 s de audio por pasada |
| Tipos de cuantizacion | float32 (archivo `nano.onnx` de 30,7 MB); no se documentan otras |
| Idiomas soportados | Uzbeko (escritura latina) |
| Licencia | CC BY 4.0 para el modelo y el diccionario; MIT para el código |
| Formato de pesos | ONNX (`nano.onnx` + `nano.json`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo más allá de indicar que se distribuye como grafo ONNX con entradas `tokens` (int64 [1, N]), `stress` (int64 [1, N], ceros), `voice` (int64 [1], valor 0), `speed` (float32 [1], 1.0 por defecto), `pitch_shift` (float32 [1], 0.0) y `pitch_range` (float32 [1], 1.0), y salidas `audio` (float32 [1, samples]) y `durations` (int64 [1, N]). El diseño del modelo y partes del runtime provienen de tiny-voca (Apache-2.0).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo procesa hasta 512 tokens por pasada, y los runtimes dividen textos largos en grupos de frases.

## Capacidades

- Síntesis de voz en uzbeko escrito en alfabeto latino, con salida a 24 kHz mono en float32.
- Una única voz femenina (`f1`) en tono neutro, con ajuste de velocidad (`speed`), desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`).
- Normalización de números, fechas y cantidades cuando se usa la librería Python `gapiring` (0.2.0 o superior), que antepone un normalizador de texto y un diccionario de lecturas de palabras inglesas (`lexicon/en_uz.tsv`, 565 mil entradas).
- Streaming por grupos de frases: el runtime Python expone `stream(long_text, pace="slow"|"fast")` o `speed` numérico, generando un fragmento por grupo de frases.
- Ejecución en navegador y Node mediante WebAssembly con `onnxruntime-web` (sin normalizador ni diccionario: los números deben escribirse como palabras).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión o audio de entrada).
- No soporta emociones, roles ni estilos más allá del tono neutro.

## Casos de uso

- Anuncios en kioscos y terminales de autoservicio: el modelo cabe en 30,7 MB y funciona sin conexión en placas de un solo chip, permitiendo leer avisos como disponibilidad de plazas de aparcamiento o turnos de cola en uzbeko.
- Atención al cliente en aplicaciones móviles: con la librería `gapiring` en Python o JavaScript, se puede integrar un asistente virtual que lea respuestas en uzbeko a 24 kHz con latencia baja (0,2 s por frase de 5,7 s en navegador).
- Accesibilidad web: mediante WebAssembly y `onnxruntime-web`, cualquier página puede leer contenido en uzbeko en el navegador del usuario sin enviar texto a servidores externos, útil para personas con discapacidad visual.
- Sistemas de megafonía embebidos: en entornos industriales o de transporte sin GPU ni conexión, el modelo puede generar avisos pregrabados dinámicamente con velocidad ajustable (`pace` lento o rápido).
- Lectura de notificaciones y alertas en paneles de información: con la normalización de fechas, importes y números de la librería Python, se pueden leer mensajes como "Uchrashuv 25-noyabr soat 14:30 da" sin preprocesar el texto manualmente.
- Prototipado de interfaces de voz en investigación: al ser un modelo de 4,8 M de parámetros con runtime ONNX y licencia permisiva, sirve como línea base para experimentos de TTS de bajos recursos en uzbeko o para comparar con modelos mayores del mismo proyecto (Gapiring Edge y Large).
- Generación de audiolibros o contenido educativo en uzbeko: el streaming por grupos de frases permite reproducir textos largos de forma progresiva sin cargar todo el audio en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de velocidad:

| Metrica | Valor |
|---|---|
| Velocidad en 1 hilo de CPU | ~50x tiempo real (Intel Core i5-13600KF, onnxruntime 1.23.2, 243 s de habla) |
| Velocidad en 4 hilos de CPU | >100x tiempo real |
| Latencia en navegador | ~0,2 s para una frase de 5,7 s (Chrome, WebAssembly, 1 hilo) |
| Carga con diccionario | ~3 s y ~400 MB de memoria (escritorio) |
| Carga sin diccionario | ~0,6 s y ~120 MB de memoria (escritorio) |

No hay cifras medidas para teléfonos ni placas de un solo chip.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU. El archivo ONNX ocupa 30,7 MB en float32.
- GPU recomendadas: no se requieren; el modelo no está optimizado para GPU según la información disponible.
- Cabe en cualquier CPU consumer, incluidas placas de un solo chip y navegadores con WebAssembly. En un Intel Core i5-13600KF alcanza ~50x tiempo real en un hilo y >100x en cuatro.
- Opciones de despliegue: `onnxruntime` en Python (con `numpy` y `soundfile`), `onnxruntime-web` en navegador y Node, y la librería `gapiring` (Python 0.2.0+ y JavaScript 0.2.0+) que incluye normalizador y diccionario en Python.
- Memoria: ~120 MB sin diccionario y ~400 MB con diccionario en escritorio; en dispositivos pequeños se recomienda omitir el diccionario si el texto no contiene palabras inglesas.
- Latencia y throughput: ~0,2 s por frase de 5,7 s en navegador; ~50x tiempo real en CPU de un hilo. No hay datos para móviles ni SBC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gapiring Nano v1 | 4,8 M | 512 tokens / 32 s por pasada, 24 kHz | CC BY 4.0 (modelo), MIT (código) | Hugging Face, ONNX |
| Gapiring Edge (gapi-uz-gapiring-v2) | no disponible | no disponible | no disponible | Hugging Face |
| Gapiring Large | no disponible | no disponible | no disponible | no disponible en la información |
| tiny-voca (base del diseño) | no disponible | no disponible | Apache-2.0 | GitHub |

La model card menciona que Gapiring Edge y Large ofrecen roles, modos y emociones, y que Edge tiene un timbre más rico que Nano a cambio de mayor tamaño. No se dispone de datos de parámetros, contexto ni licencia de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo lee uzbeko en alfabeto latino; los números, fechas e importes deben escribirse como palabras y la ortografía inglesa no se pronuncia como inglés. La librería Python añade normalizador y diccionario, pero en JavaScript y con los archivos directos hay que hacerlo manualmente.
- Una sola voz (`f1`) y un solo tono neutro: no hay roles, estilos ni emociones (a diferencia de Gapiring Edge y Large).
- Cada enunciado se genera en una sola pasada, por lo que el audio empieza a sonar cuando termina esa pasada; no hay streaming dentro de un mismo enunciado.
- Límite de 512 tokens y 32 s por pasada; los textos más largos se dividen en grupos de frases por los runtimes.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí puede haber errores de pronunciación en palabras fuera del vocabulario o en extranjerismos no cubiertos por el diccionario.
- No se documentan sesgos conocidos ni evaluación de calidad subjetiva (MOS) en la información disponible.
- Restricciones de licencia: el modelo y el diccionario son CC BY 4.0 (requiere atribución: "Gapiring Nano by Gapi"); el código es MIT; partes del runtime provienen de tiny-voca bajo Apache-2.0.
- Las métricas de rendimiento solo se han medido en un escritorio con CPU; no hay datos para teléfonos ni placas de un solo chip, por lo que el rendimiento en esos entornos es una incógnita.
- El repositorio aparece con tamaño 0.0 GB en Hugging Face, lo que puede indicar que los archivos se sirven por separado o que la métrica no está actualizada.

## Enlaces

- Hugging Face: https://huggingface.co/islomov/gapi-uz-gapiring-nano-v1
- Gapiring Edge: https://huggingface.co/islomov/gapi-uz-gapiring-v2
- tiny-voca (base del diseño): https://github.com/n4ze3m/tiny-voca
- Ejemplos de audio: https://huggingface.co/islomov/gapi-uz-gapiring-nano-v1/resolve/main/examples/parking.mp3 y https://huggingface.co/islomov/gapi-uz-gapiring-nano-v1/resolve/main/examples/queue.mp3
