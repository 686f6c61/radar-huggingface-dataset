# DictionLabs/kb-whisper-small

## Resumen

KB-Whisper Small es un modelo de reconocimiento automatico del habla (ASR) especializado en sueco, desarrollado por la Biblioteca Nacional de Suecia (KBLab) y published bajo el identificador DictionLabs/kb-whisper-small. Se trata de un ajuste fino (finetune) del modelo openai/whisper-small, entrenado sobre mas de 50.000 horas de audio en sueco procedentes del corpus KBLab/rixvox-v2.

El modelo resuelve un problema concreto: el rendimiento deficiente de los modelos Whisper de OpenAI sobre sueco. Segun la model card, kb-whisper-small alcanza un WER de 7,3 en FLEURS, 6,4 en CommonVoice y 6,6 en NST, superando a openai/whisper-large-v3 (un modelo seis veces mayor) en el mismo idioma. Este salto de rendimiento, junto con su tamano reducido (281,6 millones de parametros), lo convierte en una opcion eficiente para despliegues de transcripcion en sueco con requisitos moderados de hardware.

La arquitectura es la de Whisper (encoder-decoder transformer con atencion, procesamiento de audio en ventanas de 30 segundos), y el modelo se distribuye en multiples formatos (Hugging Face, GGML/whisper.cpp, ONNX y CTranslate2) para facilitar su integracion en distintos entornos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, basado en openai/whisper-small) |
| Parametros totales | 281.567.232 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventanas de audio de 30 segundos en inferencia estandar) |
| Tipos de cuantizacion | no disponible de forma explicita; los checkpoints CTranslate2 permiten float16 e int8 |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGML (whisper.cpp), ONNX, CTranslate2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante small: un encoder que procesa espectrogramas de audio y un decoder autoregresivo que genera tokens de texto, con atencion encoder-decoder y ventanas de 30 segundos. Sobre esta base, KBLab realizo un ajuste fino supervisado con mas de 50.000 horas de audio en sueco procedente del dataset KBLab/rixvox-v2, orientado a transcripcion.

La model card documenta dos fases de entrenamiento (stage 1 y stage 2, siendo stage 2 el predeterminado). Ademas, desde mayo de 2025 existen dos variantes de stage 2 con estilos de transcripcion diferenciados: `revision="subtitle"` (estilo mas condensado) y `revision="strict"` (estilo mas literal o verbatim), lo que permite ajustar la verbosidad de la salida segun el caso de uso. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Transcripcion de audio a texto en sueco (tarea `transcribe` y deteccion/forzado de idioma `sv`).
- Generacion de marcas de tiempo (timestamps) a nivel de segmento mediante `return_timestamps=True`.
- Marcas de tiempo a nivel de palabra mediante integracion con WhisperX y el modelo de alineacion KBLab/wav2vec2-large-voxrex-swedish.
- Tres estilos de transcripcion seleccionables mediante revision: Subtitle (menos verboso), Stage 2 (por defecto) y Strict (mas verbatim).
- Compatibilidad con multiples motores de inferencia: transformers, faster-whisper (CTranslate2), whisper.cpp (GGML), ONNX y WhisperX.
- Procesamiento por chunking de audio largo (`chunk_length_s=30`) para transcribir ficheros de duracion extensa.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio multitarea en la informacion disponible.

## Casos de uso

- Transcripcion de archivos de archivo historico de la Biblioteca Nacional de Suecia: el modelo se entrenó sobre corpus suecos y procesa audio de archivo convertido a WAV mono 16 kHz con chunking de 30 segundos, reduciendo errores sobre material real en sueco frente a modelos genericos.
- Subtitulado automatico de video en sueco: usando la revision `subtitle` y `return_timestamps=True` se obtienen segmentos temporizados con texto condensado adecuado para subtitulos.
- Generacion de transcripciones literales para investigacion linguistica: la revision `strict` produce salida verbatim util para corpus orales y analisis de habla.
- Alineacion a nivel de palabra para edicion o busqueda: combinado con WhisperX y wav2vec2-large-voxrex-swedish se obtienen timestamps precisos por palabra para sincronizar transcripciones con audio.
- Asistente o servicio de atencion al cliente en sueco: integrado en un pipeline con faster-whisper y CTranslate2 en GPU para transcripcion en tiempo real de llamadas, aprovechando su reducido tamano para baja latencia.
- Pipeline de transcripcion embebida en CPU: mediante cuantizacion GGML con whisper.cpp o CTranslate2 en int8 puede ejecutarse en entornos sin GPU para transcripcion por lotes.
- Procesamiento de podcasts y reuniones en sueco: el chunking de 30 segundos y el soporte en faster-whisper permiten transcribir horas de audio de forma eficiente con `condition_on_previous_text=False` para reducir alucinaciones.

## Benchmarks y rendimiento

La model card publica resultados de WER comparando los modelos KBLab con las versiones equivalentes de OpenAI. Los datos para kb-whisper-small son:

| Modelo | FLEURS | CommonVoice | NST |
|---|---|---|---|
| kb-whisper-small (KBLab) | 7,3 | 6,4 | 6,6 |
| openai/whisper-small | 20,6 | 26,4 | 26,4 |
| openai/whisper-large-v3 | 7,8 | 9,5 | 11,3 |

Segun la model card, kb-whisper-small supera a openai/whisper-large-v3 en las tres metricas pese a ser aproximadamente seis veces mas pequeno. No se publican resultados de otros benchmarks (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el modelo small (281,6 M parametros) ocupa ~0,6 GB en el repositorio; en inferencia con float16 requiere aproximadamente 1 GB de VRAM, y con int8 en CTranslate2 alrededor de 0,5 GB. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente (por ejemplo RTX 3050, RTX 4060 o superiores). A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU moderna; tambien es viable en CPU.
- Opciones de despliegue: transformers (`AutoModelForSpeechSeq2Seq` + `pipeline`), faster-whisper (CTranslate2, float16 o int8), whisper.cpp (GGML), ONNX y WhisperX.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cuantizacion int8 con faster-whisper se recomienda en la model card cuando el uso de memoria GPU es limitado.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | FLEURS WER | CommonVoice WER | NST WER | Licencia |
|---|---|---|---|---|---|---|
| DictionLabs/kb-whisper-small | 281,6 M | sv | 7,3 | 6,4 | 6,6 | Apache-2.0 |
| openai/whisper-small | ~244 M | multilingue | 20,6 | 26,4 | 26,4 | Apache-2.0 |
| openai/whisper-large-v3 | ~1.550 M | multilingue | 7,8 | 9,5 | 11,3 | Apache-2.0 |

Nota: los datos de openai/whisper-small y whisper-large-v3 corresponden a los resultados publicados por KBLab en la model card para los benchmarks en sueco. La longitud de contexto y otros parametros de los modelos comparables no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Modelo mono-idioma: entrenado y evaluado solo para sueco (sv); no se garantiza un rendimiento correcto en otros idiomas.
- Riesgo de alucinacion: la model card recomienda usar `condition_on_previous_text=False` en faster-whisper para reducir alucinaciones cuando no se usan prompts.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero el modelo se entrena sobre un corpus especifico (KBLab/rixvox-v2) cuya composicion no se detalla.
- Estilos de transcripcion: la verbosidad varia entre las revisiones Subtitle, Stage 2 y Strict; es necesario seleccionar la adecuada para cada caso de uso.
- Licencia Apache-2.0: permite uso comercial y modificacion sin restricciones adicionales indicadas, siempre que se cumplan las condiciones de atribucion de la licencia.
- Para produccion: es necesaria la conversion a mono 16 kHz y el manejo de audio largo mediante chunking; la ausencia de timestamps por palabra nativos requiere WhisperX o herramientas adicionales.
- El identificador del repositorio (DictionLabs/kb-whisper-small) difiere del referenciado en la model card (KBLab/kb-whisper-small), lo que debe tenerse en cuenta al resolver dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/kb-whisper-small
- Versiones relacionadas (KBLab): https://huggingface.co/KBLab/kb-whisper-tiny, https://huggingface.co/KBLab/kb-whisper-base, https://huggingface.co/KBLab/kb-whisper-small, https://huggingface.co/KBLab/kb-whisper-medium, https://huggingface.co/KBLab/kb-whisper-large
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/KBLab/rixvox-v2
- Paper (arXiv): arxiv:2505.17538
- Benchmarks referenciados: FLEURS (https://huggingface.co/datasets/google/fleurs), CommonVoice (https://huggingface.co/datasets/mozilla-foundation/common_voice_16_1), NST (https://www.nb.no/sprakbanken/en/resource-catalogue/oai-nb-no-sbr-56/)
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- WhisperX: https://github.com/m-bain/whisperX
- Modelo de alineacion: https://huggingface.co/KBLab/wav2vec2-large-voxrex-swedish
