# axom-ai/axomai-speech-xuna

## Resumen

AxomAI Speech Xuna es un modelo de reconocimiento automatico del habla (ASR) especializado en assames, una lengua indoaria hablada principalmente en el estado de Assam (India) por unos 15 millones de personas. Lo desarrolla axom-ai, un proyecto que se presenta bajo las etiquetas "sovereign-ai" y "edge-ai", lo que sugiere un enfoque en soberania linguistica y despliegue en dispositivos de borde. El modelo se distribuye en formato ONNX, lo que facilita su integracion en runtimes de inferencia ligeros y su ejecucion sin depender de frameworks de deep learning completos.

La arquitectura declarada es Conformer con decodificacion CTC, una combinacion habitual en ASR por su equilibrio entre captura de dependencias locales (convoluciones) y globales (autoatencion). El modelo soporta modo streaming, lo que lo hace apto para transcripcion en tiempo real. El repositorio ocupa 2,6 GB y el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia actual del modelo radica en su caracter especializado: la mayoria de sistemas ASR comerciales cubren mal las lenguas de bajos recursos, y un modelo dedicado a assames con soporte de streaming y formato ONNX cubre un nicho practico para transcripcion, subtitulado y asistentes de voz en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizaciones INT8/FP16 no confirmadas) |
| Idiomas soportados | assames (as) |
| Licencia | other (terminos personalizados; acceso gated) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer, que combina bloques convolucionales con mecanismos de autoatencion para modelar simultaneamente patrones acusticos locales y dependencias de largo alcance en la secuencia de audio. La cabeza de salida es CTC (Connectionist Temporal Classification), lo que permite alineamientos sin necesidad de transcripciones a nivel de fotograma y habilita decodificacion en streaming con estados incrementales.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el numero de horas de audio utilizadas ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino con RLHF (poco habitual en ASR). Tampoco se detalla el preprocesado de caracteristicas acusticas (tipo de mel-espectrograma, tamano de ventana, frecuencia de muestreo). La etiqueta "custom_code" indica que el repositorio incluye codigo propio para cargar o ejecutar el modelo, probablemente un wrapper de pre/post-procesado alrededor del grafo ONNX.

## Capacidades

- Reconocimiento automatico del habla en assames, con salida de texto a partir de audio.
- Decodificacion CTC, compatible con busqueda greedy y potencialmente con decodificacion por prefijos.
- Modo streaming: procesamiento incremental de audio para transcripcion en tiempo real o cuasi real.
- Formato ONNX: ejecutable en ONNX Runtime y otros runtimes compatibles, sin requerir PyTorch en produccion.
- Orientacion a edge AI: disenado para despliegue en dispositivos con recursos limitados.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion automatica ni deteccion de idioma.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripcion de reuniones y entrevistas en assames: el modo streaming permite generar texto a medida que se habla, util para actas y subtitulado en directo en entornos administrativos o periodisticos de Assam.
- Subtitulado automatico de contenido audiovisual: integrado en un pipeline de video, el modelo puede generar subtitulos en assames para television, YouTube o plataformas educativas, un nicho mal cubierto por ASR comerciales.
- Asistentes de voz en dispositivos de borde: gracias al formato ONNX y su orientacion edge, puede ejecutarse en moviles o equipos embebidos para dictado y comandos de voz sin enviar audio a la nube, lo que preserva la privacidad.
- Atencion ciudadana y servicios publicos: transcripcion de llamadas o ventanillas en assames para digitalizar tramites y generar registros textuales buscables en la administracion regional.
- Documentacion clinica y legal: dictado de informes en assames por parte de profesionales, con transcripcion local en equipos de la organizacion para cumplir requisitos de confidencialidad.
- Investigacion linguistica y corpus: generacion de transcripciones a gran escala de grabaciones de campo para construir corpus de assames, alimentar estudios foneticos o entrenar otros modelos de la lengua.
- Accesibilidad: conversion de voz a texto en tiempo real para personas con discapacidad auditiva en entornos donde se habla assames.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio ocupa 2,6 GB, pero ese tamano incluye pesos en varios formatos o artefactos auxiliares; la huella real en inferencia depende del grafo ONNX cargado y del tipo de precision (FP32/FP16/INT8), no confirmados.
- GPU recomendadas: al ser un modelo ASR de tipo Conformer y formato ONNX, cabe esperar ejecucion comoda en GPUs de gama media; sin datos de parametros no es posible concretar modelos como A100, H100 o RTX 4090.
- GPU de consumo: probablemente ejecutable en GPUs de consumo moderadas e incluso en CPU, dado el enfoque edge declarado, pero no hay cifras confirmadas.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), y potencialmente otros runtimes compatibles con ONNX; no se confirma soporte nativo en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AxomAI Speech Xuna | Conformer + CTC, ONNX, streaming | assames | no disponible | other (gated) | Hugging Face, acceso restringido |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingue (incluye cobertura limitada de lenguas indias) | ventanas de 30 s | MIT | abierto |
| MMS (Meta) | wav2vec2 / CTC | mas de 1000 lenguas, incluido assames | no disponible | CC-BY-NC | abierto |
| IndicWav2Vec / modelos Indic | wav2vec2 / CTC | lenguas indias | no disponible | variable | abierto |

No se dispone de datos de rendimiento comparativo (WER) para Xuna, por lo que la comparacion se limita a caracteristicas estructurales. Whisper y MMS son alternativas generalistas; Xuna se diferencia por su especializacion en assames, el formato ONNX y el soporte de streaming.

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma (assames); no es un modelo multilingue.
- No hay datos publicos de WER ni de robustez ante ruido, acentos regionales o audio telefónico.
- Riesgo de alucinacion y errores de transcripcion inherente a los sistemas CTC, especialmente con audio de baja calidad o vocabulario tecnico.
- Licencia "other" con acceso gated: es imprescindible revisar los terminos en Hugging Face antes de cualquier uso comercial; las condiciones exactas no estan disponibles en la informacion proporcionada.
- El numero de descargas (3) y likes (0) indica un modelo muy reciente y con validacion comunitaria practicamente nula; conviene evaluarlo con datos propios antes de produccion.
- La etiqueta "custom_code" implica que la carga del modelo requiere codigo del repositorio; verificar su mantenimiento y compatibilidad con la version de ONNX Runtime usada.
- No se documentan sesgos especificos, pero un corpus de entrenamiento desconocido puede infrarepresentar variantes dialectales del assames.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axom-ai/axomai-speech-xuna
- Perfil del autor: https://huggingface.co/axom-ai
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
