# DryIcedMatcha/speak-no-blocks-nb-whisper

## Resumen

Este repositorio contiene los modelos de reconocimiento automatico del habla NB-Whisper de la Biblioteca Nacional de Noruega (NbAiLab), en sus variantes base y small, convertidos al formato ONNX que consume sherpa-onnx mediante su configuracion `OfflineWhisperModelConfig` (encoder y decoder con caches de atencion cruzada) y cuantizados a int8. La conversion la firma el usuario DryIcedMatcha y esta pensada originalmente para el mod de Minecraft "Speak No Blocks", aunque los ficheros no tienen nada especifico del mod y cualquier aplicacion basada en sherpa-onnx puede utilizarlos.

NB-Whisper es un ajuste fino de OpenAI Whisper sobre corpus noruegos, y estos ONNX heredan esa arquitectura transformer encoder-decoder con atencion cruzada. El repositorio incluye dos carpetas: `base/` (161 MB en total, encoder de 29 MB y decoder de 131 MB) y `small/` (375 MB en total, encoder de 112 MB y decoder de 262 MB), ambas con pesos cuantizados dinamicamente a int8 en las operaciones MatMul.

Su relevancia practica es que permite ejecutar ASR noruego en entornos sin GPU y con dependencias minimas, algo util para aplicaciones de escritorio, juegos o dispositivos embebidos. El modelo solo transcribe a noruego (bokmal/nynorsk) incluso cuando la entrada es ingles, por lo que no sustituye a un modelo ingles si se necesita texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX con caches de atencion cruzada |
| Parametros totales | no disponible (variantes base y small de Whisper; el repositorio no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; el repositorio no la especifica) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de pesos MatMul con `onnxruntime.quantization.quantize_dynamic`) |
| Idiomas soportados | noruego (no, nb, nn); transcribe ingles a noruego, no a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `tokens.txt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OpenAI Whisper: un transformer encoder-decoder con atencion cruzada que procesa espectrogramas Mel y genera tokens de texto. NB-Whisper es un ajuste fino de ese modelo realizado por el AI-Lab de la Biblioteca Nacional de Noruega sobre datos noruegos, incluyendo subtitulos traducidos, lo que explica que con `language=no` transcriba tambien habla inglesa vertiendola al noruego.

Estos ficheros no se han reentrenado: son una conversion de los pesos originales de `NbAiLab/nb-whisper-base` (commit `2ab372b6baa181a22f54f18030cae3703402c59e`) y `NbAiLab/nb-whisper-small` (commit `e9bb5cb83cb74c96239fd506163aa97cff2fce4c`). El proceso consistio en renombrar los tensores de `model.safetensors` al layout de checkpoint de OpenAI Whisper, validar cada tensor contra `whisper.model.Whisper`, exportar encoder y decoder con el script `export-onnx.py` de sherpa-onnx (tag v2.0.2) aplicando un parche menor, y cuantizar a int8. El entorno de conversion fue Python 3.12, torch 2.7.1 (CPU), openai-whisper, onnx 1.18 y onnxruntime 1.32. Se incluyen sumas de verificacion en `SHA256SUMS`. No se documentan datos de entrenamiento adicionales, RLHF ni innovaciones de decodificacion mas alla del propio Whisper.

## Capacidades

- Transcripcion de voz a texto en noruego (bokmal y nynorsk) con reconocimiento automatico del habla offline.
- Procesamiento de audio en ficheros WAV mediante la CLI `sherpa-onnx-offline` o la API de sherpa-onnx.
- Traduccion implicita de habla inglesa a texto noruego cuando se fija `language=no`.
- Inferencia en CPU sin GPU, gracias a los pesos int8 y al runtime ONNX.
- Integracion sencilla en aplicaciones de escritorio, juegos y sistemas embebidos a traves de sherpa-onnx.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado de contenido audiovisual noruego: el modelo transcribe audio WAV a texto noruego en local, adecuado para generar subtitulos de videos o podcasts sin enviar datos a servicios en la nube.
- Accesibilidad en aplicaciones de escritorio: integrar la CLI o la API de sherpa-onnx para dictado por voz en noruego dentro de herramientas ofimaticas o editores.
- Transcripcion en juegos y mods: es el caso original de "Speak No Blocks", donde se ejecuta junto a NVIDIA Parakeet para que los jugadores hablen noruego e ingles; cualquier mod o juego con sherpa-onnx embebido puede reutilizar los ficheros.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX int8, permite transcribir grandes volumenes de audio en maquinas CPU, reduciendo costes frente a despliegues con GPU.
- Investigacion en ASR de bajo recursos: sirve como referencia reproducible para comparar variantes base y small de NB-Whisper en tareas noruegas con un runtime ligero.
- Prototipado rapido de asistentes de voz locales: la variante base (161 MB) cabe en dispositivos con poca memoria y permite validar pipelines de voz a texto antes de escalar a modelos mayores.
- Archivado y busqueda de material oral: transcribir entrevistas o grabaciones en noruego para indexarlas y hacerlas consultables por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a las model cards originales de NbAiLab para resultados de evaluacion y limitaciones.

## Requisitos de hardware

- VRAM: no aplica en el caso tipico; la inferencia se ejecuta en CPU con ONNX Runtime. En GPU, el consumo seria minimo (menos de 1 GB para la variante small en int8), aunque el repositorio no documenta despliegue con CUDA.
- GPU recomendadas: no disponibles; el flujo documentado es CPU.
- GPU de consumo: irrelevante para el uso previsto; el modelo esta disenado para ejecutarse sin GPU.
- Tamano en disco y memoria: base ocupa 161 MB (encoder 29 MB, decoder 131 MB) y small 375 MB (encoder 112 MB, decoder 262 MB); la RAM necesaria es del orden de esas cifras mas el overhead del runtime.
- Opciones de despliegue: sherpa-onnx (CLI `sherpa-onnx-offline` o API), con ONNX Runtime como backend. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este repositorio (NB-Whisper base/small int8 ONNX) | no disponible | no disponible | noruego (no, nb, nn) | Apache 2.0 | ONNX int8 |
| NbAiLab/nb-whisper-base (original) | no disponible | no disponible | noruego | Apache 2.0 | safetensors |
| NbAiLab/nb-whisper-small (original) | no disponible | no disponible | noruego | Apache 2.0 | safetensors |
| OpenAI Whisper (base/small) | no disponible | no disponible | multilingue | MIT | PyTorch/safetensors |

La diferencia principal frente a los originales de NbAiLab es el formato: estos ficheros son ONNX int8 listos para sherpa-onnx, mientras que los originales requieren PyTorch y el pipeline de Hugging Face. Frente a Whisper de OpenAI, NB-Whisper esta especializado en noruego y traduce habla inglesa al noruego en lugar de transcribirla en ingles.

## Limitaciones y advertencias

- Solo produce texto en noruego: con `language=no` transcribe habla inglesa vertiendola al noruego, por lo que no sirve si se necesita salida en ingles.
- Es una conversion no oficial; para evaluacion y limitaciones reales hay que consultar las model cards de NbAiLab.
- La cuantizacion int8 puede degradar ligeramente la precision respecto a los pesos originales en float; no se documenta la magnitud de esa perdida.
- Riesgo de alucinacion y errores en audio con ruido, acentos no noruegos o vocabulario tecnico, inherente a los modelos Whisper.
- No se documentan sesgos especificos; al entrenarse con subtitulos traducidos, puede reflejar sesgos de ese corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un ajuste de Whisper (MIT) y el script de exportacion pertenece a k2-fsa/sherpa-onnx (Apache 2.0); conviene mantener la atribucion.
- El repositorio no tiene descargas ni likes y fue creado en 2026, por lo que carece de validacion comunitaria; verificar los checksums de `SHA256SUMS` antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DryIcedMatcha/speak-no-blocks-nb-whisper
- Modelo base original: https://huggingface.co/NbAiLab/nb-whisper-base
- Modelo small original: https://huggingface.co/NbAiLab/nb-whisper-small
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
