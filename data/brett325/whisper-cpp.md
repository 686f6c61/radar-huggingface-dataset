# brett325/whisper.cpp

## Resumen

`brett325/whisper.cpp` es una réplica (mirror) del repositorio que distribuye los modelos Whisper originales de OpenAI convertidos al formato ggml para su uso con el motor de inferencia [whisper.cpp](https://github.com/ggerganov/whisper.cpp). El modelo no ha sido entrenado ni modificado por `brett325`: se trata de los pesos oficiales de Whisper (de micro a large-v3-turbo) reempaquetados con el script de conversión de whisper.cpp, más sus variantes cuantizadas q5_0, q5_1 y q8_0. El repositorio ocupa 31,0 GB e incluye todas las variantes en un único espacio.

Whisper es un modelo de reconocimiento automático del habla (*automatic speech recognition*, ASR) de tipo transformer encoder-decoder entrenado por OpenAI para transcripción y traducción de audio a texto. La relevancia del formato ggml es que permite ejecutar el modelo en CPU (e incluso en Raspberry Pi y dispositivos sin GPU) o con aceleración opcional mediante CUDA, Metal, Vulkan, OpenBLAS y otros backends que implementa whisper.cpp, con tamaños que van desde 31 MiB (tiny-q5_1) hasta 2,9 GiB (large-v3 en fp16).

La ficha técnica no declara idiomas de forma explícita (los tags de Hugging Face indican "no disponibles"), pero el origen del modelo es Whisper de OpenAI y las variantes `large`, `medium`, `small` y `base` multilingües son las que soportan transcripción multilingüe y traducción al inglés; las sufijadas `.en` son específicas de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq ASR, variante Whisper de OpenAI) |
| Parámetros totales | No disponible en la ficha; según tamaño de la familia Whisper: tiny ~39 M, base ~74 M, small ~244 M, medium ~769 M, large ~1,55 B (referencia de la familia original, no verificada en esta ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s por segmento según el diseño de Whisper; no consta en la model card de este repo) |
| Tipos de cuantización | fp16 (sin sufijo), q5_0, q5_1, q8_0 (formato ggml) |
| Idiomas soportados | No disponible (según la familia Whisper original: multilingüe en las variantes sin sufijo `.en`; inglés en las sufijadas `.en`) |
| Licencia | MIT |
| Formato de pesos | ggml / gguf-compatible (binarios generados para whisper.cpp) |

Tamaños de fichero por variante (según la model card):

| Modelo | Disco | SHA |
|---|---|---|
| tiny | 75 MiB | `bd577a113a864445d4c299885e0cb97d4ba92b5f` |
| tiny-q5_1 | 31 MiB | `2827a03e495b1ed3048ef28a6a4620537db4ee51` |
| tiny-q8_0 | 42 MiB | `19e8118f6652a650569f5a949d962154e01571d9` |
| base | 142 MiB | `465707469ff3a37a2b9b8d8f89f2f99de7299dac` |
| base-q5_1 | 57 MiB | `a3733eda680ef76256db5fc5dd9de8629e62c5e7` |
| base-q8_0 | 78 MiB | `7bb89bb49ed6955013b166f1b6a6c04584a20fbe` |
| small | 466 MiB | `55356645c2b361a969dfd0ef2c5a50d530afd8d5` |
| small-q5_1 | 181 MiB | `6fe57ddcfdd1c6b07cdcc73aaf620810ce5fc771` |
| small-q8_0 | 252 MiB | `bcad8a2083f4e53d648d586b7dbc0cd673d8afad` |
| medium | 1,5 GiB | `fd9727b6e1217c2f614f9b698455c4ffd82463b4` |
| medium-q5_0 | 514 MiB | `7718d4c1ec62ca96998f058114db98236937490e` |
| medium-q8_0 | 785 MiB | `e66645948aff4bebbec71b3485c576f3d63af5d6` |
| large-v1 | 2,9 GiB | `b1caaf735c4cc1429223d5a74f0f4d0b9b59a299` |
| large-v2 | 2,9 GiB | `0f4c8e34f21cf1a914c59d8b3ce882345ad349d6` |
| large-v2-q5_0 | 1,1 GiB | `00e39f2196344e901b3a2bd5814807a769bd1630` |
| large-v2-q8_0 | 1,5 GiB | `da97d6ca8f8ffbeeb5fd147f79010eeea194ba38` |
| large-v3 | 2,9 GiB | `ad82bf6a9043ceed055076d0fd39f5f186ff8062` |
| large-v3-q5_0 | 1,1 GiB | `e6e2ed78495d403bef4b7cff42ef4aaadcfea8de` |
| large-v3-turbo | 1,5 GiB | `4af2b29d7ec73d781377bfd1758ca957a807e941` |
| large-v3-turbo-q5_0 | 547 MiB | `e050f7970618a659205450ad97eb95a18d69c9ee` |
| large-v3-turbo-q8_0 | 834 MiB | `01bf15bedffe9f39d65c1b6ff9b687ea91f59e0e` |

## Arquitectura y entrenamiento

Whisper es un modelo transformer encoder-decoder de reconocimiento automático del habla desarrollado por OpenAI. El encoder procesa espectrogramas de audio (ventanas de 30 s en el diseño original) y el decoder genera tokens de texto de forma autorregresiva, pudiendo emitir marcas de tiempo y tokens especiales de tarea (transcripción o traducción al inglés). La conversión a ggml que ofrece este repositorio preserva la arquitectura y los pesos del original; no hay entrenamiento adicional, destilación ni *fine-tuning* por parte de `brett325`.

Los datos exactos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) no están documentados en esta model card; son los de la publicación original de OpenAI de Whisper y no se reproducen aquí. La innovación práctica de esta distribución es el formato de cuantización: whisper.cpp implementa ggml con cuantizaciones q5_0, q5_1 y q8_0 que reducen el tamaño de 2,9 GiB a 1,1 GiB en `large-v3` y a 547 MiB en `large-v3-turbo`, manteniendo la salida utilizable para la mayoría de tareas ASR. La variante `small.en-tdrz` (465 MiB) indica un modelo afinado con datos de conversación telefónica, según la convención de whisper.cpp, aunque la model card no lo describe.

## Capacidades

- Transcripción de audio a texto en varios tamaños (tiny, base, small, medium, large-v1/v2/v3 y large-v3-turbo).
- Traducción de audio a inglés en las variantes multilingües (según el diseño de Whisper; no detallado en la model card).
- Detección de idioma y emisión de marcas de tiempo a nivel de segmento (según las capacidades del formato whisper.cpp).
- Variantes específicas de inglés (`.en`) optimizadas para inglés.
- Variante `large-v3-turbo`, con el decoder reducido para menor latencia.
- Ejecución en CPU y en GPU (CUDA, Metal, Vulkan, OpenBLAS, entre otros backends de whisper.cpp).
- No soporta tool calling, ni capacidades de agente, ni visión o audio-input más allá de la propia tarea ASR.
- No hay modo *thinking* ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y entrevistas en servidor: con `large-v3` o `medium` en GPU y marcas de tiempo, se pueden generar actas con segmentos temporizados; la cuantización q5_0 reduce el consumo de VRAM.
- Subtitulado automático de vídeo: `large-v3-turbo` en fp16 (1,5 GiB) o q5_0 (547 MiB) ofrece transcripción con marcas de tiempo y latencia menor que `large-v3` en el decoder; se integra con ffmpeg para extraer el audio en un pipeline batch.
- Asistentes de voz en local sin GPU: `small-q5_1` (181 MiB) o `base-q8_0` (78 MiB) caben en CPU y en dispositivos como Raspberry Pi, con whisper.cpp como binario sin dependencias pesadas.
- Búsqueda y archivado de llamadas de atención al cliente: `small.en-tdrz` o `medium` en modo batch sobre grabaciones, generando transcripciones indexables; la cuantización q8_0 (785 MiB en `medium`) permite varios workers en una GPU de 24 GB.
- Dictado en aplicaciones de escritorio: `tiny-q5_1` (31 MiB) o `base-q5_1` (57 MiB) permiten transcripción en tiempo real en portátiles modestos mediante whisper.cpp con Metal o CPU.
- Cumplimiento normativo y transcripción offline en infraestructura aislada: el formato ggml no requiere Python ni servicios en la nube, y la licencia MIT permite redistribuir y ejecutar localmente sin restricciones de uso comercial.
- Generación de datos para entrenar correctores o evaluar calidad de audio: `large-v2-q8_0` (1,5 GiB) como referencia de alta calidad en GPU de 16-24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas de WER, MMLU ni similares para este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; como referencia, el tamaño del fichero de pesos es un límite inferior orientativo. `large-v3` (2,9 GiB) encaja en GPUs de 8-12 GB con margen para activaciones; `large-v3-turbo-q5_0` (547 MiB) y `medium-q5_0` (514 MiB) encajan en GPUs de 2-4 GB.
- GPU recomendadas: A100, H100, L40S o cualquier tarjeta NVIDIA compatible con CUDA para procesado batch; Apple Silicon con Metal para `large-v3-turbo` y `large-v2`; GTX/RTX 3060 o superior como mínimo cómodo para las variantes cuantizadas.
- Cabe en GPU de consumo: `tiny`, `base` y `small` en cualquier GPU con 2 GB; `medium-q8_0` (785 MiB) y `large-v3-turbo` (1,5 GiB) en GPUs de 4-6 GB como RTX 3050; `large-v3` (2,9 GiB) en RTX 3060 12 GB o superior.
- Opciones de despliegue: whisper.cpp (binario nativo, backends CUDA, Metal, Vulkan, OpenBLAS, cuBLAS), servidores HTTP de whisper.cpp (`whisper-server`), motores que consumen ggml; no hay soporte directo en vLLM ni TGI, que no ejecutan el formato ggml de Whisper.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `brett325/whisper.cpp` (whisper.cpp ggml) | Según variante (tiny a large-v3) | No disponible (ventana 30 s original) | No publicado en la ficha | MIT | Hugging Face, whisper.cpp |
| `ggerganov/whisper.cpp` (repositorio oficial de modelos) | Según variante (tiny a large-v3) | No disponible (ventana 30 s original) | No publicado | MIT | Hugging Face, whisper.cpp |
| `openai/whisper-large-v3` (PyTorch original) | ~1,55 B | Ventana de 30 s por segmento | Benchmark de OpenAI no reproducido aquí | MIT | Hugging Face, transforma |
| `distil-whisper` (modelos destilados) | Menor que Whisper large | Ventana de 30 s por segmento | No disponible en esta ficha | MIT/Apache 2.0 según variante | Hugging Face |

Observación: este repositorio es funcionalmente equivalente al oficial `ggerganov/whisper.cpp` en抱著 los mismos pesos ggml; la diferencia principal es el empaquetado en un único repositorio de 31,0 GB con 0 descargas y 1 like en el momento del análisis.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de verificación por terceros de los binarios; conviene comparar los hashes SHA con el repositorio oficial `ggerganov/whisper.cpp`.
- Riesgo de alucinación: Whisper puede generar texto plausible en silencios o ruido; para producción se recomienda umbral de probabilidad de no-habla y filtros de segmentos.
- Idiomas: la ficha no los declara; las variantes `.en` no sirven para otros idiomas. Verificar la variante elegida antes del despliegue.
- Precisión variable en audio con acento fuerte, música o ruido: los tamaños tiny y base tienen mayor WER; para uso profesional se recomienda small o superior.
- Licencia MIT: permite uso comercial, copia y redistribución sin restricciones más allá de mantener el aviso de copyright; aun así, verificar los términos de la licencia de los pesos originales de OpenAI (MIT).
- Cuantización q5_0/q5_1: degradan la calidad transcrita respecto a fp16; en entornos sensibles usar q8_0 o fp16.
- El modelo solo hace ASR y traducción al inglés; no genera ni comprende texto fuera de esa tarea, no soporta agentes ni llamadas a herramientas.
- Los pesos de whisper.cpp no están en safetensors y no son cargables por transformers sin conversión inversa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brett325/whisper.cpp
- Repositorio de modelos de referencia (whisper.cpp): https://huggingface.co/ggerganov/whisper.cpp/tree/main
- Proyecto whisper.cpp: https://github.com/ggerganov/whisper.cpp/tree/master/models
- Repositorio principal whisper.cpp: https://github.com/ggerganov/whisper.cpp
