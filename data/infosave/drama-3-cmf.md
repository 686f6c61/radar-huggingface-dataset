# infosave/Drama-3-cmf

## Resumen

Drama 3 — CMF es una cuantización en formato CMF del modelo de síntesis de voz y clonación de voz Fish Audio Drama 3, preparada por el usuario infosave para el motor de inferencia en Rust `cortiq`, sin dependencias de Python. El modelo subyacente es un mixto de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, acompañado de un decodificador de codebook y un códec de audio a 44,1 kHz. Está pensado para leer escenas completas en voz alta, con hasta 16 hablantes distintos en un mismo texto y marcas expresivas como `[whisper]` o `[laughs]` colocadas donde deben sonar, además de permitir la clonación de voz a partir de una grabación de 10-30 segundos.

El formato CMF empaqueta en un único archivo el modelo de lenguaje, el decodificador y el códec, reduciendo el peso de 42 GB a 20,9 GB en la variante principal `drama-3-q4tp.cmf`, que según el autor mantiene 102,9 frames por segundo en una NVIDIA A100 con CUDA, unas 4,8 veces más rápido que el tiempo real y también 2,6 veces más rápido que la implementación original en PyTorch (39,7 frames por segundo). Existe una variante `drama-3-q8_2f.cmf` de 36,5 GB más cercana al modelo original. Su relevancia ahora, dado que ambos archivos se publicaron el 28 de diciembre de 2026, radica en que ofrece un TTS expresivo y multihablante de muy alta calidad ejecutable en una GPU de gama de consumo de 24 GB y con soporte de Vulkan para tarjetas de cualquier fabricante, sin pila Python.

La ficha describe el artefacto cuantizado (no el modelo base Fish Audio Drama 3), con las cifras que constan en la model card y en la información de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje mixto de expertos (MoE) con decodificador de codebook y códec de audio de 44,1 kHz |
| Parámetros totales | 35.000 millones (modelo de lenguaje) + decodificador de codebook + códec de audio |
| Parámetros activos | 3.000 millones |
| Longitud de contexto | no disponible (texto largo segmentado en trozos de hasta 28 s, con contexto del primer y último fragmento) |
| Tipos de cuantización | Q4TP (pesos de 4 bits en el LLM, decodificador de codebook en 8 bits, códec en 16 bits) y Q8_2F (LLM y decodificador en 8 bits, códec en 16 bits) |
| Idiomas soportados | en, ru, zh, de, es, ja, ko, fr, pt, it (multilingüe; el idioma se detecta a partir del texto) |
| Licencia | fish-audio-community-license (categoría `other`) |
| Formato de pesos | CMF (archivo único para el motor `cortiq`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Fish Audio Drama 3: un modelo de lenguaje mixto de expertos de 35.000 millones de parámetros totales y 3.000 millones activos, que genera tokens de codebook interpretados por un decodificador dedicado y convertidos a audio por un códec a 44,1 kHz. La cuantización CMF integra los tres componentes en un solo archivo: en la variante q4tp, los pesos del LLM se guardan en 4 bits, el decodificador de codebook en 8 bits y el códec en 16 bits, mientras que q8_2f conserva LLM y decodificador en 8 bits. La model card no proporciona detalles sobre el conjunto de entrenamiento, número de tokens, composición de datos ni si hubo etapas de RLHF o DPO; esos datos deben consultarse en la ficha del modelo base.

A nivel de inferencia destacan dos innovaciones de ingeniería del formato CMF y del motor `cortiq`: la ejecución completamente en Rust sobre CUDA o Vulkan sin Python, y un mecanismo de segmentación de textos largos en fragmentos de hasta 28 segundos que, al ser generados, reciben contexto del primer y del último fragmento, preservando la coherencia de las voces entre piezas. El modelo produce 21,5 frames por segundo de habla y, con q4tp en A100, alcanza 102,9 frames por segundo (32,0 s para generar 56,3 s de audio). No se detallan mecanismos como atención lineal o decodificación especulativa.

## Capacidades

- Síntesis de voz expresiva a partir de texto, en modo diálogo con hasta 16 hablantes simultáneos mediante etiquetas `<|speaker:0|>` a `<|speaker:15|>`.
- Marcas expresivas en texto plano colocadas en el punto exacto de la frase, como `[whisper]`, `[excited]`, `[laughs]` o `[sighs]`.
- Clonación de voz a partir de una grabación WAV de 10-30 segundos acompañada de su transcripción mediante `--ref-audio` y `--ref-text`.
- Multilingüe en diez idiomas (en, ru, zh, de, es, ja, ko, fr, pt, it), con detección automática del idioma a partir del texto.
- Control de generación mediante semilla (`--seed`) para repetir tomas, con reproducibilidad sobre la misma GPU, y temperatura (`--temperature`, 1,0 por defecto).
- Servidor local con interfaz web y API HTTP (`cortiq serve`) que añade modos Speech y Listen junto a un modelo de chat.
- No se mencionan tool calling, capacidades de agente, visión ni razonamiento de múltiples pasos; el modelo es exclusivamente text-to-speech.

## Casos de uso

- Audiolibros y ficción dramatizada: el modelo lee escenas de varios personajes con hasta 16 hablantes y marcas como `[whisper]` o `[laughs]`, manteniendo la voz de cada personaje en textos largos gracias a la segmentación en piezas de 28 s con memoria del primer y último fragmento.
- Doblaje y locución multilingüe: con soporte para diez idiomas y clonación de voz de 10-30 segundos, permite generar una misma línea en varios idiomas con la voz de un actor concreto.
- Asistentes de voz y atención al cliente: el modo `cortiq serve` expone un servidor HTTP local con modo Speech y un botón Listen bajo cada respuesta de un modelo de chat, lo que facilita prototipos de agente conversacional con salida hablada.
- Accesibilidad y lectura de contenidos: conversión de documentos, artículos o mensajes en audio con control de marcas expresivas; los cuantizados q4tp caben en 24 GB y pueden desplegarse en estaciones de trabajo con una sola GPU.
- Prototipado de videojuegos y medios interactivos: las etiquetas de hablante y las marcas de emoción permiten generar diálogos en escena sin pipeline Python, con llamada directa a la CLI de `cortiq` o a su API HTTP.
- Verificación de calidad automatizada: la model card reporta que Whisper large-v3 transcribe sin errores la salida en inglés, ruso, chino, alemán y español en once líneas, dos de ellas con voces clonadas, lo que sirve como bucle de evaluación en producción.
- Generación de audio a velocidad superior al tiempo real: con 4,8× en A100 con q4tp (32,0 s para 56,3 s de habla), es adecuado para lotes de podcast o contenido de larga duración.

## Benchmarks y rendimiento

La model card publica mediciones de velocidad en una NVIDIA A100 (80 GB) con un texto de escena de un minuto para dos hablantes cortado en cuatro piezas:

| Archivo | Frames/s | Generación (× tiempo real) | Habla generada | Tiempo total | Memoria de GPU |
|---|---:|---:|---:|---:|---:|
| `drama-3-q4tp.cmf` | 102,9 | 4,8× | 56,3 s | 32,0 s | 22,7 GB |
| `drama-3-q8_2f.cmf` | 88,7 | 4,1× | 62,7 s | 47,6 s | 38,0 GB |

Comparación con la implementación de referencia de los autores: 39,7 frames por segundo con el código PyTorch en la misma tarjeta, frente a 102,9 con q4tp. La model card menciona asimismo resultados de velocidad en Vulkan (la tabla se corta en la información disponible y no recoge cifras completas). No se han publicado resultados de benchmarks de calidad (MOS, WER, evaluaciones subjetivas) en la información disponible.

## Requisitos de hardware

- `drama-3-q4tp.cmf` (20,9 GB en disco): 22,7 GB de memoria de GPU en las pruebas del autor, y mantuvo su velocidad completa en una tarjeta limitada a 23 GB; 24 GB de VRAM son suficientes.
- `drama-3-q8_2f.cmf` (36,5 GB en disco): 38 GB de memoria de GPU.
- GPU recomendada en las pruebas: NVIDIA A100 de 80 GB con CUDA. La model card no lista otras GPU concretas, pero el motor admite Vulkan para tarjetas de cualquier fabricante.
- Cabe en GPU de consumo de 24 GB con la variante q4tp, siempre que el motor `cortiq` funcione sobre la tarjeta elegida (vía CUDA o Vulkan).
- Opciones de despliegue: `cortiq` 0.9.77 o superior (CLI `cortiq tts`, servidor `cortiq serve` en `http://localhost:8080`), instalado vía `cargo install cortiq-cli --features cuda` o sin `--features` para Vulkan. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requisitos adicionales: controlador de NVIDIA y librerías CUDA 12 o 13 para el modo CUDA; sin `CMF_GPU=cuda` se ejecuta en Vulkan.
- Latencia y rendimiento: 102,9 frames/s y 32,0 s para 56,3 s de habla en A100 con q4tp. Los textos largos se cortan en piezas de hasta 28 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infosave/Drama-3-cmf (q4tp) | 35B MoE (3B activos) | no disponible (piezas de 28 s) | 102,9 frames/s, 4,8× tiempo real en A100; 22,7 GB VRAM | fish-audio-community-license | Hugging Face, motor `cortiq` (Rust) |
| infosave/Drama-3-cmf (q8_2f) | 35B MoE (3B activos) | no disponible (piezas de 28 s) | 88,7 frames/s, 4,1× tiempo real en A100; 38,0 GB VRAM | fish-audio-community-license | Hugging Face, motor `cortiq` (Rust) |
| fishaudio/drama-3 (base) | 35B MoE (3B activos) | no disponible | 39,7 frames/s en A100 con PyTorch | fish-audio-community-license | Hugging Face, pila Python de los autores |

No constan otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Licencia `fish-audio-community-license`: es una licencia comunitaria con condiciones propias; debe revisarse el archivo LICENSE antes de cualquier uso comercial o de redistribución.
- El modelo está orientado a síntesis de voz; no es un LLM generalista y no soporta tool calling, agentes ni visión.
- Riesgo de alucinación acústica y prosódica: la model card advierte de que algunas tomas pueden cortarse o quedarse en silencio, y recomienda cambiar `--seed` como mitigación.
- La generación no es determinista entre tarjetas: la misma semilla solo garantiza la misma grabación en la misma GPU.
- Los textos largos se segmentan en piezas de hasta 28 s con contexto del primer y último fragmento; no se especifica longitud máxima de contexto del modelo de lenguaje.
- Requiere `cortiq` 0.9.77 o superior (la 0.9.76 no reconoce el modelo) y la instalación implica compilar con Cargo/Rust.
- Las cifras de velocidad publicadas corresponden a una A100 de 80 GB; el rendimiento en Vulkan y en GPU de consumo no está cuantificado en la información disponible.
- El repositorio ocupa 57,4 GB, aunque solo se descarga el archivo CMF elegido; conviene usar `--include` para evitar bajadas innecesarias.
- Calidad de los diez idiomas verificada solo de forma parcial: la model card menciona una prueba con Whisper large-v3 en inglés, ruso, chino, alemán y español (once líneas sin errores), sin datos para ja, ko, fr, pt e it.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Drama-3-cmf
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Repositorio CMF: https://github.com/infosave2007/cmf
- Documentación del servidor: https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Licencia: https://huggingface.co/infosave/Drama-3-cmf/resolve/main/LICENSE
- Muestras de audio: https://huggingface.co/infosave/Drama-3-cmf/resolve/main/samples/en.wav (en, ru.wav, zh.wav, de.wav, es.wav, cues.wav, two.wav, scene.wav, clone.wav y voice.wav en el mismo directorio `samples/`)
- Archivo por defecto: https://huggingface.co/infosave/Drama-3-cmf/resolve/main/drama-3-q4tp.cmf
- Archivo q8_2f: https://huggingface.co/infosave/Drama-3-cmf/resolve/main/drama-3-q8_2f.cmf
