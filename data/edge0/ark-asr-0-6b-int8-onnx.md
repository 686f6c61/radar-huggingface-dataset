# Edge0/ark-asr-0.6b-int8-onnx

## Resumen

ARK-ASR-0.6B INT8 ONNX es el paquete de inferencia en formato ONNX Runtime del modelo de reconocimiento automatico del habla ARK-ASR-0.6B, publicado por el autor Edge0 en colaboracion con el proyecto AutoArk. El modelo base, ARK-ASR-0.6B, ha sido entrenado mediante una receta de adaptacion de datos de profesor y destilacion on-policy, descrita en el articulo arXiv 2605.28139 ("Data-Efficient On-Policy Distillation for Automatic Speech Recognition").

Su relevancia radica en que empaqueta un modelo ASR de 0,6B parametros en una pipeline ONNX autocontenida con cuantizacion INT8 para el decodificador, el codificador de audio y el adaptador, pensada para inferencia local y en dispositivos edge sin cargar el checkpoint completo de Transformers. El paquete ocupa 1,8 GB e incluye scripts de inferencia, tokenizer y ficheros de configuracion listos para usar con `onnxruntime`.

El modelo soporta 19 idiomas, entre ellos espanol, ingles, chino, aleman, frances, japones, coreano, italiano y polaco, y se distribuye bajo licencia Apache-2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo encoder-decoder multimodal (codificador de audio basado en Whisper + adaptador + decodificador tipo LLM Qwen), exportado a ONNX |
| Parametros totales | 0,6B (modelo base ARK-ASR-0.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la inferencia del script limita el audio a 30 segundos y `max_new_tokens` a 128 por defecto) |
| Tipos de cuantizacion | INT8 para decodificador, codificador de audio y adaptador; embeddings en FP32 |
| Idiomas soportados | zh, en, de, ja, fr, ko, es, pl, it, ro, hu, cs, nl, fi, hr, sk, sl, et, lt (19 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (.onnx + .json + .data) |
| Frecuencia de muestreo | 16 kHz |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder para ASR: un codificador de audio basado en Whisper (`audio_encoder_whisper_int8.onnx`) procesa la senal de audio a 16 kHz, un adaptador (`audio_encoder_adapter_int8.onnx`) proyecta las representaciones al espacio del decodificador, y un decodificador de tipo LLM con cache KV (`llm_kv_cpu_fp32_int8.onnx`) genera los tokens de transcripcion. Los embeddings de tokens se mantienen en FP32 (`embedding_fp32.onnx`). La nomenclatura `llm_kv_fp32_qwen_native.json` sugiere que el decodificador emplea una variante de la arquitectura Qwen.

El entrenamiento del modelo base ARK-ASR-0.6B se realizo con una receta de adaptacion de datos de profesor y destilacion on-policy, descrita en el articulo arXiv 2605.28139 de Lin, Wang, Cai y Zeng (2026). El codigo de entrenamiento y evaluacion esta disponible en el repositorio `AutoArk/open-audio-opd`. No se dispone en la model card de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 19 idiomas, incluidos espanol, ingles, chino, aleman, frances, japones, coreano, italiano y polaco.
- Transcripcion de audio a 16 kHz con ventanas de hasta 30 segundos por defecto.
- Inferencia en dispositivos edge y CPU gracias a la cuantizacion INT8 y a ONNX Runtime.
- Filtrado de tokens de control no textuales en la decodificacion, preservando el token EOS para detener la generacion.
- Ejecucion autocontenida mediante script `infer_ark_audio_onnx.py` y API Python (`ArkAsrOnnxRuntime`).
- Soporte de GPU mediante `onnxruntime-gpu` si el entorno CUDA es compatible.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion local en escritorio: el paquete ONNX permite transcribir ficheros WAV en un portatil sin GPU usando `onnxruntime` en CPU, con un modelo de 0,6B y cuantizacion INT8 que reduce el consumo de memoria.
- Subtitulado de videos en multiples idiomas: el soporte de 19 idiomas permite generar subtitulos para contenido en espanol, ingles, frances, aleman, japones o coreano con el mismo modelo.
- Asistentes de voz en dispositivos edge: la pipeline INT8 y el tamano de 1,8 GB lo hacen adecuado para dispositivos con recursos limitados donde no cabe un checkpoint completo de Transformers.
- Actas y notas de reuniones: transcripcion de segmentos de audio de hasta 30 segundos concatenados secuencialmente para generar actas automaticas.
- Busqueda de audio indexada: transcripcion previa de archivos de audio para alimentar indices de busqueda textual sobre grabaciones.
- Atencion al cliente telefonica: integracion del script de inferencia en pipelines de procesamiento de llamadas grabadas en formato WAV a 16 kHz.
- Prototipado rapido de investigacion ASR: el codigo de entrenamiento y evaluacion en `AutoArk/open-audio-opd` facilita reproducir y comparar resultados con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion INT8 y 0,6B parametros, el modelo cabe holgadamente en memoria de CPU o en GPUs consumer.
- GPU recomendadas: cualquiera compatible con `onnxruntime-gpu` y CUDA; no se especifican modelos concretos en la model card.
- Cabe en GPU consumer: si, al tratarse de un modelo de 0,6B en INT8; tampoco requiere GPU para funcionar, ya que el paquete esta pensado para CPU y edge.
- Opciones de despliegue: ONNX Runtime (`onnxruntime` en CPU, `onnxruntime-gpu` en GPU), con script `infer_ark_audio_onnx.py` o API Python `ArkAsrOnnxRuntime`. Dependencias: `torch`, `transformers`, `librosa`, `soundfile`, `numpy`.
- Latencia y throughput: no disponible.
- Requisitos de entorno: Python 3.10 o 3.11 recomendados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ARK-ASR-0.6B INT8 ONNX (este) | 0,6B | no disponible | 19 | Apache-2.0 | ONNX INT8/FP32 |
| ARK-ASR-0.6B (base) | 0,6B | no disponible | 19 | Apache-2.0 (segun repo) | Transformers |
| Whisper small | 244M | 30 s de audio | multilingue | MIT (segun repositorio original) | Transformers / ONNX |
| Whisper medium | 769M | 30 s de audio | multilingue | MIT (segun repositorio original) | Transformers / ONNX |

La comparacion con Whisper se ofrece como referencia por categoria (ASR multilingue de tamano medio-pequeno); los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible cuantificar su calidad frente a alternativas.
- La ventana de audio por defecto en el script es de 30 segundos; audios mas largos requieren segmentacion manual.
- El limite de `max_new_tokens` por defecto es 128, lo que puede truncar transcripciones largas si no se ajusta.
- La decodificacion filtra tokens de control no textuales; es necesario revisar `README_INT8_ASR_USAGE.md` si se necesita un comportamiento distinto.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni calidad por idioma en la model card.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ARK-ASR-0.6B y de las dependencias (Whisper, Qwen) antes de desplegar en produccion.
- El paquete esta orientado a inferencia, no a fine-tuning; para reentrenar hay que acudir al checkpoint completo `AutoArk-AI/ARK-ASR-0.6B` y al repositorio `AutoArk/open-audio-opd`.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/ark-asr-0.6b-int8-onnx
- Modelo base: https://huggingface.co/AutoArk-AI/ARK-ASR-0.6B
- Repositorio de entrenamiento y evaluacion: https://github.com/AutoArk/open-audio-opd
- Articulo arXiv: https://arxiv.org/abs/2605.28139
- Web del autor: https://edge0.ai/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
