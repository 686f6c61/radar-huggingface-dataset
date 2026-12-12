# diarizeapp/granite-speech-5.0-470m-turboctc-onnx

## Resumen

Granite Speech 5.0 470M TurboCTC es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por IBM dentro de la familia Granite. Esta publicacion concreta, mantenida por el usuario `diarizeapp`, redistribuye los pesos del modelo base `ibm-granite/granite-speech-5.0-470m-turboctc` en formato ONNX Runtime, con variantes FP16 e INT8 dinamica, pensadas para inferencia de baja latencia en tiempo real.

El modelo emplea una arquitectura Conformer CTC de 16 bloques, con self-conditioning desde la capa intermedia y atencion por chunks, lo que permite procesar audio de forma incremental. Con 470 millones de parametros y una entrada de log-mel de 80 dimensiones a 16 kHz (con deltas y apilado 2x de tramas, dimension de entrada 320), el modelo esta orientado a despliegues en CPU, GPU y NPU (Qualcomm Hexagon HTP) sin necesidad de infraestructura pesada.

Su relevancia actual radica en la combinacion de un modelo ASR compacto con artefactos ONNX optimizados y un manifiesto de auto-enrutado por hardware (`quant_manifest.json`), que selecciona automaticamente la precision y el execution provider segun el dispositivo. La licencia Apache-2.0 facilita su uso comercial, aunque el soporte de idiomas declarado se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (16 bloques Conformer, self-conditioning desde capa intermedia, atencion chunkwise) |
| Parametros totales | 470 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por chunks de audio; no se especifica ventana maxima) |
| Tipos de cuantizacion | FP16, INT8 dinamica (W8A32); el manifiesto menciona ademas FP8 E4M3FN, INT4 W4A16, W8A16, INT8 QDQ y contextos QNN W4A16/W8A16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.data`), con tokenizer y configuracion en JSON |
| Frecuencia de muestreo de entrada | 16 kHz, log-mel de 80 dimensiones, deltas y apilado 2x (dimension 320) |
| Vocabulario | 16.384 tokens (BPE romanizado, blank en el ID 0) |
| Tamano del repositorio | 18,3 GB |

## Arquitectura y entrenamiento

El modelo es un Conformer CTC con 16 bloques, una variante que combina convoluciones y atencion para capturar dependencias locales y globales en la senal de audio. Incorpora self-conditioning desde una capa intermedia y atencion chunkwise, lo que habilita el procesamiento por fragmentos y, por tanto, la inferencia en streaming de baja latencia. La cabeza CTC emplea un vocabulario de 16.384 tokens BPE romanizados con el token blank en la posicion 0.

La informacion disponible no detalla el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base de IBM. La publicacion de `diarizeapp` se centra en la conversion y optimizacion: exportacion a ONNX, cuantizacion dinamica INT8 (que cuantiza las matrices de las capas Conformer a INT8 con activaciones en float32 y excluye la proyeccion CTC final) y compilacion para el EP QNN de Qualcomm, que se registra como plugin mediante `add_provider_for_devices`.

## Capacidades

- Reconocimiento automatico del habla en ingles con decodificacion CTC.
- Inferencia en streaming gracias a la atencion chunkwise y a los ejes dinamicos `[batch_size, time, 320] -> [batch_size, time, 16384]`.
- Ejecucion en CPU (INT8 dinamica con SIMD), GPU (CUDA, DirectML, TensorRT) y NPU Qualcomm Hexagon HTP.
- Auto-seleccion de artefacto segun hardware mediante `quant_manifest.json`.
- Soporte de lotes dinamicos y longitud de audio variable.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Transcripcion en tiempo real en aplicaciones de escritorio: el modelo FP16 con ejes dinamicos y atencion chunkwise permite transcribir microfono en vivo con latencia baja en GPUs con SM >= 7.5.
- Subtitulado de reuniones y videollamadas: la variante INT8 (525,9 MiB) puede ejecutarse en CPU con SIMD y mantener precision de transcripcion, adecuada para portatiles sin GPU dedicada.
- Dictado por voz en dispositivos ARM64 con Snapdragon X Elite: la compilacion QNN para Hexagon HTP descarga la inferencia a la NPU y reduce el consumo energetico.
- Procesamiento por lotes de archivos de audio en servidores: el grafo ONNX con lotes dinamicos permite transcribir multiples ficheros en paralelo con TensorRT o CUDA EP.
- Integracion en pipelines de accesibilidad: generacion de subtitulos automaticos en aplicaciones de video, con licencia Apache-2.0 que permite redistribucion.
- Preprocesado para sistemas de diarizacion: el autor (`diarizeapp`) orienta el modelo a escenarios de diarizacion, donde la transcripcion por segmentos alimenta la asignacion de hablantes.
- Despliegue en entornos embebidos o edge: el modelo de 470 M parametros y los artefactos cuantizados facilitan la ejecucion en hardware con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de fidelidad de la cuantizacion frente al modelo FP32:

| Artefacto | Precision | EP objetivo | SM / SoC minimo | Tamano | Coseno vs FP32 | SNR (dB) |
|---|---|---|---|---|---|---|
| `model.fp16.onnx` | FP16 | CUDA, DirectML, TensorRT | SM >= 7.5 | 903,0 MiB | 0,999987 | 40,38 |
| `model.int8.onnx` | INT8 | CPU, CUDA | Cualquiera | 525,9 MiB | 0,999797 | 29,99 |

Ademas, el texto de la model card cita para el grafo FP16 `cos=1.000000` y `SNR=70,22 dB`, y para el INT8 `cos=0.999076` y `SNR=26,62 dB`; estas cifras no coinciden con las de la tabla del manifiesto, por lo que se recomienda verificar el artefacto concreto antes de desplegar.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para FP16 (903 MiB de pesos) y en torno a 526 MiB para INT8, mas memoria de activaciones segun la longitud de audio.
- GPU recomendadas: NVIDIA con SM >= 7.5 (Turing, Ampere, Ada, Blackwell) para FP16 con CUDA o TensorRT; DirectML para GPUs compatibles en Windows.
- GPU consumer: cabe holgadamente en cualquier GPU consumer moderna (RTX 20xx en adelante); el limite practico es la version de CUDA/TensorRT, no la memoria.
- CPU: la variante INT8 dinamica esta pensada para CPU con SIMD; el rendimiento depende del numero de nucleos y del soporte de instrucciones vectoriales.
- NPU: Qualcomm Hexagon HTP mediante `onnxruntime-qnn` 2.x; el binario de contexto es especifico de cada dispositivo y debe compilarse localmente con `scripts/compile_qnn_granite.py`.
- Opciones de despliegue: ONNX Runtime con Execution Providers CUDA, TensorRT, DirectML, CPU y QNN. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC (esta publicacion) | 470 M | Audio 16 kHz, chunkwise | Ingles | Apache-2.0 | ONNX |
| OpenAI Whisper (small / medium) | 244 M / 769 M | Audio 16 kHz, ventana de 30 s | Multilingue | MIT | PyTorch, ONNX, GGML |
| NVIDIA Parakeet CTC / RNNT | ~120 M - 1,1 B | Audio 16 kHz, streaming | Ingles (variantes) | CC-BY-4.0 (segun variante) | NeMo, ONNX |
| Meta MMS / Wav2Vec2 CTC | 300 M - 1 B | Audio 16 kHz | Multilingue | MIT / CC-BY-NC | PyTorch |

Los datos de modelos comparables no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards; no se dispone de comparaciones de WER entre ellos en este contexto.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas pese a la etiqueta `multilingual` del repositorio.
- Es un modelo CTC sin componente de lenguaje externo, por lo que la puntuacion y el formato del texto pueden ser inferiores a los de modelos seq2seq con decodificador.
- Riesgo de alucinacion y de errores en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; no se documentan tasas de WER.
- La cuantizacion INT8 preserva la cabeza CTC, pero las metricas de fidelidad publicadas son inconsistentes entre el texto y la tabla; conviene validar el artefacto con un conjunto propio.
- El binario QNN compilado es especifico de cada dispositivo y no se incluye en el repositorio.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribucion a IBM Granite y revisarse las condiciones del modelo base.
- Repositorio de terceros: la publicacion la mantiene `diarizeapp`, no IBM; para produccion conviene contrastar con los pesos oficiales del modelo base.
- No se documentan sesgos especificos ni evaluaciones de robustez.

## Enlaces

- Repositorio ONNX: https://huggingface.co/diarizeapp/granite-speech-5.0-470m-turboctc-onnx
- Variante QNN para NPU: https://huggingface.co/diarizeapp/granite-speech-5.0-470m-turboctc-onnx-qnn
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Organizacion IBM Granite en Hugging Face: https://huggingface.co/ibm-granite
