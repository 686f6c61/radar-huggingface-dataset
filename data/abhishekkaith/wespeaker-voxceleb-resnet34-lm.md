# abhishekkaith/wespeaker-voxceleb-resnet34-LM

## Resumen

`abhishekkaith/wespeaker-voxceleb-resnet34-LM` es una copia sin modificaciones del modelo oficial `Wespeaker/wespeaker-voxceleb-resnet34-LM`, publicado por el proyecto WeSpeaker (wenet-e2e) en la revisión `f0c48c298fd835726c27956a5d617bad7115627e`. No es un modelo generativo: es un extractor de embeddings de hablante (speaker embeddings) basado en una red ResNet34 que produce representaciones vectoriales de identidad vocal, es decir, un modelo de reconocimiento de hablante y diarización, no un modelo de lenguaje. La etiqueta `pipeline_tag: summarization` de la model card es incorrecta y no refleja la funcionalidad real del modelo.

El modelo se entrenó sobre el conjunto VoxCeleb2 Dev (5994 hablantes) y emplea un esquema de r-vector con ResNet34, seguido de un ajuste fino con large margin (LM). Con 6,63 millones de parámetros y 4,55 GFLOPs, es extremadamente ligero y está pensado para producción: permite extraer embeddings, calcular similitudes entre audios, hacer diarización y construir sistemas de registro/reconocimiento de hablante.

La relevancia de esta copia concreta es la reproducibilidad: al fijar una revisión y mantener los archivos idénticos, garantiza que cualquier máquina descargue exactamente el mismo binario. El autor original no respalda esta copia y no es un release oficial. El repo tiene 0,0 GB de tamaño reportado y 25 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34 con pooling TSTP y cabecera de embedding (r-vector) |
| Parametros totales | 6,63 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizacion no especificada) |
| Idiomas soportados | no disponible (independiente del idioma; entrena sobre voz) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (tag `onnx`); pesos originales en el repo de WeSpeaker |
| FLOPs | 4,55 G |
| Dataset de entrenamiento | VoxCeleb2 Dev (5994 hablantes) |
| Dimension de embedding | 256 (segun nombre `emb256` en la tabla de resultados) |

## Arquitectura y entrenamiento

El modelo es una red convolucional ResNet34 adaptada a reconocimiento de hablante. La arquitectura emplea pooling de tipo TSTP (temporal statistics pooling) para agregar las activaciones temporales en un vector de dimensión fija (256), que constituye el embedding de hablante o r-vector. Se entrenó sobre VoxCeleb2 Dev (5994 hablantes) y posteriormente se aplicó un ajuste fino con large margin (LM), técnica de margen angular que mejora la discriminación entre hablantes.

No se dispone de información sobre el número exacto de tokens, composición del dataset más allá de VoxCeleb2 Dev, ni sobre el uso de RLHF/DPO (no aplica a este tipo de modelo). La innovación técnica principal es el uso de AS-Norm (adaptive score normalization) en la fase de puntuación, que reduce las tasas de error de verificación de hablante. El modelo se distribuye en formato ONNX y se integra con el toolkit WeSpeaker para extracción de embeddings, similitud y diarización.

## Capacidades

- Extracción de embeddings de hablante (r-vectors de 256 dimensiones) a partir de audio.
- Cálculo de similitud entre dos audios para verificación de hablante.
- Diarización de audio (segmentación por hablante dentro de una grabación).
- Registro y reconocimiento de hablantes (register/recognize) para sistemas de identificación.
- Procesamiento por lotes mediante listas Kaldi (`wav.scp`).
- Ejecución en CPU o GPU (CUDA).
- Independiente del idioma: modela características vocales, no contenido lingüístico.
- No soporta tool calling, agentes, generación de texto ni visión.

## Casos de uso

- Verificación biométrica de voz: comparar un audio de entrada con el embedding registrado de un usuario para autenticación, usando `compute_similarity` con umbral calibrado.
- Diarización de reuniones y transcripciones: segmentar una grabación multi-hablante para atribuir cada intervención a un hablante antes de pasar el texto a un ASR.
- Registro y reconocimiento de hablantes en call centers: construir un directorio de embeddings de agentes o clientes y reconocerlos en llamadas posteriores con `register`/`recognize`.
- Indexación y búsqueda de archivos de audio: extraer embeddings de una biblioteca de audios y agrupar por similitud para búsqueda por voz.
- Control de acceso en dispositivos embebidos: con 6,63 M de parámetros y 4,55 GFLOPs, el modelo cabe en hardware modesto y puede ejecutarse en CPU o en GPUs de consumo.
- Preprocesado para pipelines de ASR: la diarización previa mejora la atribución de hablante en transcripciones automáticas de podcasts, entrevistas o juicios.
- Antifraude y detección de suplantación: comparar la voz de una llamada con la voz registrada del titular para detectar discrepancias de identidad.

## Benchmarks y rendimiento

Resultados de la model card original sobre VoxCeleb (tasa de error, EER, en %; menor es mejor):

| Modelo | Params | Flops | LM | AS-Norm | vox1-O-clean | vox1-E-clean | vox1-H-clean |
|:------|:------:|:------|:--:|:-------:|:------------:|:------------:|:------------:|
| ResNet34-TSTP-emb256 | 6,63M | 4,55G | × | × | 0,867 | 1,049 | 1,959 |
|  |  |  | × | √ | 0,787 | 0,964 | 1,726 |
|  |  |  | √ | × | 0,797 | 0,937 | 1,695 |
|  |  |  | √ | √ | 0,723 | 0,867 | 1,532 |

La configuración con LM y AS-Norm alcanza 0,723 % EER en vox1-O-clean, 0,867 % en vox1-E-clean y 1,532 % en vox1-H-clean.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima (modelo de 6,63 M de parámetros; inferencia en CPU viable).
- GPU recomendadas: cualquier GPU con CUDA; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son sobradas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: runtime ONNX (onnxruntime), toolkit WeSpeaker (CLI `wespeaker` y API Python), integración en pipelines Kaldi.
- Latencia y throughput: no disponibles en la información proporcionada; con 4,55 GFLOPs por audio es un modelo de baja latencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto | EER vox1-O-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wespeaker-voxceleb-resnet34-LM (este) | 6,63 M | no aplica | 0,723 % (LM+AS-Norm) | CC BY 4.0 | Hugging Face / WeSpeaker |
| Otros modelos WeSpeaker (ResNet, ECAPA) | no disponible | no aplica | no disponible | no disponible | WeSpeaker |
| Modelos de reconocimiento de hablante alternativos (p. ej. SpeechBrain ECAPA-TDNN) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos detallados de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de resumen: la etiqueta `pipeline_tag: summarization` es incorrecta y puede inducir a error.
- Es una copia no oficial; el autor original (WeSpeaker) no la respalda.
- El rendimiento depende de la calidad del audio, el ruido y la duración de las muestras; no se documentan condiciones adversas.
- Riesgo de confusión entre hablantes con voces similares; requiere umbral calibrado y, preferiblemente, AS-Norm.
- Sesgos demográficos potenciales no documentados (edad, género, acento), dado que VoxCeleb2 es un dataset de celebridades.
- Licencia CC BY 4.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- No se especifican requisitos de idioma, pero el modelo no modela contenido lingüístico.
- La información sobre cuantización y pesos originales es limitada; el repo reporta 0,0 GB.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/abhishekkaith/wespeaker-voxceleb-resnet34-LM
- Modelo original: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Repositorio WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Paper WeSpeaker (arXiv 2210.17016): https://arxiv.org/pdf/2210.17016.pdf
- Paper r-vector (arXiv 1910.12592): https://arxiv.org/abs/1910.12592
- Demo: https://huggingface.co/spaces/wenet/wespeaker_demo
