# BrnCorp/wwt-whisper-turbo-sk-npu-mediatek

## Resumen

`wwt-whisper-turbo-sk-npu-mediatek` es un paquete de reconocimiento automático de voz (ASR) en eslovaco orientado a inferencia 100 % en dispositivo, publicado por BrnCorp.ie para su aplicación Android "What was that?". Deriva del modelo `kinit/whisper-large-v3-turbo-sk`, a su vez un fine-tuning en eslovaco de Whisper large-v3 turbo, y se distribuye convertido a LiteRT/sherpa-onnx para ejecutarse sobre la NPU de MediaTek (LiteRT) en chips Dimensity 9300, 9400 y 9500 con 8 GB de RAM o más.

Su relevancia radica en que demuestra un flujo completo de despliegue de ASR de gran tamaño en móvil sin conexión: la aplicación descarga un paquete comprimido de 1,76 GB, verifica su sha256 y compila las partes del modelo en el propio teléfono en el primer uso. No hay reentrenamiento: los pesos son los del modelo base, almacenados en fp16 o int8.

Las mediciones publicadas por el autor sobre 20 clips de FLEURS en eslovaco indican un 5,5 % de WER en audio limpio y un 5,5 % en banda telefónica, con una velocidad aproximada de 4× tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (large-v3 turbo), convertida a LiteRT/sherpa-onnx para NPU MediaTek |
| Parametros totales | no disponible (ropa del modelo base Whisper large-v3 turbo; el autor no publica la cifra) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper large-v3 turbo; el autor no la explicita) |
| Tipos de cuantizacion | fp16 o int8 en almacenamiento de pesos, segun indica el autor |
| Idiomas soportados | Eslovaco (sk) |
| Licencia | MIT (la misma que el modelo base) |
| Formato de pesos | LiteRT / sherpa-onnx, empaquetado en `wwt-whisper-turbo-sk-npu.zip` (1,76 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base: un encoder-decoder Transformer de la familia Whisper en su variante large-v3 turbo, es decir, una versión reducida del decoder de Whisper large-v3 que mantiene el encoder completo. El autor indica explícitamente que **no hubo entrenamiento adicional**: el trabajo consistió en convertir los pesos del modelo `kinit/whisper-large-v3-turbo-sk` a formatos de inferencia en dispositivo (LiteRT y sherpa-onnx), con almacenamiento en fp16 o int8.

La innovación técnica relevante no está en el entrenamiento sino en el empaquetado para NPU: el paquete se compila parcialmente en el teléfono durante el primer uso, lo que permite ejecutar el modelo sobre la NPU de MediaTek (Dimensity 9300/9400/9500) en lugar de la CPU o GPU. El autor advierte que la salida puede aparecer en minúsculas y sin puntuación, porque el modelo base se entrenó sobre texto normalizado.

## Capacidades

- Reconocimiento automático de voz en eslovaco, en modo offline.
- Transcripción de llamadas y reuniones (caso de uso declarado de la app).
- Inferencia 100 % local: el audio no sale del dispositivo.
- Ejecución acelerada por NPU de MediaTek mediante LiteRT.
- Empaquetado verificado con sha256 para integridad en la descarga.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de ASR.
- Sin modo "thinking" ni funciones especiales adicionales descritas por el autor.

## Casos de uso

- **Transcripción offline de llamadas en Android**: la app integra el paquete y transcribe conversaciones sin enviar audio a la nube; es adecuado porque el modelo está compilado para NPU MediaTek y funciona sin red.
- **Actas de reuniones en eslovaco**: con 5,5 % de WER en FLEURS y ~4× tiempo real, permite generar transcripciones de actas de forma local en un teléfono de gama alta.
- **Aplicaciones de privacidad estricta (sanidad, legal)**: al no salir el audio del dispositivo, encaja en escenarios con requisitos de confidencialidad donde el ASR en la nube no es aceptable.
- **Dictado y notas de voz en eslovaco**: transcripción en tiempo casi real (4× tiempo real) para dictado y notas en aplicaciones Android de productividad.
- **Subtitulado de grabaciones locales**: procesar audios almacenados en el teléfono sin costes de API ni latencia de red.
- **Evaluación de ASR en eslovaco sobre dispositivos móviles**: útil como referencia reproducible para comparar WER y latencia en NPU frente a CPU/GPU usando FLEURS.

## Benchmarks y rendimiento

El autor publica una medición propia sobre 20 clips de FLEURS en eslovaco (paquete dividido, 20-12-2026):

| Benchmark | Resultado |
|---|---|
| FLEURS sk (20 clips) - WER audio limpio | 5,5 % |
| FLEURS sk (20 clips) - WER banda telefónica | 5,5 % |
| Velocidad | ~4× tiempo real |
| Comparación con modelos similares | no disponible en la información proporcionada |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- **NPU MediaTek**: requerido para el modo acelerado; el autor indica Dimensity 9300, 9400 y 9500 sobre LiteRT.
- **RAM**: mínimo 8 GB en el dispositivo.
- **Almacenamiento**: 1,76 GB para el paquete `wwt-whisper-turbo-sk-npu.zip` una vez descargado.
- **Compilación en dispositivo**: parte del modelo se compila en el teléfono en el primer uso, con latencia inicial añadida.
- **Consumer GPU**: no aplicable; el paquete está destinado a NPU móvil, no a GPU de escritorio.
- **Opciones de despliegue**: LiteRT y sherpa-onnx (según indica el autor); vLLM, llama.cpp, Ollama o TGI no se mencionan ni son el formato del paquete.
- **Latencia/throughput**: ~4× tiempo real medido en el dispositivo del autor, sin más detalle sobre hardware exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-whisper-turbo-sk-npu-mediatek | no disponible | no disponible | FLEURS sk 5,5 % WER (20 clips), ~4× RT | MIT | Hugging Face (BrnCorp) |
| kinit/whisper-large-v3-turbo-sk | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas ASR en eslovaco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos de comparación con otros modelos eslovacos; el único punto de referencia proporcionado es el propio modelo base, del cual este paquete no modifica los pesos.

## Limitaciones y advertencias

- Solo soporta **eslovaco**; no está pensado para multilingüe.
- La salida puede ser **minúscula y sin puntuación** según el entrenamiento del base.
- Requiere hardware MediaTek específico (Dimensity 9300/9400/9500); no funciona en otros chips con el mismo rendimiento.
- Necesita 8 GB de RAM como mínimo y 1,76 GB de almacenamiento.
- El primer uso implica compilación parcial en dispositivo, con latencia inicial que el autor no cuantifica.
- La medición de WER se basa en solo **20 clips**, por lo que la robustez estadística es limitada.
- No se han realizado entrenamientos adicionales: cambios de dominio no están cubiertos por este paquete.
- Licencia MIT: permite uso comercial, siempre citando a los autores originales (kinit) y al convertidor (BrnCorp.ie).
- Riesgo de alucinación inherente a los modelos tipo Whisper en audio ruidoso o de silencio; no se documenta mitigación específica.
- El autor avisa de que el paquete se descarga y verifica por sha256 `cc0956623343389fbe38c5468c9ffe3935d872739a9a7e15df7e7008e2fe4491`.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-whisper-turbo-sk-npu-mediatek
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
