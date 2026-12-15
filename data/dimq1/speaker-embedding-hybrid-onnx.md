# DimQ1/speaker-embedding-hybrid-onnx

## Resumen

Speaker-embedding-hybrid-onnx es un modelo de verificacion e identificacion de hablante distribuido como un unico archivo ONNX de 57,6 MB. Lo publica el usuario DimQ1 como trabajo derivado que combina dos modelos ya existentes: CAM++ de 3D-Speaker (ModelScope) y TitaNet-small de NVIDIA NeMo. No entrena pesos nuevos: fusiona ambos modelos en un solo grafo ONNX Runtime y produce un vector de embedding de 384 dimensiones a partir de audio de 16 kHz mono.

El modelo resuelve la extraccion de embeddings de voz para comparacion por similitud coseno, orientado a identificacion de hablante en dispositivo dentro de la aplicacion VoiceType (proyecto C# de DimQ1). La innovacion principal es que el coseno entre dos embeddings híbridos es exactamente la media de los cosenos de CAM++ y TitaNet-small por separado, de modo que ofrece un punto intermedio de precision a costa de aproximadamente el doble de tiempo de CPU frente a CAM++ solo.

Es relevante porque demuestra un patron de empaquetado reproducible: un solo archivo ONNX determinista (hash SHA-256 verificable), con los front-ends de caracteristicas (Kaldi fbank y NeMo log-mel) plegados dentro del grafo como pesos de Conv1d, sin dependencias de PyTorch ni pickle, ejecutable en ONNX Runtime CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: CAM++ (3D-Speaker) + TitaNet-small (NVIDIA NeMo), ambas redes de embedding de hablante concatenadas |
| Parametros totales | No disponible (archivo ONNX de 57.585.403 bytes, 3534 nodos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de audio variable N >= 400 muestras (recomendado >= 8000 = 0,5 s) a 16 kHz |
| Tipos de cuantizacion | No disponible (pesos en float32, sin variantes cuantizadas publicadas) |
| Idiomas soportados | Chino (zh) y ingles (en); evaluado tambien en ruso |
| Licencia | Apache 2.0 (con NOTICE.md y carpeta licenses/ de ambos modelos fuente) |
| Formato de pesos | ONNX (opset 17, IR 8) |
| Dimension del embedding | 384 (192 de CAM++ + 192 de TitaNet-small, concatenados, divididos por sqrt(2) y L2-normalizados) |
| Entrada | waveform float32 [1, N], PCM16/32768, batch 1 unicamente |
| Runtime | ONNX Runtime CPU (probado con 1.27 Python y 1.30.0 C#); tambien WebGPU EP (correcto pero ~10x mas lento) |
| Identificador de BD | campplus-zh-en-adv+titanet-small-hybrid-v1 |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero. Es una obra derivada que parte de dos archivos ONNX publicados en la release speaker-recongition-models de k2-fsa/sherpa-onnx: CAM++ (`iic/speech_campplus_sv_zh_en_16k-common_advanced`, opset 13) y TitaNet-small (NVIDIA NeMo, con cabeza clasificadora de 16.681 hablantes de entrenamiento). Las modificaciones documentadas en NOTICE.md son: conversion de CAM++ de opset 13 a opset 17, prefijado de nombres de nodos y tensores (`cam/` y `tn/`), eliminacion de la cabeza `logits` de TitaNet-small, plegado de ambos front-ends de caracteristicas (Kaldi fbank 80 para CAM++ y NeMo log-mel para TitaNet-small) dentro del grafo como pesos de Conv1d, y fusion de los dos embeddings L2-normalizados mediante concatenacion, division por sqrt(2) y nueva L2-normalizacion.

Los pesos entrenados no se han modificado ni reentrenado. El front-end de CAM++ aplica frame 400 / shift 160, eliminacion de DC por frame, pre-enfasis 0,97, ventana de Povey, zero-padding a 512, 80 triangulos mel Kaldi de 20 Hz a 8 kHz y `ln(max(x, 1.1920929e-7))`. El de TitaNet-small aplica pre-enfasis 0,97, zero-padding de 200 muestras por lado, frame 400 / hop 160, ventana Hann simetrica, 257 bins de potencia, 80 filtros mel Slaney de 0 a 8000 Hz, `ln(x + 2^-24)` y normalizacion por media y desviacion tipica insesgada. La build es determinista: el script build_hybrid.py reproduce el hash SHA-256 00918e3505c3e2c5b08db55d516aaf2ac296caf5f51ad5466e1a42a281228146.

## Capacidades

- Extraccion de embeddings de hablante: convierte audio de 16 kHz mono en un vector unitario de 384 dimensiones.
- Verificacion de hablante (1:1): la puntuacion entre dos audios es el producto escalar de sus embeddings, equivalente a la media de los cosenos de CAM++ y TitaNet-small.
- Identificacion de hablante (1:N): comparacion contra una biblioteca de voces recordadas; los vectores de biblioteca se obtienen como media de los embeddings L2-normalizados y se re-L2-normalizan.
- Procesamiento de audio variable: acepta clips desde 400 muestras (recomendado >= 0,5 s) sin batch.
- Ejecucion en CPU con ONNX Runtime, sin dependencias de PyTorch ni pickle.
- Front-ends de caracteristicas integrados en el grafo: no requiere extraccion externa de fbank ni log-mel.
- Soporte multilingue: chino e ingles en el modelo base CAM++; el autor reporta evaluacion adicional en ruso.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo thinking; es exclusivamente un modelo de embedding de audio.

## Casos de uso

- Identificacion de hablante en dispositivo: la aplicacion VoiceType calcula un vector para unos segundos de voz de un hablante y lo compara con las voces que el usuario ha decidido recordar, manteniendo los vectores en el dispositivo. El modelo hibrido es la opcion opcional mas precisa frente a CAM++ solo, con aproximadamente el doble de tiempo de CPU.
- Control de acceso por voz local: verificar que la persona que habla coincide con un perfil enrolado comparando el coseno del embedding con un umbral calibrado segun el tamano de la biblioteca (T(L) = 0,455 + 0,062 log10(L)).
- Deteccion de voces duplicadas en una biblioteca: usar el umbral de duplicado de 0,57 para clips de 10 s o mas y 0,50 para un solo clip, para fusionar o avisar de perfiles repetidos.
- Enrolamiento de perfiles de usuario en aplicaciones de escritorio o moviles: con al menos 10 a 15 s de habla por hablante y agregacion por centroide, el autor reporta un 93,7 % de nombres correctos en ingles con 100 personas y sondas de 3 s.
- Pipeline de autenticacion en centros de llamadas o asistentes de voz: verificar la identidad del locutor antes de dar acceso a informacion sensible, ejecutando el modelo en CPU sin GPU dedicada.
- Indexacion y agrupacion de grabaciones: generar embeddings para archivos de audio y agrupar por similitud coseno para separar interlocutores en grabaciones de reuniones o entrevistas.
- Verificacion en aplicaciones C#/.NET: el autor ha probado el modelo con ONNX Runtime 1.30.0 en C#, con coseno >= 0,99999 frente a las salidas esperadas en todos los clips de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (como VoxCeleb EER) en la informacion disponible. Los unicos datos de precision reportados por el autor son:

| Metrica | Valor |
|---|---|
| Nombres correctos, 100 personas, sondas de 3 s, ingles | 93,7 % |
| Nombres correctos, 100 personas, sondas de 3 s, ruso (un clip de enrolamiento) | 88,9 % |
| Umbral de aceptacion T(L) | 0,455 + 0,062 log10(L) (0,536 / 0,560 / 0,579 / 0,609 para 20 / 50 / 100 / 300 personas) |
| Umbral de sugerencia | T - 0,05 |
| Umbral de voz duplicada | 0,57 (10 s o mas) / 0,50 (un clip) |
| Concordancia con pipelines separados | Coseno de componentes >= 0,99999976; vector fusionado max abs 1,9e-6 |
| Concordancia C# vs referencia | Coseno >= 0,99999 en todos los clips |

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el archivo ONNX ocupa 57,6 MB y los tensores intermedios son pequenos para clips de pocos segundos.
- GPU recomendadas: no se reportan; el modelo esta orientado a ONNX Runtime CPU. El plugin WebGPU EP funciona pero es aproximadamente 10 veces mas lento que la CPU segun el autor.
- Cabe en cualquier consumer GPU y en CPU de escritorio; el consumo de CPU es aproximadamente el doble que CAM++ solo.
- Opciones de despliegue: ONNX Runtime (Python 1.27, C# 1.30.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Configuracion recomendada: `session.intra_op.allow_spinning = 0`, 1 hilo intra-op para una etapa en segundo plano y ejecucion secuencial.
- Latencia y throughput: no disponibles en cifras absolutas; solo la relacion relativa de ~2x frente a CAM++ solo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speaker-embedding-hybrid-onnx (este) | No disponible (57,6 MB ONNX) | Audio 16 kHz mono, N >= 400 muestras | 93,7 % (en) / 88,9 % (ru) a 100 personas, 3 s | Apache 2.0 | Hugging Face, 0 descargas |
| CAM++ (3D-Speaker) | No disponible | Audio 16 kHz mono | Base del hibrido; el autor lo describe como menos preciso pero ~2x mas rapido | Apache 2.0 | ModelScope / sherpa-onnx |
| TitaNet-small (NVIDIA NeMo) | No disponible | Audio 16 kHz mono | Base del hibrido; embedding de 192 dimensiones | NeMo Toolkit (Apache 2.0) | NGC / sherpa-onnx |
| Embeddings de hablante de sherpa-onnx (otros) | No disponible | Audio 16 kHz mono | No disponible | Variable segun modelo | GitHub k2-fsa/sherpa-onnx |

## Limitaciones y advertencias

- Las cifras de precision se midieron sobre Common Voice 17 con una sola sesion de grabacion por hablante, por lo que son cotas superiores: la misma persona en distintas salas y microfonos obtiene puntuaciones mas bajas.
- Los vectores de distintos identificadores de modelo no deben compararse nunca entre si; la base de datos debe etiquetar los vectores con `campplus-zh-en-adv+titanet-small-hybrid-v1`.
- Solo admite batch 1 y audio de 16 kHz mono; no procesa estereo ni otras frecuencias sin remuestreo previo.
- No es un modelo publicado, respaldado ni soportado por NVIDIA ni por los autores de 3D-Speaker.
- Al redistribuir el archivo hay que conservar NOTICE.md y la carpeta licenses/ y declarar que el modelo fue modificado.
- El modelo es una obra derivada con doble origen de licencia (Apache 2.0 y NeMo Toolkit license, ambas Apache 2.0); conviene revisar las condiciones de atribucion en uso comercial.
- No se han publicado benchmarks estandar de verificacion de hablante (EER, minDCF) ni evaluacion de sesgos por genero, edad o acento.
- El rendimiento en WebGPU es aproximadamente 10 veces peor que en CPU; no usar ese backend en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DimQ1/speaker-embedding-hybrid-onnx
- Script de construccion: https://github.com/DimQ1/nemotron-speech-csharp/blob/master/tools/SpeakerIdBench/build_hybrid.py
- Aplicacion VoiceType: https://github.com/DimQ1/nemotron-speech-csharp
- 3D-Speaker (CAM++): https://github.com/modelscope/3D-Speaker
- ModelScope CAM++: https://www.modelscope.cn/models/iic/speech_campplus_sv_zh_en_16k-common_advanced
- Paper CAM++: https://arxiv.org/abs/2303.00332
- TitaNet-small en NGC: https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/titanet_small
- Paper TitaNet: https://arxiv.org/abs/2110.04410
- Release sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models
