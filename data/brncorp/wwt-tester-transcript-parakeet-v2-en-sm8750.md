# BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8750

## Resumen

`wwt-tester-transcript-parakeet-v2-en-sm8750` es un paquete de reconocimiento automático del habla (ASR) en inglés derivado de `nvidia/parakeet-tdt-0.6b-v2`, convertido por BrnCorp.ie para ejecución en el NPU de Qualcomm del Snapdragon 8 Elite (SM8750) mediante LiteRT y QNN. Su propósito es alimentar la app Android "What was that?", que transcribe llamadas y reuniones de forma totalmente offline: nada sale del teléfono.

Se trata de una build de pruebas para testers, no de un modelo entrenado desde cero: los pesos son los del modelo base (almacenados en fp16 o int8), sin entrenamiento adicional. La conversión está orientada a inferencia on-device con sherpa-onnx/LiteRT y requiere 8 GB de RAM o más. El repositorio ocupa 1,3 GB y distribuye un único fichero `wwt-parakeet-v2-en-snapdragon-SM8750-split8.zip` de 1,29 GB con verificación sha256.

Su relevancia es acotada pero concreta: demuestra un pipeline de ASR de ~0,6 B de parámetros ejecutado en NPU de móvil, con licencia CC-BY-4.0 y sin dependencia de la nube. El autor advierte explícitamente de que el rendimiento (velocidad, memoria, precisión) aún no se ha medido en un teléfono real y de que el paquete puede fallar o ser reemplazado en cualquier momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), heredada de `nvidia/parakeet-tdt-0.6b-v2`; empaquetada para LiteRT + QNN (NPU Qualcomm) |
| Parametros totales | ~0,6 B (según el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | almacenamiento fp16 o int8 (según model card); no se detalla la configuración exacta del paquete |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT / sherpa-onnx, empaquetado en `wwt-parakeet-v2-en-snapdragon-SM8750-split8.zip` (1,29 GB) |
| Modelo base | `nvidia/parakeet-tdt-0.6b-v2` |
| Plataforma de ejecución | Qualcomm NPU, precompilado solo para Snapdragon 8 Elite (SM8750), 8 GB de RAM o más |
| Librería | `litert` |
| Tarea | `automatic-speech-recognition` (transcripción, no resúmenes) |
| sha256 del paquete | `8eeff3c940385fcfa24df1a0bef88f839f1d3c254a9d6f860d11c0dfd247bab6` |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-0.6b-v2` emplea una arquitectura TDT (Token-and-Duration Transducer), un transductor que predice conjuntamente el token de salida y su duración, lo que reduce el número de pasos de decodificación frente a un transductor clásico. El paquete publicado no introduce entrenamiento nuevo: la model card indica que los pesos son los del modelo base, almacenados en fp16 o int8, y que el único trabajo realizado es la conversión para inferencia on-device con LiteRT/sherpa-onnx y la compilación para el NPU QNN del SM8750.

No se proporcionan en la información disponible datos sobre tokens de entrenamiento, composición del dataset, ni si el modelo base usó RLHF o DPO. Tampoco se detalla el esquema de split en 8 partes que sugiere el nombre del fichero (`split8`), más allá de que la app descarga el zip y verifica su sha256. La única validación reportada es que el texto de un clip de prueba en el simulador QNN es idéntico al del modelo original; no hay mediciones en dispositivo físico.

## Capacidades

- Transcripción de voz a texto en inglés, orientada a llamadas y reuniones.
- Ejecución completamente offline en el dispositivo (la app no envía audio ni transcripciones fuera del teléfono).
- Inferencia acelerada en NPU Qualcomm (QNN) vía LiteRT, con reparto en 8 particiones.
- Salida de texto plano; la model card advierte de que la salida puede aparecer en minúsculas y sin puntuación, ya que el modelo base se entrenó con texto normalizado.
- No se declaran capacidades de resumen, diarización de hablantes, traducción, tool calling, agentes ni multimodalidad.
- Soporte multilingüe: solo inglés.

## Casos de uso

- Transcripción de llamadas telefónicas en Android: la app captura el audio de la llamada y lo pasa al paquete LiteRT; al ejecutarse en NPU y sin red, es adecuado para conversaciones con datos sensibles que no deben salir del dispositivo.
- Actas de reuniones presenciales: grabación y transcripción local en un Snapdragon 8 Elite con 8 GB o más de RAM, con la salvedad de que la salida puede carecer de puntuación y requerir postprocesado.
- Notas de voz dictadas: conversión de grabaciones cortas a texto en el propio móvil, útil en entornos sin cobertura o con requisitos de privacidad.
- Accesibilidad para personas con dificultades auditivas: subtitulado diferido de conversaciones grabadas, siempre que el dispositivo objetivo sea SM8750.
- Evaluación interna de pipelines on-device: el paquete sirve como banco de pruebas para medir velocidad, memoria y precisión en hardware real antes de decidir un despliegue.
- Integración en apps de productividad con requisito de soberanía del dato: al no haber llamadas a la nube, encaja en sectores con restricciones de tratamiento de audio (sanidad, legal, banca) en inglés.
- Verificación de integridad en distribución: la app comprueba el sha256 del zip antes de instalar, un patrón reutilizable para distribuir modelos on-device firmados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el texto de un clip de prueba en el simulador QNN coincide con el del modelo original y que velocidad, uso de memoria y precisión en un teléfono real están pendientes de medir.

## Requisitos de hardware

- RAM: 8 GB o más en el dispositivo (requisito explícito de la model card).
- SoC: exclusivamente Qualcomm Snapdragon 8 Elite (SM8750); el paquete está precompilado para su NPU vía QNN y no es portable a otros chips sin reconversión.
- GPU de escritorio: no aplica; no hay soporte declarado para CUDA, ROCm ni CPU genérica en este paquete.
- Consumer GPU: no aplica. Para ejecutar el modelo base `nvidia/parakeet-tdt-0.6b-v2` en otro hardware habría que usar el repositorio original, no este zip.
- Despliegue: LiteRT + QNN + sherpa-onnx en Android; la app descarga `wwt-parakeet-v2-en-snapdragon-SM8750-split8.zip` y valida su sha256.
- Latencia y throughput: no disponibles (no medidos en dispositivo físico).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| `wwt-tester-transcript-parakeet-v2-en-sm8750` | ~0,6 B | no disponible | en | CC-BY-4.0 | NPU Snapdragon 8 Elite (SM8750) |
| `nvidia/parakeet-tdt-0.6b-v2` (base) | ~0,6 B | no disponible | en | CC-BY-4.0 | GPU/CPU (formato original) |
| Whisper small (referencia de la categoría) | ~244 M | 30 s de audio por ventana | multilingüe | MIT | CPU/GPU/NPU según runtime |
| Whisper large-v3-turbo (referencia de la categoría) | ~809 M | 30 s de audio por ventana | multilingüe | MIT | CPU/GPU |

La comparativa con Whisper se ofrece como referencia de categoría: no se dispone de datos de benchmarks en la información proporcionada para comparar precisión entre ellos. Frente al modelo base, la diferencia es de empaquetado y plataforma, no de pesos.

## Limitaciones y advertencias

- Build de pruebas: la model card la etiqueta como "TESTER" y advierte de que puede fallar o ser reemplazada en cualquier momento; no es apta para producción sin validación propia.
- Sin mediciones en dispositivo: velocidad, memoria y precisión en un teléfono real no se han medido; la única comprobación es un clip en simulador QNN.
- Hardware restringido: solo Snapdragon 8 Elite (SM8750) con 8 GB o más de RAM; no funciona en otros SoC sin reconversión.
- Idioma único: solo inglés; no hay soporte para castellano ni otras lenguas.
- Formato de salida: posible texto en minúsculas y sin puntuación por el entrenamiento del modelo base con texto normalizado.
- Sin resumen ni diarización: el paquete hace transcripción literal, no resúmenes ni separación de hablantes.
- Riesgo de alucinación en ASR: no se documentan tasas de error ni comportamiento en audio ruidoso o con acentos; debe evaluarse antes de usar en contextos críticos.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a los autores del modelo base (`nvidia/parakeet-tdt-0.6b-v2`) y a BrnCorp.ie por la conversión.
- Sesgos: no se documentan sesgos conocidos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8750
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Fichero distribuido: `wwt-parakeet-v2-en-snapdragon-SM8750-split8.zip` (1,29 GB), sha256 `8eeff3c940385fcfa24df1a0bef88f839f1d3c254a9d6f860d11c0dfd247bab6`
- App asociada: "What was that?" de BrnCorp.ie (no se proporciona URL en la información disponible)
- Paper, blog o demo adicionales: no disponibles
