# BrnCorp/wwt-whisper-turbo-sk-npu-mediatek

## Resumen

`wwt-whisper-turbo-sk-npu-mediatek` es un paquete de reconocimiento automático del habla (ASR) en eslovaco, empaquetado por BrnCorp.ie para su aplicación Android "What was that?", orientada a transcripción offline de llamadas y reuniones. No es un modelo entrenado desde cero: es una conversión del modelo base `kinit/whisper-large-v3-turbo-sk` (a su vez un fine-tuning de Whisper large-v3-turbo) para inferencia on-device mediante LiteRT y sherpa-onnx sobre la NPU de MediaTek.

El paquete está diseñado para ejecutarse íntegramente en el teléfono, sin enviar audio a servidores externos, lo que lo hace relevante para casos de privacidad estricta (transcripción de llamadas y reuniones). El repositorio ocupa 1,8 GB y el artefacto distribuido es un ZIP de 1,76 GB con pesos en fp16 o int8.

Los pesos son los del modelo base sin entrenamiento adicional; el trabajo del autor se limita a la conversión y al empaquetado para el runtime LiteRT en NPU MediaTek (Dimensity 9300/9400/9500 con 12 GB de RAM o más). El rendimiento medido por el autor es de 5,5 % WER en FLEURS eslovaco (20 clips, audio limpio) y 6,9 % WER en banda telefónica, a 4× tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) convertido a LiteRT |
| Parametros totales | no disponible (el modelo base es Whisper large-v3-turbo; el autor no indica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantizacion | fp16 e int8 (almacenamiento de pesos) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | LiteRT / sherpa-onnx empaquetado en `wwt-whisper-turbo-sk-npu.zip` (1,76 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, un transformer encoder-decoder para ASR, en su variante fine-tuneada al eslovaco por `kinit/whisper-large-v3-turbo-sk`. No hay entrenamiento adicional en este paquete: el autor indica explícitamente que los pesos son los del modelo base y que el único cambio es la conversión para inferencia on-device con LiteRT y sherpa-onnx.

La innovación técnica del paquete es el despliegue: compilación en el propio teléfono en el primer uso para ejecutar sobre la NPU de MediaTek, con verificación de integridad mediante sha256 (`2a70fde4d63b8649c3183fd1c10c73146b9d8f3aa5b3c5b0b7012395191f9add`). No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Reconocimiento automático del habla en eslovaco, con salida de texto plano.
- Transcripción offline en dispositivo, sin envío de audio a servidores.
- Ejecución sobre NPU MediaTek (Dimensity 9300/9400/9500) mediante LiteRT.
- Integración con sherpa-onnx como runtime alternativo.
- Procesamiento a 4× tiempo real según la medición del autor.
- No se documentan capacidades de traducción, diarización de hablantes, timestamps, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de llamadas telefónicas en el propio dispositivo: el paquete está pensado para la app "What was that?", que graba y transcribe llamadas sin salida de red; el WER de 6,9 % en banda telefónica lo hace adecuado para este escenario.
- Actas de reuniones offline: con 4× tiempo real y ejecución en NPU, se puede transcribir una reunión de una hora en unos 15 minutos en el teléfono, manteniendo el audio local.
- Notas de voz privadas en Android: integración mediante LiteRT en apps que requieren cumplimiento de privacidad (sin subida a la nube).
- Subtitulado diferido de grabaciones en eslovaco: el modelo produce texto plano apto para post-procesado y alineación posterior.
- Asistentes de accesibilidad para personas con discapacidad auditiva: transcripción local de conversaciones en tiempo casi real (4× tiempo real permite margen).
- Pipelines de análisis de audio en dispositivos MediaTek sin conectividad: el paquete se distribuye como ZIP verificable por sha256, apto para despliegue en flotas de dispositivos gestionados.
- Evaluación de ASR eslovaco en entornos con restricciones de privacidad: sirve como referencia reproducible con FLEURS sk (20 clips) para comparar con otros backends.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no hay tabla comparativa con otros modelos):

| Benchmark | Condicion | Resultado |
|---|---|---|
| FLEURS sk (20 clips) | Audio limpio | 5,5 % WER |
| FLEURS sk (20 clips) | Banda telefónica | 6,9 % WER |
| Velocidad | Inferencia en NPU MediaTek | 4× tiempo real |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el autor indica 12 GB de RAM o más en el dispositivo; el paquete pesa 1,76 GB (fp16 o int8).
- GPU/NPU recomendadas: NPU MediaTek de Dimensity 9300, 9400 o 9500. No se documenta soporte en GPU NVIDIA ni en otras NPU.
- Cabe en consumer GPU: no aplica; el paquete está orientado a móvil con NPU MediaTek. No se documenta ejecución en RTX 4090 u otras GPU de escritorio.
- Opciones de despliegue: LiteRT (compilación en el teléfono en el primer uso) y sherpa-onnx. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4× tiempo real medido por el autor en NPU MediaTek; no se detallan latencias absolutas ni throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-whisper-turbo-sk-npu-mediatek | no disponible (base Whisper large-v3-turbo) | no disponible | 5,5 % WER FLEURS sk limpio; 6,9 % banda telefónica | MIT | Hugging Face (BrnCorp) |
| kinit/whisper-large-v3-turbo-sk | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| Whisper large-v3-turbo (OpenAI) | no disponible | no disponible | no disponible en la informacion | MIT | Hugging Face / OpenAI |

La comparativa se limita al modelo base y a Whisper large-v3-turbo; no se dispone de datos de benchmarks de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo eslovaco (sk); no se documenta soporte multilingüe.
- La salida puede aparecer en minúsculas y sin puntuación cuando el modelo base fue entrenado con texto normalizado.
- El paquete está restringido a NPU MediaTek (Dimensity 9300/9400/9500, 12 GB de RAM o más); no se documenta funcionamiento en otros dispositivos.
- La compilación en el teléfono en el primer uso añade latencia inicial no cuantificada.
- El modelo base es Whisper large-v3-turbo, con el riesgo de alucinación propio de Whisper en audio ruidoso o silencioso; no se documentan mitigaciones específicas.
- La medición de WER se basa en solo 20 clips de FLEURS sk, una muestra pequeña; la generalización a otros dominios (acentos, ruido, jerga) no está validada.
- Licencia MIT: permite uso comercial, pero el autor pide atribución a `kinit/whisper-large-v3-turbo-sk` y a BrnCorp.ie.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-whisper-turbo-sk-npu-mediatek
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Aplicación "What was that?" de BrnCorp.ie: no disponible (no se enlaza URL en la model card)
