# mlboydaisuke/whisper-large-v3-turbo-onnxruntime-genai-fp32

## Resumen

whisper-large-v3-turbo-onnxruntime-genai-fp32 es una exportación del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3-turbo al formato ONNX Runtime GenAI, publicada por el usuario mlboydaisuke. El modelo base, desarrollado por OpenAI, es la variante "turbo" de Whisper large-v3, una arquitectura transformer encoder-decoder optimizada para transcripción multilingüe con un número reducido de capas en el decodificador. Esta exportación concreta convierte los pesos a fp32 (partiendo del checkpoint original en fp16) y los empaqueta como grafos ONNX (encoder.onnx, decoder.onnx) con su configuración genai_config.json, tokenizer y procesador de audio, listos para ejecutarse con la librería onnxruntime-genai 0.19.0.

La relevancia de esta ficha radica en que permite ejecutar Whisper large-v3-turbo en Windows sobre CPU (y parcialmente sobre GPU Intel vía OpenVINO) sin depender de PyTorch, con un rendimiento medido por el autor sobre 150 clips de FLEURS: WER de 5,22 % en inglés, CER de 9,16 % en chino mandarín y CER de 3,79 % en japonés, con un RTF de 0,341 en CPU. El autor documenta además un parche necesario para que el builder oficial de ONNX Runtime GenAI 0.19.0 pueda exportar correctamente este modelo, dado un desajuste entre el número de capas del encoder (32) y del decodificador (4) en whisper-large-v3-turbo.

El repositorio ocupa 3,5 GB y se distribuye bajo licencia MIT. No se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de despliegue: la relación con el modelo base es de cuantización/exportación según los metadatos del Hub, aunque el autor aclara que los pesos son fp32 sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a grafos ONNX (encoder.onnx, decoder.onnx) para ONNX Runtime GenAI |
| Parametros totales | no disponible (el modelo base whisper-large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 s; max_length de decodificacion configurado a 448 tokens en el ejemplo del autor) |
| Tipos de cuantizacion | fp32 (esta exportacion); existe una exportacion fp16 para CUDA del mismo autor |
| Idiomas soportados | no disponibles en la metadata del repo; el modelo base Whisper large-v3-turbo es multilingue (el autor evalua en, zh y ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx y ficheros de pesos asociados), mas genai_config.json, tokenizer y config del procesador de audio |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder para ASR. La variante "turbo" reduce el número de capas del decodificador a 4 (frente a las 32 del encoder), lo que acelera la decodificacion manteniendo la calidad de transcripcion. Esta exportacion no entrena ni afina el modelo: parte del checkpoint openai/whisper-large-v3-turbo (revision 41f01f3f), castea los pesos de fp16 a fp32 y los convierte a grafos ONNX mediante el model builder de ONNX Runtime GenAI 0.19.0 con los flags `-p fp32 -e cpu`. El resultado incluye encoder.onnx, decoder.onnx, sus pesos, genai_config.json, el tokenizer y la configuración del procesador de audio.

La innovación técnica destacable no está en el modelo sino en el proceso de exportación: el builder oficial 0.19.0 (`builders/whisper.py`, clase WhisperEncoder) genera una salida K/V de cross-attention por capa del encoder, mientras que el runtime lee un par por capa del decodificador (`src/models/io/cross_kv_cache.cpp`). Como whisper-large-v3-turbo tiene 32 capas de encoder y 4 de decodificador, la exportación falla con `IndexError: index 4 is out of range`. El autor aplicó el parche `patch_genai_whisper.py` de john-rocky/windows-audio-zoo para que los bucles cuenten capas del decodificador, y propuso la corrección en el PR microsoft/onnxruntime-genai#2940 (abierto y sin fusionar a fecha de 2026-11-12). No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO en esta exportación.

## Capacidades

- Reconocimiento automático del habla (transcripción) sobre audio de 16 kHz mono, con ventanas de 30 s propias de Whisper.
- Transcripción multilingüe: el prompt permite fijar el idioma hablado mediante el token correspondiente (por ejemplo `<|en|>`); el autor evalúa inglés, chino mandarín y japonés.
- Modo transcripción (`<|transcribe|>`) y modo sin timestamps (`<|notimestamps|>`) configurables mediante tokens de tarea en el prompt.
- Decodificacion autorregresiva gestionada por ONNX Runtime GenAI (`generate_next_token`, `set_search_options` con `max_length` y `batch_size`).
- Procesamiento de audio integrado: el `multimodal_processor` del runtime acepta ficheros WAV y construye las entradas a partir del prompt y el audio.
- Ejecución en CPU y, parcialmente, en GPU Intel vía OpenVINO (el decoder puede ejecutarse en GPU; el encoder queda en CPU en la configuración medida).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni thinking mode: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo puede ejecutarse en CPU de portátiles Windows con onnxruntime-genai, sin GPU dedicada, con un RTF de 0,341 medido en un Core Ultra 9 386H, lo que permite transcribir en tiempo casi real.
- Subtitulado de vídeo y podcasts multilingües: fijando el token de idioma en el prompt se obtienen transcripciones en inglés, chino o japonés con WER/CER medidos de 5,22 %, 9,16 % y 3,79 % respectivamente, adecuados para generar subtítulos.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la API de ONNX Runtime GenAI permite iterar sobre ficheros WAV y decodificar secuencias con `max_length=448`, integrándose en scripts Python de automatización.
- Despliegue en entornos Windows sin PyTorch: al ser un artefacto ONNX con runtime propio, se evita la dependencia de torch en producción, reduciendo el tamaño del entorno y simplificando el empaquetado.
- Transcripción en el borde (edge) con aceleración Intel: la ruta OpenVINO permite mover el decoder a la GPU integrada Intel manteniendo el encoder en CPU, útil en portátiles y mini-PC con gráficos Intel.
- Prototipado e investigación en ASR: el repositorio incluye un runner reproducible (`pc/run_asr_genai.py`) y registros de resultados (`results/whisper/genai-fp32-cpu.json`, `genai-fp32-igpu.json`) que facilitan comparar exportaciones ONNX frente a transformers fp32.
- Base para integraciones en aplicaciones de accesibilidad: transcripción de audio a texto en tiempo real en equipos de sobremesa sin hardware especializado, gracias al soporte CPU del runtime.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 150 clips de test de FLEURS (50 de en_us, 50 de cmn_hans_cn y 50 de ja_jp; 1806 s en total), decodificacion greedy, idioma fijado en el prompt, un proceso por fila tras un clip de calentamiento no cronometrado. RTF = tiempo de transcripción / tiempo de audio; primer token = desde la apertura del clip hasta el primer token decodificado (incluye el encoder), media sobre los clips. Equipo: MSI Stealth 16 AI+ (Intel Core Ultra 9 386H, Intel Graphics driver 32.0.101.8724), Windows 11 Home 25H2 build 26200.9711, onnxruntime-genai 0.19.0, onnxruntime 1.31.1, onnxruntime-ep-openvino 1.8.1, fecha 2026-11-10.

| Dispositivo | Execution provider | WER en | CER zh | CER ja | RTF | Primer token |
|---|---|---|---|---|---|---|
| CPU | CPU | 5,22 % | 9,16 % | 3,79 % | 0,341 | 3,67 s |
| GPU Intel (decoder), CPU (encoder) | OpenVINO (plugin EP 1.8.1, device GPU) para el decoder, CPU para el encoder | 5,22 % | 9,16 % | 3,79 % | 0,351 | 3,70 s |

Referencia del autor: transformers fp32 en la misma CPU da 5,13 / 9,11 / 3,83 %. Las dos filas de la tabla producen la misma respuesta en los 150 clips. En la fila de GPU Intel, el decoder se ejecutó en la GPU Intel y el encoder en la CPU; el runner fija el provider en código (`--ep openvino`), que en onnxruntime-genai 0.19.0 solo afecta al decoder, y el genai_config.json de esta exportación no nombra provider para el encoder (la GPU Intel ocupó 1.042 MiB; encoder.onnx.data pesa 2.600.488.960 bytes). No se midió una fila con el encoder también en GPU Intel.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el encoder.onnx.data ocupa 2.600.488.960 bytes (unos 2,6 GB) y el repositorio completo 3,5 GB en fp32. En la prueba con GPU Intel, el decoder ocupó 1.042 MiB.
- GPU recomendadas: no se documentan pruebas con A100, H100 ni RTX 4090 para esta exportación fp32 (la variante fp16 para CUDA del mismo autor apunta a ese escenario). El autor mide en Intel Graphics integrada y CPU.
- Cabe en GPU de consumo: no confirmado para esta exportación; el tamaño de pesos fp32 (unos 3 GB) sugiere que cabría en GPUs de consumo con suficiente memoria, pero no hay medición publicada.
- Opciones de despliegue: onnxruntime-genai 0.19.0 con onnxruntime 1.31.1 (y onnxruntime-ep-openvino 1.8.1 para la ruta Intel GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: RTF de 0,341 en CPU y 0,351 en GPU Intel (decoder), con primer token medio de 3,67 s y 3,70 s respectivamente, sobre clips de FLEURS. El autor reporta una transcripción de ejemplo de 7,2 s de audio en CPU de un Core Ultra 9 386H.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-onnxruntime-genai-fp32 (esta ficha) | no disponible (base ~809 M, no confirmado) | ventanas de 30 s; max_length 448 tokens | WER 5,22 % en, CER 9,16 % zh, 3,79 % ja (FLEURS, medición del autor) | MIT | ONNX Runtime GenAI, Windows CPU/Intel GPU |
| openai/whisper-large-v3-turbo (modelo base) | no disponible en la informacion proporcionada | ventanas de 30 s | no disponible en la informacion proporcionada | MIT (según el repo derivado) | Hugging Face, transformers |
| whisper-large-v3-turbo-onnxruntime-genai-fp16-cuda (mismo autor) | no disponible | ventanas de 30 s | no disponible | MIT | ONNX Runtime GenAI, CUDA |
| transformers fp32 (referencia del autor) | no disponible | ventanas de 30 s | WER 5,13 % en, CER 9,11 % zh, 3,83 % ja (misma CPU) | no aplica (runtime) | PyTorch |

No se dispone de datos de benchmarks de otros modelos ASR comparables (por ejemplo, versiones de Whisper large-v3 estándar o alternativas como Parakeet) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni agentes.
- El proceso de exportación requiere un parche no oficial (`patch_genai_whisper.py`) porque el builder de ONNX Runtime GenAI 0.19.0 falla con whisper-large-v3-turbo; el PR de corrección (microsoft/onnxruntime-genai#2940) seguía abierto y sin fusionar a 2026-11-12.
- En la ruta OpenVINO medida, solo el decoder se ejecuta en GPU Intel; el encoder permanece en CPU, por lo que la aceleración es limitada. No se midió el encoder en GPU.
- Los benchmarks provienen de una única máquina (portátil con Core Ultra 9 386H) y de 150 clips de FLEURS; no son extrapolables a otros hardware sin verificación.
- Los idiomas soportados no están declarados en la metadata del repositorio; aunque el modelo base es multilingüe, la cobertura real por idioma no está cuantificada más allá de en, zh y ja.
- Riesgo de alucinación inherente a Whisper en segmentos con silencio, ruido o audio musical; no se documenta mitigación específica en esta exportación.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al heredarse del modelo base, aplican los sesgos conocidos de Whisper large-v3-turbo.
- Licencia MIT declarada en el repositorio, lo que en principio permite uso comercial, pero conviene verificar la licencia del modelo base openai/whisper-large-v3-turbo antes de producción.
- El repositorio tiene 63 descargas y 0 likes en el momento de la consulta, con fecha de creación 2026-11-09; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/whisper-large-v3-turbo-onnxruntime-genai-fp32
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Exportación fp16 para CUDA del mismo autor: https://huggingface.co/mlboydaisuke/whisper-large-v3-turbo-onnxruntime-genai-fp16-cuda
- Parche del builder: https://github.com/john-rocky/windows-audio-zoo/blob/main/pc/patch_genai_whisper.py
- Runner y registros de resultados: https://github.com/john-rocky/windows-audio-zoo
- Pull request de corrección del builder: https://github.com/microsoft/onnxruntime-genai/pull/2940
