# alphaedge-ai/whisper-large-v3-turbo-tgk-32768

## Resumen

`alphaedge-ai/whisper-large-v3-turbo-tgk-32768` es una version recortada (trimmed) de `openai/whisper-large-v3-turbo`, un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura encoder-decoder de Whisper. Lo publica el usuario `alphaedge-ai` y esta especializado en tayiko (codigo de idioma `tg`) mediante la reduccion del vocabulario del tokenizador de 51.865 a 32.768 tokens, lo que supone una reduccion del 36,82% en vocabulario y del 3,02% en numero de parametros (de 808.878.080 a 784.432.640).

El modelo resuelve el problema de desplegar ASR en tayiko con una huella de memoria menor que el modelo original, manteniendo un rendimiento esperado similar para ese idioma. Es relevante porque el tayiko es un idioma de bajos recursos con poca cobertura en modelos ASR generalistas, y la tecnica de trimming permite adaptar un modelo grande existente sin reentrenarlo desde cero. El repo ocupa 1,6 GB y se distribuye en formato safetensors con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder disenado para transcripcion y traduccion de voz, con entrada de audio a 16 kHz y ventana de 30 segundos. No se ha reentrenado: la adaptacion consiste en un recorte del vocabulario del tokenizador a 32.768 tokens, seleccionados mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Tras el recorte, los embeddings y la capa de salida se reducen en consecuencia, lo que explica la bajada de parametros.

La model card no detalla el numero de tokens de entrenamiento original, la composicion del dataset de Whisper ni si hubo tecnicas de alineacion como RLHF o DPO. La innovacion tecnica destacable es precisamente el metodo de trimming documentado en el blog de Hugging Face, que permite especializar un modelo ASR multilingue a un idioma concreto reduciendo el coste de memoria sin perder calidad esperada en ese idioma.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en tayiko.
- Traduccion de voz a texto segun la tarea configurada en Whisper (`transcribe` o `translate`), aunque la model card solo ejemplifica `transcribe`.
- Procesamiento de audio a 16 kHz con ventana de 30 segundos por segmento.
- Integracion con la libreria `transformers` mediante `pipeline("automatic-speech-recognition")`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en tayiko: el modelo convierte audio de 16 kHz en texto con un pipeline de `transformers`, adecuado para generar actas o subtitulos en un idioma con poca cobertura ASR.
- Subtitulado de contenido audiovisual en tayiko: se puede integrar en un flujo que segmenta el audio en bloques de 30 segundos y genera subtitulos con menor huella de memoria que el modelo original.
- Archivado y busqueda de grabaciones: transcripcion de archivos historicos en tayiko para indexarlos y hacerlos buscables, aprovechando el menor tamano del modelo para procesar lotes en hardware modesto.
- Atencion al cliente por voz en tayiko: transcripcion de llamadas para analisis de calidad o enrutamiento, con el modelo desplegado en un endpoint compatible.
- Investigacion linguistica: generacion de corpus transcritos en tayiko para estudios de fonetica o entrenamiento de modelos posteriores, gracias a la reduccion de vocabulario orientada a ese idioma.
- Prototipado de asistentes de voz locales: el modelo cabe en GPUs de consumo y permite pruebas rapidas de ASR en tayiko sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,6 GB en safetensors, por lo que la inferencia en precision completa ronda los 2-3 GB de VRAM; con cuantizacion a 8 bits o 4 bits puede bajar de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 ofrecen margen sobrado para procesar lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: `transformers` con `pipeline`, endpoints de inferencia de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-tgk-32768 | 784.432.640 | 30 s | tayiko | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | 30 s | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | 30 s | multilingue | Apache 2.0 | Hugging Face |

El modelo recortado reduce parametros y vocabulario respecto al original, a costa de perder cobertura en idiomas distintos del tayiko. Frente a `whisper-large-v3`, la comparativa de rendimiento no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en tayiko, por lo que el modelo puede degradarse en otros idiomas.
- No hay benchmarks publicados que confirmen el rendimiento real en tayiko frente al modelo original.
- Riesgo de alucinacion propio de Whisper en audio ruidoso o silencioso, no mitigado por el trimming.
- La ventana de audio de 30 segundos obliga a segmentar audios largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de mineria.
- El modelo tiene muy pocas descargas (34) y ningun like, lo que reduce la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-tgk-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
