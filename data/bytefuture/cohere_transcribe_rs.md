# bytefuture/cohere_transcribe_rs

## Resumen

`bytefuture/cohere_transcribe_rs` no es un modelo de pesos, sino un espejo en Hugging Face de un proyecto de Rust que implementa la inferencia de los modelos de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0 (`cohere_asr_v2`), publicados por CohereLabs en dos variantes: una de 2B parámetros y otra "nano" de 0,5B. El repositorio fuente vive en GitHub (`second-state/cohere_transcribe_rs`) y el espejo en Hugging Face ocupa 0,0 GB, lo que confirma que no contiene pesos, solo la model card.

El proyecto ofrece un binario CLI autocontenido (`transcribe`) y un servidor con API compatible con OpenAI (`transcribe-server`), sin necesidad de Python ni PyTorch en tiempo de ejecución. Soporta dos backends seleccionables en compilación: MLX sobre GPU Metal en Apple Silicon (macOS 14+) y libtorch sobre CPU en Linux x86_64, Linux aarch64 con SVE y macOS Apple Silicon.

Su relevancia radica en que permite desplegar transcripción de voz multilingüe (14 idiomas, con detección automática de idioma y marcas de tiempo por palabra) en entornos donde no se quiere arrastrar el stack de Python/PyTorch, con paquetes precompilados para macOS y Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el proyecto es un runtime de inferencia; la arquitectura del modelo Cohere Transcribe 2.0 no se detalla en la informacion proporcionada) |
| Parametros totales | 2B (variante `cohere-transcribe-2.0`) y 0,5B (variante `cohere-transcribe-2.0-nano`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se leen como `model.safetensors`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino (14 idiomas), con deteccion automatica opcional |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `config.json`, `processor_config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

La informacion disponible describe el runtime de inferencia, no la arquitectura interna del modelo Cohere Transcribe 2.0. El proyecto Rust carga los pesos en formato safetensors junto con la configuracion del procesador y el tokenizador, y reproduce las transcripciones de la implementacion de referencia en Python. Se ofrecen dos backends de computo: MLX (compilado con `--no-default-features --features mlx`, usa la GPU Metal de Apple Silicon y compila shaders Metal en tiempo de compilacion) y libtorch (backend por defecto, ejecucion en CPU, con libtorch 2.7.0 para x86_64 y 2.7.1 para aarch64 con SVE).

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineamiento como RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo mas alla de las capacidades funcionales descritas (deteccion automatica de idioma y marcas de tiempo por palabra).

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica de idioma opcional.
- Marcas de tiempo por palabra (word timestamps) opcionales.
- Ejecucion como CLI autocontenido (`transcribe`) sobre ficheros de audio WAV (los ejemplos usan `sample2.wav`).
- Servidor con API compatible con OpenAI (`transcribe-server`), con opcion de puerto (`--port 8080`).
- Uso como biblioteca (crate) de Rust.
- Dos backends de computo: MLX sobre GPU Metal (Apple Silicon) y libtorch sobre CPU (Linux x86_64, Linux aarch64 con SVE, macOS Apple Silicon).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, ya que el modelo es exclusivamente de reconocimiento del habla.

## Casos de uso

- Transcripcion por lotes en servidores Linux sin Python: el binario `transcribe` con backend libtorch en CPU permite procesar ficheros de audio en x86_64 o aarch64 con SVE (por ejemplo, AWS Graviton3) sin instalar PyTorch ni Python, leyendo directamente los cuatro ficheros del directorio del modelo.
- Servicio de transcripcion con API compatible con OpenAI: `transcribe-server` expone un endpoint compatible con el esquema de OpenAI, lo que facilita sustituir un servicio de ASR existente en aplicaciones que ya hablan ese protocolo, sin reescribir el cliente.
- Aplicaciones de escritorio en macOS Apple Silicon: el backend MLX usa la GPU Metal y permite transcribir audio localmente en portatiles con macOS 14+, sin depender de servicios en la nube.
- Subtitulado y alineacion temporal: las marcas de tiempo por palabra opcionales permiten generar subtitulos sincronizados o indexar transcripciones por instante, util en herramientas de edicion de video y busqueda sobre audio.
- Contenido multilingüe: la deteccion automatica de idioma y el soporte de 14 idiomas permiten transcribir grabaciones de reuniones o llamadas en las que los hablantes cambian de idioma, sin configurar el idioma de origen manualmente.
- Integracion en pipelines de Rust: el proyecto puede usarse como crate, lo que permite incrustar la transcripcion en servicios o herramientas ya escritas en Rust sin introducir un runtime de Python.
- Despliegue en hardware modesto con la variante nano: el modelo de 0,5B requiere unos 4 GB de RAM en ejecucion, lo que lo hace viable en maquinas sin GPU dedicada; la variante de 2B requiere unos 13 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM en ejecucion: aproximadamente 4 GB para `cohere-transcribe-2.0-nano` (0,5B, descarga de 0,9 GB) y aproximadamente 13 GB para `cohere-transcribe-2.0` (2B, descarga de 4,3 GB).
- GPU: el backend MLX requiere Apple Silicon con GPU Metal y macOS 14+; el backend libtorch se ejecuta en CPU y no se documenta soporte de GPU para el.
- CPU: Linux x86_64 y Linux aarch64 con SVE (Graviton3+, Ampere Altra). En Linux se recomienda fijar `OMP_NUM_THREADS` al numero de nucleos fisicos si la maquina tiene nucleos de eficiencia o hyper-threading.
- Paquetes precompilados: `transcribe-macos-aarch64.zip` (MLX, GPU), `transcribe-linux-x86_64.zip` (libtorch, CPU) y `transcribe-linux-aarch64.zip` (libtorch, CPU con SVE).
- Compilacion desde fuente: requiere Rust estable, CMake y Xcode completo con Metal Toolchain para MLX; libtorch 2.7.0 (x86_64) o 2.7.1 (aarch64) para el backend por defecto.
- Opciones de despliegue: CLI `transcribe`, servidor `transcribe-server` compatible con OpenAI y uso como crate de Rust.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Idiomas | Licencia | Backend |
|---|---|---|---|---|---|
| `cohere_transcribe_rs` (este proyecto) | Runtime de inferencia en Rust para Cohere Transcribe 2.0 | 0,5B y 2B (del modelo subyacente) | 14 | Apache 2.0 | MLX (GPU Apple) y libtorch (CPU) |
| `CohereLabs/cohere-transcribe-2.0` | Modelo ASR de referencia | 2B | 14 (segun el runtime) | no disponible en la informacion proporcionada | Python/PyTorch (implementacion de referencia) |
| `CohereLabs/cohere-transcribe-2.0-nano` | Modelo ASR de referencia | 0,5B | 14 (segun el runtime) | no disponible en la informacion proporcionada | Python/PyTorch (implementacion de referencia) |

No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Este repositorio de Hugging Face es un espejo: el codigo fuente, las incidencias y las pull requests se gestionan en GitHub (`second-state/cohere_transcribe_rs`), no en Hugging Face.
- El repositorio tiene 0,0 GB y no contiene los pesos; es necesario descargar por separado `CohereLabs/cohere-transcribe-2.0` o `CohereLabs/cohere-transcribe-2.0-nano`.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto del modelo subyacente.
- El backend libtorch solo se ejecuta en CPU; no se documenta aceleracion por GPU en Linux.
- En Linux aarch64 sin SVE, o en macOS con libtorch, es necesario compilar desde fuente.
- Los binarios precompilados para macOS requieren macOS 14+ y Apple Silicon; no hay paquete para macOS Intel.
- La licencia del runtime es Apache 2.0; la licencia de los modelos Cohere Transcribe 2.0 subyacentes no se indica en la informacion proporcionada, por lo que debe verificarse antes de un uso comercial.
- El proyecto fue creado el 2026-12-05 y actualizado el 2026-12-07, con 0 descargas y 1 like en Hugging Face: es un proyecto muy reciente y con poca validacion de la comunidad en esa plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bytefuture/cohere_transcribe_rs
- Codigo fuente en GitHub: https://github.com/second-state/cohere_transcribe_rs
- Pagina de releases (binarios precompilados): https://github.com/second-state/cohere_transcribe_rs/releases
- Modelo Cohere Transcribe 2.0 (2B): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo Cohere Transcribe 2.0 nano (0,5B): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Fichero de audio de ejemplo: https://github.com/second-state/cohere_transcribe_rs/raw/main/tests/fixtures/sample2.wav
- libtorch CPU para macOS arm64: https://download.pytorch.org/libtorch/cpu/libtorch-macos-arm64-2.7.0.zip
- libtorch CPU para Linux x86_64: https://download.pytorch.org/libtorch/cpu/libtorch-cxx11-abi-shared-with-deps-2.7.0%2Bcpu.zip
- libtorch para aarch64 con SVE: https://github.com/second-state/libtorch-releases/releases/download/v2.7.1/libtorch-cxx11-abi-aarch64-2.7.1.tar.gz
