# HundredKicks/IndicWhisper-Medium-Marathi

## Resumen

IndicWhisper-Medium-Marathi es un ajuste fino (fine-tuning) del modelo Whisper Medium de OpenAI, publicado por el usuario HundredKicks en Hugging Face, orientado al reconocimiento automatico del habla (ASR) en marathi (`mr`), una lengua indoaria hablada principalmente en el estado indio de Maharashtra. El modelo parte de la arquitectura encoder-decoder de tipo transformer de Whisper, con aproximadamente 769 millones de parametros en su version Medium, y hereda la ventana de contexto de audio de 30 segundos propia de la familia Whisper.

La relevancia de este modelo radica en su especializacion: Whisper original esta entrenado de forma masiva y multilingue, pero su rendimiento en lenguas de bajos recursos como el marathi puede mejorarse mediante ajuste fino con datos especificos del idioma. Este checkpoint ofrece una alternativa ligera (1,5 GB en el repositorio) para tareas de transcripcion en marathi, con licencia MIT que permite uso comercial sin restricciones adicionales.

No obstante, la informacion publicada es muy limitada: la model card no incluye detalles sobre el dataset de entrenamiento, hiperparametros, metricas de evaluacion ni resultados de benchmarks, por lo que cualquier evaluacion debe realizarse de forma empirica por el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) |
| Parametros totales | Aproximadamente 769 millones (heredados de openai/whisper-medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (caracteristica de Whisper) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Marathi (`mr`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repo de 1,5 GB; probablemente safetensors/binarios, no especificado) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper Medium de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El encoder procesa espectrogramas Mel de audio de 30 segundos y el decoder genera tokens de texto de forma autoregresiva, con soporte nativo para tareas como transcripcion, traduccion y deteccion de idioma. La version Medium cuenta con 24 capas de encoder y 24 de decoder, con una dimension de modelo de 1024.

El proceso de ajuste fino se realizo sobre el checkpoint `openai/whisper-medium` con datos especificos del idioma marathi, segun indica la etiqueta `base_model:finetune:openai/whisper-medium`. Sin embargo, la model card no proporciona informacion sobre el numero de tokens de audio utilizados, la composicion del dataset, si se aplicaron tecnicas de regularizacion, aumento de datos o ajuste de hiperparametros, ni si hubo etapas de RLHF o DPO (poco habituales en modelos ASR). Tampoco se documenta si se congelaron capas o se ajusto el modelo completo.

## Capacidades

- Reconocimiento automatico del habla en marathi, con transcripcion de audio a texto.
- Procesamiento de audio en ventanas de 30 segundos, con capacidad de manejar grabaciones mas largas mediante segmentacion.
- Hereda las capacidades multilingues del modelo base, aunque el ajuste fino puede haber especializado el modelo hacia el marathi y degradado su rendimiento en otros idiomas.
- Soporte de transcripcion con marcas de tiempo a nivel de segmento (caracteristica estandar de Whisper).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, ya que no son capacidades propias de un modelo ASR.
- No se documenta modo de pensamiento (thinking mode) ni capacidades de vision o audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y entrevistas en marathi: el modelo puede convertir grabaciones de audio en texto para actas, subtitulos o busquedas posteriores, aprovechando la ventana de 30 segundos y la segmentacion automatica de Whisper.
- Generacion de subtitulos para contenido audiovisual en marathi: integrado en pipelines de postproduccion, permite generar subtitulos con marcas de tiempo para videos, cursos o material educativo.
- Atencion al cliente en marathi: transcripcion de llamadas o mensajes de voz para su posterior analisis, clasificacion o respuesta automatizada en centros de contacto que operen en este idioma.
- Accesibilidad para personas con discapacidad auditiva: conversion de audio en marathi a texto en tiempo casi real para aplicaciones de accesibilidad en movil o escritorio.
- Archivado y digitalizacion de contenido oral: transcripcion de archivos historicos, entrevistas etnograficas o grabaciones de radio en marathi para su indexacion y consulta.
- Analisis de opinion y mineria de datos en audio: transcripcion de encuestas telefonicas o llamadas de soporte en marathi para alimentar sistemas de analitica de sentimiento o topicos.
- Integracion en asistentes de voz locales: como componente ASR en un pipeline de asistente conversacional en marathi, combinado con un LLM para la generacion de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como WER (Word Error Rate) o CER (Character Error Rate) sobre conjuntos de evaluacion en marathi, ni comparaciones con el modelo base o con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en precision fp16 para los 769 millones de parametros, mas el overhead de activaciones y buffers de audio (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para inferencia en fp16; tarjetas con 8 GB o mas de VRAM pueden ejecutar el modelo en fp16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4080 o superiores; en GPUs con 6-8 GB puede requerir cuantizacion o precision reducida.
- Opciones de despliegue: transformers (PyTorch), faster-whisper (CTranslate2) para mayor eficiencia, whisper.cpp para CPU, y servidores como vLLM no aplican directamente a Whisper pero existen integraciones con TGI para modelos de audio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la implementacion (faster-whisper suele ofrecer mejor throughput que la implementacion original de transformers).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicWhisper-Medium-Marathi | ~769 M | 30 s audio | Marathi | MIT | Hugging Face (27 descargas) |
| openai/whisper-medium | ~769 M | 30 s audio | Multilingue (99 idiomas) | MIT | Hugging Face, muy popular |
| openai/whisper-small | ~244 M | 30 s audio | Multilingue | MIT | Hugging Face |
| AI4Bharat IndicWhisper (familia) | Variable | 30 s audio | Lenguas indias | MIT/Apache (segun variante) | Hugging Face |

El modelo comparado mas directo es `openai/whisper-medium`, del que deriva. La diferencia principal es la especializacion en marathi, que previsiblemente mejora el WER en este idioma a costa de un posible deterioro en otros. Frente a `whisper-small`, este modelo ofrece mayor capacidad (769 M vs 244 M) pero mayor coste computacional. La familia IndicWhisper de AI4Bharat es la alternativa mas cercana en cuanto a especializacion en lenguas indias, aunque no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste fino sobre Whisper, puede heredar sesgos del modelo base en cuanto a acentos, genero o variedades dialectales del marathi.
- Riesgo de alucinacion: Whisper es conocido por generar texto inventado en segmentos de silencio o ruido, especialmente en lenguas de bajos recursos; este riesgo persiste en el ajuste fino.
- Limitaciones de contexto o idioma: el modelo esta especializado en marathi y su rendimiento en otros idiomas no esta garantizado; la ventana de 30 segundos limita el procesamiento de audio largo sin segmentacion previa.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion sin restricciones significativas, siempre que se incluya el aviso de copyright.
- Caveats para produccion: no hay documentacion sobre el dataset de entrenamiento, lo que dificulta evaluar la cobertura de dominios (conversacional, formal, ruido de fondo); no se han publicado metricas de calidad; el numero de descargas (27) y likes (0) sugiere que el modelo no ha sido ampliamente validado por la comunidad; se recomienda evaluar con un conjunto de prueba propio antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HundredKicks/IndicWhisper-Medium-Marathi
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- faster-whisper (implementacion eficiente): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp (implementacion en C/C++): https://github.com/ggerganov/whisper.cpp
