# alphaedge-ai/whisper-large-v3-turbo-vie-16384

## Resumen

`whisper-large-v3-turbo-vie-16384` es una version recortada (trimmed) de `openai/whisper-large-v3-turbo`, publicada por el usuario `alphaedge-ai`, especializada en reconocimiento automatico del habla (ASR) en vietnamita. El modelo aplica la tecnica de trimming de vocabulario: reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens, lo que se traduce en una reduccion del 68,41% en el tamano del vocabulario y del 5,61% en el numero total de parametros (de 808.878.080 a 763.461.120).

El objetivo es mantener un rendimiento similar al modelo original en vietnamita con una huella de memoria menor, a costa de degradar el rendimiento en otros idiomas cuyos tokens se han eliminado. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 1,5 GB, y es compatible con la libreria `transformers` y con endpoints de inferencia.

Es relevante para desarrolladores que despliegan ASR en vietnamita en entornos con restricciones de memoria o latencia, ya que permite reducir el coste de almacenamiento y computo del modelo sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via transformers/bitsandbytes) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo, disenada para transcripcion de audio a texto con ventanas de 30 segundos y muestreo a 16 kHz. La modificacion respecto al modelo base consiste en el recorte del vocabulario del tokenizador a 16.384 tokens, seleccionados mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para conservar los tokens mas relevantes en vietnamita.

No se ha realizado un reentrenamiento completo del modelo: el proceso de trimming ajusta la matriz de embeddings y la capa de salida al nuevo vocabulario, manteniendo el resto de pesos del modelo original. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF o DPO en la documentacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en vietnamita.
- Traduccion de audio a texto (task `translate` heredada de Whisper, aunque el modelo esta optimizado para transcripcion).
- Procesamiento de audio a 16 kHz con ventanas de hasta 30 segundos por segmento.
- Integracion con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en vietnamita: el modelo procesa audio a 16 kHz y genera transcripciones con un coste de memoria reducido respecto a Whisper large-v3-turbo, adecuado para servidores con GPU modestas.
- Subtitulado automatico de contenido audiovisual en vietnamita: se integra en pipelines de transcripcion por segmentos de 30 segundos y reduce el tamano del modelo desplegado en produccion.
- Atencion al cliente por voz: permite transcribir llamadas en vietnamita en tiempo casi real con un modelo de 763 M de parametros que cabe en GPU de consumo.
- Generacion de actas y resumenes a partir de audio: la transcripcion sirve como entrada a un LLM posterior; el menor tamano del modelo libera VRAM para el modelo de lenguaje.
- Investigacion en ASR de bajo recurso: sirve como punto de partida para experimentos de trimming y evaluacion de vocabularios reducidos en vietnamita.
- Despliegue en dispositivos edge o entornos con RAM limitada: el recorte del 5,61% en parametros y del 68,41% en vocabulario reduce el peso en disco y en memoria frente al modelo original.
- Procesamiento por lotes de archivos de audio en vietnamita: compatible con pipelines de `transformers` y con endpoints de inferencia para ejecucion batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB (763 M de parametros).
- VRAM estimada en fp16/bf16: aproximadamente 1,5-2 GB.
- VRAM estimada con cuantizacion int8: aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo (GTX 1660, RTX 2060, RTX 3060 y superiores) en fp16.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia compatibles; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-vie-16384 | 763.461.120 | 16.384 | 30 s | apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 | 30 s | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | no disponible | no disponible | 30 s | apache-2.0 | Hugging Face |

El modelo trimado reduce parametros y vocabulario frente a `whisper-large-v3-turbo`, pero pierde cobertura multilingue al eliminar tokens de otros idiomas. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para vietnamita; el rendimiento en otros idiomas puede degradarse significativamente al haberse eliminado tokens de sus vocabularios.
- No se han publicado benchmarks que validen la calidad de transcripcion frente al modelo original.
- Riesgo de alucinacion en segmentos de audio con ruido, silencio o habla no vietnamita, comportamiento heredado de Whisper.
- La ventana de audio de 30 segundos obliga a segmentar audios largos, lo que puede introducir errores en los cortes.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `openai/whisper-large-v3-turbo`.
- El proceso de trimming puede introducir ligeras diferencias en la tokenizacion de nombres propios o terminos tecnicos en vietnamita.
- No se documenta soporte de cuantizacion oficial ni formatos GGUF/ONNX en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-vie-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
