# hojreh/Quds-v4-pro

## Resumen

Quds v4 pro es un modelo de reconocimiento automático del habla (ASR) en persa (farsi) desarrollado por el usuario hojreh, orientado específicamente al dominio de estudios islámicos: transcripción de recitación del Corán, tafsir y textos de fiqh (jurisprudencia). Se presenta como la versión "pro" del modelo Quds v4 (publicado en formato ONNX), con tres mejoras declaradas por el autor: mayor precisión, mejor robustez frente al ruido y soporte unificado de transcripción offline y en streaming en un único modelo.

El modelo emplea una arquitectura híbrida FastConformer con decodificación RNNT (transducer), una combinación habitual en ASR moderno que equilibra precisión y eficiencia de inferencia. Incluye soporte de timestamps y está etiquetado con el paper arXiv:2505.21230, que introduce la métrica SW-WER (según la referencia del propio autor). El modelo está publicado en Hugging Face con pipeline `automatic-speech-recognition` y etiqueta de idioma `fa`.

Su relevancia radica en la especialización vertical: la mayoría de los modelos ASR multilingües tienen un rendimiento pobre en persa y, en particular, en vocabulario religioso y terminología jurídica islámica. Quds v4 pro declara métricas sobre un conjunto de evaluación propio del dominio (hawza-asr-eval-v2), aunque no se han publicado detalles sobre el tamaño del modelo, los datos de entrenamiento ni la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido con decodificación RNNT (transducer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa (fa) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el modelo base Quds v4 se publica en ONNX; el formato de esta versión pro no se especifica) |

## Arquitectura y entrenamiento

La arquitetura declarada en las etiquetas es FastConformer híbrido con RNNT. FastConformer es una variante del Conformer que reduce la resolución temporal de las representaciones intermedias (mediante subsampling por capas) para disminuir el coste computacional manteniendo la precisión, y la decodificación RNNT (Recurrent Neural Network Transducer) permite alineación monotónica y streaming sin necesidad de un modelo de lenguaje externo. El modelo se presenta como "híbrido", lo que en la literatura ASR suele indicar la combinación de salidas CTC y RNNT en un mismo encoder.

El autor declara que esta versión pro es un modelo unificado que soporta tanto transcripción offline como streaming. No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de aumento de datos o de ajuste fino con RLHF/DPO (no aplicable en ASR puro), ni sobre detalles del tokenizador o del vocabulario. Tampoco se especifica si el modelo incluye puntuación, normalización de texto o soporte de diacríticos árabes/persas.

## Capacidades

- Reconocimiento automático del habla en persa (farsi), orientado a contenido de estudios islámicos (Corán, tafsir, fiqh).
- Transcripción offline y en streaming con el mismo modelo, según declara el autor.
- Generación de timestamps (etiqueta `timestamp`), útil para alineación de audio con texto.
- Robustez frente a ruido mejorada respecto a Quds v4, según declaración del autor.
- Decodificación RNNT, que facilita el procesamiento incremental de audio.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la propia señal de voz.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para persa.

## Casos de uso

- Transcripción de recitación coránica: el modelo está entrenado o ajustado para vocabulario coránico, por lo que puede transcribir audio de recitación con terminología y pronunciación específicas, y con timestamps para alinear versículos.
- Digitalización de clases y sermones en hawza: transcripción en streaming de conferencias sobre tafsir o fiqh, permitiendo generar actas o subtítulos en tiempo real.
- Archivado y búsqueda de audio religioso: transcripción offline por lotes de archivos de audio (clases, sermones, recitaciones) para indexar y buscar por texto.
- Subtitulado automático de vídeos educativos: generación de subtítulos con marcas temporales para contenido en persa de temática jurídica o religiosa.
- Asistentes de voz para consultas de fiqh: integración como módulo STT en un pipeline de pregunta-respuesta por voz sobre textos jurídicos islámicos.
- Evaluación de calidad de recitación: uso de la transcripción obtenida para comparar con el texto de referencia y detectar errores o desviaciones en la recitación.
- Transcripción en entornos ruidosos: el autor destaca la mejora en robustez frente a ruido, lo que permite su uso en grabaciones de aula o mezquita con condiciones acústicas pobres.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto `hojreh/hawza-asr-eval-v2` (métricas no verificadas):

| Metrica | Resultado |
|---|---|
| Test WER | 0,120 (12 %) |
| Test SW-WER | 0,095 (9,5 %) |
| Test CER | 0,063 (6,3 %) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) ni comparativas oficiales con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el número de parámetros no se ha publicado, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo ASR híbrido FastConformer/RNNT, sería compatible en principio con frameworks de inferencia ASR como NeMo o ONNX Runtime si se publican los pesos en esos formatos, pero esto no está confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto, licencia ni benchmarks comparables en la información proporcionada para establecer una comparativa fiable con alternativas como Whisper (OpenAI), NeMo FastConformer persa u otros modelos ASR en persa. Los únicos datos disponibles son las métricas declaradas por el autor sobre su propio conjunto de evaluación, que no son directamente comparables con benchmarks públicos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quds v4 pro | no disponible | no disponible | no disponible | Hugging Face (hojreh/Quds-v4-pro) |
| Alternativas ASR en persa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar especializado en contenido islámico, es probable que su rendimiento fuera de ese dominio sea inferior, aunque el autor no publica datos al respecto.
- Riesgo de alucinación: en ASR el riesgo se manifiesta como sustituciones, inserciones o borrados; el WER declarado del 12 % implica un margen de error no trivial en producción.
- Limitaciones de contexto o idioma: el modelo solo está etiquetado para persa (fa); no hay evidencia de soporte para árabe clásico ni otros idiomas, pese a que el dominio coránico incluye árabe.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si se permite uso comercial. El autor indica que para "test/buy" hay que dejar un correo en la sección Community, lo que sugiere un modelo de acceso restringido o comercial; debe aclararse antes de cualquier uso en producción.
- Caveat importante: las métricas de benchmarks están marcadas como no verificadas (`verified: false`) y se han evaluado sobre un dataset propio del autor, no sobre un benchmark público independiente.
- No se han publicado detalles sobre el tamaño del modelo, los datos de entrenamiento ni el formato de pesos, lo que dificulta la reproducibilidad y la planificación de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hojreh/Quds-v4-pro
- Modelo base Quds v4 (ONNX): https://huggingface.co/hojreh/Quds-v4-onnx
- Dataset de evaluación: https://huggingface.co/datasets/hojreh/hawza-asr-eval-v2
- Paper SW-WER: https://arxiv.org/abs/2505.21230
- Discusiones / contacto del autor: https://huggingface.co/hojreh/Quds-v4-pro/discussions
