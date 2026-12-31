# gtmpsky/wespeaker-voxceleb-resnet34-LM

## Resumen

`gtmpsky/wespeaker-voxceleb-resnet34-LM` es un espejo no modificado del modelo oficial `Wespeaker/wespeaker-voxceleb-resnet34-LM` del proyecto WeSpeaker (wenet-e2e). Se trata de un extractor de embeddings de hablante (speaker embedding) basado en una arquitectura ResNet34 con agregacion TSTP (Temporal Statistics Pooling) y entrenado con large margin fine-tuning sobre VoxCeleb2 Dev (5994 hablantes). No es un modelo generativo: produce vectores de 256 dimensiones que representan la identidad vocal de un fragmento de audio.

El modelo se distribuye en formato ONNX y esta pensado para tareas de reconocimiento y verificacion de hablante, diarizacion y comparacion de similitud entre audios. Su relevancia practica radica en que es un componente ligero (6,63 M de parametros, 4,55 GFLOPs) que se integra facilmente en pipelines de audio en produccion, con resultados competitivos en VoxCeleb1 (EER de 0,723 % en vox1-O-clean con LM y AS-Norm).

El repositorio espejo existe para garantizar la disponibilidad de la distribucion en aplicaciones, y solo incluye el archivo `voxceleb_resnet34_LM.onnx` (revision `f0c48c298fd835726c27956a5d617bad7115627e`). La etiqueta `pipeline_tag: summarization` de la ficha de Hugging Face es incorrecta para la funcion real del modelo, que es la extraccion de embeddings de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34 con TSTP (Temporal Statistics Pooling), r-vector con large margin fine-tuning |
| Parametros totales | 6,63 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | en (segun metadatos; el modelo es independiente del idioma a nivel de embedding) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`voxceleb_resnet34_LM.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura r-vector propuesta por Zeinali et al. (2019), implementada en el toolkit WeSpeaker (Wang et al., ICASSP 2023). El backbone es una ResNet34 que procesa caracteristicas acusticas (tipicamente log-Mel) y agrega la informacion temporal mediante TSTP, produciendo un embedding de 256 dimensiones. Sobre este backbone se aplica large margin fine-tuning, una etapa de ajuste que mejora la separabilidad entre hablantes.

El entrenamiento se realizo sobre VoxCeleb2 Dev, con 5994 hablantes. No se documentan en la informacion disponible el numero total de tokens ni la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es el uso de LM (large margin) y AS-Norm (adaptive score normalization) en la evaluacion, que reducen el EER de forma significativa respecto al modelo base. El coste computacional es de 4,55 GFLOPs por inferencia.

## Capacidades

- Extraccion de embeddings de hablante (speaker embedding) de 256 dimensiones a partir de audio.
- Verificacion de hablante: comparacion de similitud entre dos audios (`compute_similarity`).
- Reconocimiento de hablante: registro de voces (`register`) y reconocimiento posterior (`recognize`).
- Diarizacion de hablantes: segmentacion de audio por hablante (`diarize`).
- Procesamiento por lotes mediante listas Kaldi (`wav.scp`) con `extract_embedding_list`.
- Inferencia en CPU o GPU (CUDA) mediante `set_gpu`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue: no documentada; el modelo opera sobre caracteristicas acusticas y no depende del idioma, aunque los metadatos solo declaran `en`.

## Casos de uso

- Verificacion de identidad en llamadas o acceso por voz: el modelo compara el embedding de un audio entrante con el embedding registrado del usuario y devuelve una puntuacion de similitud; su tamano reducido (6,63 M de parametros) permite ejecutarlo en tiempo real en CPU.
- Diarizacion en transcripcion de reuniones: `diarize` segmenta un audio multi-hablante y asigna cada tramo a un hablante, lo que permite etiquetar transcripciones de ASR con quien habla en cada momento.
- Deteccion de fraude o suplantacion: comparar la voz de una llamada con la voz registrada del titular para detectar suplantaciones, usando la similitud coseno entre embeddings.
- Indexado y busqueda de archivos de audio: extraer embeddings de un corpus grande con `extract_embedding_list` y almacenarlos en una base vectorial para recuperar todas las intervenciones de un mismo hablante.
- Control de acceso biometrico en aplicaciones locales: el modelo ONNX se integra en apps de escritorio o movil para autenticar al usuario por voz sin depender de servicios en la nube.
- Analisis de audiencia en medios: agrupar intervenciones por hablante en grabaciones de radio, podcasts o television para medir tiempos de palabra y participacion.
- Preprocesado para pipelines de ASR: separar hablantes antes de transcribir para mejorar la precision en reuniones y entrevistas.

## Benchmarks y rendimiento

Resultados en VoxCeleb1 (EER en %, menor es mejor), segun la model card:

| Modelo | Parametros | Flops | LM | AS-Norm | vox1-O-clean | vox1-E-clean | vox1-H-clean |
|---|---:|---:|:--:|:--:|---:|---:|---:|
| ResNet34-TSTP-emb256 | 6,63M | 4,55G | x | x | 0,867 | 1,049 | 1,959 |
| ResNet34-TSTP-emb256 | 6,63M | 4,55G | x | v | 0,787 | 0,964 | 1,726 |
| ResNet34-TSTP-emb256 | 6,63M | 4,55G | v | x | 0,797 | 0,937 | 1,695 |
| ResNet34-TSTP-emb256 | 6,63M | 4,55G | v | v | 0,723 | 0,867 | 1,532 |

La configuracion con LM y AS-Norm alcanza 0,723 % de EER en vox1-O-clean, 0,867 % en vox1-E-clean y 1,532 % en vox1-H-clean.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,63 M de parametros y pesos en ONNX, el modelo ocupa del orden de decenas de MB en memoria, aunque no se documenta una cifra exacta.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requiere A100, H100 ni RTX 4090. El modelo esta disenado para ejecutarse tambien en CPU.
- Cabe en cualquier GPU consumer, incluida una integrada o una RTX de gama baja, y en CPU.
- Opciones de despliegue: ONNX Runtime, el propio toolkit WeSpeaker (`pip install git+https://github.com/wenet-e2e/wespeaker.git`) con interfaz de linea de comandos o Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el coste de 4,55 GFLOPs por inferencia sugiere latencias de milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia de la misma familia, el propio benchmark de la model card incluye variantes del mismo backbone con y sin LM y AS-Norm (tabla anterior). No se han documentado comparaciones con otros extractores de hablante como ECAPA-TDNN o x-vector en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a VoxCeleb2 Dev (5994 hablantes, predominantemente anglofonos y de YouTube), por lo que el rendimiento puede degradarse en hablantes fuera de esa distribucion, en otros idiomas o en condiciones acusticas distintas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud entre embeddings puede producir falsos positivos o falsos negativos en condiciones de ruido, canal o duracion de audio bajas.
- Limitaciones de contexto o idioma: no es un modelo de texto; no procesa contexto textual. Los metadatos solo declaran `en`, aunque el embedding es acustico.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al proyecto WeSpeaker y a los articulos originales.
- Caveat importante: la etiqueta `pipeline_tag: summarization` de la ficha de Hugging Face no corresponde a la funcionalidad real del modelo; hay que tratarlo como extractor de embeddings de hablante.
- El repositorio es un espejo no modificado con 0 descargas y 0 likes en el momento de la consulta; para produccion conviene referenciar el repositorio oficial `Wespeaker/wespeaker-voxceleb-resnet34-LM`.
- Solo se distribuye el archivo ONNX; no se ofrecen pesos en safetensors ni GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gtmpsky/wespeaker-voxceleb-resnet34-LM
- Repositorio oficial: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Proyecto WeSpeaker (GitHub): https://github.com/wenet-e2e/wespeaker
- Paper WeSpeaker (ICASSP 2023): https://arxiv.org/pdf/2210.17016.pdf
- Paper r-vector (2019): https://arxiv.org/abs/1910.12592
- Demo: https://huggingface.co/spaces/wenet/wespeaker_demo
