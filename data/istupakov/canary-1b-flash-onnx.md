# istupakov/canary-1b-flash-onnx

## Resumen

Canary 1B Flash ONNX es una exportación a formato ONNX del modelo NVIDIA Canary 1B Flash, realizada por el desarrollador independiente istupakov para su uso con la librería `onnx-asr`. El modelo original es un sistema NeMo Conformer con decoder AED (Attention Encoder-Decoder) orientado a reconocimiento automático de voz (ASR) y traducción automática de voz (AST). Esta versión ONNX permite ejecutar inferencia en CPU, CUDA, TensorRT, WebGPU y MLX sin depender del stack de NeMo.

El modelo transcribe audio en inglés, francés, alemán y español, y traduce voz entre el inglés y cada uno de esos tres idiomas. Con un tamaño de repositorio de 4,5 GB y variantes FP32 (por defecto) e INT8 pre-cuantizada, está pensado para despliegues ligeros y portables donde no se quiere arrastrar dependencias pesadas de PyTorch/NVIDIA NeMo. Su licencia CC-BY-4.0 y la disponibilidad de VAD integrado (Silero VAD) lo hacen adecuado para pipelines de transcripción de audio largo con marcas temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (Attention Encoder-Decoder) |
| Parametros totales | no disponible (nombre comercial "1B"; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 6.399.999 muestras a 16 kHz por segmento (justo por debajo de 400 segundos); el decoder puede alcanzar su limite de tokens antes del final del segmento |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | en, de, es, fr (transcripcion); traduccion voz entre ingles y cada uno de los otros tres |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX |
| Libreria | onnx-asr |
| Tamano del repositorio | 4,5 GB |
| Modelo base | nvidia/canary-1b-flash |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Canary 1B Flash, una arquitectura NeMo Conformer con encoder y decoder de tipo AED (Attention Encoder-Decoder). El encoder procesa la señal de audio y el decoder genera la secuencia de texto objetivo, lo que permite tanto transcripcion (mismo idioma) como traduccion (idioma origen distinto al destino) con el mismo modelo. Esta exportacion a ONNX conserva esa arquitectura y expone las operaciones necesarias para ejecutar inferencia con `onnx-asr`.

No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del export ONNX mas alla de la propia conversion, la disponibilidad de cuantizacion INT8 y el soporte de VAD externo (Silero VAD) para segmentar audio largo. El encoder soporta segmentos de hasta 6.399.999 muestras a 16 kHz (casi 400 segundos), aunque la memoria disponible puede obligar a usar segmentos mas cortos.

## Capacidades

- Reconocimiento automatico de voz (ASR) en ingles, frances, aleman y espanol.
- Traduccion automatica de voz (AST) entre ingles y cada uno de los otros tres idiomas.
- Control de puntuacion y mayusculas mediante el parametro `pnc` (por defecto activado; `pnc=False` lo desactiva).
- Segmentacion de audio largo mediante VAD (Silero VAD) con marcas de inicio y fin en segundos.
- Ejecucion en CPU, CUDA, TensorRT, WebGPU y MLX segun la variante de exportacion y la disponibilidad de hardware.
- Cuantizacion INT8 para reducir huella de memoria y acelerar inferencia.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles, frances, aleman o espanol: el modelo procesa audio de hasta casi 400 segundos por segmento y, combinado con Silero VAD, genera transcripciones con marcas temporales por segmento de habla.
- Subtitulado y traduccion de contenido audiovisual: usando el parametro `target_language`, se puede transcribir audio en ingles y traducirlo a frances, aleman o espanol (o viceversa) en un solo paso, lo que simplifica pipelines de localizacion.
- Atencion al cliente multilingue: transcripcion de grabaciones de soporte en los cuatro idiomas soportados para alimentar sistemas de analitica o busqueda sobre conversaciones.
- Despliegue en entornos sin GPU: al estar exportado a ONNX y soportar CPU e INT8, puede ejecutarse en servidores modestos, portatiles o dispositivos edge donde no se quiere instalar el stack completo de NeMo.
- Aplicaciones web en el navegador: la variante ONNX con soporte WebGPU permite integrar transcripcion en aplicaciones cliente sin enviar audio a un servidor.
- Pipelines de investigacion en habla: como modelo base para experimentos de ASR/AST con `onnx-asr`, aprovechando la API sencilla de carga y la posibilidad de cambiar entre FP32 e INT8.
- Archivado y busqueda de audio historico: transcripcion por lotes de grabaciones largas con VAD para segmentar y anadir metadatos temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 4,5 GB en FP32 y la variante INT8 reduce esa huella, pero no se publican cifras exactas de memoria en inferencia.
- GPU recomendadas: no se especifican modelos concretos; la documentacion de `onnx-asr` menciona aceleracion por CUDA y TensorRT, ademas de WebGPU y MLX.
- Compatibilidad con GPU de consumo: si, al soportar CPU, CUDA y variantes cuantizadas INT8; no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: `onnx-asr` (libreria principal), con backends CPU, CUDA, TensorRT, WebGPU y MLX; VAD opcional mediante Silero VAD.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/canary-1b-flash-onnx | ~1B (segun nombre) | hasta ~400 s por segmento (6.399.999 muestras a 16 kHz) | en, de, es, fr | cc-by-4.0 | ONNX |
| nvidia/canary-1b-flash | ~1B (segun nombre) | no disponible en esta ficha | en, de, es, fr | no disponible en esta ficha | checkpoint NeMo |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base NVIDIA, ya que no se proporcionan datos de otros modelos ASR en la informacion disponible.

## Limitaciones y advertencias

- El decoder puede alcanzar su limite de tokens antes de que termine un segmento largo, lo que puede truncar transcripciones.
- El encoder admite hasta 6.399.999 muestras a 16 kHz por segmento, pero la memoria disponible puede obligar a usar segmentos mas cortos.
- Solo cubre cuatro idiomas (en, de, es, fr); no hay soporte documentado para otros.
- La traduccion de voz solo se realiza entre ingles y los otros tres idiomas; no se documenta traduccion directa entre, por ejemplo, frances y aleman.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero son habituales en modelos ASR/AST y deben evaluarse en el dominio de uso.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario cumplir las condiciones de atribucion.
- Al ser una exportacion de terceros, la fidelidad respecto al checkpoint original de NVIDIA no esta verificada en la informacion disponible.
- No se documentan garantias de rendimiento ni latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-1b-flash-onnx
- Modelo base: https://huggingface.co/nvidia/canary-1b-flash
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Guia de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleracion por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guia de conversion de Canary: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
