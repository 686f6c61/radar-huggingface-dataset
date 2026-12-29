# jssaluja/zipformer-medium-causal-sggs-ncer-train-115414-test-4934-tok-v1char65-from-v1-blend-a50

## Resumen

Este repositorio de Hugging Face aloja un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Zipformer, en su variante "medium" y con configuración causal, entrenado específicamente para el reconocimiento de Gurbani en escritura Gurmukhi (idioma punjabi, código `pa`). El modelo lo publica el usuario `jssaluja` bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar las condiciones en la plataforma antes de la descarga. El repositorio ocupa 0,3 GB e incluye un único punto de control cuyo nombre codifica detalles del entrenamiento: corpus SGGSNCER con 115.414 ejemplos de entrenamiento y 4.934 de test, vocabulario de tokens de tipo v1char65 y un blend de datos con proporción a50 procedente de una versión anterior (v1).

El problema que aborda es el reconocimiento de voz para textos religiosos sij (Sri Guru Granth Sahib), un dominio con características acústicas y léxicas muy particulares: recitación cantada, vocabulario sánscrito-punjabi arcaico y escritura Gurmukhi. La relevancia de este tipo de modelos radica en que los sistemas ASR generalistas tienen un error elevado en este dominio, y los modelos específicos con arquitectura causal (streaming) permiten aplicaciones de transcripción en tiempo real con baja latencia.

El modelo no tiene descargas ni "likes" en el momento de la consulta (0 y 0), y la información pública disponible en la ficha de Hugging Face es mínima: no se indica pipeline, ni métricas de evaluación, ni hiperparámetros, ni detalles del dataset más allá de los que sugiere el nombre del repositorio. Por tanto, las secciones siguientes distinguen explícitamente entre los datos confirmados y los no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (variante medium, configuración causal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | punjabi (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño de repo 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura indicada en el identificador del repositorio es Zipformer, un encoder basado en atención con reducción jerárquica de la resolución temporal y un mecanismo de downsampling por bloques que ha demostrado eficiencia computacional frente a conformer y transformer estándar en tareas de ASR (es la base de los modelos y sistemas de Icefall/K2). La variante "medium" hace referencia a una escala de tamaño intermedia dentro de la familia Zipformer, aunque no se especifica el número exacto de parámetros. La etiqueta "causal" indica que el modelo opera en modo streaming, es decir, que cada fotograma de salida solo depende del pasado acústico y no de fotogramas futuros, lo que permite transcripción en tiempo real.

En cuanto al entrenamiento, el nombre del modelo indica el uso de un corpus denominado SGGSNCER (probablemente un conjunto de datos de recitación/transcripción de Sri Guru Granth Sahib con calcular de tasa de error a nivel de carácter, NCER) con 115.414 muestras de entrenamiento y 4.934 de test. La cadena "tok-v1char65" sugiere un tokenizador v1 a nivel de carácter con un vocabulario de 65 unidades (plausible para el alfabeto Gurmukhi más signos y tokens especiales), y "from-v1-blend-a50" apunta a un ajuste fino desde un modelo v1 previo usando un blend de datos con proporción a50. No se dispone de información sobre el número total de tokens de audio, composición del dataset, técnicas de aumento de datos, función de pérdida (transducer, CTC o attention), ni si se empleó RLHF o DPO (poco habitual en ASR).

## Capacidades

- Reconocimiento automático del habla en punjabi, orientado al dominio Gurbani y a la transcripción en escritura Gurmukhi.
- Decodificación en streaming gracias a la configuración causal del encoder (inferencia fotograma a fotograma).
- Salida de transcripciones de texto en escritura Gurmukhi (inferida del tag `gurmukhi` y del vocabulario de caracteres).
- Capacidad de ajuste continuo (fine-tuning) sobre el punto de control, dado que la licencia Apache 2.0 lo permite.
- No hay evidencia de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá del propio ASR, ni modo "thinking".
- No se documentan capacidades multilingües: la única lengua declarada es `pa`.

## Casos de uso

- Transcripción de recitaciones del Sri Guru Granth Sahib: el modelo está entrenado específicamente sobre este dominio (corpus SGGSNCER), por lo que puede generar transcripciones en Gurmukhi de grabaciones de recitación con menor tasa de error que un ASR generalista.
- Subtitulación en tiempo real de kirtán o recitaciones en directo: la naturaleza causal permite emitir texto con latencia baja mientras el audio se está reproduciendo, útil para transmisiones en línea.
- Indexación y búsqueda de archivos de audio devocional: transcribir grandes colecciones de grabaciones y construir un índice de texto searchable sobre el contenido en Gurmukhi.
- Aplicaciones educativas para el aprendizaje de la lectura del Gurbani: comparar la transcripción del modelo con el texto de referencia para señalar desviaciones en la pronunciación.
- Archivística y preservación digital: conversión de casetes y grabaciones antiguas a texto revisable por humanos.
- Ajuste fino para dominios cercanos: con la licencia Apache 2.0, los desarrolladores pueden adaptar el punto de control a variantes dialéctales del punjabi (majhi, doabi, malwai) o a otros estilos de recitación.
- Integración en pipelines de ASR con vocalización cantada: el modelo está entrenado sobre recitación (no conversación), lo que lo hace adecuado como componente especializado dentro de un sistema más amplio que enrute según el tipo de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El nombre del repositorio codifica 115.414 ejemplos de entrenamiento y 4.934 de test, pero no se aportan valores de WER, CER o NCER en la ficha pública. Tampoco hay comparaciones publicadas frente a Whisper, wav2vec2 o MMS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con un tamaño de repositorio de 0,3 GB (que incluye pesos y posiblemente ficheros de configuración), los pesos en precisión indefinida ocupan ese orden de magnitud; la VRAM necesaria depende del formato y la precisión, que no se especifican.
- GPU recomendadas: no disponible. Dado el tamaño reducido del repositorio, es probable que el modelo quepa en GPUs de consumo (por ejemplo, RTX 3060, RTX 4090) y en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: probable por el tamaño, pero no confirmado.
- Opciones de despliegue: no disponibles. No se indica si hay exportación a ONNX, GGUF, TorchScript, sherpa-onnx o si está preparado para vLLM, llama.cpp u Ollama (que no son necesarios para ASR en la mayoría de los casos).
- Latencia y throughput: no disponibles. La naturaleza causal implica capacidad de streaming, pero no se han publicado métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jssaluja/zipformer-medium-causal-sggs-ncer (este) | no disponible | no disponible | no disponible | Apache 2.0 | gated en Hugging Face |
| Whisper (ASR generalista, OpenAI) | 39M-1,55B según variante | 30 s de audio por ventana | no se dispone de datos comparativos para punjabi/Gurbani en esta ficha | MIT | abierto |
| MMS (Meta, ASR multilingüe) | 300M aprox. | no disponible | no se dispone de datos comparativos | CC-BY-NC 4.0 (variante multilingüe) | abierto |
| Wav2Vec2 / XLS-R (Meta) | 300M-2B según variante | no disponible | no se dispone de datos comparativos | MIT / CC-BY-NC (según modelo) | abierto |

Nota: la comparativa es cualitativa porque no hay cifras públicas de rendimiento de este modelo en la ficha de Hugging Face.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar entrenado sobre un único corpus devocional (SGGSNCER), el modelo podría sesgarse hacia el estilo de recitación y el léxico de ese corpus, con peor desempeño en habla coloquial punjabi.
- Riesgo de alucinación: habitual en ASR transductivo o por atención; sin métricas publicadas no se puede cuantificar en este modelo.
- Limitaciones de contexto o idioma: solo punjabi (`pa`), en el dominio Gurbani; no se declara soporte para otros idiomas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar las condiciones de Hugging Face antes de la descarga.
- Caveat de producción: el modelo no tiene descargas ni "likes" (0 y 0), lo que indica que no ha sido validado por la comunidad; no hay pipeline declarado y no hay métricas de evaluación publicadas. Para uso en producción se recomienda validación propia con un conjunto de test representativo.
- Nombre del repositorio: los metadatos del nombre mezclan detalles de entrenamiento (NCER train/test, vocabulario v1char65, blend a50) sin documentar en la model card; tratar cualquier interpretación como hipótesis y verificar en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/zipformer-medium-causal-sggs-ncer-train-115414-test-4934-tok-v1char65-from-v1-blend-a50
