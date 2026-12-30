# BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8750

## Resumen

`BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8750` es un paquete de reconocimiento automático de voz (ASR) en eslovaco, derivado de `kinit/whisper-large-v3-turbo-sk`, que a su vez procede de la familia Whisper large-v3-turbo de OpenAI. Lo publica BrnCorp.ie como compilación de prueba para su aplicación Android "What was that?", dedicada a transcripción offline de llamadas y reuniones sin salida de datos del dispositivo.

El paquete está convertido a LiteRT con el backend QNN de Qualcomm y compilado específicamente para la NPU del Snapdragon 8 Elite (SM8750), con pesos en 8 bits y activaciones en 16 bits en el codificador. El repositorio ocupa 1,18 GB y se distribuye como archivo ZIP que la aplicación descarga y verifica por SHA-256.

Su relevancia actual es acotada: no es un modelo nuevo sino una conversión de inferencia en dispositivo de un modelo existente, sin entrenamiento adicional, y con el estado explícito de build de pruebas. Sirve como referencia para quienes necesitan ASR eslovaco completamente local en hardware Android concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder), convertido a LiteRT + QNN |
| Parámetros totales | No disponible (etiquetado como large-v3-turbo, sin cifra publicada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos de 8 bits y activaciones de 16 bits en el codificador (paquete `-q8`); conversión a fp16 o int8 en el almacenamiento de pesos |
| Idiomas soportados | Eslovaco (`sk`) |
| Licencia | MIT |
| Formato de pesos | LiteRT/QNN empacados en ZIP (`wwt-whisper-sk-snapdragon-SM8750-q8.zip`) |

## Arquitectura y entrenamiento

El modelo base es una variante `large-v3-turbo` de Whisper, una arquitectura estándar de transformer encoder-decoder orientada a ASR. La model card indica que los pesos son los del modelo base, almacenados en fp16 o int8, y que no se realizó entrenamiento adicional durante la conversión. La conversión se realizó para inferencia en dispositivo con LiteRT / sherpa-onnx y el backend QNN de Qualcomm.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste con RLHF o DPO. La única información relevante sobre el comportamiento del texto generado es que la salida puede aparecer en minúsculas y sin puntuación cuando el modelo base fue entrenado sobre texto normalizado.

## Capacidades

- Transcripción de voz a texto en eslovaco (tarea `automatic-speech-recognition`).
- Ejecución completamente offline en dispositivo, sin envío de audio ni transcripciones a servidores.
- Inferencia en NPU Qualcomm mediante LiteRT y QNN.
- Uso previsto en transcripción de llamadas y reuniones dentro de la aplicación Android "What was that?".
- Salida de transcripción directa, no de resúmenes.
- No se documentan capacidades de traducción, detección de idioma, diarización de hablantes, tool calling ni visión.

## Casos de uso

- **Transcripción de llamadas en local**: la aplicación descarga el paquete y procesa el audio en la NPU, manteniendo la conversación en el dispositivo; encaja porque el modelo está compilado para SM8750 y el paquete se verifica por hash.
- **Actas de reuniones sin conexión**: grabaciones de reuniones en eslovaco transcritas en el propio teléfono, útil en entornos con restricciones de confidencialidad o sin cobertura.
- **Validación de builds de prueba (tester interno)**: el repositorio está pensado para testers de WWT que deben evaluar velocidad, memoria y precisión en un teléfono real antes de un despliegue estable.
- **Integración en flujos de accesibilidad**: generación de subtítulos o transcripciones locales para personas sordas en dispositivos Snapdragon 8 Elite con al menos 8 GB de RAM.
- **Preprocesado para búsqueda en grabaciones**: transcribir audio archivado en eslovaco para indexarlo y localizar fragmentos por texto.
- **Punto de partida para conversiones LiteRT**: equipos que necesiten empaquetar Whisper large-v3-turbo-sk en LiteRT/QNN pueden usar este repositorio y su archivo ZIP como referencia de nombres, cuantización y verificación SHA-256.

## Benchmarks y rendimiento

La model card proporciona una única medición, realizada en un Galaxy S25 Ultra con 20 clips de FLEURS en eslovaco:

| Métrica | Valor |
|---|---|
| WER FLEURS sk (limpio) | 5,8 % |
| WER FLEURS sk (banda telefónica) | 5,2 % |
| Velocidad | 11,4x tiempo real |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con otros modelos.

## Requisitos de hardware

- **RAM**: 8 GB o más según la model card.
- **Hardware de inferencia**: NPU Qualcomm del Snapdragon 8 Elite (SM8750), exclusivamente; el paquete está precompilado para ese SoC con LiteRT + QNN.
- **GPU de escritorio**: no aplica; no hay soporte documentado para A100, H100 o RTX en este paquete.
- **Consumer GPU**: no cabe plantearlo como despliegue en GPU de consumo; el artefacto está orientado a móvil.
- **Opciones de despliegue**: LiteRT / QNN en Android mediante la app "What was that?"; el modelo base pudo convertirse también con sherpa-onnx según la model card, pero este ZIP es específico de SM8750.
- **Latencia y throughput**: 11,4x tiempo real medido en Galaxy S25 Ultra (20 clips FLEURS sk), sin otras cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8750` | no disponible | no disponible | WER 5,8 % FLEURS sk (limpio), 11,4x RT en S25 Ultra | MIT | HF, build de pruebas |
| `kinit/whisper-large-v3-turbo-sk` | no disponible | no disponible | no disponible | MIT (según model card) | HF, modelo base |
| Whisper large-v3-turbo (original) | no disponible | no disponible | no disponible | MIT | HF / OpenAI |
| sherpa-onnx Whisper (conversión genérica) | no disponible | no disponible | no disponible | según modelo base | repositorio sherpa-onnx |

No se dispone de cifras comparativas de los demás modelos en la información proporcionada.

## Limitaciones y advertencias

- **Estado de build de pruebas**: la model card avisa explícitamente de que velocidad, memoria y precisión en un teléfono real siguen en evaluación, y que el paquete puede fallar o ser reemplazado en cualquier momento.
- **Hardware muy restringido**: solo funciona en Snapdragon 8 Elite (SM8750) con LiteRT + QNN y 8 GB de RAM o más; no es portable a otros SoC sin reconversión.
- **Un único idioma**: solo eslovaco (`sk`); no hay soporte documentado para castellano ni otros idiomas.
- **Texto de salida potencialmente normalizado**: puede devolver minúsculas y sin puntuación, lo que afecta a tareas posteriores que dependan de formato.
- **Sesgos**: no se documentan sesgos específicos; al ser una conversión sin entrenamiento adicional, hereda los del modelo base.
- **Alucinación**: no hay evaluación publicada de alucinación en ASR para este paquete; el WER medido sobre 20 clips es una muestra muy pequeña.
- **Licencia**: MIT, igual que el modelo base; conviene mantener la atribución a los autores originales de `kinit/whisper-large-v3-turbo-sk` y a BrnCorp.ie.
- **Verificación de integridad**: la aplicación comprueba el SHA-256 del ZIP; cualquier modificación manual del paquete invalida esa comprobación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8750
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Aplicación "What was that?" (BrnCorp.ie): no disponible como enlace directo en la información proporcionada
- LiteRT: no disponible como enlace directo en la información proporcionada
- sherpa-onnx: no disponible como enlace directo en la información proporcionada
