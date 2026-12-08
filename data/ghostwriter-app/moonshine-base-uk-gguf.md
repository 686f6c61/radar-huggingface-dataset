# ghostwriter-app/moonshine-base-uk-gguf

## Resumen

moonshine-base-uk-gguf es la conversión a formato GGUF del modelo de reconocimiento automático de voz (ASR) UsefulSensors/moonshine-base-uk, un fine-tune de Moonshine base especializado en ucraniano. Lo publica el usuario ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ pensada para inferencia local eficiente. El modelo original lo desarrolla UsefulSensors a partir de la arquitectura Moonshine de Moonshine AI.

Se trata de un transformer encoder-decoder de 61,5 millones de parámetros que consume PCM crudo a 16 kHz mediante un stem de tres capas Conv1d, sin STFT ni banco de filtros mel, y emite únicamente la transcripción. Es un modelo monolingüe (ucraniano) sin traducción, sin detección de idioma y sin marcas de tiempo.

Su relevancia práctica radica en el tamaño reducido (77 MB en Q8_0) y en los tiempos de inferencia medidos: factor de tiempo real (RTF) de 69,65 en CPU y 66,17 en Metal sobre un Apple M4 Max, y de 17,38 en CPU y 26,79 en Vulkan sobre un Ryzen 4750U. Esto lo hace apto para transcripción local en hardware modesto, aunque su licencia restrictiva limita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Moonshine), stem Conv1d de 3 capas sobre PCM crudo a 16 kHz |
| Parametros totales | 61.513.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de generacion: 192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Moonshine AI Community License (licencia "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine: un encoder-decoder transformer de 62M de parámetros que procesa audio PCM crudo a 16 kHz a través de un stem de tres capas Conv1d, prescindiendo de STFT y de banco de filtros mel. Esta eleccion reduce el preprocesado y permite consumir la forma de onda directamente. La generacion es transcript-only, con decodificacion greedy, num_beams=1 y max_length=192, en linea con el generation_config original.

El fine-tune sobre ucraniano parte de Moonshine base y lo realiza UsefulSensors. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original esta generada automaticamente y no detalla estos extremos. La conversion a GGUF se realizo desde el commit upstream a52b2e9 (fijado el 2026-05-12) y se valido contra la referencia de transformers en el commit 90bf720 de transcribe.cpp.

## Capacidades

- Transcripcion de voz a texto en ucraniano a partir de audio PCM mono a 16 kHz.
- Procesamiento de audio sin preprocesado espectral (entrada de forma de onda directa).
- Salida de transcripcion sin marcas de tiempo (timestamps: none).
- Sin traduccion: no convierte entre idiomas, solo transcribe.
- Sin deteccion de idioma: asume ucraniano como entrada.
- Sin soporte de streaming (streaming: false).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni capacidades de agente.
- Capacidad multilingue limitada a un unico idioma.

## Casos de uso

- Transcripcion local de reuniones en ucraniano: el modelo procesa audio a 16 kHz mono y genera la transcripcion en un equipo de sobremesa, con un RTF de 17,38 en CPU de un Ryzen 4750U, lo que permite transcribir en tiempo real o mas rapido.
- Subtitulado de contenido audiovisual ucraniano: conversion previa con ffmpeg a WAV 16 kHz mono y transcripcion por lotes; la ausencia de marcas de tiempo exige alineacion posterior si se necesitan subtitulos sincronizados.
- Procesamiento en el dispositivo (edge): con 77 MB en Q8_0 y soporte Vulkan/Metal, puede integrarse en aplicaciones de escritorio o moviles sin conexion a la nube.
- Archivado y busqueda de grabaciones: transcripcion masiva de un corpus de audio ucraniano para indexacion textual, aprovechando el bajo coste computacional del modelo.
- Accesibilidad: generacion de texto a partir de voz para personas con discapacidad auditiva en contextos ucranianos, ejecutandose localmente.
- Investigacion en ASR de bajos recursos: base ligera para experimentos de fine-tune o evaluacion sobre ucraniano, con la advertencia de la licencia no comercial.
- Integracion en pipelines de C++: mediante transcribe.cpp y su CLI, se puede invocar desde scripts de automatizacion para transcribir lotes de WAV.

## Benchmarks y rendimiento

| Metrica | Q8_0 | F16 | F32 | Referencia Transformers F32 |
|---|---:|---:|---:|---:|
| WER FLEURS uk (%) | 14,38 | 14,49 | 14,49 | 14,51 |

Mediciones sobre el split completo de FLEURS ucraniano (750 enunciados), batch sizes 1 y 8, sin marcas de tiempo. La referencia de transformers se ejecuto en fp32 sobre MPS.

| Plataforma | RTF CPU | RTF GPU/acelerador |
|---|---:|---:|
| Apple M4 Max | 69,65 | 66,17 (Metal) |
| Ryzen 4750U | 17,38 | 26,79 (Vulkan) |

El RTF mide la relacion entre tiempo de audio y tiempo de proceso; valores superiores a 1 indican procesamiento mas rapido que tiempo real. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones (77 MB Q8_0, 132 MB F16, 248 MB F32); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Se beneficia de Metal (Apple Silicon) y Vulkan (AMD/Intel) segun las mediciones.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; tambien en Raspberry Pi si el soporte de transcribe.cpp lo permite (no confirmado).
- Opciones de despliegue: transcribe.cpp (CLI y libreria C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato GGUF aqui es especifico de transcribe.cpp.
- Latencia y throughput: RTF de 69,65 (CPU M4 Max), 66,17 (Metal M4 Max), 17,38 (CPU Ryzen 4750U) y 26,79 (Vulkan Ryzen 4750U). El throughput depende del hardware; con RTF de 17,38 en un portatil modesto se transcriben mas de 17 segundos de audio por segundo de proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS uk | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| moonshine-base-uk-gguf (este) | 61,5M | No disponible | 14,38-14,49% | Moonshine AI Community (no comercial sin registro) | GGUF en HF |
| UsefulSensors/moonshine-base-uk | 61,5M | No disponible | No publicado por el autor | Moonshine AI Community | Transformers en HF |
| Moonshine base (ingles) | 61,5M | No disponible | No disponible | MIT | HF / Moonshine AI |
| Whisper base (referencia generica) | 74M | 30 s de audio | No disponible para uk en esta ficha | MIT | HF / multiples |

La comparacion con Whisper base es orientativa: no se dispone de cifras de WER en ucraniano para ese modelo en la informacion proporcionada. Moonshine AI publica sus modelos en ingles y de streaming bajo licencia MIT, mientras que este fine-tune hereda la licencia comunitaria restrictiva.

## Limitaciones y advertencias

- Licencia Moonshine AI Community: uso gratuito solo para investigacion y fines no comerciales. El uso comercial exige registro con Moonshine AI y esta limitado a organizaciones con ingresos anuales inferiores a 1 millon de USD.
- Modelo monolingue: solo ucraniano; no traduce ni detecta idioma, por lo que audio en otro idioma producira transcripciones incorrectas.
- Sin marcas de tiempo: no apto para subtitulado sincronizado sin alineacion externa.
- Sin streaming: no soporta transcripcion incremental en tiempo real; requiere audio completo o segmentado manualmente.
- Riesgo de alucinacion en audio ruidoso o con acentos no representados en el entrenamiento; el WER de 14,38% en FLEURS indica un margen de error apreciable.
- No se dispone de informacion sobre sesgos demograficos o dialectales del fine-tune.
- Dependencia de transcribe.cpp: el GGUF no es compatible con llama.cpp ni con el ecosistema GGUF generico; requiere la herramienta especifica.
- La model card original esta generada automaticamente y carece de detalles sobre datos de entrenamiento, lo que dificulta evaluar su robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-base-uk-gguf
- Modelo base en Hugging Face: https://huggingface.co/UsefulSensors/moonshine-base-uk
- Commit upstream fijado: https://huggingface.co/UsefulSensors/moonshine-base-uk/commit/a52b2e9
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentacion de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Licencia Moonshine AI: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Paper de referencia (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
