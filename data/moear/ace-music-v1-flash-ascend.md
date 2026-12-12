# Moear/ACE-Music-V1-Flash-Ascend

## Resumen

ACE Music V1 Flash · Ascend es una adaptación comunitaria del modelo de generación de música a partir de texto ACE-Music-V1-Flash, publicada por el usuario Moear. No se trata de un reentrenamiento ni de una conversión de pesos: el repositorio contiene exactamente los mismos pesos BF16 del modelo original (10.554.643.261 bytes en 20 archivos), verificables por SHA-256, y la aportación consiste en un conjunto de optimizaciones de runtime para ejecutar la inferencia sobre aceleradores Ascend 910C y GPUs NVIDIA, junto con una API HTTP y un WebUI para servirlo.

El sistema completo es una pipeline de tres etapas: un modelo de lenguaje (3,9 GB) que planifica la canción y genera tokens musicales y de partitura, un DiT de difusión (5,9 GB) que convierte esos tokens en latentes de audio, y un decodificador (724 MB) que produce audio estéreo a 48 kHz. Incluye además una capa recurrente de 8,4 MB en el LM. La licencia es la ACE Music v1 Flash Community License del modelo original, con restricciones específicas para uso comercial y servicios alojados.

Su relevancia es doble: por un lado demuestra que un modelo de generación musical de ~10,5 GB puede ejecutarse en hardware Ascend con aceleraciones de hasta 2,40× sobre la ruta estándar de PyTorch; por otro, documenta de forma reproducible (hashes, benchmarks por dispositivo, muestras de audio) el comportamiento de la pipeline en dos plataformas distintas. El repo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: LM autoregresivo con capa recurrente (loop) + DiT de difusión + decodificador de audio |
| Parametros totales | No disponible (repo de 10,6 GB en BF16; desglose por componentes en la tabla de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El autor menciona "variantes de cuantización opcionales" que no forman parte de este combo de inferencia; no se detallan formatos |
| Idiomas soportados | No disponible (el ejemplo de la model card usa letras en chino) |
| Licencia | ace-music-v1-flash-community-license (con anexo A; restricciones comerciales y de hosting) |
| Formato de pesos | safetensors (BF16) |

Desglose de pesos declarado por el autor:

| Componente | Bytes | Funcion |
|---|---:|---|
| lm/model.safetensors | 3.896.914.424 | Planificacion de cancion, partitura y tokens musicales |
| lm/loop/weights.safetensors | 8.397.032 | Capa recurrente del LM |
| dit/weights.safetensors | 5.875.962.576 | Generacion de latentes a partir de tokens musicales |
| decoder/weights.safetensors | 724.341.928 | Decodificacion a estereo 48 kHz |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de lenguaje con una capa recurrente que genera la planificación de la canción, la partitura (se exporta en formato ABC) y los tokens musicales; un Diffusion Transformer (DiT) que transforma esos tokens en latentes de audio; y un decodificador final que rinde audio estéreo a 48 kHz. El autor indica que el LM emplea capas de atención lineal de un solo token, sobre las que aplica replay de grafo para acelerar la inferencia, y que la ruta `fast` en Ascend fusiona los dos términos del lado derecho del DiT y usa una resolución triangular por bloques en FP32.

No hubo reentrenamiento, cuantización ni conversión de pesos: los ficheros son byte a byte idénticos al commit fijado del modelo original (5d871e92…). Por tanto, no se aportan datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información disponible. La innovación es exclusivamente de runtime: replay de grafo sobre las capas de atención lineal (con restauración del estado de la canción en cada paso), fusión de operaciones en el DiT y eliminación de las llamadas a MatrixTriangularSolve en la AI CPU del Ascend (de 36 a 0 en una captura de un paso con 200 frames).

## Capacidades

- Generación de música a partir de texto: acepta letras y parámetros de creación (por ejemplo, un JSON con letra en chino y ajustes de estilo) y produce una canción completa.
- Salida de audio estéreo a 48 kHz.
- Exportación de partitura en formato ABC junto al audio.
- Planificación musical multi-etapa: el LM planifica la estructura, genera la partitura y los tokens musicales antes de la difusión.
- Servicio vía API HTTP (`POST /v1/generate`, consulta de eventos por ID de tarea, descarga de audio y partitura) y WebUI oficial.
- Ejecución en dos backends: Ascend 910C (CANN, imagen `ghcr.io/moeary/ace-music-api:ascend`) y NVIDIA CUDA (imagen `:cuda`).
- Modos de ejecución configurables: `standard`, `graph` (por defecto) y `fast` (solo Ascend).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Generación de maquetas musicales para compositores: el modelo produce una canción completa con partitura ABC exportable a partir de letras y parámetros de estilo, lo que permite iterar sobre arreglos antes de grabar.
- Producción de música de fondo para vídeo y podcasts: la API `POST /v1/generate` permite lanzar trabajos por lotes y descargar FLAC estéreo a 48 kHz, integrable en un pipeline de postproducción.
- Servicio interno de generación musical: el WebUI y la API con token de acceso (`data/api.token`) permiten desplegar un servicio multiusuario en una sola GPU o un solo Ascend 910C.
- Investigación en modelos generativos de audio: el repositorio fija commit y hashes SHA-256, lo que facilita reproducir experimentos y comparar rutas de inferencia (standard frente a graph frente a fast) con métricas de tiempo medidas.
- Evaluación de hardware Ascend frente a NVIDIA: los benchmarks incluidos (8 s de jazz, 12 s de electrónica) sirven para dimensionar infraestructura y comparar latencias entre 910C y RTX 6000D con la misma pipeline.
- Prototipado de aplicaciones creativas con letras en chino: el ejemplo publicado (36 s de la canción "河堤") demuestra el flujo completo con letras no inglesas, útil para productos dirigidos a ese mercado.
- Benchmarking de optimizaciones de runtime: el par de rutas graph/fast y las muestras de audio publicadas permiten validar regresiones numéricas (SNR de forma de onda de ~29,35 dB en jazz y ~23,1 dB en electrónica entre fast y standard).

## Benchmarks y rendimiento

Tiempos de generación medidos por el autor (mediana tras calentamiento; incluye planificación, tokens musicales, difusión y decodificación; excluye descarga de ficheros):

| Hardware | Modo | Jazz 8 s | Electronica 12 s | Aceleracion (jazz) |
|---|---|---:|---:|---:|
| Ascend 910C | standard | 26,60 s | 38,03 s | 1,00× |
| Ascend 910C | graph (por defecto) | 16,54 s | 23,61 s | 1,61× |
| Ascend 910C | fast (opcional) | 11,06 s | 15,22 s | 2,40× |
| RTX 6000D | standard | 16,36 s | 22,25 s | 1,00× |
| RTX 6000D | graph (por defecto) | 6,14 s | 9,21 s | 2,67× |

Ejemplo de canción completa de 36 s (letra y parámetros idénticos, muestreo aleatorio distinto por máquina):

| Dispositivo y modo | Primer PCM | Finalizacion |
|---|---:|---:|
| Ascend 910C · fast | 37,86 s | 43,67 s |
| NVIDIA RTX 6000D · graph | 19,56 s | 22,15 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, FAD, CLAP u otras métricas de calidad musical) en la información disponible. Las cifras anteriores son medidas de latencia, no de calidad subjetiva; el propio autor advierte que la SNR de forma de onda no mide calidad perceptual.

## Requisitos de hardware

- VRAM/ memoria de acelerador: el combo completo en BF16 ocupa ~10,55 GB de pesos; se necesita margen adicional para activaciones y latentes. No se publica un mínimo oficial de memoria.
- GPU recomendadas: NVIDIA RTX 6000D (medida por el autor, 6,14 s para 8 s de jazz en modo graph); no se documentan pruebas en A100, H100 ni RTX 4090.
- Acelerador alternativo: Ascend 910C con CANN, driver local y una tarjeta libre; despliegue ARM64 mediante contenedor `ghcr.io/moeary/ace-music-api:ascend`.
- GPU de consumo: no hay datos publicados sobre RTX 4090 u otras consumer; dado el tamaño de pesos en BF16 (~10,55 GB), encajaría en GPUs de 16 GB o más, pero es una estimación no confirmada por el autor.
- Despliegue: imagen Docker (`:ascend` o `:cuda`), instalación nativa con Pixi en Linux x86-64, y cliente de escritorio mediante SSH al puerto 23765. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el modo `graph` es el recomendado por defecto y el `fast` solo está disponible en Ascend.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash (original) | ~10,55 GB BF16 | No disponible | Referencia de calidad; sin aceleraciones de runtime documentadas | ace-music-v1-flash-community-license | Hugging Face (ACE-Music/ACE-Music-V1-Flash) |
| ACE Music V1 Flash · Ascend (este repo) | ~10,55 GB BF16 (mismos pesos) | No disponible | 2,40× en Ascend 910C fast; 2,67× en RTX 6000D graph | misma licencia | Hugging Face (Moear/ACE-Music-V1-Flash-Ascend) |
| Otros modelos text-to-music open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con otros sistemas de generación musical (por ejemplo, familias tipo MusicGen, Stable Audio o similares), por lo que no se pueden aportar cifras de terceros.

## Limitaciones y advertencias

- Licencia restrictiva: la ACE Music v1 Flash Community License incluye anexo A con umbrales comerciales, obligaciones de atribución y limitaciones para servicios alojados; es imprescindible leerla antes de descargar o usar. El autor exige aceptarla explícitamente.
- No es un modelo nuevo: los pesos son idénticos al original; las mejoras son solo de runtime. Cualquier limitación del modelo base (sesgos, calidad, idiomas) se hereda sin cambios.
- Idiomas: no se declaran idiomas soportados; el único ejemplo publicado usa letras en chino. El comportamiento con letras en castellano no está documentado.
- Calidad subjetiva no evaluada: las métricas publicadas son de latencia y de fidelidad numérica (SNR de forma de onda), no de calidad musical perceptual.
- El modo `fast` altera el orden de redondeo (SNR ~29,35 dB en jazz y ~23,1 dB en electrónica frente a la ruta estándar); puede producir diferencias audibles en casos límite.
- Muestras pequeñas: los benchmarks se basan en pocas generaciones (8 s de jazz, 12 s de electrónica) y el propio autor advierte que el tamaño de muestra es limitado.
- Riesgo de alucinación y contenido no deseado: no se documentan filtros de seguridad ni evaluaciones de sesgo para el contenido generado.
- Requisitos de despliegue no triviales: Ascend requiere CANN, driver y una tarjeta dedicada; la instalación nativa asume Linux x86-64 con Git, curl y herramientas de compilación.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, mantenido por un autor independiente (Moeary), no por el equipo original de ACE Music.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend
- Modelo original: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Commit fijado del modelo original: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/tree/5d871e92f030e22ff9f2f8b1c61c78ffc7de6549
- Sitio del proyecto: https://acemusic.ai
- Repositorio de servicio y WebUI: https://github.com/Moeary/ACE-Music-API
- Documentación de despliegue: https://github.com/Moeary/ACE-Music-API/blob/main/docs/deploy.md
- Documentación de la API HTTP: https://github.com/Moeary/ACE-Music-API/blob/main/docs/api.md
- Informe de operadores (benchmarks): https://github.com/Moeary/ACE-Music-API/blob/main/benchmarks/anomaly_report_ace_dit.md
- Licencia: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/LICENSE
- Atribución: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/NOTICE
- Manifiesto de reproducción: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/assets.json
- Hashes SHA-256: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/WEIGHTS.sha256
- README en inglés: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/README.en.md
- Ejemplo de parámetros de creación: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/examples/river36.json
- Muestra Ascend (FLAC): https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/resolve/main/examples/river-ascend.flac
- Muestra CUDA (FLAC): https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/resolve/main/examples/river-cuda.flac
- Partitura Ascend (ABC): https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/resolve/main/examples/river-ascend.abc
- Partitura CUDA (ABC): https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/resolve/main/examples/river-cuda.abc
