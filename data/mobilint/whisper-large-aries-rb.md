# mobilint/whisper-large-aries-rb

## Resumen

El modelo `mobilint/whisper-large-aries-rb` es una compilación cuantizada de OpenAI Whisper large para la NPU Aries-RB de Mobilint. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint `openai/whisper-large` (commit `4ef9b41f`) que empaqueta los componentes encoder y decoder en ficheros `.mxq` que consume el runtime de la NPU, acompañados de `model.safetensors` como proxy y del código necesario para cargarlo desde PyTorch/Transformers con `trust_remote_code`.

Su relevancia está en que demuestra que un modelo ASR de un solo encoder-decoder transformer puede desplegarse con cuantización de 8 bits de pesos en una NPU edge, manteniendo la precisión del modelo float según los datos del autor: en Fleurs macro error rate baja de 0,1289 (float) a 0,1279 (NPU), y en el subconjunto en_us el WER pasa de 0,0446 a 0,0455 (retención ≈ 98 %). El tamaño total del repositorio es de 1,9 GB y los pesos completos ascienden a 66.960.640 parámetros, coherentes con el encoder-decoder de Whisper large.

Las limitaciones documentales son notables: la model card no declara idiomas soportados y no todos los detalles de la arquitectura privativa de la NPU son públicos. La licencia es Apache 2.0, heredada del upstream, y no otorga permisos adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large) compilado para NPU Aries-RB; módulos `.mxq` + proxy safetensors |
| Parámetros totales | 66.960.640 (según metadatos del Hub: 66.960.640) |
| Parámetros activos | No aplica (no MoE) |
| Longitud de contexto | 512 tokens en decoder (maxSequenceLength y maxCacheLength); maxCoreDataLength 128 |
| Tipos de cuantización | Pesos a 8 bits; activaciones a 8 o 16 bits según proyección; esquema `m3-hqsym-bcoff-head-floor` |
| Idiomas soportados | No disponible en la model card (heredados de Whisper large en el upstream) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxq` (encoder y decoder) + `model.safetensors` (proxy de carga) + `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

Whisper large sigue la arquitectura seq2seq de OpenAI: encoder y decoder transformer con atención por capas en el encoder y atención con memoria cruzada en el decoder. En esta release ambos componentes se compilan por separado para la NPU Aries-RB (`encoder.mxq` de 655.305.755 bytes y `decoder.mxq` de 960.099.314 bytes), con `target core` distinto para cada componente (`0:0:0` para encoder y `0:1:0` para decoder). El decoder emplea un esquema de inferencia `all` con batch 1 y modo core `single`.

La cuantización utiliza el esquema `m3-hqsym-bcoff-head-floor`. Todas las proyecciones se cuantizan a 8 bits los pesos; las activaciones son de 16 bits en `output`, `ffn.up`, `ffn.gate` y `ffn.down`, y de 8 bits en `query`, `key`, `value`, el head y el router (en el decoder). No hay overrides de bits por capa. El calibrado se realizó con el dataset `mobilint/whisper-large_CalibrationDataset` (commit `fb6d19`). El autor no indica datos de entrenamiento adicionales ni procesos de RLHF/DPO; estos datos provienen del modelo base `openai/whisper-large`.

No hay innovaciones de decodificación especulativa ni atención lineal descritas. El componente novedoso es la compilación para NPU y la distribución de un runtime Python específico (`transformers-mblt==0.1.0`).

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés y en los idiomas cubiertos por Whisper large.
- Transcripción y traducción de audio a tareas de secuencia a secuencia según el pipeline `automatic-speech-recognition`.
- Detección de actividad de voz y separación por segmento mediante los tokens especiales de Whisper.
- Manejo de audio en el preprocesado estándar de Whisper (mel spectrograma a 16 kHz).
- Ejecución en NPU Aries-RB con un flujo `AutoModelForSpeechSeq2Seq` y `AutoProcessor` tras instalar `transformers-mblt`.
- No hay soporte documentado de tool calling, agentes, función multimodal con imagen o audio generativo, ni modo «thinking».

## Casos de uso

- **Transcripción de voz en dispositivos edge con Aries-RB**: el modelo está compilado específicamente para la NPU Aries-RB con cuantización de 8 bits de pesos, por lo que se puede integrar en equipos con esa NPU para transcribir audio localmente sin GPU.
- **Subtitulado automático en tiempo cuasi real**: el decoder tiene ventana de 512 tokens y batch 1, adecuado para procesar segmentos cortos de audio y emitir transcripciones al vuelo en un fotograma de subtitulado.
- **Traducción hablada a inglés**: Whisper large soporta tareas de traducción de audio a texto en inglés; los valores de retención altos en Fleurs respaldan su uso en subtítulos traducidos.
- **Sistemas de actas y reuniones locales**: en una caja con NPU Aries-RB y almacenamiento local, procesar grabaciones en lotes de segmentos y guardar transcripciones sin enviar audio a la nube.
- **Búsqueda sobre audio grabado en archivo**: transcribir archivos de audio históricos y construir un índice de texto para búsqueda semántica posterior.
- **Control por voz en aplicaciones con NPU**: transcripción en el propio dispositivo para alimentar un downstream de comandos o intent classification, manteniendo privacidad del audio.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| Fleurs | `fleurs/fleurs-whisper-macro@1` | `test/first20-per-config-339` | 339 | Macro Error Rate | 0,1279 | 0,1289 | 100,72 % |
| Fleurs | `fleurs/fleurs-whisper-macro@1` | `test/en_us-all-647` | 647 | WER | 0,0455 | 0,0446 | 98,04 % |

La retención se calcula como NPU / float para accuracy o float / NPU para tasa de error. No se publican más resultados en la información disponible.

## Requisitos de hardware

- **VRAM / memoria de NPU**: la NPU objetivo es Aries-RB; el repositorio ocupa 1,9 GB, con `decoder.mxq` (~0,96 GB) y `encoder.mxq` (~0,66 GB) más el proxy safetensors de 267.842.816 bytes.
- **GPU recomendadas**: no se especifica una GPU CUDA; el modelo está compilado para NPU Aries-RB. En hardware x86 con GPU (A100, H100, RTX 4090) solo podrá ejecutarse el proxy safetensors si el runtime lo permite, lo que no garantiza la model card.
- **Consumer GPU**: no procede; el despliegue está pensado para la NPU Aries-RB.
- **Opciones de despliegue**: `transformers` con `transformers-mblt==0.1.0` y `trust_remote_code=True`; el runtime hace dispatch a la NPU Aries-RB. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| `mobilint/whisper-large-aries-rb` | 66,96 M (metadatos Hub) | 512 tokens (decoder) | Apache 2.0 | HF, NPU Aries-RB | Cuantizado 8 bits, compilado para NPU |
| `openai/whisper-large` | ≈ 1550 M (upstream) | 448 tokens (decoder) | MIT (Whisper) | HF, GPU/CPU | Modelo float de referencia |
| `openai/whisper-large-v3` | ≈ 1550 M | 448 tokens | MIT (Whisper) | HF | Versión posterior de Whisper large |

Advertencia: los 66.960.640 parámetros que reporta el Hub son un conteo de los tensores incluidos, inferior al de Whisper large float estándar (≈ 1550 M), lo que probablemente refleja cómo el Hub contabiliza los ficheros cuantizados/proxy. No se ofrecen datos comparativos de rendimiento frente a Whisper large-v3 en la información disponible.

## Limitaciones y advertencias

- La model card no declara la lista de idiomas soportados; hay que asumirla del upstream `openai/whisper-large`.
- Los benchmarks publicados son limitados: solo dos configuraciones de Fleurs (macro error rate y en_us WER). No hay datos de MMLU, HumanEval, GSM8K (no aplican a ASR) ni de otros idiomas.
- Dependencia obligatoria de `transformers-mblt==0.1.0` y del hardware Aries-RB; no está claro que el modelo funcione en GPU/CPU.
- Los pesos `.mxq` requieren el runtime de la NPU; el `model.safetensors` es un proxy y no un peso float regenerable sin herramientas adicionales.
- Licencia Apache 2.0 heredada; el autor aclara que no otorga derechos adicionales. No hay restricciones documentadas de uso comercial distintas de la licencia.
- Riesgo de alucinación de contenidos de audio silencioso o ruidoso, comportamientos conocidos en la familia Whisper; la model card no los cuantifica.
- Los datos de evaluación son pequeños (339 y 647 muestras) y sesgados al subset de Fleurs utilizado, por lo que la retención reportada no debe extrapolarse a otros dominios o idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/whisper-large-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-large
- Commit upstream: `openai/whisper-large@4ef9b41f0d4fe232daafdb5f76bb1dd8b23e01d7`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-large_CalibrationDataset
- Evaluación Fleurs macro: https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset
- Evaluación Fleurs en_us: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset
- Paquete PyPI: `transformers-mblt==0.1.0`
