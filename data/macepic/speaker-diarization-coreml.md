# MacEpic/speaker-diarization-coreml

## Resumen
`MacEpic/speaker-diarization-coreml` es un paquete de modelos Core ML para diarizacion de hablantes (identificar quien habla y cuando) generado a partir del pipeline `pyannote/speaker-diarization-community-1`. Lo publica el usuario MacEpic como espejo de la conversion a Core ML realizada por Fluid Inference, que transforma el pipeline original de PyTorch en tres modelos compilados (`Segmentation.mlmodelc`, `FBank.mlmodelc` y `Embedding.mlmodelc`) junto con los parametros PLDA y de transformacion de x-vectors en JSON.

El pipeline combina un modelo de segmentacion con loss powerset multi-clase, un extractor de embeddings de hablante WeSpeaker ResNet34 entrenado sobre VoxCeleb con frontend FBank, y el clustering PLDA de BUT Speech@FIT. El objetivo es ejecutar diarizacion completa en plataformas Apple (macOS, iOS) sin depender de PyTorch, aprovechando la aceleracion nativa de Core ML en CPU, GPU y Neural Engine.

El repositorio no incluye pesos en formato safetensors ni GGUF, sino artefactos Core ML compilados; el tamano total declarado es de 0.0 GB y el commit de origen contiene 21 ficheros que suman 21.602.787 bytes. Es relevante para desarrolladores que necesitan diarizacion local y de baja latencia en dispositivos Apple, ya que no existe una version oficial Core ML del pipeline community-1 publicada por pyannote.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarizacion: segmentacion powerset (pyannote) + embedding WeSpeaker ResNet34 + clustering PLDA (BUT Speech@FIT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | almacenamiento en precision mixta (mixed-precision storage) segun la model card; no se detallan niveles concretos |
| Idiomas soportados | no disponible (independiente del idioma del audio) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`) + JSON (`plda-parameters.json`, `xvector-transform.json`) |

## Arquitectura y entrenamiento
El pipeline reproduce la arquitectura de `pyannote/speaker-diarization-community-1`: un modelo de segmentacion entrenado con loss powerset multi-clase (Plaquet y Bredin, INTERSPEECH 2023) que predice actividad de hablante y cambios de turno; un modelo de embeddings de hablante WeSpeaker ResNet34 (Wang et al., ICASSP 2023) entrenado sobre VoxCeleb, con un frontend FBank separado; y un modulo de clustering bayesiano de x-vectors basado en PLDA y VBx (Landini et al., 2022) de BUT Speech@FIT.

Fluid Inference realizo la conversion a Core ML introduciendo formas de entrada fijas y enumeradas, almacenamiento en precision mixta, un frontend FBank independiente y compilacion para plataformas Apple. No se documentan en la informacion disponible el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste adicionales mas alla de las del pipeline original de pyannote.

## Capacidades
- Diarizacion de hablantes: detecta segmentos de voz y asigna cada uno a un hablante identificado.
- Deteccion de actividad de voz (VAD) integrada en el pipeline de segmentacion.
- Extraccion de embeddings de hablante (x-vectors de 256 dimensiones segun el estandar WeSpeaker ResNet34, aunque la dimension concreta no se detalla en la model card).
- Clustering de hablantes mediante PLDA/VBx para agrupar segmentos del mismo locutor.
- Ejecucion nativa en Apple Silicon y dispositivos Apple mediante Core ML.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales de lenguaje.

## Casos de uso
- Transcripcion de reuniones en macOS: el pipeline separa las intervenciones por hablante antes de pasar el audio a un motor ASR, permitiendo etiquetar cada fragmento transcrito con su locutor.
- Actas automaticas de entrevistas y podcast: al identificar turnos de palabra, se pueden generar resumenes atribuidos a cada participante sin necesidad de servidor.
- Analisis de llamadas de atencion al cliente en local: al ejecutarse en Core ML, el audio no sale del dispositivo, lo que facilita el cumplimiento de requisitos de privacidad.
- Investigacion cualitativa con grabaciones de campo: segmentacion y agrupacion de voces en entrevistas largas directamente en un portatil Apple.
- Sistemas de videoconferencia en iOS: integracion del pipeline en apps nativas para resaltar al hablante activo en tiempo real.
- Indexado de archivos de audio historicos: procesado por lotes en macOS para etiquetar quien habla en cada tramo antes de almacenar en un buscador.
- Herramientas de accesibilidad: generacion de subtitulos con identificacion de hablante en apps de transcripcion en directo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no disponible en la model card; el commit de origen ocupa 21.602.787 bytes en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no aplica GPU dedicada; el pipeline esta compilado para Core ML y se ejecuta en CPU, GPU integrada o Neural Engine de Apple.
- Compatibilidad consumer: disenado para Apple Silicon (serie M) y dispositivos iOS compatibles con Core ML; no esta pensado para GPU NVIDIA.
- Opciones de despliegue: Core ML en macOS/iOS mediante `coremltools` o APIs nativas; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| MacEpic/speaker-diarization-coreml | Core ML (segmentacion + embedding + PLDA) | no disponible | CC BY 4.0 | Hugging Face, espejo de FluidInference |
| pyannote/speaker-diarization-community-1 | PyTorch (pipeline original) | no disponible | CC BY 4.0 | Hugging Face (requiere aceptar condiciones) |
| FluidInference/speaker-diarization-coreml | Core ML (origen de la conversion) | no disponible | CC BY 4.0 | Hugging Face |

La diferencia principal frente al pipeline original de pyannote es el formato: Core ML compilado con formas fijas y frontend FBank separado, frente a PyTorch con formas dinamicas. Frente al repositorio de Fluid Inference, este espejo omite `PLDA.mlmodelc`, `PldaRho.mlmodelc`, modelos legacy, `mlpackages/`, graficas y `config.json`, y anade `bundle.json` con tamanos y SHA-256 de cada fichero.

## Limitaciones y advertencias
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su autor no es el desarrollador original del pipeline; conviene verificar la procedencia antes de usarlo en produccion.
- Es un espejo modificado: faltan `PLDA.mlmodelc`, `PldaRho.mlmodelc`, `config.json` y otros artefactos presentes en el repositorio de Fluid Inference, lo que puede afectar a la reproducibilidad exacta del pipeline.
- Las formas de entrada son fijas y enumeradas, por lo que no admite audio de duracion arbitraria sin troceado previo.
- La licencia CC BY 4.0 exige atribucion a pyannote (CNRS, pyannoteAI), WeSpeaker y BUT Speech@FIT, ademas de indicar los cambios realizados respecto al origen.
- No se documentan sesgos, tasas de error (DER) ni comportamiento en condiciones de ruido o solapamiento de voces.
- Solo es ejecutable en plataformas Apple con Core ML; no hay versiones para Linux o Windows.
- El pipeline no genera texto ni transcripciones: solo etiqueta segmentos de hablante, por lo que requiere un motor ASR adicional.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MacEpic/speaker-diarization-coreml
- Repositorio origen (Fluid Inference): https://huggingface.co/FluidInference/speaker-diarization-coreml
- Commit de origen: https://huggingface.co/FluidInference/speaker-diarization-coreml/tree/7eab74f3463c736418d0eb10296261ae581146c9
- Modelo base pyannote: https://huggingface.co/pyannote/speaker-diarization-community-1
- Codigo pyannote-audio: https://github.com/pyannote/pyannote-audio
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
