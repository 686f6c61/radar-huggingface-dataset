# arnoldatse/volutora-sound-models

## Resumen

`arnoldatse/volutora-sound-models` es un repositorio de modelos ONNX orientados a clasificación de audio y diarización de hablantes, utilizados por la aplicación de escritorio Volutora Studio para ejecutar inferencia local con ONNX Runtime sin enviar datos a servidores externos. El repositorio agrupa dos familias: tres etiquetadores de sonido (sound taggers) entrenados sobre AudioSet y dos modelos de separación de hablantes (segmentación y embeddings de voz).

Los etiquetadores son YAMNet (Google), EfficientAT mn04_as (Florian Schmid) y PANNs CNN14 (Kong et al.), con 521 o 527 clases de AudioSet y ventanas de 0,975 s o 3 s según el modelo. Los modelos de diarización combinan `pyannote-segmentation-3.0` (segmentación de hasta 3 hablantes locales por ventana de 10 s) con `wespeaker-resnet34-fbank` (vectores de 256 dimensiones para verificar si dos voces pertenecen a la misma persona).

El valor del repositorio no está en un modelo nuevo, sino en el empaquetado reproducible: todos los grafos incluyen el front-end de audio dentro del propio grafo ONNX (log-mel o filter bank), lo que simplifica el despliegue en cualquier execution provider de ONNX Runtime y permite ejecución completamente offline en CPU o GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YAMNet, PANNs CNN14, WeSpeaker ResNet34) y CNN con atención (EfficientAT mn04_as); segmentación pyannote 3.0 |
| Parametros totales | no disponible (repo de 0,4 GB con 5 grafos ONNX; pesos individuales no desglosados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventanas de audio: 0,975 s para YAMNet; 3 s para EfficientAT y PANNs; 10 s para segmentación pyannote) |
| Tipos de cuantizacion | no disponible (grafos ONNX en float32) |
| Idiomas soportados | no disponible (modelos de audio independientes del idioma; clases AudioSet en inglés) |
| Licencia | per-file: Apache-2.0 (YAMNet, WeSpeaker), MIT (EfficientAT, pyannote), CC BY 4.0 pesos + MIT código (PANNs) |
| Formato de pesos | ONNX (opset 17, batch dinámico) |

## Arquitectura y entrenamiento

Los tres etiquetadores de sonido son redes convolucionales entrenadas sobre AudioSet (clips de YouTube). YAMNet se portó desde los pesos oficiales de Keras (`yamnet.h5`) a PyTorch y de ahí a ONNX, con el front-end log-mel integrado en el grafo; se validó frente a TensorFlow 2.21 sobre 377 ventanas de voz y sonido de videojuego con una diferencia máxima de puntuación de 1,6e-5 y la misma clase top en todas las ventanas. EfficientAT mn04_as (release v0.0.1, checkpoint `mn04_as_mAP_432.pt`) y PANNs CNN14 (`Cnn14_mAP=0.431.pth`, Zenodo 3987831) se exportaron desde el código PyTorch original con una diferencia máxima de 2e-6.

La parte de diarización usa dos modelos en cadena. `pyannote-segmentation-3.0.onnx` es la copia ONNX publicada por `onnx-community` de `pyannote/segmentation-3.0`, sin cambios en los pesos: recibe 10 s de audio mono a 16 kHz y devuelve logits powerset de forma `(batch, 589, 7)` que codifican silencio, 3 hablantes y 3 pares de hablantes solapados. `wespeaker-resnet34-fbank.onnx` parte de `Wespeaker/wespeaker-voxceleb-resnet34` y le añade delante un front-end de filter bank (tramas de 25 ms cada 10 ms, pre-énfasis 0,97, ventana Hamming, espectro de potencia de 512 puntos, 80 bins mel de 20 Hz a Nyquist, logaritmo natural y normalización por media) implementado solo con operadores ONNX estándar, de modo que el modelo acepta directamente la forma de onda. Los pesos de WeSpeaker no se modificaron y el modelo se entrenó sobre VoxCeleb 1 y 2. La segmentación pyannote se entrenó con AISHELL-4, AliMeeting, AMI, AVA-AVD, DIHARD, Ego4D, MSDWild, REPERE y VoxConverse.

## Capacidades

- Clasificación de eventos de audio con 521 clases (YAMNet, mapa de clases YAMNet) o 527 clases (EfficientAT y PANNs, AudioSet): disparos, risas, música, voces, efectos de sonido, etc.
- Salida multietiqueta mediante sigmoide por clase (`probs` de forma `(batch, classes)`).
- Batch dinámico en los grafos ONNX, apto para procesar varios fragmentos en paralelo.
- Segmentación de hablantes con solapamientos: hasta 3 hablantes locales por ventana de 10 s, con representación powerset que modela pares simultáneos.
- Extracción de embeddings de hablante de 256 dimensiones para comparar voces y decidir si dos segmentos pertenecen a la misma persona.
- Ejecución local con ONNX Runtime en cualquier execution provider (CPU, CUDA, DirectML, CoreML, etc.), sin envío de datos a la red.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales más allá del audio.

## Casos de uso

- Etiquetado automático de archivos de audio en una aplicación de escritorio: al cargar una grabación, se trocea en ventanas de 3 s y se pasa por EfficientAT o PANNs para obtener las clases AudioSet presentes y construir un índice de búsqueda por contenido.
- Detección de contenido sensible en plataformas UGC: YAMNet o PANNs permiten marcar fragmentos con disparos, gritos o música con derechos antes de la publicación, con umbrales por clase ajustables sobre las puntuaciones sigmoide.
- Diarización de reuniones y entrevistas: la segmentación pyannote divide cada 10 s en turnos de hasta 3 hablantes y WeSpeaker genera un vector de 256 dimensiones por turno; agrupando esos vectores (por ejemplo con clustering coseno) se obtiene la transcripción atribuida a cada persona.
- Análisis de llamadas de atención al cliente: combinar el etiquetado de sonido (para detectar tono de espera, música o silencios) con la diarización permite medir tiempos de habla por participante y separar agente de cliente sin subir el audio a la nube.
- Indexación y búsqueda en archivos de audio domésticos o de archivo histórico: ejecutando los tres taggers en paralelo sobre la misma ventana se obtiene un consenso de etiquetas y se reducen falsos positivos de un único modelo.
- Verificación de identidad de voz en local: el embedding WeSpeaker permite comparar la voz de un segmento con una referencia almacenada y decidir si coinciden, útil en aplicaciones de notas de voz con control de acceso sin salida a red.
- Edición de audio asistida en el escritorio: localizar automáticamente risas, aplausos o música para recortar o sustituir fragmentos en un editor, usando las ventanas de 0,975 s de YAMNet para una resolución temporal más fina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona los valores de mAP de los checkpoints originales de los que derivan los grafos (`mn04_as_mAP_432.pt` para EfficientAT y `Cnn14_mAP=0.431.pth` para PANNs CNN14), sin tabla comparativa propia ni métricas de diarización (DER) medidas sobre este empaquetado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB y los grafos individuales van desde 5,99 MB (`pyannote-segmentation-3.0`) y 27,44 MB (`wespeaker-resnet34-fbank`) hasta los taggers de AudioSet, que en conjunto completan el resto del tamaño del repo.
- GPU recomendadas: cualquiera compatible con ONNX Runtime (CUDA para NVIDIA, DirectML para Windows, CoreML en macOS); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los grafos, aunque la model card no publica requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (cualquier execution provider); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YAMNet (este repo) | no disponible | 0,975 s, 16 kHz | no publicado en la card | Apache-2.0 | ONNX en este repo; original en TF Hub / tensorflow/models |
| EfficientAT mn04_as (este repo) | no disponible | 3 s, 32 kHz | checkpoint original con mAP 432 (referencia del autor) | MIT | ONNX en este repo; original en github.com/fschmid56/EfficientAT |
| PANNs CNN14 (este repo) | no disponible | 3 s, 32 kHz | checkpoint original con mAP 0,431 | CC BY 4.0 pesos + MIT código | ONNX en este repo; original en Zenodo 3987831 |
| pyannote segmentation 3.0 (este repo) | no disponible | 10 s, 16 kHz, hasta 3 hablantes | no publicado en la card | MIT | ONNX en este repo y en onnx-community; original en pyannote/segmentation-3.0 |
| WeSpeaker ResNet34 (este repo) | no disponible | ventana variable, 16 kHz | no publicado en la card | Apache-2.0 | ONNX en este repo; original en Wespeaker/wespeaker-voxceleb-resnet34 |

## Limitaciones y advertencias

- Los etiquetadores están entrenados sobre AudioSet (YouTube), por lo que heredan sus sesgos de dominio y de anotación; el rendimiento fuera de ese tipo de audio no está documentado.
- Las clases de salida están en inglés y el modelo no ofrece etiquetas localizadas; la card no declara idiomas soportados.
- La diarización está limitada a 3 hablantes locales por ventana de 10 s; conversaciones con más participantes simultáneos requieren postprocesado adicional.
- El modelo de embeddings se entrenó sobre VoxCeleb (vídeos públicos de celebridades) y puede degradarse en condiciones acústicas o demográficas alejadas de ese corpus.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y negativos en la clasificación por umbral; los umbrales deben calibrarse por caso de uso.
- La licencia es "per-file": cada grafo tiene su propia licencia (Apache-2.0, MIT o CC BY 4.0) y PANNs exige atribución a los autores del paper; cualquier uso comercial debe revisar los ficheros de `licences/` del repositorio.
- Los términos de los conjuntos de entrenamiento (AudioSet, VoxCeleb, corpus de pyannote) los publican sus propietarios, no este repositorio, y pueden imponer restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no se ha auditado externamente; conviene validar los grafos y las diferencias numéricas declaradas antes de llevarlo a producción.
- No se publican requisitos de hardware, latencias ni métricas de diarización (DER) para este empaquetado concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arnoldatse/volutora-sound-models
- YAMNet original (tensorflow/models): https://github.com/tensorflow/models/tree/master/research/audioset/yamnet
- EfficientAT: https://github.com/fschmid56/EfficientAT
- PANNs (audioset_tagging_cnn): https://github.com/qiuqiangkong/audioset_tagging_cnn
- Pesos PANNs CNN14: https://zenodo.org/records/3987831
- pyannote.audio: https://github.com/pyannote/pyannote-audio
- Copia ONNX de pyannote segmentation 3.0: https://huggingface.co/onnx-community/pyannote-segmentation-3.0
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Modelo WeSpeaker VoxCeleb ResNet34: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34
