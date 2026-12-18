# debdut/parakeet-tdt-0.6b-v3-q8

## Resumen

Parakeet-TDT-0.6B-v3 MLX (q8) es una conversión a formato MLX Safetensors cuantizado a 8 bits del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, publicada por el usuario debdut. El modelo original emplea una arquitectura FastConformer acoplada a un decodificador TDT (Token-and-Duration Transducer) y está orientado a transcripción de voz en 25 idiomas europeos, incluyendo castellano, con soporte de puntuación, capitalización y marcas de tiempo.

La versión cuantizada ocupa 678 MB en disco y alcanza un promedio de 8,65 bits por parámetro, con un consumo pico de memoria de 1130,6 MB y un RTFx de 82,1 en el benchmark publicado por el autor. Preserva las capacidades del modelo base: duraciones TDT `[0,1,2,3,4]`, evaluación por lotes mediante manifiestos y salida con timestamps.

Es relevante porque permite ejecutar un modelo ASR multilingüe de calidad cercana al original en hardware Apple Silicon mediante MLX, con una huella de memoria reducida. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline ni licencia en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | 185.321.918 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (8 bits, 8,65 bits promedio por parámetro) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | no disponible |
| Formato de pesos | MLX Safetensors (q8) |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-0.6b-v3` es un sistema ASR de tipo transducer: un encoder FastConformer procesa el audio y un decodificador TDT predice conjuntamente tokens y duraciones, con el conjunto de duraciones `[0,1,2,3,4]`. Esta formulación permite emitir varios tokens por paso y manejar de forma eficiente secuencias de audio largas.

La versión publicada por debdut es una conversión y cuantización a 8 bits en formato MLX Safetensors, pensada para inferencia en Apple Silicon. No se dispone de información sobre el dataset de entrenamiento, el número de tokens de audio utilizados, ni sobre si el modelo original empleó técnicas de ajuste adicional (RLHF, DPO u otras). Tampoco se detallan innovaciones de entrenamiento específicas más allá de la propia arquitectura TDT.

## Capacidades

- Transcripción de voz a texto (ASR) en 25 idiomas europeos, incluido el castellano.
- Puntuación y capitalización automáticas en la salida.
- Generación de marcas de tiempo por segmento mediante la opción `--timestamps`.
- Evaluación por lotes con manifiestos (`--manifest`).
- Decodificación TDT con duraciones `[0,1,2,3,4]`, que reduce pasos de decodificación frente a transducers clásicos.
- Inferencia optimizada para MLX en Apple Silicon.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa audio en 25 idiomas con puntuación y timestamps, lo que facilita generar actas con marcas temporales por intervención.
- Subtitulado automático de vídeo: la salida con `--timestamps` permite alinear fragmentos de texto con el eje temporal para generar ficheros de subtítulos.
- Dictado y notas de voz en aplicaciones de escritorio para macOS: al estar en formato MLX, puede integrarse en apps nativas de Apple Silicon con bajo consumo de memoria (pico de 1130,6 MB).
- Procesamiento por lotes de archivos de audio: la opción `--manifest` permite transcribir grandes volúmenes de grabaciones de forma desatendida, con un RTFx de 82,1 según el benchmark del autor.
- Atención al cliente con grabaciones: transcripción de llamadas en castellano (WER 4,3 %, CER 0,8 % en el benchmark publicado) para análisis de calidad y extracción de información.
- Indexación y búsqueda de archivos de audio: convertir un archivo histórico de grabaciones a texto para hacerlo consultable mediante búsqueda por palabras clave.
- Investigación en ASR multilingüe: servir como línea base cuantizada para comparar técnicas de decodificación o de ajuste en idiomas europeos de menor recursos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Avg Bits | 8,65 |
| Disk (MB) | 678,0 |
| Peak Mem (MB) | 1130,6 |
| Load (s) | 0,02 |
| RTFx | 82,1 |
| Overall WER % | 5,14 |
| Overall CER % | 1,52 |

Resultados por idioma (WER / CER):

| Idioma | WER % | CER % |
|---|---:|---:|
| de | 5,4 | 1,2 |
| en | 5,1 | 2,0 |
| es | 4,3 | 0,8 |
| fr | 8,2 | 1,7 |
| it | 0,0 | 0,0 |
| pt | 7,6 | 3,5 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- Memoria pico de inferencia: 1130,6 MB según el benchmark del autor.
- Tamaño en disco: 678 MB (0,7 GB de repositorio).
- Tiempo de carga: 0,02 s en el entorno medido por el autor.
- Hardware objetivo: Apple Silicon con soporte MLX (series M1, M2, M3, M4 y posteriores). No se documenta compatibilidad con GPU NVIDIA ni con CPU x86.
- Cabe en cualquier equipo Apple Silicon con al menos 2 GB de RAM libre; no requiere GPU dedicada.
- Despliegue: script `scripts/parakeet_tdt_mlx_infer.py` incluido en el repositorio; descarga mediante `hf download` con endpoint local opcional (`HF_ENDPOINT`).
- Throughput: RTFx de 82,1 en el benchmark publicado (no se especifica el hardware exacto de la medición).
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo ASR en formato MLX.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base `nvidia/parakeet-tdt-0.6b-v3` comparte arquitectura y parámetros (0,6B) con esta versión cuantizada, pero no se han facilitado métricas del original para contrastar el impacto de la cuantización q8.

| Modelo | Parametros | Contexto | WER overall | Licencia | Formato |
|---|---|---|---|---|---|
| debdut/parakeet-tdt-0.6b-v3-q8 | 185,3 M | no disponible | 5,14 % | no disponible | MLX Safetensors q8 |
| nvidia/parakeet-tdt-0.6b-v3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está indicada en los metadatos del Hub; antes de un uso comercial es necesario consultar la licencia del modelo base `nvidia/parakeet-tdt-0.6b-v3`.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha; no hay evidencia de validación por parte de la comunidad.
- La cuantización q8 introduce una pérdida de precisión respecto al modelo original; no se publica una comparativa directa de WER entre ambos.
- El rendimiento por idioma es desigual: francés (8,2 % WER) y portugués (7,6 % WER) presentan tasas de error notablemente superiores a castellano (4,3 %) o inglés (5,1 %). El resultado de italiano (0,0 %) debe interpretarse con cautela, ya que probablemente corresponda a un conjunto de evaluación muy reducido.
- Solo se soportan 25 idiomas europeos; no hay cobertura documentada de otras lenguas.
- El modelo es exclusivamente ASR: no genera texto libre, no razona y no soporta tool calling.
- Depende del ecosistema MLX, por lo que no es directamente desplegable en infraestructura con GPU NVIDIA sin una conversión adicional.
- No se documentan sesgos específicos, pero al ser un modelo de reconocimiento de voz hereda los sesgos de sus datos de entrenamiento (acentos, variedades dialectales, ruido de fondo), que no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/parakeet-tdt-0.6b-v3-q8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
