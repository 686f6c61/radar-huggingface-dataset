# avanevis/speakrs-models

## Resumen

`avanevis/speakrs-models` es un repositorio de artefactos de modelos para diarización de hablantes y detección de actividad de voz (VAD), publicado por AvaNevis como copia sin modificaciones de los ficheros que su aplicación descarga para la identificación opcional de hablantes. No contiene un modelo propio: empaqueta el modelo de segmentación `pyannote/segmentation-3.0`, los embeddings de hablante de WeSpeaker (`pyannote/wespeaker-voxceleb-resnet34-LM`) y los parámetros PLDA y VBx de `pyannote/speaker-diarization-community-1`, convertidos a Core ML y safetensors por avencera para el proyecto Speakrs.

El repositorio ocupa aproximadamente 0,2 GB y está orientado a la ejecución local en macOS y dispositivos Apple mediante Core ML (ficheros `.mlmodelc` con pesos `weight.bin`), además de un `segmentation-3.0.safetensors` de unos 5,9 MB. Su relevancia es de tipo operativo: sirve como espejo para que la configuración inicial de AvaNevis siga funcionando si los ficheros originales cambian de ubicación, y ofrece hashes SHA-256 verificables de cada artefacto.

No es un modelo de lenguaje ni un modelo generativo: es un conjunto de modelos de audio para segmentación de voz, extracción de embeddings de hablante y agrupamiento (clustering) de segmentos. La licencia declarada en el repositorio es CC BY 4.0, con componentes bajo MIT y CC BY 4.0 según el detalle de atribución de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de segmentación y extracción de embeddings de hablante (pyannote segmentation-3.0 y WeSpeaker ResNet34), más parámetros PLDA/VBx para clustering |
| Parametros totales | No disponible (el repositorio no declara el recuento de parámetros; los pesos de segmentación en safetensors ocupan 5.897.576 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio; la ventana se define por los chunks de entrada, p. ej. variantes `b32`, `b64`, `w21`, `w36`, `w111`) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors y en formato Core ML (`.mlmodelc` con `weight.bin`) |
| Idiomas soportados | No disponible (modelo de audio independiente del idioma; no se declara lista de idiomas) |
| Licencia | CC BY 4.0 (componentes: segmentación MIT, Copyright (c) 2020 CNRS; embeddings WeSpeaker CC BY 4.0; PLDA/VBx CC BY 4.0) |
| Formato de pesos | safetensors, Core ML (`.mlmodelc`), NumPy (`.npy` para PLDA) |

## Arquitectura y entrenamiento

El repositorio agrupa tres componentes de un pipeline de diarización. Primero, `pyannote/segmentation-3.0`, un modelo de segmentación de voz que produce actividades de hablante por tramas; se distribuye en safetensors y en varias variantes Core ML (`segmentation-3.0.mlmodelc`, `segmentation-3.0-b32.mlmodelc`, `segmentation-3.0-b64.mlmodelc`). Segundo, los embeddings de hablante de WeSpeaker mediante `pyannote/wespeaker-voxceleb-resnet34-LM`, una ResNet34 entrenada sobre VoxCeleb, distribuida en Core ML con distintas ventanas de chunk (`w21`, `w36`, `w111`). Tercero, los parámetros PLDA y VBx (`plda_lda.npy`, `plda_mean1.npy`, `plda_mean2.npy`, `plda_mu.npy`, `plda_psi.npy`, `plda_tr.npy`) procedentes de `pyannote/speaker-diarization-community-1`, usados para el agrupamiento y la asignación de hablantes.

No se proporcionan en la información disponible datos sobre número de tokens, composición del dataset de entrenamiento, ni si hubo RLHF o DPO (no aplica a este tipo de modelos). La conversión a Core ML y safetensors la realizó avencera para Speakrs, y AvaNevis copia los ficheros byte a byte sin cambios desde el commit `67f963b6a1d94fcd4678948237b3cc8bd69bf1d8` de `avencera/speakrs-models`.

## Capacidades

- Detección de actividad de voz (VAD) y segmentación de hablante por tramas.
- Extracción de embeddings de hablante (huella de voz) mediante WeSpeaker ResNet34.
- Diarización de hablantes: agrupamiento de segmentos mediante PLDA y VBx para asignar etiquetas de hablante.
- Ejecución local en Apple Silicon mediante Core ML (`.mlmodelc`), con variantes de tamaño de chunk (`b32`, `b64`, `w21`, `w36`, `w111`).
- Uso de pesos en safetensors para integración en el ecosistema Python.
- Verificación de integridad mediante hashes SHA-256 publicados para cada fichero.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Identificación opcional de hablantes en la aplicación AvaNevis: el repositorio actúa como espejo de los ficheros que la app descarga en la configuración inicial, garantizando que la descarga siga funcionando si el repositorio original se mueve o cambia.
- Diarización de reuniones y entrevistas en local en macOS: el pipeline segmenta quién habla y cuándo usando Core ML, sin enviar audio a la nube, adecuado para entornos con requisitos de privacidad.
- Transcripción con etiquetas de hablante: combinado con un motor ASR, los segmentos de hablante permiten anotar cada fragmento de texto con el interlocutor correspondiente en actas y notas.
- Análisis de grabaciones de atención al cliente: separar agente y cliente en llamadas para medir tiempos de habla, turnos y silencios.
- Indexación y búsqueda por voz: extraer embeddings de hablante para agrupar grabaciones de la misma persona en archivos de audio largos.
- Investigación en procesamiento de audio: usar los pesos safetensors de segmentación y los parámetros PLDA/VBx como base reproducible para experimentos de diarización.
- Verificación de integridad en despliegues: comparar los ficheros descargados con la tabla de SHA-256 antes de ejecutar el pipeline en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa unos 0,2 GB, y los pesos de segmentación en safetensors ocupan 5,9 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; el formato Core ML está orientado a Apple Silicon (CPU, GPU y Neural Engine de chips M1/M2/M3/M4).
- Cabe en GPU de consumo: sí, por el tamaño reducido de los artefactos; no se detallan modelos concretos de GPU.
- Opciones de despliegue: Core ML en macOS/iOS, safetensors con Python, y la librería `speakrs` (librería declarada en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `avanevis/speakrs-models` | No disponible | No disponible | No disponible | CC BY 4.0 (componentes MIT y CC BY 4.0) | Hugging Face, 0 descargas, 0 likes |
| `pyannote/segmentation-3.0` | No disponible | No disponible | No disponible | MIT (según atribución del repositorio) | Hugging Face (original) |
| `pyannote/speaker-diarization-community-1` | No disponible | No disponible | No disponible | CC BY 4.0 | Hugging Face (original) |
| `pyannote/wespeaker-voxceleb-resnet34-LM` | No disponible | No disponible | No disponible | CC BY 4.0 | Hugging Face (original) |

La comparativa se limita a los componentes originales de los que deriva este repositorio; no se dispone de datos de rendimiento ni de recuento de parámetros para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Es una copia sin modificaciones de `avencera/speakrs-models`; el modelo pertenece a sus autores originales, que no respaldan a AvaNevis.
- El repositorio contiene solo los ficheros que AvaNevis usa, no el repositorio original completo.
- Licencia CC BY 4.0 en el repositorio, con componentes bajo MIT (segmentación, Copyright (c) 2020 CNRS) y CC BY 4.0 (embeddings WeSpeaker y parámetros PLDA/VBx); es obligatorio mantener la atribución y las licencias incluidas en `ATTRIBUTION.md` y `LICENSES/`.
- El rendimiento de diarización depende de la calidad del audio, del solapamiento de voces y del número de hablantes; no se publican métricas de error (DER) en la información disponible.
- No se declaran idiomas soportados ni sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-17; no hay evidencia de uso comunitario ni de mantenimiento más allá de la copia.
- Las versiones se añaden sin reemplazar ficheros, según la model card; conviene fijar el commit o el tag concreto para reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/speakrs-models
- Repositorio original copiado: https://huggingface.co/avencera/speakrs-models (commit `67f963b6a1d94fcd4678948237b3cc8bd69bf1d8`)
- Proyecto Speakrs: https://github.com/avencera/speakrs
- Modelo de segmentación: https://huggingface.co/pyannote/segmentation-3.0
- Embeddings de hablante: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
- Diarización community: https://huggingface.co/pyannote/speaker-diarization-community-1
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- AvaNevis: https://avanevis.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
