# arnoldatse/transcriptor-sound-models

## Resumen

`arnoldatse/transcriptor-sound-models` es un repositorio de modelos ONNX orientados a clasificación de audio y diarización de hablantes, empaquetados para su uso local con ONNX Runtime en la aplicación de escritorio Volutora Studio. No es un modelo único, sino un conjunto de cinco grafos ONNX que cubren dos tareas: etiquetado de eventos sonoros (sound tagging) y separación de hablantes (segmentación más embeddings de voz).

Los taggers de sonido son tres modelos AudioSet preentrenados (YAMNet, EfficientAT mn04_as y PANNs CNN14) exportados a ONNX con el front-end log-mel integrado en el grafo, de forma que la entrada es directamente la forma de onda. Para la separación de hablantes se combinan dos piezas: una segmentación de pyannote 3.0 que identifica hasta tres hablantes locales por ventana de 10 segundos, y un extractor de embeddings WeSpeaker ResNet34 que convierte cada voz en un vector de 256 dimensiones para agrupar hablantes entre ventanas.

El interés del repositorio es práctico: ofrece un pipeline completo de análisis de audio (detección de eventos y diarización) ejecutable en local y sin envío de datos a servidores externos, con pesos derivados de modelos consolidados y verificados numéricamente frente a los originales (diferencias máximas del orden de 1e-5 frente a TensorFlow y 2e-6 frente a PyTorch). El tamaño total del repositorio es de 0,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (YAMNet, PANNs CNN14, EfficientAT), ResNet34 (WeSpeaker), red de segmentación tipo pyannote |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de audio; ventanas de 0,975 s y 3 s en taggers; 10 s en segmentación) |
| Tipos de cuantización | no disponible (pesos ONNX sin cuantizar en el repositorio) |
| Idiomas soportados | no disponible (depende del contenido de audio, no de idioma de texto) |
| Licencia | per-file (Apache-2.0, MIT y CC BY 4.0 según el archivo) |
| Formato de pesos | ONNX (opset 17, batch dinámico) |

## Arquitectura y entrenamiento

El repositorio agrupa modelos de naturaleza distinta. Los tres taggers de sonido son redes convolucionales entrenadas sobre AudioSet (527 clases, salvo YAMNet con 521). YAMNet (Google) se portó desde los pesos Keras oficiales (`yamnet.h5`) a PyTorch y luego a ONNX, con el front-end log-mel dentro del grafo; trabaja a 16 kHz con ventanas de 15 600 muestras (0,975 s) y devuelve 521 puntuaciones sigmoideas. EfficientAT mn04_as (Florian Schmid, release v0.0.1, `mn04_as_mAP_432.pt`) y PANNs CNN14 (Kong et al., `Cnn14_mAP=0.431.pth`) se exportaron desde el código PyTorch original y operan a 32 kHz con ventanas de 96 000 muestras (3 s) y 527 clases.

Para la diarización, `pyannote-segmentation-3.0.onnx` es una copia ONNX sin cambios del modelo de Hervé Bredin (CNRS), con entrada de 10 s a 16 kHz y salida de logits powerset de forma `(batch, 589, 7)` (silencio, tres hablantes y tres pares). `wespeaker-resnet34-fbank.onnx` parte de `Wespeaker/wespeaker-voxceleb-resnet34` y le antepone un front-end de filter bank implementado con operadores ONNX estándar (tramas de 25 ms cada 10 ms, pre-énfasis 0,97, ventana Hamming, espectro de potencia de 512 puntos, 80 bandas mel de 20 Hz a Nyquist, logaritmo natural y normalización de media), de modo que acepta directamente la forma de onda y produce un vector de 256 números por voz. Los pesos de WeSpeaker no se modifican.

El entrenamiento de los modelos originales usó AudioSet (tres taggers), VoxCeleb 1 y 2 (WeSpeaker) y, para la segmentación, los conjuntos AISHELL-4, AliMeeting, AMI, AVA-AVD, DIHARD, Ego4D, MSDWild, REPERE y VoxConverse.

## Capacidades

- Detección de eventos sonoros en grabaciones: disparos, risas, música y el resto de clases AudioSet (521 o 527 según el modelo).
- Diarización de hablantes: segmentación local de hasta tres voces por ventana de 10 s, con solapamientos incluidos.
- Extracción de embeddings de voz de 256 dimensiones para comparar y agrupar hablantes entre ventanas.
- Inferencia completamente local con ONNX Runtime, sin envío de datos a servicios externos.
- Ejecución sobre cualquier execution provider de ONNX Runtime, incluido CPU.
- Batch dinámico en los grafos ONNX.
- Front-end acústico integrado en el grafo (log-mel en los taggers, filter bank en WeSpeaker), lo que simplifica la integración.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Etiquetado automático de archivos de audio: aplicar los taggers sobre grabaciones para generar metadatos de eventos (música, voces, efectos) que alimenten un índice de búsqueda o un sistema de recomendación.
- Moderación y análisis de contenido en apps de audio: detectar risas, gritos, disparos u otros eventos relevantes en clips subidos por usuarios, ejecutando el modelo en local para preservar la privacidad.
- Diarización de reuniones y entrevistas: combinar `pyannote-segmentation-3.0.onnx` con `wespeaker-resnet34-fbank.onnx` para saber quién habla en cada momento y agrupar intervenciones del mismo hablante a lo largo de una grabación.
- Transcripción con etiquetas de hablante: usar la salida de diarización como capa previa o posterior a un sistema ASR para anotar cada segmento de texto con el hablante correspondiente.
- Análisis de grabaciones de videojuegos o streaming: YAMNet y los taggers a 32 kHz permiten localizar eventos sonoros concretos en partidas o directos, útil para resaltar momentos o generar clips automáticos.
- Herramientas de accesibilidad: generar descripciones de eventos sonoros para personas con discapacidad auditiva a partir de la salida de los taggers.
- Procesado por lotes en servidor sin GPU: al ser ONNX y con batch dinámico, los modelos pueden ejecutarse en CPU en pipelines de análisis masivo de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta verificaciones de equivalencia numérica frente a los modelos originales: diferencia máxima de 1,6e-5 en YAMNet frente a TensorFlow 2.21 sobre 377 ventanas (misma clase top en todas), y diferencia máxima de 2e-6 en EfficientAT y PANNs frente a sus implementaciones PyTorch. Los nombres de los checkpoints originales incluyen mAP de AudioSet (`mn04_as_mAP_432`, `Cnn14_mAP=0.431`), pero no se detallan métricas adicionales en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, y los grafos individuales van desde unos 6 MB (segmentación) y 27 MB (WeSpeaker) hasta los taggers de mayor tamaño.
- GPU recomendadas: no se especifican; al ser modelos ONNX pequeños, son aptos para GPU consumer (RTX 3060, RTX 4090) y también para CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido de los grafos.
- Opciones de despliegue: ONNX Runtime (cualquier execution provider), integración en aplicaciones de escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (YAMNet + EfficientAT + PANNs + pyannote + WeSpeaker, ONNX) | Audio tagging y diarización | no disponible | 0,975 s / 3 s / 10 s | per-file (Apache-2.0, MIT, CC BY 4.0) | Hugging Face, ONNX |
| YAMNet original (TensorFlow) | Audio tagging | no disponible | 0,975 s a 16 kHz | Apache-2.0 | tensorflow/models |
| PANNs CNN14 original | Audio tagging | no disponible | 3 s a 32 kHz | CC BY 4.0 (pesos) / MIT (código) | GitHub, Zenodo |
| pyannote/segmentation-3.0 original | Diarización (segmentación) | no disponible | 10 s a 16 kHz | MIT | Hugging Face, PyTorch |
| WeSpeaker ResNet34 original | Speaker embedding | no disponible | variable a 16 kHz | Apache-2.0 | Hugging Face, ONNX/PyTorch |

La ventaja diferencial de este repositorio frente a los originales es el empaquetado en ONNX con el front-end acústico integrado y la verificación numérica frente a las implementaciones de referencia, lo que facilita el despliegue local sin dependencias de TensorFlow o PyTorch.

## Limitaciones y advertencias

- La licencia es "per-file": cada archivo tiene su propia licencia (Apache-2.0, MIT o CC BY 4.0), por lo que el uso comercial exige revisar y cumplir la licencia y atribución de cada modelo por separado.
- Los taggers están entrenados sobre AudioSet (clips de YouTube) y WeSpeaker sobre VoxCeleb (vídeos públicos de celebridades); pueden heredar sesgos de esos conjuntos y degradarse en dominios acústicos distintos.
- La segmentación limita a tres hablantes locales por ventana de 10 s; escenas con más voces simultáneas pueden requerir procesado adicional.
- La diarización depende de la calidad del embedding para agrupar hablantes entre ventanas; no se documentan umbrales ni métricas de error (DER) en la información disponible.
- No se especifican idiomas soportados ni evaluación multilingüe.
- Los términos de los conjuntos de entrenamiento originales los publican sus propietarios, no este repositorio.
- No hay datos de latencia, throughput ni requisitos mínimos de hardware documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arnoldatse/transcriptor-sound-models
- YAMNet (tensorflow/models): https://github.com/tensorflow/models/tree/master/research/audioset/yamnet
- EfficientAT: https://github.com/fschmid56/EfficientAT
- PANNs (audioset_tagging_cnn): https://github.com/qiuqiangkong/audioset_tagging_cnn
- Pesos PANNs CNN14 (Zenodo): https://zenodo.org/records/3987831
- pyannote.audio: https://github.com/pyannote/pyannote-audio
- Copia ONNX de pyannote-segmentation-3.0: https://huggingface.co/onnx-community/pyannote-segmentation-3.0
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Modelo WeSpeaker VoxCeleb ResNet34: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34
