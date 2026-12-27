# BrnCorp/wwt-tester-transcript-whisper-sk-fast-sm8750

## Resumen
`wwt-tester-transcript-whisper-sk-fast-sm8750` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco, derivado del modelo base `kinit/whisper-large-v3-turbo-sk`, desarrollado por BrnCorp.ie para la aplicacion Android "What was that?" (transcripcion offline de llamadas y reuniones). No es un modelo entrenado desde cero: se trata de una conversion del modelo base a formato LiteRT/QNN para ejecucion en la NPU de Qualcomm, con pesos en fp16 o int8 y sin entrenamiento adicional.

El paquete esta disenado exclusivamente para la NPU Qualcomm de los Snapdragon 8 Elite (SM8750), con al menos 8 GB de RAM. Es una compilacion de prueba (TESTER) para usuarios de pruebas internas; el autor indica que el rendimiento en telefonos reales aun no se ha medido y que el paquete puede fallar o ser reemplazado en cualquier momento.

Su relevancia radica en el despliegue on-device de Whisper turbo en eslovaco sin salida de datos del dispositivo, si bien su alcance esta restringido a un SoC concreto y a un uso de transcripcion, no de resumenes.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a LiteRT / QNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 o int8 en el almacenamiento de pesos |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | LiteRT / sherpa-onnx (paquete `wwt-whisper-sk-snapdragon-SM8750-fast.zip`, 1.83 GB) |

## Arquitectura y entrenamiento
El modelo subyacente es `kinit/whisper-large-v3-turbo-sk`, una variante de Whisper large-v3-turbo ajustada para eslovaco. La arquitectura corresponde a la de Whisper (transformer encoder-decoder para reconocimiento automatico del habla) con la configuracion turbo del modelo base, aunque la informacion disponible no detalla el numero exacto de parametros ni la longitud de contexto.

No se ha realizado ningun entrenamiento adicional: el paquete conserva los pesos del modelo base en fp16 o int8 y solo aplica la conversion para inferencia on-device mediante LiteRT y sherpa-onnx, orientada a la NPU QNN de Qualcomm. La unica evaluacion reportada es que el texto de un clip de prueba en el simulador QNN coincide con el del modelo original.

## Capacidades
- Reconocimiento automatico del habla en eslovaco (speech to text).
- Transcripcion offline de llamadas y reuniones integrada en la app Android "What was that?".
- Ejecucion sobre NPU Qualcomm (LiteRT + QNN) en Snapdragon 8 Elite (SM8750).
- Verificacion de integridad del paquete mediante sha256.
- No soporta resumenes: el proposito declarado es solo transcripcion.
- No se reporta soporte de tool calling, agentes, vision ni otras modalidades.

## Casos de uso
- Transcripcion de llamadas en el dispositivo: la app descarga el paquete y ejecuta Whisper en la NPU del telefono para convertir audio de llamadas a texto sin enviar datos a la nube.
- Transcripcion de reuniones offline: captura y transcripcion local de reuniones en eslovaco, con la premisa de privacidad de que nada sale del telefono.
- Accesibilidad en dispositivos moviles: convertir voz eslovaca en texto para usuarios con dificultades auditivas dentro de un dispositivo compatible con SM8750.
- Flujos de notas de voz en eslovaco: transcripcion de grabaciones de voz en aplicaciones de productividad Android con la app integrada.
- Pruebas internas de calidad (WWT testers): validacion de velocidad, memoria y exactitud en telefonos reales antes de distribuir el paquete.
- Procesamiento de audio sensible en entornos sin conectividad: entornos con requisitos de confidencialidad y sin red, dado que la inferencia es local y precompilada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la velocidad, el consumo de memoria y la exactitud en un telefono real aun no se han medido; solo se reporta una prueba en el simulador QNN cuyo texto coincide con el del modelo original.

## Requisitos de hardware
- VRAM/RAM: 8 GB de RAM o mas en el dispositivo.
- GPU/NPU: NPU Qualcomm precompilada para Snapdragon 8 Elite (SM8750) unicamente; no compatible con otras NPUs ni con GPU.
- No cabe en consumer GPU al no existir una ruta de despliegue documentada fuera de LiteRT/QNN.
- Opciones de despliegue: LiteRT con QNN, sherpa-onnx; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (sin mediciones en dispositivo).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| wwt-tester-transcript-whisper-sk-fast-sm8750 | no disponible | no disponible | eslovaco (sk) | MIT | LiteRT/QNN, solo Snapdragon 8 Elite |
| kinit/whisper-large-v3-turbo-sk (base) | no disponible | no disponible | eslovaco (sk) | MIT | Whisper estandar (GPU/CPU) |
| Whisper large-v3-turbo (original) | no disponible en la informacion | no disponible | multilingue | MIT (segun original) | GPU/CPU, vLLM, faster-whisper, etc. |

## Limitaciones y advertencias
- Compilacion de prueba para testers: el autor advierte de que puede fallar o ser reemplazada en cualquier momento.
- Solo funciona en Snapdragon 8 Elite (SM8750) con NPU QNN; no es portable a otros dispositivos.
- La salida puede ser en minusculas y sin puntuacion donde el modelo base fue entrenado con texto normalizado.
- No se han medido velocidad, memoria ni exactitud en un telefono real; los resultados en produccion no estan validados.
- Riesgo de errores de transcripcion inherente a un modelo ASR no verificado en dispositivo.
- Licencia MIT: uso comercial permitido, con atribucion a los autores del modelo base segun el propio autor.
- No hay capacidades de resumen ni otras tareas fuera de la transcripcion.

## Enlaces
- https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-sk-fast-sm8750
- https://huggingface.co/kinit/whisper-large-v3-turbo-sk (modelo base)
- BrnCorp.ie (desarrollador de la app "What was that?", sin URL especifica en la informacion)
