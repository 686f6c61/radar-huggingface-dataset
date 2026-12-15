# andreykyz/kokoro-ru-gguf

## Resumen

`kokoro-ru-gguf` es una conversión al formato GGUF nativo de `kokoro_tts` de los ajustes finos en ruso del modelo Kokoro-82M, publicada por el usuario andreykyz. El objetivo es ofrecer síntesis de voz (TTS) en ruso ejecutable íntegramente en local mediante `audio.cpp`, sin depender de Python ni del runtime de ONNX. El modelo está pensado para su uso en dispositivos (on-device) y para despliegues en CPU o GPU con un único binario en C++.

La particularidad técnica del proyecto es el tratamiento del acento léxico ruso: palabras como за́мок (castillo) y замо́к (candado) se diferencian únicamente por la posición del acento, de modo que el pipeline resuelve acentos, la letra ё y homógrafos en C++ antes de la fonemización, empleando los modelos GGUF de RUAccent y datos de eSpeak-ng adaptados para respetar el acento agudo combinante.

El repositorio ocupa 4,4 GB e incluye dos ficheros de modelo (`kokoro-ru-v2-base.gguf` con las voces sveta y masha, y `kokoro-ru-v2-dima.gguf` con la voz dima) junto con los directorios externos de recursos `ruaccent/`, `ruaccent-data/` y `espeak-ng-data/`. La licencia es OpenRAIL y el único idioma soportado es el ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (familia StyleTTS2), exportada al formato nativo `kokoro_tts` de GGUF; el modelo base Kokoro-82M tiene 82 millones de parametros |
| Parametros totales | 82 M (modelo base Kokoro-82M; no se detalla el recuento exacto tras el ajuste fino) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un modelo TTS; el texto largo se trocea automaticamente, con opcion `text_chunk_size=160`) |
| Tipos de cuantizacion | No disponible (se distribuye en GGUF; no se especifican niveles de cuantizacion) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | OpenRAIL |
| Formato de pesos | GGUF (formato nativo `kokoro_tts` de audio.cpp); recursos auxiliares en GGUF y binarios |

## Arquitectura y entrenamiento

El modelo deriva de Kokoro-82M, una arquitectura de síntesis de voz de la familia StyleTTS2 con 82 millones de parametros, ajustada al ruso y convertida al formato GGUF nativo `kokoro_tts` para su ejecución en `audio.cpp`. Los ficheros GGUF embeben los pesos, la configuración, el vocabulario y los paquetes de voces, mientras que los recursos rusos (modelos GGUF de RUAccent para acento, homógrafos, uso de acento y homógrafos de ё, diccionarios y vocabularios del tokenizador, y datos de eSpeak-ng) permanecen externos para poder compartirse entre ambos modelos sin duplicarse.

El entrenamiento se realizó sobre datos de eSpeak-ng con soporte de acento agudo (acute-aware), según indica la model card. No se especifican el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación destacable está en el pipeline de preprocesado: `audio.cpp` resuelve el acento léxico, la ё y los homógrafos nativamente en C++ antes de la fonemización, y el directorio `espeak-ng-data/` incluido no es el eSpeak estándar, sino que su `ru_dict` está construido para respetar la marca de acento agudo combinante; sustituirlo por los datos del sistema empeora notablemente el acento.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso a partir de texto en ruso, no de transcripciones IPA.
- Tres voces disponibles: `sveta` (femenina), `masha` (femenina) y `dima` (masculina); sveta y masha comparten checkpoint y difieren solo en el paquete de voz.
- Resolución nativa de acento léxico, letra ё y homógrafos en C++ antes de la fonemización.
- Síntesis en modo streaming (`--mode streaming`).
- Troceado automático de texto largo en fragmentos, con opción de reducir el tamaño del trozo (`text_chunk_size=160`).
- Procesamiento por lotes desde fichero UTF-8 (`--batch-text-file` con `--batch-merge-audio concat`), útil para texto no latino en Windows.
- Servidor compatible con la API de OpenAI (`audiocpp_server`), con endpoint `/v1/audio/speech` y selección de voz por `family`/`kokoro_tts`.
- Ejecución en CPU (x86_64 Linux) o GPU (build con CUDA de audio.cpp).
- No se mencionan capacidades de visión, audio de entrada, tool calling ni razonamiento multi-paso.

## Casos de uso

- Audiolibros y lectura de textos largos en ruso: el modelo trocea automáticamente el texto en fragmentos y permite concatenar la salida, por lo que puede narrar documentos extensos con una de las tres voces disponibles sin infraestructura Python.
- Asistentes de voz en dispositivos (on-device): al ejecutarse con `audio.cpp` en CPU x86_64 y sin runtime de ONNX, encaja en dispositivos locales o embebidos donde no se quiere desplegar un stack Python.
- Atención al cliente automatizada en ruso: el servidor compatible con OpenAI permite integrar la síntesis en un pipeline de voz existente mediante `/v1/audio/speech`, eligiendo voz femenina (sveta o masha) o masculina (dima) según el caso.
- Síntesis en streaming para aplicaciones interactivas: el modo `--mode streaming` permite emitir audio conforme se procesa el texto, adecuado para respuestas de baja latencia en interfaces conversacionales.
- Generación de locuciones para contenidos multimedia: producción de narraciones para vídeos, cursos o anuncios en ruso con control de voz y sin coste de API externa.
- Integración en pipelines de CI/CD o procesado por lotes: el modo `--batch-text-file` con concatenación de audio permite generar múltiples locuciones desde un fichero de texto en una sola ejecución.
- Prototipado e investigación en TTS ruso: al ser un formato GGUF abierto con recursos externos compartidos, facilita experimentar con las voces y el pipeline de acento sin recompilar modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 82 millones de parametros, por lo que el peso de los ficheros GGUF es reducido comparado con el tamaño total del repositorio (4,4 GB), que incluye recursos auxiliares.
- GPU recomendadas: no se especifican modelos concretos; el proyecto soporta build de GPU de `audio.cpp` con `-DENGINE_ENABLE_CUDA=ON` (y arquitectura CUDA si es necesario).
- CPU: Linux x86_64, con ejemplo de ejecución con `--backend cpu --threads 8`.
- Cabe en GPU de consumo: no disponible (no se indica VRAM mínima ni GPU concretas).
- Opciones de despliegue: `audio.cpp` (CLI `audiocpp_cli` y servidor `audiocpp_server` compatible con OpenAI), rama `feat/kokoro-ru` del fork de andreykyz; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Requisitos adicionales: biblioteca compartida `libespeak-ng.so.1` (o build estático de eSpeak con `espeak-ng-data.bin`/`.gguf` junto al binario) y los directorios `ruaccent/`, `ruaccent-data/` y `espeak-ng-data/` junto al GGUF o con variables de sobrescritura (`AUDIOCPP_KOKORO_RU_RESOURCES`, `AUDIOCPP_KOKORO_RU_ACCENT_MODELS`, entre otras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| `andreykyz/kokoro-ru-gguf` | 82 M (base Kokoro-82M) | No disponible (TTS con troceado) | Ruso | OpenRAIL | GGUF nativo `kokoro_tts`, audio.cpp |
| Kokoro-82M original | 82 M | No disponible | Multilingue (segun version) | Apache 2.0 (segun el proyecto original) | ONNX, PyTorch |
| StyleTTS2 | No disponible | No disponible | Ingles principalmente | MIT (segun el proyecto original) | PyTorch |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parametros, idioma, licencia y formato de despliegue.

## Limitaciones y advertencias

- Solo soporta ruso: las voces `sveta`, `masha` y `dima` rechazan explícitamente otros idiomas.
- Es un modelo TTS, no un modelo de lenguaje: no ofrece razonamiento, generación de código ni tool calling.
- La calidad del acento depende críticamente de los datos de eSpeak-ng incluidos; sustituir `espeak-ng-data/` por los datos estándar del sistema empeora notablemente el acento.
- Requiere alimentar el modelo con texto en ruso, no con transcripciones IPA.
- Depende de un fork específico de `audio.cpp` (rama `feat/kokoro-ru`) y de la biblioteca `libespeak-ng.so.1` o de un build estático de eSpeak; no funciona con el `audio.cpp` upstream sin ese soporte.
- La licencia OpenRAIL impone restricciones de uso (uso responsable) que deben revisarse antes de un despliegue comercial.
- No se han publicado benchmarks ni métricas objetivas de calidad (MOS, WER) en la información disponible.
- En Windows, el texto no latino debe pasarse mediante fichero UTF-8 con `--batch-text-file` en lugar de `--text`.
- El repositorio tiene 255 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andreykyz/kokoro-ru-gguf
- Fork de audio.cpp con soporte ruso de Kokoro (rama `feat/kokoro-ru`): https://github.com/andreykyz/audio.cpp
- Muestras de audio: https://huggingface.co/andreykyz/kokoro-ru-gguf/resolve/main/samples/ru_g2p_sveta.wav , https://huggingface.co/andreykyz/kokoro-ru-gguf/resolve/main/samples/ru_g2p_masha.wav , https://huggingface.co/andreykyz/kokoro-ru-gguf/resolve/main/samples/ru_g2p_dima.wav
