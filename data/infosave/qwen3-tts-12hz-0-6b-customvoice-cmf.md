# infosave/qwen3-tts-12hz-0.6b-customvoice-cmf

## Resumen

`infosave/qwen3-tts-12hz-0.6b-customvoice-cmf` es una conversión cuantizada del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, empaquetada en un único archivo CMF para el motor `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de aprendizaje automático. El paquete reúne en un solo contenedor el talker, el predictor de códigos y el decodificador del tokenizador de voz de 12 Hz, de modo que la inferencia se ejecuta con un binario nativo (`cortiq-cli`) sobre CUDA, Vulkan o Metal.

El modelo base sintetiza voz en diez idiomas con nueve voces integradas y genera audio WAV a 24 kHz. Esta versión cuantizada reduce los pesos del talker y del predictor de códigos a 8 bits (q8_2f) o 4 bits (q4tp), manteniendo en f16 las embeddings de texto, las embeddings y cabezas del predictor y el decodificador de voz. La relevancia actual reside en que permite TTS multilingüe en tiempo real o por encima de él (1,7–1,9× en Apple M4 con Metal; 1,1–1,4× en RTX A5000 con CUDA) sin pila Python, algo poco habitual en modelos de voz de este tamaño.

La ficha describe el paquete de `infosave`, no el modelo original de Qwen; el autor declara explícitamente que este repositorio no está hecho ni respaldado por Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz (talker autoregresivo + predictor de códigos + decodificador de tokenizador de voz a 12 Hz) |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_2f (8 bits en talker y predictor de códigos), q4tp (4 bits en talker y predictor de códigos); embeddings de texto, embeddings y cabezas del predictor y decodificador de voz en f16 |
| Idiomas soportados | zh, en, de, it, pt, es, ja, ko, fr, ru (y modo `auto`) |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (contenedor propio de `cortiq`); el repo incluye además un CMF con los archivos originales para el puente Python `run_qwen3_tts_cmf.py` |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un sistema de texto a voz compuesto por un talker (modelo autoregresivo que predice tokens de voz), un predictor de códigos y un decodificador de un tokenizador de voz que opera a 12 Hz. El paquete CMF integra los tres componentes en un único archivo y los ejecuta con `cortiq`, un motor en Rust que prescinde de Python y de frameworks de ML, con backend CUDA para NVIDIA y Metal para Apple (los tags también mencionan Vulkan).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO; esa información no aparece en la model card proporcionada. Como innovación destacable, la conversión mantiene decodificación greedy idéntica frame a frame respecto a la implementación de referencia `qwen_tts`, y el autor verifica la inteligibilidad haciendo transcribir el audio con Whisper. El repositorio ofrece dos niveles de cuantización y conserva un CMF adicional con los archivos originales para el puente Python.

## Capacidades

- Síntesis de voz multilingüe en diez idiomas: chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso, con detección automática mediante `--lang auto`.
- Nueve voces integradas seleccionables: `serena`, `vivian`, `uncle_fu`, `ryan`, `aiden`, `ono_anna`, `sohee`, `eric` y `dylan`.
- Generación de audio WAV a 24 kHz.
- Control de decodificación: temperatura configurable (0,9 por defecto) y modo greedy con `--temperature 0`.
- Control de variabilidad mediante semilla (`--seed`) para obtener tomas distintas de una misma frase.
- Inferencia nativa sin Python mediante `cortiq-cli`, con backend CUDA en NVIDIA y Metal en Apple.
- No se mencionan capacidades de clonación de voz, vision, audio de entrada, tool calling ni razonamiento multi-paso; no disponibles en la información proporcionada.

## Casos de uso

- Narración de contenidos en varios idiomas: el modelo cubre diez idiomas con una sola instalación, por lo que puede generar audiolibros, resúmenes o artículos locutados eligiendo idioma y voz por parámetro.
- Asistentes de voz locales en escritorio: al ejecutarse con un binario Rust sin Python y a velocidad superior a la real en Apple M4 (1,7–1,9×), resulta adecuado para integrar TTS en aplicaciones de escritorio con requisitos de latencia estrictos.
- Atención al cliente automatizada: la disponibilidad de nueve voces y diez idiomas permite asignar voces distintas por canal o región y generar respuestas habladas en tiempo real.
- Generación de avisos y locuciones en ruso: para este idioma el autor recomienda el archivo q8_2f (1,55 GB), que transcribe correctamente en todas las tomas comprobadas, mientras que q4tp corrompe 3 de 8 semillas.
- Prototipado y pruebas de accesibilidad: la salida WAV a 24 kHz y la posibilidad de fijar semilla facilitan generar conjuntos de audio reproducibles para pruebas de interfaces o lectores de pantalla.
- Despliegue en entornos sin pila Python: al no requerir Python ni frameworks de ML, encaja en contenedores mínimos o sistemas embebidos con GPU compatible (CUDA, Metal o Vulkan).
- Evaluación comparativa de cuantizaciones: los dos archivos permiten medir el compromiso entre tamaño (1,29 GB frente a 1,55 GB) y calidad, útil para decidir el formato en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye mediciones de velocidad de inferencia:

| Plataforma | Archivo | Frase en ruso | Frases en inglés |
|---|---|---|---|
| Apple M4 (24 GB), Metal | q4tp | 1,78× tiempo real (4,40 s en 2,5 s) | 1,85× tiempo real (8,56 s en 4,7 s) |
| RTX A5000 (24 GB), CUDA | q4tp | 1,11× tiempo real | 1,42× tiempo real |
| RTX A5000 (24 GB), CUDA | q8_2f | 0,92× tiempo real | 1,34× tiempo real |

El autor indica además que la decodificación greedy coincide frame a frame con la implementación de referencia `qwen_tts` y que Whisper transcribe el audio generado de vuelta al texto de entrada.

## Requisitos de hardware

- VRAM estimada: el archivo q8_2f ocupa 1,55 GB y el q4tp 1,29 GB; con el decodificador y las embeddings en f16, el consumo de memoria se sitúa en torno a esos tamaños más el overhead del motor, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: RTX A5000 (24 GB) con CUDA es la referencia medida; Apple M4 (24 GB) con Metal es la plataforma más rápida reportada.
- GPU de consumo: no se especifica compatibilidad con GPUs de gama consumer; dado el tamaño de los archivos, es plausible que quepan en GPUs de 8 GB o menos, pero no hay datos que lo confirmen.
- Opciones de despliegue: `cortiq-cli` (instalable con `cargo install cortiq-cli`, añadiendo `--features cuda` para NVIDIA), con backends CUDA, Metal y Vulkan; también se incluye un CMF con archivos originales para el puente Python `run_qwen3_tts_cmf.py`.
- Latencia y throughput: 1,7–1,9× tiempo real en Apple M4 con Metal (q4tp) y 1,1–1,4× en RTX A5000 con CUDA; en q8_2f sobre RTX A5000 la frase en ruso cae a 0,92× tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infosave/qwen3-tts-12hz-0.6b-customvoice-cmf | 0,6 B (cuantizado q8_2f / q4tp) | No disponible | 10 | Apache-2.0 | Hugging Face, motor cortiq (Rust) |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6 B | No disponible | 10 | Apache-2.0 | Hugging Face, implementación de referencia `qwen_tts` |
| Otras alternativas de TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo base de Qwen: el paquete de `infosave` reduce el tamaño a 1,29–1,55 GB por archivo y elimina la dependencia de Python, a cambio de cuantizar el talker y el predictor de códigos. No se dispone de datos de benchmarks ni de comparativas con otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- La cuantización q4tp degrada la calidad en ruso con decodificación por muestreo: 3 de 8 semillas producen audio corrupto tanto en Metal como en CPU; para ruso debe usarse q8_2f.
- El paquete es una conversión no oficial: el autor declara que el repositorio no está hecho ni respaldado por Qwen.
- No se publican datos sobre sesgos de género, acento o idioma en las nueve voces integradas.
- No hay información sobre la tasa de alucinación o de errores de pronunciación más allá de la verificación cualitativa con Whisper.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de una conversión de terceros conviene revisar también las condiciones del modelo base.
- El ecosistema de despliegue es reducido: depende exclusivamente del motor `cortiq` y del formato CMF, con soporte limitado fuera de ese entorno.
- No se especifican requisitos mínimos de hardware ni compatibilidad con GPUs de gama consumer.
- La longitud de contexto del modelo no está documentada, lo que dificulta planificar entradas de texto largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/qwen3-tts-12hz-0.6b-customvoice-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Muestra de audio en ruso: https://huggingface.co/infosave/qwen3-tts-12hz-0.6b-customvoice-cmf/resolve/main/samples/q8_2f_cuda_ru.mp3
- Muestra de audio en inglés: https://huggingface.co/infosave/qwen3-tts-12hz-0.6b-customvoice-cmf/resolve/main/samples/q4tp_cuda_en.mp3
- Perfil del autor: https://huggingface.co/infosave
