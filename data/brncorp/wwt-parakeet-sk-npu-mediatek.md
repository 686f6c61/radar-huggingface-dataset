# BrnCorp/wwt-parakeet-sk-npu-mediatek

## Resumen

`wwt-parakeet-sk-npu-mediatek` es un paquete de reconocimiento automático del habla (ASR) en eslovaco, empaquetado por BrnCorp.ie para la aplicación Android "What was that?", que realiza transcripción offline de llamadas y reuniones sin enviar datos fuera del dispositivo. El modelo no es un entrenamiento nuevo: es una conversión del modelo base `kinit/parakeet-tdt-0.6b-v3-sk` (familia Parakeet TDT de 0,6 mil millones de parámetros) a formato LiteRT para ejecutarse sobre la NPU de MediaTek en el propio teléfono.

El paquete está pensado para despliegue on-device en Android con aceleración NPU (LiteRT, compilado en el dispositivo en el primer uso) en chips Dimensity 9300, 9400 y 9500 con 12 GB de RAM o más. Se distribuye como un ZIP de 1,32 GB con verificación sha256. Su relevancia radica en ser un ejemplo de pipeline ASR completamente local en un dispositivo móvil para un idioma de menor representación como el eslovaco, con una tasa de error de palabra (WER) medida de 6,2 % en FLEURS sk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer, familia NeMo/Parakeet); empaquetado en LiteRT para NPU MediaTek |
| Parametros totales | ~0,6 mil millones (según nombre del modelo base `parakeet-tdt-0.6b-v3-sk`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 o int8 en almacenamiento de pesos (según model card) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT (paquete ZIP `wwt-parakeet-sk-npu.zip`, 1,32 GB); conversión compatible con LiteRT / sherpa-onnx |

## Arquitectura y entrenamiento

El modelo base es `kinit/parakeet-tdt-0.6b-v3-sk`, un modelo de la familia Parakeet TDT (transducer) con aproximadamente 0,6 mil millones de parámetros. Esta conversión no implica entrenamiento adicional: los pesos son los del modelo base (almacenados en fp16 o int8) y únicamente se han convertido para inferencia on-device mediante LiteRT / sherpa-onnx, con compilación para NPU MediaTek en el primer uso en el teléfono.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base, número de tokens, composición de datos ni si se aplicaron técnicas como RLHF o DPO. La model card indica que el modelo base fue entrenado con texto normalizado, por lo que la salida puede aparecer en minúsculas y sin puntuación.

## Capacidades

- Reconocimiento automático del habla (ASR) en eslovaco, orientado a transcripción de llamadas y reuniones.
- Inferencia completamente offline en el dispositivo: el paquete se descarga y se verifica por sha256, y no requiere conexión a red para transcribir.
- Aceleración por NPU MediaTek mediante LiteRT, con compilación en el dispositivo en el primer uso.
- Integración con la aplicación Android "What was that?" de BrnCorp.ie.
- Compatible con pipelines LiteRT y sherpa-onnx.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción offline de llamadas telefónicas en Android: el paquete se integra en la app y ejecuta ASR local sobre la NPU, de modo que el audio de la llamada nunca sale del teléfono, lo que resulta adecuado para usuarios preocupados por la privacidad.
- Actas de reuniones en eslovaco: grabación y transcripción en el dispositivo con el modelo Parakeet TDT, sin subir audio a servidores externos.
- Accesibilidad para personas con dificultades auditivas: subtitulado en tiempo real de conversaciones en eslovaco en dispositivos Dimensity con NPU.
- Aplicaciones de notas de voz en eslovaco: conversión de grabaciones a texto en local para apps de productividad que no quieren depender de APIs en la nube.
- Procesamiento en entornos sin conectividad: uso en zonas rurales o situaciones sin red donde se necesita transcripción en eslovaco.
- Evaluación de pipelines ASR on-device: el paquete sirve como referencia para medir WER y latencia en NPU MediaTek con FLEURS sk (6,2 % WER medido en PC con el pipeline del paquete).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| FLEURS sk (40 clips) | 6,2 % WER | Medido con el pipeline del paquete en un PC, no en dispositivo |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- NPU MediaTek: Dimensity 9300, 9400 o 9500 (compilación LiteRT en el dispositivo en el primer uso).
- RAM: 12 GB o más en el dispositivo Android.
- Almacenamiento: paquete ZIP de 1,32 GB (`wwt-parakeet-sk-npu.zip`).
- GPU de escritorio: no aplica para el paquete NPU; el pipeline del paquete se probó en PC para medir el WER.
- Opciones de despliegue: LiteRT en Android con NPU MediaTek; también compatible con sherpa-onnx según la model card.
- Latencia y throughput en dispositivo: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwt-parakeet-sk-npu-mediatek` | ~0,6 B | no disponible | eslovaco | CC-BY-4.0 | Hugging Face (paquete LiteRT para NPU MediaTek) |
| `kinit/parakeet-tdt-0.6b-v3-sk` (modelo base) | ~0,6 B | no disponible | eslovaco | CC-BY-4.0 | Hugging Face |
| Otras alternativas ASR eslovaco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas con otros modelos ASR de tamaño o tarea similares.

## Limitaciones y advertencias

- Solo soporta eslovaco; no está entrenado ni validado para otros idiomas.
- La salida puede aparecer en minúsculas y sin puntuación, ya que el modelo base se entrenó con texto normalizado.
- Restricción de hardware: requiere NPU MediaTek (Dimensity 9300/9400/9500) y 12 GB de RAM o más; no funcionará en dispositivos con otras NPU o con menos memoria.
- La compilación LiteRT para NPU se realiza en el dispositivo en el primer uso, lo que puede añadir latencia inicial.
- El WER de 6,2 % se midió en FLEURS sk (40 clips) usando el pipeline del paquete en un PC, no en el dispositivo final; el rendimiento real en teléfono puede diferir.
- Licencia CC-BY-4.0: permite uso comercial con atribución a los autores del modelo base (`kinit/parakeet-tdt-0.6b-v3-sk`) y a BrnCorp.ie por la conversión.
- Riesgo de alucinación en ASR: como cualquier modelo de transcripción, puede producir palabras incorrectas en audio con ruido, acentos marcados o solapamiento de hablantes.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-parakeet-sk-npu-mediatek
- Modelo base: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicación "What was that?" de BrnCorp.ie: no disponible (no se proporciona URL en la información)
