# islomov/gapi-uz-gapiring-nano-v1

## Resumen

Gapiring Nano v1 es un modelo de síntesis de voz (text-to-speech) para uzbeko desarrollado por el autor de Hugging Face `islomov` bajo el proyecto Gapiring. Con solo 4,8 millones de parámetros y un único archivo ONNX de 30,7 MB en float32, está diseñado para entornos sin GPU, sin servidor y sin conexión: placas de un solo board, kioscos, terminales, páginas web y aplicaciones móviles. Genera audio mono a 24 kHz con una única voz femenina (`f1`) de tono neutro.

Su relevancia radica en la eficiencia extrema: según el autor, procesa voz unas 50 veces más rápido que el tiempo real en un solo hilo de CPU y más de 100 veces en cuatro hilos (medido en un Intel Core i5-13600KF con onnxruntime 1.23.2 sobre 243 s de audio). En navegador (Chrome, WebAssembly, un hilo) una frase de 5,7 s se sintetiza en unos 0,2 s. Es una alternativa ligera frente a modelos TTS más grandes como Gapiring Edge o Gapiring Large del mismo ecosistema.

El modelo está pensado para integrarse mediante las librerías `gapiring` (Python y JavaScript/WebAssembly) o directamente con los archivos del repositorio (`nano.onnx` y `nano.json`). La licencia es CC BY 4.0 para el modelo y el diccionario, y MIT para el código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en formato ONNX; diseño derivado de tiny-voca) |
| Parámetros totales | 4,8 M (4.770.959) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; hasta 512 tokens y 32 s de audio por pasada |
| Tipos de cuantización | float32 (archivo `nano.onnx`, 30,7 MB); no se documentan otras |
| Idiomas soportados | uzbeko (`uz`), en alfabeto latino |
| Licencia | CC BY 4.0 (modelo y diccionario); MIT (código) |
| Formato de pesos | ONNX (`nano.onnx`) + `nano.json` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentación proporcionada. El modelo se distribuye como un grafo ONNX con entradas `tokens` (int64, [1, N]), `stress` (int64, [1, N], ceros), `voice` (int64, [1], valor 0), `speed` (float32, [1], 1.0 por defecto; mayor es más rápido), `pitch_shift` (float32, [1], 0.0) y `pitch_range` (float32, [1], 1.0). Las salidas son `audio` (float32, [1, samples]) y `durations` (int64, [1, N]). El modelo acepta hasta 512 tokens y 32 s de audio por pasada; los runtimes trocean textos más largos en grupos de frases.

El diseño del modelo y partes del runtime provienen de [tiny-voca](https://github.com/n4ze3m/tiny-voca) (licencia Apache-2.0). El proyecto incluye además un normalizador de texto y un diccionario de lecturas de palabras inglesas (`lexicon/en_uz.tsv`, 565 mil entradas) que se aplican en la librería Python antes de la inferencia, pero no en JavaScript ni en el uso directo de los archivos. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de ajuste (RLHF, DPO u otras).

## Capacidades

- Síntesis de voz en uzbeko (alfabeto latino) con salida mono a 24 kHz.
- Una única voz femenina (`f1`) de tono neutro, con control de velocidad (`speed`) y ajuste de tono (`pitch_shift`, `pitch_range`).
- Lectura de números, fechas y cantidades si se escriben como palabras; la librería Python añade un normalizador que permite escribirlos en cifras.
- Diccionario de lecturas de palabras inglesas (565 mil entradas) en la librería Python, con un coste aproximado de 3 s y 400 MB de memoria al cargar (0,6 s y 120 MB sin él).
- Procesamiento por lotes de frases: el runtime divide textos largos en grupos de frases; el audio de cada grupo se produce en una sola pasada (no hay streaming dentro de una misma utterance).
- Ejecución en CPU, en navegador (WebAssembly) y en Node.js mediante la librería `gapiring` 0.2.0 o superior.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada ni modos de razonamiento.

## Casos de uso

- **Kioscos y terminales de atención al público**: el modelo cabe en un archivo de 30,7 MB y funciona en CPU sin GPU, por lo que se puede desplegar en terminales de autoservicio para anunciar información en uzbeko (por ejemplo, plazas libres en un aparcamiento o turnos de cola) con latencia baja.
- **Anuncios en placas de un solo board (Raspberry Pi y similares)**: al ejecutarse en ONNX Runtime sobre CPU, es adecuado para sistemas embebidos que necesitan locución en uzbeko sin conexión a internet. El autor advierte de que aún no hay mediciones en móviles ni en placas.
- **Locución en páginas web sin backend**: mediante la librería JavaScript y WebAssembly, una frase de 5,7 s se sintetiza en unos 0,2 s en Chrome de escritorio, lo que permite añadir lectura en voz alta en uzbeko a una web sin enviar texto a un servidor.
- **Aplicaciones móviles o de escritorio con requisitos mínimos**: el tamaño reducido (30,7 MB) y la ejecución en CPU lo hacen viable en apps que necesitan TTS en uzbeko sin depender de servicios en la nube.
- **Sistemas de megafonía y avisos automatizados**: para mensajes pregrabados dinámicamente (avisos de cola, información de transporte) donde se requiere una voz neutra y comprensible y no se necesita variación emocional.
- **Integración en pipelines Python de generación de audio**: la librería `gapiring` permite generar archivos WAV desde línea de comandos (`gapiring say ... --model nano --out hello.wav`) o desde código, con normalización de números, fechas y moneda, lo que simplifica la producción de locuciones para contenidos formativos o informativos.
- **Prototipado y pruebas de accesibilidad**: para validar flujos de lectura en voz alta en uzbeko antes de invertir en modelos TTS más grandes como Gapiring Edge o Gapiring Large.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta métricas de velocidad de inferencia:

| Métrica | Valor | Entorno |
|---|---|---|
| Velocidad en CPU (1 hilo) | ~50x tiempo real | Intel Core i5-13600KF, onnxruntime 1.23.2, 243 s de audio |
| Velocidad en CPU (4 hilos) | >100x tiempo real | Mismo entorno |
| Latencia en navegador | ~0,2 s para una frase de 5,7 s | Chrome de escritorio, WebAssembly, 1 hilo |
| Carga con diccionario | ~3 s y ~400 MB de memoria | Escritorio |
| Carga sin diccionario | ~0,6 s y ~120 MB de memoria | Escritorio |

No hay cifras para móviles ni para placas de un solo board.

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo es de 30,7 MB en float32 y está pensado para ejecutarse en CPU.
- **GPU recomendadas**: no aplica; el autor lo ha medido únicamente en CPU de escritorio.
- **CPU**: funciona en un solo hilo; con cuatro hilos supera 100x tiempo real en un Intel Core i5-13600KF.
- **Memoria RAM**: aproximadamente 120 MB sin diccionario y 400 MB con diccionario al cargar (medido en escritorio).
- **Consumer GPU**: no es necesario; cabe en cualquier equipo con CPU moderna.
- **Opciones de despliegue**: ONNX Runtime (Python, WebAssembly en navegador, Node.js), librería `gapiring` 0.2.0+ (Python y JavaScript), y ejecución directa de `nano.onnx` con `runtime/nano_onnx.py` o `runtime/web/nano.js`.
- **Latencia y throughput**: ~50x tiempo real en 1 hilo de CPU y >100x en 4 hilos; ~0,2 s para una frase de 5,7 s en Chrome con WebAssembly.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / límite | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gapiring Nano v1 | 4,8 M | 512 tokens / 32 s por pasada | uzbeko | CC BY 4.0 (modelo), MIT (código) | ONNX, Hugging Face |
| Gapiring Edge | no disponible | no disponible | uzbeko | no disponible | Hugging Face (`islomov/gapi-uz-gapiring-v2`) |
| Gapiring Large | no disponible | no disponible | uzbeko | no disponible | no disponible en la información proporcionada |

No se dispone de datos de parámetros, contexto ni licencia de Gapiring Edge y Gapiring Large más allá de que el autor las menciona como alternativas con más voces, estilos y emociones. No se han identificado otros modelos TTS en uzbeko comparables en la información disponible.

## Limitaciones y advertencias

- El modelo lee uzbeko escrito en alfabeto latino; los números, fechas y cantidades deben escribirse como palabras, y la ortografía inglesa no se pronuncia como inglés. La librería Python añade un normalizador y un diccionario de lecturas inglesas; en JavaScript y con los archivos directos, esa normalización debe hacerse manualmente.
- Una sola voz (`f1`) y un solo estilo neutro: no hay roles, estilos ni emociones (Gapiring Edge y Large sí los tienen).
- Cada utterance se genera en una sola pasada, por lo que el audio empieza a sonar cuando termina la pasada completa; no hay streaming dentro de una misma frase.
- Límite de 512 tokens y 32 s de audio por pasada; los runtimes trocean textos más largos en grupos de frases.
- No hay mediciones de rendimiento en móviles ni en placas de un solo board; las cifras publicadas son de CPU de escritorio.
- Riesgo de alucinación no aplicable en el sentido habitual de modelos de lenguaje, pero sí puede haber errores de pronunciación en palabras no cubiertas por el diccionario o en texto no normalizado.
- Licencia CC BY 4.0 para el modelo y el diccionario: permite uso comercial con atribución ("Gapiring Nano by Gapi"); el código es MIT. El diseño del modelo y partes del runtime provienen de tiny-voca (Apache-2.0), cuyo texto de licencia se incluye en `LICENSE-tiny-voca`.
- El repositorio figura con 0,0 GB de tamaño y 0 descargas en la información proporcionada, lo que sugiere un modelo recién publicado y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/islomov/gapi-uz-gapiring-nano-v1
- Gapiring Edge (modelo hermano): https://huggingface.co/islomov/gapi-uz-gapiring-v2
- tiny-voca (base del diseño y partes del runtime): https://github.com/n4ze3m/tiny-voca
- Ejemplos de audio: https://huggingface.co/islomov/gapi-uz-gapiring-nano-v1/resolve/main/examples/parking.mp3 y https://huggingface.co/islomov/gapi-uz-gapiring-nano-v1/resolve/main/examples/queue.mp3
