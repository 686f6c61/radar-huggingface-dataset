# gbetche/fon-fastconformer-ctc-onnx

## Resumen

`fon-fastconformer-ctc-onnx` es un modelo de reconocimiento automático del habla (ASR) para fongbè (fon), una lengua del sur de Benín, desarrollado por Gbétché Tech. Se obtiene mediante ajuste fino del modelo inglés `nvidia/stt_en_fastconformer_ctc_large` sobre el corpus *J'aime Ma Langue* (JML-Hackathon-fon-asr-data) y se distribuye ya exportado a ONNX en cuantización INT8 para inferencia rápida en CPU con `sherpa-onnx`.

El modelo emplea la arquitectura FastConformer CTC de NVIDIA NeMo (`EncDecCTCModelBPE`) con un vocabulario BPE específico de fongbè de 256 tokens más el token `<blk>`. El checkpoint final corresponde a la época 17, con un WER de validación en FP32 del 19,47 % y métricas en INT8 sobre CPU de 22,14 % WER y 10,77 % CER.

Su relevancia radica en cubrir una lengua de bajos recursos con un artefacto de solo 131,3 MB que alcanza un factor de tiempo real (RTF) de 0,0371 (unas 27 veces más rápido que tiempo real) en CPU, lo que lo hace viable para despliegue en dispositivos modestos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer CTC (`EncDecCTCModelBPE`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio a 16 kHz mono) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | fongbè (fon) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) |
| Vocabulario | BPE de fongbè, 256 tokens + `<blk>` (257 en `tokens.txt`) |
| Tamano del modelo | 131,3 MB (`model.int8.onnx`) |
| Frecuencia de muestreo esperada | 16 kHz, mono |
| Libreria / runtime | NeMo (entrenamiento), `sherpa-onnx` (inferencia) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer CTC de NVIDIA NeMo, una variante del Conformer con downsampling agresivo del eje temporal que reduce el coste computacional manteniendo precisión en tareas ASR. La cabeza es CTC (Connectionist Temporal Classification) sobre tokens BPE, lo que permite decodificación greedy sin necesidad de un modelo de lenguaje externo.

El ajuste fino parte de `nvidia/stt_en_fastconformer_ctc_large` y se realiza sobre el corpus `JaimeMaLangue/JML-Hackathon-fon-asr-data` (J'aime Ma Langue / ASIN). El mejor checkpoint se selecciona en la época 17 con un WER de validación en FP32 del 19,47 %. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tras el ajuste, el modelo se exporta a ONNX y se cuantiza a INT8 para su uso con `sherpa-onnx`, que incrusta metadatos en el propio fichero ONNX.

## Capacidades

- Reconocimiento automático del habla en fongbè a partir de audio de 16 kHz en mono.
- Decodificación CTC greedy (`decoding_method="greedy_search"`) con `sherpa-onnx`.
- Inferencia offline (no streaming) mediante `OfflineRecognizer.from_nemo_ctc`.
- Ejecución en CPU con cuantización INT8 y RTF de 0,0371 (~27× tiempo real).
- Tokenización BPE específica de fongbè (256 tokens + `<blk>`).
- No soporta tool calling, agentes, visión, audio de salida ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe limitada al fongbè; no se declaran otros idiomas.

## Casos de uso

- Transcripción de audio en fongbè para archivado y documentación lingüística: el modelo convierte grabaciones de 16 kHz mono en texto BPE con un CER del 10,77 % en INT8, adecuado para corpus de investigación y preservación de la lengua.
- Subtitulado y transcripción de contenido audiovisual en fongbè: al ejecutarse en CPU con RTF de 0,0371, puede procesar horas de audio en minutos en un servidor sin GPU.
- Integración en aplicaciones móviles o embebidas: el artefacto de 131,3 MB en ONNX INT8 cabe en dispositivos con recursos limitados y se ejecuta con `sherpa-onnx` sin dependencias de CUDA.
- Asistentes de voz para servicios públicos en Benín: permite construir interfaces de voz en fongbè para consultas administrativas o sanitarias, con inferencia local y sin coste de GPU.
- Transcripción de llamadas o atención al cliente en fongbè: el modelo puede alimentar pipelines de post-procesado (búsqueda, análisis) sobre grabaciones de centros de atención.
- Evaluación y benchmarking de ASR en lenguas de bajos recursos: sirve como línea base reproducible (WER 22,14 %, CER 10,77 %) para comparar futuros ajustes finos sobre el mismo corpus JML.
- Generación de datos etiquetados para entrenamiento: transcripciones automáticas de audio no etiquetado que luego se revisan y se incorporan a corpus de fongbè.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Entorno |
|---|---|---|
| WER | 22,14 % | INT8, CPU |
| CER | 10,77 % | INT8, CPU |
| WER (validacion) | 19,47 % | FP32 |
| RTF | 0,0371 | INT8, CPU (~27× tiempo real) |

Dataset de evaluación: `JaimeMaLangue/JML-Hackathon-fon-asr-data`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU con ONNX INT8.
- Tamano en disco: 131,3 MB (`model.int8.onnx`) más `tokens.txt` y `metadata.json`.
- GPU recomendadas: no aplica; el runtime declarado es `sherpa-onnx` con `provider="cpu"`.
- Cabe en cualquier equipo consumer: portátiles, Raspberry Pi y dispositivos embebidos con CPU moderna.
- Opciones de despliegue: `sherpa-onnx` (Python, C++, Android, iOS, etc.) con `OfflineRecognizer.from_nemo_ctc`; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR CTC).
- Latencia y throughput: RTF de 0,0371 en CPU con `num_threads=4`, es decir, aproximadamente 27 veces más rápido que tiempo real.
- Formato de audio de entrada: WAV de 16 kHz, mono, en float32.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros modelos ASR para fongbè. Como referencia estructural, el modelo base `nvidia/stt_en_fastconformer_ctc_large` es un FastConformer CTC para inglés, pero no se han facilitado métricas de ese modelo en la información disponible para establecer una comparación cuantitativa.

| Modelo | Idioma | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gbetche/fon-fastconformer-ctc-onnx` | fongbè | FastConformer CTC (ONNX INT8) | Audio 16 kHz mono | CC-BY-4.0 | Hugging Face |
| `nvidia/stt_en_fastconformer_ctc_large` (base) | inglés | FastConformer CTC | Audio 16 kHz mono | CC-BY-4.0 | Hugging Face |
| Otros ASR para fongbè | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre el corpus JML, el modelo puede tener un rendimiento inferior en variedades dialectales, acentos o dominios no representados en ese dataset.
- Alucinación: como todo modelo CTC, puede producir transcripciones incorrectas o inventar tokens en audio ruidoso o fuera de dominio; el WER del 22,14 % implica aproximadamente uno de cada cinco tokens erróneos.
- Contexto e idioma: solo soporta fongbè; no está entrenado para otros idiomas ni para audio que no sea 16 kHz mono.
- Formato de audio: es necesario remuestrear a 16 kHz y convertir a mono antes de la inferencia.
- Licencia: CC-BY-4.0 permite uso comercial con atribución; es obligatorio acreditar al autor (Gbétché Tech) y al modelo base de NVIDIA.
- Runtime: depende de `sherpa-onnx`; no se declara compatibilidad con otros runtimes ASR como NeMo nativo en este repositorio (solo se distribuye el ONNX INT8).
- Métricas no verificadas: los valores de WER y CER están marcados como `verified: false` en el model-index.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gbetche/fon-fastconformer-ctc-onnx
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large
- Dataset de entrenamiento: https://huggingface.co/datasets/JaimeMaLangue/JML-Hackathon-fon-asr-data
- `sherpa-onnx`: https://github.com/k2-fsa/sherpa-onnx
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
