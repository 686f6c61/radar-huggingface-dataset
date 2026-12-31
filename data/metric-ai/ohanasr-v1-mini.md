# Metric-AI/OhanASR-v1-mini

## Resumen

OhanASR-v1-mini es un modelo de reconocimiento automático del habla (ASR) para armenio desarrollado por Metric-AI (Metric-AI-Lab) y publicado el 31 de diciembre de 2026. Se trata de un ajuste fino del modelo base TinyASR de TelegramMessenger, pensado para ejecutarse en CPUs convencionales: un único fichero de 43 MB con pesos cuantizados a 4 bits, 70,7 millones de parámetros y un consumo aproximado de 100 MB de memoria. Incluye además puntuación y mayúsculas en la transcripción, algo poco habitual en modelos ASR de este tamaño.

El modelo cubre el armenio (`hy`) e incluye capacidades de code-switching. Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0 y buen rendimiento en hardware modesto: según la model card, alcanza 17 veces el tiempo real en un núcleo y 25 veces en cuatro núcleos sobre un Intel Xeon Platinum 8570, lo que lo hace adecuado para despliegue en dispositivo (on-device) y aplicaciones de bajo consumo.

En la model card se indica explícitamente que para mayor precisión existe una variante superior, OhanASR-v1, y que v1-mini debe entenderse como la versión optimizada en tamaño y velocidad frente a OhanASR-v0.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyASR (arquitectura ASR del modelo base TelegramMessenger/TinyASR); detalles concretos no disponibles |
| Parámetros totales | 70,7 M |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (trabaja con ventanas de audio; streaming con fragmentos de 640 ms) |
| Tipos de cuantización | pesos en int4 (fichero `model-int4.tzf` de 43 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | armenio (`hy`), con soporte declarado de code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf` (formato propio de la librería TinyASR) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base TinyASR (número de capas, mecanismo de atención, etc.), solo que OhanASR-v1-mini es un ajuste fino de TelegramMessenger/TinyASR, que a su vez se distribuye bajo licencia Apache 2.0. El modelo resultante tiene 70,7 millones de parámetros y se distribuye cuantizado a 4 bits en un único fichero `.tzf` de 43 MB.

Respecto a los datos de entrenamiento, la model card únicamente menciona que se ha empleado el conjunto YODAS 3.1 (CC BY 3.0); no se especifica el número total de horas, la composición completa del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la propia optimización del modelo base y la cuantización a 4 bits para ejecución en CPU. Las métricas presentadas se midieron en PyTorch, tanto en modo offline como en streaming con fragmentos de 640 ms.

## Capacidades

- Transcripción de voz a texto en armenio (`hy`), con salida que incluye puntuación y mayúsculas.
- Reconocimiento en modo offline (sobre el fichero completo de audio) y en modo streaming con fragmentos de 640 ms.
- Soporte declarado de code-switching (cambio entre idiomas dentro de una misma frase).
- Ejecución en dispositivo (CPU), sin necesidad de GPU, gracias a la cuantización int4 y a los 70,7 M de parámetros.
- Integración programática mediante la librería TinyASR (API C compilada con Rust y envoltorio Python `Transcriber`).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio (más allá de ASR) ni modo thinking.

## Casos de uso

- Transcripción de audio en aplicaciones de escritorio o móviles sin conexión: el modelo cabe en 100 MB de memoria y se ejecuta en CPU, por lo que puede empaquetarse dentro de una aplicación para transcribir notas de voz o reuniones sin enviar audio a la nube.
- Atención al cliente en armenio: transcripción en tiempo real de llamadas o chats de voz usando el modo streaming con fragmentos de 640 ms, con la ventaja de no requerir infraestructura GPU.
- Generación de subtítulos para vídeo: el modo offline con salida puntuada y con mayúsculas facilita la creación de subtítulos legibles; la model card reporta un WER del 16,69 % combinado (7,67 % normalizado) en ArmBench-ASR.
- Procesado de corpus para investigación lingüística: transcripción masiva de grabaciones en armenio con 17–25 veces el tiempo real por instancia, adecuado para convertir archivos de audio en texto en pipelines de investigación.
- Integración en dispositivos embebidos o de borde: su reducido consumo de memoria y sus 43 MB de pesos permiten desplegarlo en servidores modestos, Raspberry Pi o portátiles, siempre que se compile la librería TinyASR.
- Normalización de audio parareseñado de contenido multimedia: transcripción de películas, poesía o emisiones informativas en armenio (la model card reporta métricas específicas para estos dominios) para indexación y búsqueda textual.
- Prototipado rápido en Python: el envoltorio `Transcriber` permite transcribir ficheros WAV con pocas líneas de código, útil para validar ideas antes de invertir en modelos más grandes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ArmBench-ASR (10.113 clips, 20,7 horas). WER en porcentaje; menor es mejor. "Normalizado" ignora mayúsculas y puntuación. El streaming se midió con fragmentos de 640 ms en PyTorch.

| Dataset | WER offline | WER offline normalizado | WER streaming | WER streaming normalizado |
|---|---:|---:|---:|---:|
| **Combinado** | **16,69** | **7,67** | **19,51** | **9,46** |
| Common Voice 26 | 10,31 | 6,97 | 13,05 | 9,00 |
| FLEURS | 10,84 | 4,00 | 13,55 | 5,41 |
| Poems | 27,23 | 8,64 | 30,61 | 11,01 |
| Movies | 43,54 | 21,35 | 46,25 | 22,99 |
| Infocom May 26 | 13,01 | 3,16 | 15,66 | 4,01 |

Velocidad reportada sobre un Intel Xeon Platinum 8570, procesando un clip cada vez: 17 veces el tiempo real en 1 núcleo y 25 veces en 4 núcleos.

No se han publicado resultados de benchmarks comparativos frente a otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en su configuración prevista; el modelo está diseñado para CPU. Consumo de memoria aproximado de 100 MB en ejecución, con un fichero de pesos de 43 MB.
- GPU: no se especifica una GPU recomendada; la model card compara v1-mini (CPU de 4 núcleos) frente a v0.1 en la GPU de un NVIDIA DGX Spark, pero no documenta requisitos de VRAM para v1-mini.
- Cabe en cualquier equipo de consumo, incluidos portátiles y ordenadores de un solo núcleo, al ejecutarse en CPU.
- Opciones de despliegue: librería TinyASR (compilada con Rust como `libtinyasr.so`, `libtinyasr.dylib` o `tinyasr.dll`) con envoltorio Python `Transcriber`, y dependencias `huggingface_hub`, `numpy`, `soundfile` y `soxr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17 veces el tiempo real en 1 núcleo y 25 veces en 4 núcleos sobre un Intel Xeon Platinum 8570; no se documentan latencias absolutas ni throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Ejecución | Notas |
|---|---|---|---|---|
| OhanASR-v1-mini | 70,7 M | Apache 2.0 | CPU (on-device), int4 | 43 MB de pesos; métricas propias en ArmBench-ASR |
| OhanASR-v1 | no disponible | no disponible | no disponible | Variante de mayor precisión recomendada por el autor |
| OhanASR-v0.1 | no disponible | no disponible | GPU (NVIDIA DGX Spark según la comparación) | Versión anterior; la model card indica que v1-mini es más pequeña y rápida |
| TinyASR (TelegramMessenger) | no disponible | Apache 2.0 | no disponible | Modelo base del ajuste fino |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que la comparación se limita a lo indicado en la model card.

## Limitaciones y advertencias

- El rendimiento depende claramente del dominio: el WER normalizado combinado es del 7,67 %, pero asciende al 21,35 % en películas y al 8,64 % en poesía, por lo que en dominios específicos puede fallar más de lo que sugiere la media.
- El streaming degrada la precisión: el WER combinado pasa de 16,69 % a 19,51 % (normalizado de 7,67 % a 9,46 %).
- Solo cubre armenio (`hy`); no hay datos sobre otros idiomas, más allá del soporte declarado de code-switching, cuya calidad no está cuantificada.
- No se detallan sesgos conocidos ni la composición completa del entrenamiento (solo se cita YODAS 3.1), lo que dificulta evaluar riesgos de alucinación o errores sistemáticos en nombres propios y entidades concretas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y la atribución a TinyASR y a YODAS 3.1 (CC BY 3.0) tal como indica la model card.
- Dependencia de la librería TinyASR (compilación con Rust), que añade un paso de configuración frente a modelos distribuidos en GGUF o safetensors estándar; el formato `.tzf` no es interoperable con runtimes convencionales.
- Al momento de la ficha el repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria ni informes de terceros.
- El tamaño del repositorio en Hugging Face aparece como 0.0 GB, lo que resulta inconsistente con el fichero de 43 MB citado en la model card; convendría verificarlo al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metric-AI/OhanASR-v1-mini
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Versión superior: https://huggingface.co/Metric-AI/OhanASR-v1
- Versión anterior: https://huggingface.co/Metric-AI/OhanASR-v0.1
- Benchmark ArmBench-ASR: https://huggingface.co/spaces/Metric-AI/ArmBench-ASR
- Librería TinyASR: https://github.com/dkaraush/tinyasr
- Herramienta Rust (compilación): https://rustup.rs
- Dataset YODAS 3.1: https://huggingface.co/datasets/espnet/yodas3.1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
