# kjarni-ai/Kokoro-82M

## Resumen

Kokoro-82M para Kjarni es una conversión a safetensors del modelo de síntesis de voz Kokoro-82M de hexgrad, publicada por kjarni-ai. Los pesos no se han modificado: se distribuye empaquetado para funcionar en local mediante la librería nativa Kjarni, sin necesidad de runtime de Python, PyTorch, espeak-ng ni ONNX Runtime. El modelo convierte texto en audio a 24 kHz y se especializa en inglés, con soporte posterior de voces en español.

La propuesta técnica es un TTS pequeño (unos 81,8 millones de parámetros, aproximadamente 355 MB en disco) basado en la arquitectura StyleTTS2, con conversión de grafemas a fonemas mediante los diccionarios de misaki (gold y silver) y byt5-g2p como respaldo para palabras fuera de diccionario. Incluye 54 voces de hexgrad, permite mezclar voces y no tiene límite de longitud de texto porque segmenta y une fragmentos por frases.

Su relevancia práctica está en la ejecución offline y multiplataforma: se integra desde línea de comandos, Python, Rust, C#, C++ o Go, expone un endpoint compatible con `/v1/audio/speech` de OpenAI mediante `kjarni serve`, y en CPU (Intel Core i7-13700) sintetiza 66 segundos de audio en 14 segundos, igualando la implementación PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (síntesis de voz neuronal, etiqueta `styletts2`) |
| Parametros totales | 81.763.410 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de secuencia de texto); sin límite de longitud de texto por segmentación por frases |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (model card); español con voces `ef_dora`, `em_alex`, `em_santa` desde Kjarni 0.9.6 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (0,5 GB de repositorio; modelo ~355 MB) |
| Frecuencia de muestreo | 24 kHz |
| Librería / runtime | `kjarni` (requiere Kjarni 0.9.5 o superior) |
| Pipeline | text-to-speech |
| Modelo base | hexgrad/Kokoro-82M (fine-tune / conversión) |
| Idiomas declarados en el Hub | `en` |

## Arquitectura y entrenamiento

El modelo es una conversión directa de hexgrad/Kokoro-82M a safetensors con los pesos sin cambios, según indica la model card. Se etiqueta como `styletts2`, por lo que adopta la arquitectura StyleTTS2 para síntesis de voz: un pipeline de texto a fonemas y de fonemas a audio, con una fuente armónica que incorpora ruido y un decoder que puede ejecutarse en CPU o en GPU (`--gpu`, `device="gpu"`). No hay información sobre la composición del dataset, el número de tokens o si hubo etapas de RLHF o DPO.

Sobre el preprocesado, el texto se convierte en fonemas mediante los diccionarios de misaki, con tratamiento explícito de números, precios, horas, fechas y unidades. Las palabras ausentes en los diccionarios se envían a `byt5-g2p` (kjarni-ai/g2p_multilingual_byT5_small_100, 1,2 GB que se descarga junto al modelo), el punto donde la implementación original recurre a espeak-ng. Para español, Kjarni aplica reglas propias de conversión a fonemas sin diccionario ni espeak-ng. Los textos largos se sintetizan por grupos de frases y se concatenan. La model card afirma además que el resultado coincide con la implementación PyTorch de Kokoro (kokoro 0.9.4, float32 en CPU) en 5 frases con voz americana y británica usando el mismo ruido en la fuente armónica; el texto queda cortado antes de detallar el criterio exacto de comparación.

## Capacidades

- Síntesis de voz (texto a audio) a 24 kHz para inglés y español.
- 54 voces de hexgrad, diferenciadas por prefijo: `a` para inglés americano, `b` para inglés británico; `af_heart` es la mejor valorada y se pueden mezclar voces (`"af_bella,af_sky"`).
- Voces españolas `ef_dora`, `em_alex` y `em_santa` desde Kjarni 0.9.6, con lectura de números y horas.
- Conversión de grafemas a fonemas con diccionarios misaki y fallback a byt5-g2p.
- Normalización de números, precios, horas, fechas y unidades en la entrada.
- Salida en `mp3`, `opus`, `flac`, `wav` y `pcm` sin dependencia de ffmpeg (el formato lo determina la extensión del archivo).
- Marcas de tiempo por palabra (`--words words.json`) e inspección de fonemas generados (`--show-phonemes`).
- Control de pronunciación mediante fichero de léxico (`--lexicon`, `load_lexicon`) o notación inline tipo `[Kjarni](/kjˈɑɹni/)`.
- Procesamiento de texto de longitud arbitraria por segmentación en frases.
- Servidor HTTP compatible con el endpoint `/v1/audio/speech` de OpenAI mediante `kjarni serve`.
- Librerías nativas sin Python en Python, Rust, C#, C++ (C++23) y Go.
- Ejecución en CPU con opción de aceleración del decoder en GPU.

## Casos de uso

- **Integración en aplicaciones de escritorio y móviles multiplataforma**: el modelo se consume desde Python, Rust, C#, C++ o Go mediante la misma librería nativa, sin empaquetar Python ni ONNX Runtime. Es adecuado para leer notificaciones, mensajes o documentos en local.
- **Servidor compatible con OpenAI**: `kjarni serve` atiende `/v1/audio/speech` en `mp3`, `opus`, `flac`, `wav` o `pcm`, lo que permite sustituir llamadas a un TTS en la nube por un servicio local sin cambiar el código cliente.
- **Generación masiva offline**: al no necesitar red después de la primera descarga y(trabajar por frases sin límite de longitud, sirve para convertir artículos, transcripciones o documentación completa a audio en lotes con un script de línea de comandos.
- **Accesibilidad y lectura por voz**: la salida de 24 kHz y la mezcla de voces americanas y británicas permiten construir lectores por voz configurables (`--voice`, `--list-voices`) para personas con discapacidad visual o para consumo de contenido en movimiento.
- **Sincronización de subtítulos y doblaje ligero**: las marcas de tiempo por palabra (`--words words.json`) y el resaltado de palabras interactivo (`--h`/`--interactive` en `kjarni`), junto con la exportación a Opus o WAV, facilitan alinear texto y audio en vídeo.
- **Contenido para productos en España**: con las voces `ef_dora`, `em_alex` y `em_santa` y las reglas de fonemización propias, el modelo lee texto en español con elaboración numérica de horas, importes y fechas, algo útil para avisos, tarifas o mensajes de aplicaciones locales.
- **Corrección de pronunciación en producción**: para nombres propios, marcas o jerga técnica se inyecta un léxico o una notación inline, evitando los errores típicos de lectura de nombres de producto sin reentrenar el modelo.
- **Generación de audio en tiempo de respuesta en CPU**: con 66 segundos de voz en 14 segundos sobre un Intel Core i7-13700, el modelo es suficiente para mensajes cortos sintetizados al vuelo en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente una comparación de velocidad y fidelidad cualitativa frente a la implementación PyTorch de Kokoro:

| Medida | Valor |
|---|---|
| Velocidad en CPU (Intel Core i7-13700) | 66 s de habla en 14 s (~4,7x tiempo real) |
| Referencia comparada | Kokoro 0.9.4 PyTorch, float32 en CPU, misma velocidad |
| Fidelidad | Coincidencia con Kokoro PyTorch en 5 frases (voz americana y británica, mismo ruido) |
| Métricas objetivas (MOS, WER) | No disponible |

## Requisitos de hardware

- **Almacenamiento**: ~355 MB del modelo (repositorio de 0,5 GB); `byt5-g2p` añade 1,2 GB que se descargan con el modelo.
- **VRAM**: no se especifica. El modelo está pensado para ejecutarse en CPU; el modo `--gpu` (`device="gpu"`) ejecuta únicamente el decoder en GPU. No hay cifras de VRAM publicadas.
- **GPU recomendadas**: no disponible; el uso base es en CPU y la GPU es opcional.
- **En tarjeta gráfica de consumo**: no se aportan datos concretos de compatibilidad; cualquier GPU soportada por Kjarni debería servir para el decoder, pero la información no lo confirma.
- **CPU**: funciona completamente en CPU con rendimiento comparable a PyTorch float32 (66 s de audio en 14 s sobre Core i7-13700).
- **Opciones de despliegue**: librería nativa Kjarni (CLI, Python `kjarni`, Rust, C#, C++, Go) y servidor HTTP con API compatible con OpenAI (`kjarni serve`). Instalación: `curl -fsSL https://kjarni.ai/install.sh | sh` en Linux/macOS y `irm https://kjarni.ai/install.ps1 | iex` en Windows. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ~4,7x tiempo real en CPU en el hardware citado; no hay datos de throughput en GPU.
- **Dependencias eliminadas**: no requiere Python en ejecución, PyTorch, espeak-ng ni ONNX Runtime; tampoco ffmpeg para exportar formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| kjarni-ai/Kokoro-82M | 81,8 M | Inglés; español como añadido en Kjarni | Apache 2.0 | Hugging Face y librería Kjarni | ~4,7x tiempo real en CPU (i7-13700) |
| hexgrad/Kokoro-82M | 82 M (según nombre) | Inglés | No disponible en la informacion | Hugging Face | Referencia PyTorch homologada en velocidad |
| kjarni-ai/g2p_multilingual_byT5_small_100 | No disponible (dependencia de 1,2 GB) | Multilingüe (G2P) | No disponible | Hugging Face | No disponible |

La información disponible no incluye comparativas con otros modelos TTS de tamaño similar (por ejemplo, variantes de VITS, Piper o XTTS), por lo que la comparativa se limita al modelo base y a la dependencia de fonemización documentada.

## Limitaciones y advertencias

- Los idiomas oficialmente declarados en el Hub son solo inglés (`en`); el español depende de la capa de reglas de Kjarni y de tres voces concretas, no de un entrenamiento multilingüe documentado.
- Las voces de idiomas distintos del inglés y del español aceptan únicamente fonemas (`--phonemes`, `speak_phonemes`), no texto directo.
- Requiere Kjarni 0.9.5 o superior (0.9.6 para las voces españolas); el modelo no se ofrece en formatos GGUF, ONNX ni como checkpoint PyTorch cargable en otros runtime en este repositorio.
- Primera descarga de 1,2 GB adicionales por byt5-g2p, lo que condiciona despliegues en entornos de almacenamiento reducido.
- Se desconocen sesgos, calidad prosódica fuera de las métricas cualitativas, comportamiento de la voz en contenido sensible y política de uso respecto al modelo base.
- La model card no detalla cuántos fonemas o frases se compararon ni qué métrica se usó en la afirmación de coincidencia con PyTorch; no hay MOS ni WER publicados.
- El modelo no está pensado para clonación de voz ni para transferencia de estilo a partir de audio de entrada; solo ofrece las 54 voces predefinidas y sus mezclas.
- Al ser una conversión con pesos sin cambios, las limitaciones del modelo base Kokoro-82M serán las mismas; no se han documentado en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar si el modelo base tiene términos adicionales o condiciones de uso aceptable, que no aparecen en la información disponible.

## Enlaces

- [Hugging Face: kjarni-ai/Kokoro-82M](https://huggingface.co/kjarni-ai/Kokoro-82M)
- [Modelo base: hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
- [Dependencia G2P: kjarni-ai/g2p_multilingual_byT5_small_100](https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100)
- [Web de Kjarni](https://kjarni.ai)
- [Instalación (Linux/macOS)](https://kjarni.ai/install.sh) / [Instalación (Windows)](https://kjarni.ai/install.ps1)
- [Repositorio Kjarni](https://github.com/kjarni-ai/kjarni)
- [Releases de Kjarni](https://github.com/kjarni-ai/kjarni/releases/latest)
- [Repositorio de ejemplos](https://github.com/kjarni-ai/kjarni-examples)
- [Ejemplo rust-text-to-speech](https://github.com/kjarni-ai/kjarni-examples/tree/main/rust-text-to-speech)
- [Paquete Go](https://github.com/kjarni-ai/kjarni-go)
- [Artículo del blog: Text to speech from the command line](https://kjarni.ai/blog/text-to-speech-command-line/)
- Papers referenciados en las etiquetas: [arXiv:2306.07691](https://arxiv.org/abs/2306.07691) (StyleTTS2) y [arXiv:2203.02395](https://arxiv.org/abs/2203.02395)
- Fichero de voces `VOICES.md` (referenciado en la model card del repositorio)
