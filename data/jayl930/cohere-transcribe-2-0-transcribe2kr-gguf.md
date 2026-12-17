# Jayl930/cohere-transcribe-2.0-transcribe2kr-GGUF

## Resumen

Cohere Transcribe 2.0 GGUF (transcribe2kr) es una conversión a formato GGUF de los modelos de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0 (2B) y cohere-transcribe-2.0-nano (450M), realizada por el usuario Jayl930 para el motor transcribe2kr.cpp, un fork de transcribe2.cpp. El modelo resuelve transcripción de audio a texto en coreano con una arquitectura de tipo conformer (encoder convolucional + bloques de atención) y está pensado para ejecución local en CPU, GPU y Apple Neural Engine.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada en 8 bits (Q8_0) de un modelo ASR de Cohere, con un CER de 2,46 % en FLEURS Korean (2B) y 3,13 % (Nano), prácticamente idéntico al checkpoint original en PyTorch fp32 (2,48 % y 3,09 %). El repo ocupa 4,6 GB e incluye pesos GGUF, un encoder Core ML opcional para Apple Silicon y scripts de conversión. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder convolucional + atención), modelo ASR |
| Parametros totales | 455.945.095 (variante Nano, según metadatos del Hub); variante 2B no disponible en metadatos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, per channel) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v2 (formato `cohere_asr_v2.t2`), más Core ML para el encoder (opcional) |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2.0, un sistema ASR con encoder de tipo conformer (bloques convolucionales con BatchNorm plegada en las convoluciones durante la conversión) y decoder de transcripción. La conversión a GGUF renombra y fusiona tensores, incrusta el filtro mel y el tokenizador en el archivo, y cuantiza a Q8_0 mediante `transcribe2-quantize`. El encoder Core ML opcional compila los bloques conformer del modelo 2B para ejecutarse en el Neural Engine de Apple Silicon (macOS 15), dejando el resto de la inferencia en GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el checkpoint original. La model card del autor de la conversión no detalla estos datos. La innovación destacable es la conversión a GGUF compatible exclusivamente con transcribe2kr.cpp y transcribe2.cpp (otros motores GGUF no pueden cargar estos archivos por diferencias de layout), junto con la opción de aceleración por Neural Engine.

## Capacidades

- Transcripción de audio a texto en coreano (ASR).
- Soporte de VAD (detección de actividad de voz) mediante Silero VAD v6 en formato GGUF.
- Salida en JSON (`-ojson`) y modo de guarda (`--guard`) con límite de tokens por segundo (`--max-tps 8`).
- Procesamiento de archivos de audio como `.m4a`.
- Ejecución local en CPU, GPU y Apple Neural Engine (encoder Core ML opcional).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni multilingüismo más allá del coreano.

## Casos de uso

- Transcripción de reuniones en coreano: el CLI acepta archivos `.m4a` y produce JSON con marcas de tiempo, usando VAD para segmentar el audio y `--max-tps` para controlar la velocidad de generación.
- Subtitulado de contenido audiovisual en coreano: la salida JSON facilita la integración en pipelines de postproducción para generar subtítulos con precisión de 2,46 % CER en FLEURS Korean.
- Investigación en ASR de bajo recurso: el modelo Nano (450M, 0,49 GB en Q8_0) permite experimentar en equipos modestos con una degradación mínima (3,13 % CER frente a 2,48 % del 2B).
- Despliegue en Apple Silicon: el encoder Core ML opcional ejecuta los bloques conformer en el Neural Engine, reduciendo la carga de la GPU en Mac con macOS 15.
- Integración en aplicaciones de transcripción local: el C API (`t2_context_params.coreml_encoder`) permite incrustar el motor en aplicaciones nativas sin dependencia de servicios en la nube.
- Evaluación comparativa de cuantización: los archivos Q8_0 con SHA-256 documentados permiten reproducir benchmarks de CER frente al checkpoint fp32 original.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado | Referencia |
|---|---|---|---|
| FLEURS Korean (100 clips), CER | 2B Q8_0 | 2,46 % | PyTorch fp32: 2,48 % |
| FLEURS Korean (100 clips), CER | Nano Q8_0 | 3,13 % | PyTorch fp32: 3,09 % |
| FLEURS Korean (382 clips), CER | 2B Q8_0 + Core ML encoder | 2,25 % | Sin Core ML: 2,25 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada: 2B Q8_0 ocupa 2,30 GB en disco; Nano Q8_0 ocupa 0,49 GB. La VRAM de inferencia será ligeramente superior al tamaño del archivo por buffers de activación (no disponible el dato exacto).
- GPU recomendadas: no especificadas en la información disponible; el modelo está diseñado para ejecución local en CPU, GPU y Apple Neural Engine.
- Cabe en GPU consumer: sí, ambas variantes (2,30 GB y 0,49 GB) caben en GPUs consumer con 4 GB o más de VRAM.
- Opciones de despliegue: transcribe2kr.cpp (CLI `transcribe2-cli`) y transcribe2.cpp; otros motores GGUF (llama.cpp, Ollama, vLLM, TGI) no son compatibles por diferencias de layout.
- Latencia y throughput: no disponibles; el CLI permite limitar a 8 tokens por segundo con `--max-tps 8`.
- Aceleración opcional: encoder Core ML (1,79 GB) para Apple Neural Engine en Apple Silicon con macOS 15; la preparación inicial tarda aproximadamente un minuto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS Korean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 GGUF (2B Q8_0) | ~2B | No disponible | 2,46 % | Apache 2.0 | GGUF para transcribe2kr.cpp |
| Cohere Transcribe 2.0 Nano GGUF (450M Q8_0) | 455.945.095 | No disponible | 3,13 % | Apache 2.0 | GGUF para transcribe2kr.cpp |
| Cohere Transcribe 2.0 original (PyTorch fp32) | No disponible | No disponible | 2,48 % | Apache 2.0 | Hugging Face (CohereLabs) |
| Cohere Transcribe 2.0 Nano original (PyTorch fp32) | No disponible | No disponible | 3,09 % | Apache 2.0 | Hugging Face (CohereLabs) |

No se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano (`language: ko`); no hay soporte multilingüe documentado.
- Los archivos GGUF son exclusivos de transcribe2kr.cpp y transcribe2.cpp; otros motores GGUF no pueden cargarlos.
- Las transcripciones con el encoder Core ML no siempre son idénticas a las generadas por GPU.
- El encoder Core ML requiere Apple Silicon y macOS 15, y su preparación inicial tarda aproximadamente un minuto.
- Riesgo de alucinación en segmentos de audio con ruido o silencios largos; se recomienda usar VAD (`--vad-model assets/silero-vad-v6.gguf`) y `--guard`.
- Los pesos son versiones modificadas de los originales (tensores renombrados y fusionados, BatchNorm plegada, cuantización Q8_0); no están afiliados ni respaldados por Cohere.
- No se dispone de información sobre sesgos del modelo ni sobre limitaciones de longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero las marcas "Cohere" y "Transcribe" pertenecen a sus titulares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jayl930/cohere-transcribe-2.0-transcribe2kr-GGUF
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor transcribe2kr.cpp: https://github.com/jayl930/transcribe2kr.cpp
- Motor upstream transcribe2.cpp: https://github.com/hydai/transcribe2.cpp
