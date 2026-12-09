# appautomaton/cohere-transcribe-2.0-6bit-mlx

## Resumen

Cohere Transcribe 2.0 (Mixed 6-bit MLX) es una compilación cuantizada y calibrada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de CohereLabs, publicada por el usuario appautomaton. El modelo original es un sistema ASR de 2.297 millones de parámetros (aproximadamente 2,3 mil millones) que combina un codificador FastConformer v2 de 48 capas con un decodificador GQA de 8 capas, e incorpora cabeceras de alineamiento para marcas de tiempo a nivel de palabra. Esta versión concreta reempaqueta los pesos en formato MLX con precisión mixta de 6 bits para su ejecución nativa en Apple Silicon, sin dependencias de PyTorch ni de Transformers.

El problema que resuelve es doble: por un lado, ofrece transcripción multilingüe de extremo a extremo en 14 idiomas con marcas de tiempo de 10 ms por palabra y alineamiento forzado independiente; por otro, lo hace con un consumo de memoria contenido (2,08 GiB en disco y 3,01 GiB de pico en memoria MLX) que permite ejecutarlo en equipos de sobremesa y portátiles con chip de Apple. La cuantización mixta mantiene las cabeceras de alineamiento en FP32 y el decodificador en BF16, mientras comprime las capas del codificador menos sensibles a INT6 afín con grupo de 32.

Su relevancia actual radica en que demuestra que es posible reducir a la mitad el peso de un modelo ASR de 2B sin deriva medible en la salida (0,000 % de deriva de palabras/caracteres frente a BF16 en la validación del autor) y con un rendimiento de 42,6 veces el tiempo real en transcripción completa sobre un Apple M5 Max. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer v2 (48 capas) + decodificador GQA (8 capas) con cabeceras de alineamiento CTC y convolucional dilatada |
| Parámetros totales | 2.297.455.635 (aproximadamente 2,3 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mezcla calibrada: FP32 (cabeceras de alineamiento), BF16 (decodificador, front-end, normas), INT8 afín grupo 32 (capas 0-8, 24, 47 del codificador), INT6 afín grupo 32 (capas 9-23 y 25-46 del codificador) |
| Idiomas soportados | Árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2.929 tensores con 576 proyecciones lineales cuantizadas |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR híbrido con un codificador FastConformer v2 de 48 capas que concentra el 92 % de los parámetros, un decodificador de atención de consultas agrupadas (GQA) de 8 capas, un submuestreador acústico de 8 convoluciones 2D y un embedding de 16K tokens compartido con la cabeza de lenguaje. Incluye dos cabeceras de alineamiento: una CTC a 80 ms que toma la salida de la capa 8 y otra convolucional dilatada a 10 ms que combina la capa 24 con características mel. Esta combinación permite transcripción y alineamiento forzado en un mismo paso.

La versión aquí descrita no reentrena el modelo, sino que aplica una política de precisión mixta calibrada mediante un barrido de sensibilidad KLD capa por capa sobre audio real en inglés y chino. Los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable es la política `mix6-early8-rest32-dec16`, que mantiene en FP32 las cabeceras de alineamiento (81 MiB), en BF16 el decodificador y el front-end (303 MiB), en INT8 las 132 proyecciones lineales de las capas sensibles del codificador (483,9 MiB) y en INT6 las 444 proyecciones restantes (1,24 GiB). El resultado son 2,084 GiB en disco frente a los 4,039 GiB del modelo en BF16.

## Capacidades

- Reconocimiento automático del habla multilingüe de extremo a extremo en 14 idiomas.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms mediante cabecera convolucional dilatada.
- Alineamiento forzado independiente que hace salida temprana en la capa 24 del codificador y omite el decodificador.
- Cabecera CTC a 80 ms para alineamiento grueso y decodificación auxiliar.
- Transcripción con decodificador autorregresivo GQA de 8 capas.
- Ejecución nativa en MLX sobre Apple Silicon sin PyTorch ni Transformers.
- Soporte de cuantización mixta calibrada con degradación mínima frente a BF16.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo genera texto con marcas de tiempo de 10 ms por palabra, lo que permite segmentar hablantes y sincronizar subtítulos con precisión en entornos de documentación corporativa.
- Generación de subtítulos para vídeo: la resolución temporal de 10 ms y el soporte de 14 idiomas facilitan la creación de pistas SRT o VTT alineadas con el audio original, con la ventaja de ejecutarse localmente en un Mac.
- Alineamiento forzado de corpus: la modalidad de alineamiento independiente, que hace salida temprana en la capa 24 y omite el decodificador, permite alinear transcripciones existentes con audio a 169,4 veces el tiempo real, útil para preparar datasets de entrenamiento o evaluación.
- Subtitulado y doblaje en producción audiovisual: la combinación de transcripción y timestamps permite generar guiones temporizados para doblaje en los 14 idiomas soportados sin depender de servicios en la nube.
- Investigación lingüística y análisis de corpus orales: el soporte de árabe, griego, polaco, vietnamita y otros idiomas menos cubiertos por modelos comerciales permite transcribir entrevistas y grabaciones de campo en local.
- Procesamiento por lotes en estaciones de trabajo Apple: con 3,01 GiB de pico de memoria MLX y 42,6 veces el tiempo real, un Mac con chip M5 Max puede transcribir horas de audio en minutos sin GPU dedicada.
- Asistentes de voz y notas de voz: la latencia y el consumo contenido permiten integrar el modelo en aplicaciones de dictado o toma de notas que se ejecutan íntegramente en el dispositivo.

## Benchmarks y rendimiento

Los datos de validación publicados por el autor se midieron sobre 50 clips de voz de estudio (25 en inglés y 25 en mandarín, 9,73 minutos, 10 guiones y 4 voces) en un Apple M5 Max con `batch_size=1`.

| Build | Tamaño de pesos | `dec_KLD` | `ctc_KLD` | `bnd_KLD` | WER EN / CER ZH | Deriva vs BF16 | Alineamiento 10 ms idéntico (p95 / máx) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 + FP32 align (original) | 4,039 GiB | 0 | 0 | 0 | 1,61 % / 2,47 % | 0,000 % (50/50) | 100,0 % (0 / 0 ms) |
| Uniforme `int8` (`g=64`) | 2,185 GiB | 4,3e-5 | 3,45e-3 | 3e-6 | 1,61 % / 2,38 % | 0,053 % (46/50) | 99,5 % (0 / 240 ms) |
| Uniforme `mxfp8` (`g=32`) | 2,123 GiB | 2,57e-4 | 1,42e-2 | 1,4e-5 | 1,61 % / 2,47 % | 0,053 % (49/50) | 99,0 % (0 / 240 ms) |
| Mezcla 6 bits (este repo) | 2,084 GiB | 9,4e-5 | 2,82e-3 | 8e-6 | 1,61 % / 2,47 % | 0,000 % (49/50) | 99,7 % (0 / 80 ms) |
| Codificador `int4` (`g=32`) + dec BF16 | 1,521 GiB | 2,01e-3 | 7,67e-2 | 6,7e-4 | 1,61 % / 2,56 % | 0,212 % (41/50) | 94,7 % (10 / 400 ms) |

Rendimiento en Apple M5 Max con `batch_size=1`: 42,6 veces el tiempo real para ASR completo y 169,4 veces el tiempo real para alineamiento forzado independiente.

## Requisitos de hardware

- VRAM estimada: 3,01 GiB de pico en memoria MLX para inferencia completa; 2,084 GiB de pesos en disco.
- GPU recomendadas: chips de Apple Silicon; las pruebas del autor se realizaron en un Apple M5 Max. No se proporcionan datos para A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon con al menos 4 GiB de memoria unificada disponible; el modelo está pensado para equipos de sobremesa y portátiles Apple.
- Opciones de despliegue: `mlx-speech` (librería del autor, instalable con `pip install mlx-speech`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 42,6 veces el tiempo real para ASR y 169,4 veces el tiempo real para alineamiento forzado en Apple M5 Max con `batch_size=1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (6 bits MLX, este repo) | 2,3 mil millones | No disponible | 14 | Apache 2.0 | MLX / Apple Silicon |
| Cohere Transcribe 2.0 (BF16 original) | 2,3 mil millones | No disponible | 14 | Apache 2.0 | PyTorch / Transformers |
| Whisper large-v3 | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los valores de KLD y WER/CER se midieron únicamente sobre narración limpia en inglés y mandarín; acústicas con ruido, acentos marcados u otros idiomas soportados tienen mayor entropía base y pueden mostrar un KLD absoluto mayor.
- La validación se realizó con 50 clips y 4 voces, una muestra reducida que no cubre la variabilidad completa de los 14 idiomas.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es ejecutable directamente en CUDA ni en CPU x86 sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0 por si hubiera términos adicionales.
- No se dispone de información sobre sesgos demográficos, acústicos o lingüísticos del modelo base en la documentación proporcionada.
- Riesgo de alucinación inherente a los modelos autorregresivos de ASR: el decodificador GQA puede generar texto no presente en el audio en segmentos con ruido o silencios largos.
- No se especifica la longitud máxima de audio procesable ni el contexto del decodificador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appautomaton/cohere-transcribe-2.0-6bit-mlx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio del runtime: https://github.com/appautomaton/mlx-speech
- Sitio del autor: https://appautomaton.com/mlx-speech/
- Perfil del autor en Hugging Face: https://huggingface.co/appautomaton
