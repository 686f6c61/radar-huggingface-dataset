# Hansda/VoxLock-SVD-11.34M

## Resumen

VoxLock SVD 11.34M es un modelo de extraccion de hablante objetivo (target-speaker extraction) publicado por el usuario Hansda en Hugging Face. Se trata de una compresion mediante descomposicion en valores singulares (SVD) del modelo VoxLock original de Arbaz Siddiqui, que contaba con 27,24 millones de parametros. El modelo resultante conserva 11.350.002 parametros distribuidos en seis bloques y permite aislar la voz de una persona concreta dentro de una grabacion mezclada, utilizando como referencia una muestra separada de tres segundos de su habla.

El modelo resuelve el problema clasico de la separacion de fuentes de audio cuando se conoce de antemano la identidad del hablante de interes: en lugar de separar todas las voces presentes en la mezcla, extrae unicamente la del hablante cuya huella vocal se proporciona como referencia. Esto resulta especialmente util en escenarios de grabaciones telefonicas, entrevistas, reuniones o material audiovisual donde conviene aislar a un interlocutor concreto.

La relevancia de esta variante radica en su reducido tamano: los pesos en precision completa ocupan 45,54 MB y el repositorio completo apenas 0,1 GB, lo que facilita su despliegue local con PyTorch sin necesidad de infraestructura GPU dedicada. La model card incluye ejemplos de escucha comparativos en ingles e idiomas indicos (hindi, bengali, gujarati, malayalam y telugu), lo que sugiere capacidad multilingue aunque no se declaren idiomas oficiales en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (compresion SVD de seis bloques del modelo VoxLock) |
| Parametros totales | 11.350.002 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en precision completa, 45,54 MB) |
| Idiomas soportados | No declarados; ejemplos en ingles, hindi, bengali, gujarati, malayalam y telugu |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La informacion disponible indica que VoxLock SVD 11.34M es una compresion del modelo VoxLock original (27,24 millones de parametros) obtenida mediante descomposicion en valores singulares (SVD), reduciendo el numero de parametros a 11.350.002 organizados en seis bloques. No se detalla en la model card la arquitectura interna exacta del modelo base (tipo de capas, mecanismo de atencion, codificador de referencia del hablante ni estrategia de fusion entre la mezcla y la huella vocal). Tampoco se especifican los datos de entrenamiento, el numero de horas de audio utilizadas, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino adicionales tras la compresion SVD.

El modelo base VoxLock esta documentado en el paper arXiv:2610.40727, al que se remite desde la model card. La unica innovacion tecnica explicitamente descrita es el propio proceso de compresion por SVD, que reduce el tamano del modelo a menos de la mitad manteniendo, segun los ejemplos cualitativos publicados, una calidad de extraccion comparable a la del profesor. No se aportan detalles sobre destilacion, fine-tuning posterior a la compresion ni metricas objetivas de degradacion.

## Capacidades

- Extraccion de hablante objetivo: aisla la voz de una persona concreta a partir de una mezcla de audio y una muestra de referencia de tres segundos de ese mismo hablante.
- Separacion de voces solapadas: gestiona escenarios de dos voces hablando simultaneamente.
- Robustez ante interrupciones: los ejemplos publicados cubren casos en los que el hablante objetivo deja de hablar mientras el otro continua, y situaciones de interrupcion tardia.
- Soporte multilingue observado: se han publicado ejemplos en ingles, hindi, bengali, gujarati, malayalam y telugu.
- Inferencia local: el codigo de inferencia funciona en local con PyTorch cargando directamente el estudiante.
- Entrada y salida de audio: pipeline audio-to-audio, sin capacidades de texto, vision ni tool calling.
- No dispone de modo de razonamiento, function calling ni soporte de agentes.

## Casos de uso

- Aislamiento de interlocutor en grabaciones telefonicas: dado un audio de llamada con ruido de fondo y otras voces, se extrae unicamente la voz del cliente usando una muestra de referencia de tres segundos, lo que facilita la transcripcion y el analisis posterior.
- Limpieza de entrevistas y podcasts: cuando varias personas hablan a la vez, se puede aislar la pista de un invitado concreto para reeditar el audio o generar subtitulos dirigidos a esa persona.
- Analisis forense de audio: extraer la voz de un sujeto de interes a partir de una grabacion de referencia permite mejorar la inteligibilidad de una mezcla compleja antes de un analisis pericial.
- Preprocesado para reconocimiento automatico del habla (ASR): al reducir la interferencia de otras voces, se mejora la precision de sistemas ASR en reuniones y llamadas multiparticipe.
- Produccion audiovisual y doblaje: separar la voz de un actor o locutor de una mezcla con musica y otros sonidos para reutilizarla en una nueva edicion o doblaje.
- Investigacion en separacion de fuentes: al ser un modelo de 11,34 M de parametros con licencia Apache 2.0, sirve como linea base ligera y reproducible para experimentos academicos de extraccion de hablante.
- Despliegue en dispositivos con recursos limitados: su tamano reducido (45,54 MB en precision completa) permite integrarlo en aplicaciones de escritorio o entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye comparaciones cualitativas mediante ejemplos de audio (mezcla, referencia, profesor y estudiante) en distintos escenarios e idiomas, sin metricas objetivas como SI-SNR, SDR, BSS Eval ni tasas de error de reconocimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (pesos de 45,54 MB); el consumo real dependera del tamano de los buffers de audio y del framework.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU para audios de duracion moderada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (carga directa del estudiante); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxLock SVD 11.34M | 11,35 M | No disponible | Extraccion de hablante objetivo | Apache 2.0 | Hugging Face |
| VoxLock (profesor) | 27,24 M | No disponible | Extraccion de hablante objetivo | No disponible en la informacion | Hugging Face (arbazsiddiqui/voxlock) |
| Alternativas de separacion de fuentes | No disponible | No disponible | Separacion ciega de fuentes | No disponible | No disponible |

No se dispone de datos objetivos de rendimiento que permitan una comparacion cuantitativa con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo se ha validado cualitativamente mediante ejemplos de audio; no hay metricas objetivas publicadas que cuantifiquen la perdida de calidad frente al modelo profesor.
- La compresion SVD puede degradar la calidad en escenarios no representados en los ejemplos (mas de dos hablantes, ruido intenso, reverberacion).
- No se declaran idiomas oficialmente soportados; la cobertura multilingue se infiere de los ejemplos publicados y no de una evaluacion sistematica.
- Riesgo de confusion si la muestra de referencia contiene ruido, musica u otras voces, lo que puede degradar la extraccion.
- No se documentan sesgos especificos, pero al ser un modelo de audio puede comportarse de forma desigual segun acento, genero, edad o calidad de grabacion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base original antes de redistribuir derivados.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La model card no detalla el proceso de entrenamiento ni el dataset, lo que dificulta evaluar su robustez en dominios alejados de los ejemplos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hansda/VoxLock-SVD-11.34M
- Modelo base VoxLock: https://huggingface.co/arbazsiddiqui/voxlock
- Pesos del modelo base (revision concreta): https://huggingface.co/arbazsiddiqui/voxlock/tree/1df3074af3359070ec1c08d9627f3a28d711b9b9
- Paper de VoxLock: https://arxiv.org/abs/2610.40727
- Video comparativo: https://huggingface.co/Hansda/VoxLock-SVD-11.34M/resolve/main/examples/comparisons/comparison.mp4?v=indic-captions
- Subtitulos en ingles (WebVTT): https://huggingface.co/Hansda/VoxLock-SVD-11.34M/resolve/main/examples/comparisons/comparison.en.vtt
- Subtitulos en idiomas indicos (WebVTT): https://huggingface.co/Hansda/VoxLock-SVD-11.34M/resolve/main/examples/comparisons/comparison.multilingual.vtt
