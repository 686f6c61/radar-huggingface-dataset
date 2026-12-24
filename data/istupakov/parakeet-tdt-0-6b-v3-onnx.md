# istupakov/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 ONNX es la exportacion a formato ONNX del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v3, publicada por el desarrollador istupakov para su uso con la libreria onnx-asr. El modelo transcribe voz en 25 idiomas europeos (entre ellos espanol, ingles, frances, aleman, italiano, portugues, neerlandes, polaco, ruso y ucraniano) con puntuacion y capitalizacion automaticas, y no permite seleccion manual de idioma: la deteccion es implicita.

Se trata de una arquitectura NeMo Conformer-TDT (Transformer Transducer con prediccion conjunta Token-and-Duration) de aproximadamente 0,6 mil millones de parametros, pensada para ser ligera y ejecutable en CPU, CUDA, TensorRT, WebGPU o MLX segun la variante de exportacion elegida. La relevancia actual reside en que comparte exactamente el modelo base de NVIDIA con licencia CC-BY-4.0, lo que permite uso comercial e integracion en produccion, y ofrece cuantizaciones FP32, FP16 mixta e INT8 que reducen el tamano del repo (8,5 GB) y facilitan el despliegue en entornos sin GPU dedicada.

El repositorio se actualizo el 23 de diciembre de 2026 corrigiendo una regresion de precision INT8 en CPUs sin instrucciones VNNI, y el 20 de diciembre de 2026 con mejoras de precision y soporte FP16 mixto. Con mas de 119.000 descargas, es una de las exportaciones ONNX de ASR mas utilizadas del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (Transformer Transducer) |
| Parametros totales | 0,6 B (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | segmentos de audio de hasta 399 segundos; con VAD se procesa audio de longitud arbitraria |
| Tipos de cuantizacion | FP32 (por defecto), FP16 mixta, INT8 |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (modelo exportado para onnx-asr) |
| Tamano del repositorio | 8,5 GB |
| Libreria | onnx-asr |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Pipeline | automatic-speech-recognition (ASR) |
| Aceleracion hardware | CPU, CUDA, TensorRT, WebGPU, MLX (segun variante y proveedor de ejecucion) |
| Fecha de creacion | 2025-08-16 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo base NVIDIA Parakeet TDT 0.6B v3 emplea una arquitectura Conformer (bloques de atencion y convolucion) combinada con la cabeza TDT (Token-and-Duration Transducer), un esquema de prediccion conjunta que emite tanto el token como su duracion, permitiendo decodificacion no autoregresiva y mas rapida que un transducer clasico. Esta exportacion ONNX conserva esa arquitectura y la adapta a la libreria onnx-asr, con tres variantes de precision (FP32, FP16 mixta e INT8) para ajustar coste computacional.

No se detallan en la informacion disponible el numero de horas o tokens de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF/DPO; el modelo base es de NVIDIA y su model card completa esta enlazada como referencia. La innovacion principal de esta exportacion es la cuantizacion INT8 optimizada para CPUs sin instrucciones VNNI (corregida el 23 de diciembre de 2026) y el soporte FP16 mixto que mantiene los tipos originales en entradas y salidas, e integra Silero VAD para segmentacion de audio largo con timestamps de inicio y fin.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 25 idiomas europeos.
- Puntuacion y capitalizacion automaticas en la transcripcion.
- Deteccion implicita de idioma: no admite seleccion manual de idioma.
- Transcripcion de grabaciones largas mediante segmentacion (hasta 399 segundos por segmento) y VAD opcional (Silero VAD) con marcas de tiempo.
- Ejecucion en multiples backends: CPU, CUDA, TensorRT, WebGPU y MLX.
- Cuantizacion INT8 para inferencia en CPU y FP16 mixta para CUDA.
- No incluye generacion de texto, razonamiento, codigo, tool calling ni capacidades multimodales: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el modelo procesa segmentos de hasta 399 segundos y, combinado con VAD, puede encadenar segmentos para reuniones completas con marcas de inicio y fin de cada intervencion.
- Subtitulacion de contenido audiovisual: con la puntuacion automatica y los timestamps de Silero VAD se pueden generar subtitulos sincronizados en cualquiera de los 25 idiomas soportados.
- Atencion al cliente con transcripcion en tiempo casi real: desplegado en CPU con INT8 o en CUDA con FP16, permite transcribir llamadas para analitica y busqueda en centros de contacto.
- Generacion de actas y notas de voz: el modelo transcribe audios de usuario en aplicaciones moviles o de escritorio mediante WebGPU o MLX sin depender de servicios en la nube.
- Analisis de medios y periodismo: transcripcion masiva de archivos de audio y video multilingues para indexacion y busqueda por palabra clave.
- Accesibilidad: subtitulado automatico de conferencias, clases y contenido en directo con segmentacion por VAD.
- Procesamiento por lotes en servidores sin GPU: la variante INT8 optimizada para CPUs sin VNNI permite escalar la transcripcion en granjas de CPU.
- Integracion en pipelines de datos: con onnx-asr como libreria, se puede incorporar el modelo en scripts de Python que procesen carpetas enteras de audio y exporten transcripciones estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ RAM estimada: el modelo tiene 0,6 B de parametros; en FP32 ocupa aproximadamente 2,4 GB, en FP16 mixta alrededor de 1,2 GB y en INT8 cerca de 0,6 GB (estimacion a partir del tamano de parametros, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con CUDA puede usar el proveedor CUDAExecutionProvider; TensorRT esta soportado como proveedor opcional. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: si, el tamano del modelo permite ejecutarlo en GPU de consumo con CUDA o FP16; la model card no detalla una lista de GPUs verificadas.
- Despliegue: la libreria onnx-asr (pip install "onnx-asr[cpu,hub]") con proveedores CPU, CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Memoria para audio largo: la model card advierte que cada segmento puede durar hasta 399 segundos y que la memoria disponible puede obligar a usar segmentos mas cortos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas como Whisper o Canary.

| Modelo | Parametros | Contexto/segmento | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6 B | 399 s por segmento con VAD | CC-BY-4.0 | ONNX | 25 idiomas europeos, sin seleccion manual de idioma |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | no disponible en esta ficha | no disponible | Modelo base de NVIDIA |
| Otras alternativas (Whisper, Canary, etc.) | no disponible | no disponible | no disponible | no disponible | No se han aportado datos comparativos |

## Limitaciones y advertencias

- No admite seleccion manual de idioma: la deteccion se realiza de forma implicita, lo que puede provocar errores en audios con cambio de idioma.
- Solo cubre 25 idiomas europeos; no soporta otras lenguas.
- Los segmentos de audio estan limitados a 399 segundos; audios mas largos requieren segmentacion y, idealmente, VAD.
- Al ser un modelo de transcripcion, puede cometer errores en nombres propios, terminologia tecnica, ruido de fondo o acentos marcados; no se han publicado tasas de error (WER) en la informacion disponible.
- La cuantizacion INT8 puede degradar la precision respecto a FP32; la version del 23 de diciembre de 2026 corrige una regresion en CPUs sin VNNI, por lo que se recomienda usar la revision mas reciente.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y al modelo base NVIDIA.
- El repositorio ocupa 8,5 GB, por lo que el almacenamiento necesario para descargar todas las variantes es considerable.
- No se han publicado requisitos minimos de hardware detallados ni metricas de latencia; conviene validar el rendimiento en el entorno de destino antes de pasar a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentacion de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guia de instalacion y aceleracion hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guia de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guia de conversion NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Version anterior (onnx-asr-v0.13): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx/tree/onnx-asr-v0.13
