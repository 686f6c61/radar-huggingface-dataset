# DimQ1/campplus-zh-en-advanced-onnx

## Resumen

CAM++ zh-en (common advanced) ONNX es un export en formato ONNX del modelo de embeddings de locutor CAM++ desarrollado por el equipo 3D-Speaker de Alibaba, orientado a tareas de verificacion e identificacion de hablante. El archivo `model.onnx` es byte-identico al export publicado por k2-fsa/sherpa-onnx (`3dspeaker_speech_campplus_sv_zh_en_16k-common_advanced.onnx`), y esta ficha en Hugging Face lo replica sin modificaciones para que la aplicacion VoiceType pueda descargarlo.

El modelo no es un LLM ni un sistema de generacion de texto: es un extractor de embeddings de locutor que, a partir de audio mono a 16 kHz, produce un vector de 192 dimensiones que se compara mediante similitud coseno para determinar si dos fragmentos corresponden al mismo hablante. La arquitectura CAM++ (Context-Aware Masking) esta disenada para ser rapida y eficiente en verificacion de locutor, con entrenamiento orientado a chino e ingles.

Su relevancia practica reside en que permite identificacion de locutor en dispositivo (on-device) con un unico archivo de ~28 MB, sin dependencias de framework pesado, lo que facilita su integracion en aplicaciones de escritorio o moviles que necesitan reconocimiento de voz personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (Context-Aware Masking), red neuronal para speaker verification |
| Parametros totales | no disponible (tamano de archivo ONNX: 28.281.165 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: fragmentos de audio; ventana de analisis de 25 ms con salto de 10 ms) |
| Tipos de cuantizacion | no disponible (export ONNX unico, sin variantes cuantizadas publicadas) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

CAM++ es una red neuronal de verificacion de locutor basada en Context-Aware Masking, presentada en el paper "CAM++: A Fast and Efficient Network for Speaker Verification Using Context-Aware Masking" (arXiv:2303.00332, 2023). La arquitectura emplea mecanismos de enmascaramiento contextual para modelar las caracteristicas del hablante de forma eficiente, con el objetivo de reducir el coste computacional manteniendo precision en tareas de speaker verification.

El modelo original fue entrenado por el equipo 3D-Speaker (Alibaba) sobre datos de habla en chino e ingles. El export ONNX no incluye el front-end de extraccion de caracteristicas: la entrada esperada son caracteristicas filter-bank de Kaldi de 80 bins (ventana Povey, trama de 400 muestras, salto de 160, 80 bins mel de 20 Hz a 8 kHz, logaritmo y eliminacion de la media por enunciado). La salida es un embedding de 192 dimensiones que debe normalizarse L2 antes de calcular la similitud coseno. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio mono a 16 kHz.
- Verificacion de locutor (comparacion 1:1) mediante similitud coseno entre dos embeddings.
- Identificacion de locutor (comparacion 1:N) frente a un conjunto de voces almacenadas.
- Procesamiento en dispositivo (on-device) con un unico archivo ONNX de ~28 MB.
- Soporte de habla en chino e ingles.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking: es un modelo discriminativo de audio, no generativo.

## Casos de uso

- Identificacion de locutor en aplicaciones de escritorio: la aplicacion VoiceType calcula un vector de 192 dimensiones para unos segundos de audio de un hablante y lo compara con las voces que el usuario ha decidido recordar, manteniendo los vectores en el dispositivo.
- Autenticacion por voz en local: verificacion 1:1 entre una muestra de audio y el embedding registrado del usuario, con umbral ajustable segun la precision deseada.
- Diarizacion asistida en transcripciones: agrupar segmentos de audio de una reunion por similitud de embeddings para separar intervinientes antes de transcribir.
- Filtrado de locutor en grabaciones: descartar o etiquetar fragmentos que no corresponden a un hablante de interes en pipelines de audio.
- Personalizacion de asistentes de voz: adaptar respuestas o permisos segun el locutor detectado en el dispositivo.
- Control de acceso en kioscos o terminales: verificacion rapida de identidad por voz como segundo factor, con la advertencia de que una coincidencia es una sugerencia y no una prueba de identidad.
- Analisis forense preliminar de audio: comparar muestras de voz para priorizar revisiones humanas, siempre con validacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que VoiceType midio precision sobre Common Voice 17 con una sesion de grabacion por hablante, pero no se proporcionan cifras concretas (EER, minDCF ni tasas de acierto) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo ONNX ocupa 28,28 MB, por lo que la huella de memoria es muy reducida y compatible con CPU.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en dispositivo (CPU), sin requisitos de GPU dedicada.
- Cabe en cualquier GPU consumer y tambien en CPU; no requiere GPU para funcionar.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), sherpa-onnx, integracion directa en aplicaciones C# (como hace VoiceType) u otros lenguajes con soporte ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAM++ zh-en (este) | no disponible (ONNX de 28,28 MB) | no aplica (audio) | no disponible | Apache 2.0 | Hugging Face, sherpa-onnx, ModelScope |
| 3D-Speaker CAM++ original (ModelScope) | no disponible | no aplica (audio) | no disponible | Apache 2.0 | ModelScope |
| Otros modelos de speaker embedding de 3D-Speaker | no disponible | no aplica (audio) | no disponible | no disponible | ModelScope |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Las puntuaciones dependen del hablante, la sala y el microfono; las cifras de precision medidas sobre Common Voice 17 con una sesion por hablante son cotas superiores y la misma persona en distintas salas y microfonos obtiene puntuaciones menores. Es necesario recalibrar los umbrales con datos propios.
- El modelo esta orientado a habla en chino e ingles; no fue entrenado en ruso ni en otros idiomas, y las mediciones en ruso sobre Common Voice fueron inferiores a las de ingles.
- Las muestras cortas (menos de aproximadamente 3 s) y el audio con ruido son menos fiables.
- Una coincidencia de voz es una sugerencia, no una prueba de identidad; no debe usarse como unico factor de autenticacion en entornos sensibles.
- El front-end de extraccion de caracteristicas (filter-bank Kaldi de 80 bins) no esta incluido en el grafo ONNX y debe implementarse por separado; un front-end incorrecto degrada el resultado.
- El modelo no esta publicado ni respaldado por los autores de 3D-Speaker, ModelScope, Alibaba ni k2-fsa; es una replica sin modificaciones del export de sherpa-onnx.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y avisos correspondientes (`LICENSE`, `NOTICE.md`).
- Verificar la integridad del archivo con SHA-256 `53cab20ba8f2eb2f6e2d89ecc18e88ef3222169b61b4419cbc13666744a4574b` antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DimQ1/campplus-zh-en-advanced-onnx
- Modelo original en ModelScope: https://www.modelscope.cn/models/iic/speech_campplus_sv_zh_en_16k-common_advanced
- Repositorio 3D-Speaker: https://github.com/modelscope/3D-Speaker
- Export ONNX en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models
- Paper CAM++: https://arxiv.org/abs/2303.00332
- Aplicacion VoiceType: https://github.com/DimQ1/nemotron-speech-csharp
