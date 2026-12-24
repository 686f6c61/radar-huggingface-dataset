# chawinkn/pathumma-large-v3-noise-ct2

## Resumen

Pathumma large v3 noise ct2 es una conversión a CTranslate2 del modelo de reconocimiento automático del habla (ASR) PogusTheWhisper/Pathumma-whisper-th-large-v3-natural-noise-finetuned, un fine-tune en tailandés de la familia Whisper large v3 de OpenAI. Lo publica el usuario chawinkn como copia no oficial con pesos almacenados en coma flotante de 16 bits, sin entrenamiento adicional: es la misma red, reempaquetada para su uso con faster-whisper y con la herramienta Transcribey del propio autor.

El modelo resuelve la transcripción de voz en tailandés en condiciones de ruido ambiental, un escenario problemático para Whisper estándar en un idioma de bajos recursos con tonos léxicos. La ficha se actualizó el 24 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, y ocupa 3,1 GB en el repositorio de Hugging Face.

Por su licencia Apache 2.0 y su empaquetado en CTranslate2, es una pieza desplegable en entornos de producción con CPU o GPU modesta, sin necesidad del stack de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large v3) |
| Parametros totales | no disponible en la model card (la serie Whisper large v3 declara 1,55 mil millones, dato externo a la ficha) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper large v3, dato externo a la ficha; la model card recomienda chunk_length=15) |
| Tipos de cuantizacion | pesos en coma flotante de 16 bits en formato CTranslate2; la model card no indica otras cuantizaciones |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 |

## Arquitectura y entrenamiento

El modelo base es Whisper large v3 de OpenAI, un transformer encoder-decoder entrenado para reconocimiento del habla multilingüe. Sobre esa base, nectec/Pathumma-whisper-th-large-v3 lo ajusta en tailandés, y a su vez PogusTheWhisper/Pathumma-whisper-th-large-v3-natural-noise-finetuned lo especializa en audio con ruido natural. La copia publicada por chawinkn toma la revisión 76aa372a05 de ese último fine-tune y aplica una conversión a CTranslate2 con pesos en 16 bits, sin entrenamiento adicional.

La model card no detalla el volumen de datos, la composición del corpus, ni si hubo RLHF, DPO u otras técnicas de alineamiento. Tampoco documenta innovaciones arquitectónicas respecto a Whisper large v3: el aporte de este repositorio es exclusivamente el reempaquetado y la recomendación de parámetros de inferencia con faster-whisper.

## Capacidades

- Transcripción de voz a texto en tailandés, con exportación de segmentos por fragmento (API de faster-whisper).
- Detección de idioma y codificación forzada mediante el parámetro language="th".
- Procesamiento de audio por bloques con control de chunk_length: la model card recomienda chunk_length=15 "para que el texto de un habla tailandesa rápida no se corte".
- Especialización declarada en audio con ruido natural (fine-tune de ruido sobre Pathumma-whisper-th-large-v3).
- Inferencia con CTranslate2, lo que abre el uso en CPU sin GPU y en entornos con memoria limitada.
- Integración con Transcribey (repositorio del autor) y con faster-whisper.
- No se documentan capacidades de visión, audio multilingüe fuera de tailandés, tool calling ni modos de razonamiento: no aplica en un modelo ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en tailandés: el modelo está ajustado a ruido natural y puede procesar grabaciones reales con ambiente de oficina, segmentando la salida por bloques para postprocesar actas.
- Subtitulado de vídeo en tailandés: la API de faster-whisper devuelve segmentos con marcas temporales, que se pueden convertir en ficheros SRT con un script mínimo, y el modelo tolera ruido de fondo de grabaciones domésticas.
- Atención al cliente con reconocimiento de llamadas: se podría desplegar sobre CPU en un servicio que transcribe el audio entrante y lo pasa a un sistema de extracción de intenciones, gracias a que CTranslate2 elimina la dependencia de PyTorch.
- Archivo de audio histórico o periodístico: transcribir entrevistas con calidad de sonido degradada en las que el ruido natural motivó el fine-tune.
- Pipeline de ASR en dispositivos de borde: los pesos en 16 bits y el formato CTranslate2 permiten ejecución en hardware sin GPU para volúmenes moderados.
- Evaluación comparativa de modelos ASR tailandeses: la copia sirve como referencia del linaje Pathumma-whisper-th-large-v3 → fine-tune de ruido → conversión, útil para medir el efecto del ruido sin costo de entrenamiento.
- Herramienta Transcribey: el autor la menciona explícitamente como destino de la copia, por lo que cualquier instalación de Transcribey puede consumir este modelo como backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. La familia Whisper large v3 suele requerir en la práctica del orden de 3-6 GB en FP16 según el backend (dato externo a la ficha); en CTranslate2 con pesos de 16 bits el requisito es comparable.
- GPU recomendadas: no especificadas por el autor. Un ASR de este tamaño es viable en RTX 3060/4060 con 8 GB y superiores; A100/H100 son innecesarias para este volumen de parámetros salvo cargas concurrentes.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más, aunque no lo documenta la model card.
- Despliegue: faster-whisper (documentado, con ejemplo de código) y Transcribey; la librería declarada es ctranslate2. No se documentan vLLM ni llama.cpp, que no son aplicables a un modelo ASR.
- Latencia y throughput: no disponibles. El ejemplop de código recomienda chunk_length=15 por calidad del corte, no por rendimiento medido.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| chawinkn/pathumma-large-v3-noise-ct2 | Whisper large v3 en CTranslate2, fine-tune tailandés + ruido | no disponible en la ficha | no disponible | Apache 2.0 | Copia no oficial, 3,1 GB, 0 descargas |
| PogusTheWhisper/Pathumma-whisper-th-large-v3-natural-noise-finetuned | Whisper large v3, fine-tune tailandés + ruido, formato original | historiado como base_model | no disponible | Apache 2.0 | Fuente original de esta conversión |
| nectec/Pathumma-whisper-th-large-v3 | Whisper large v3, fine-tune tailandés | no disponible en la ficha | no disponible | Apache 2.0 | Base del fine-tune de ruido |
| openai/whisper-large-v3 | Whisper large v3 multilingüe original | 1,55 mil millones | ventana de audio de 30 s | MIT/Apache según publicación de OpenAI | Referencia general, sin especialización en tailandés ni en ruido |

## Limitaciones y advertencias

- Es una copia no oficial: el autor declara explícitamente que no está hecha ni recomendada por los autores originales, por lo que la trazabilidad de la conversión se limita a la model card.
- Idiomas: solo tailandés; no se declara soporte para otros idiomas aunque el ancestro Whisper large v3 sea multilingüe.
- Riesgo de alucinación: inherente a Whisper en pasajes ruidosos o sin voz, sin que la model card aporte mitigaciones documentadas.
- Rendimiento en condiciones de ruido: el fine-tune apunta a ruido natural, pero no se publican métricas (WER/CER) que lo respalden en la ficha.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribución y conservación del aviso; es la misma licencia que el modelo original.
- Reempaquetado: los pesos están en 16 bits en CTranslate2; no se documentan variantes cuantizadas adicionales (8 bits, 4 bits) que podrían reducir consumo de memoria.
- Cero descargas y cero likes en el momento de la consulta: sin evidencia comunitaria de uso en producción; conviene validar la calidad antes de adoptarlo.
- El parámetro chunk_length=15 se recomienda por integridad del texto en habla rápida; su efecto en latencia no está medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chawinkn/pathumma-large-v3-noise-ct2
- Modelo base (fine-tune de ruido): https://huggingface.co/PogusTheWhisper/Pathumma-whisper-th-large-v3-natural-noise-finetuned
- Fine-tune intermedio tailandés: https://huggingface.co/nectec/Pathumma-whisper-th-large-v3
- Whisper large v3 original: https://huggingface.co/openai/whisper-large-v3
- Repositorio Transcribey: https://github.com/chawinkn/transcribey
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Licencia Apache 2.0: https://huggingface.co/chawinkn/pathumma-large-v3-noise-ct2/blob/main/LICENSE
