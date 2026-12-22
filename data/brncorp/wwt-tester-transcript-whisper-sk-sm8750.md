# BrnCorp/wwt-tester-transcript-whisper-sk-sm8750

## Resumen

`wwt-tester-transcript-whisper-sk-sm8750` es una build de pruebas de reconocimiento automatico del habla (ASR) en eslovaco, derivada de `kinit/whisper-large-v3-turbo-sk` y publicada por BrnCorp. No se trata de un modelo entrenado desde cero: los pesos son los del modelo base, convertidos para inferencia en dispositivo (LiteRT / sherpa-onnx) y precompilados para ejecutarse en la NPU de Qualcomm del Snapdragon 8 Elite (SM8750) mediante LiteRT + QNN.

El paquete esta pensado para la aplicacion Android "What was that?", que realiza transcripcion offline de llamadas y reuniones sin enviar audio fuera del telefono. El repositorio distribuye un unico archivo `wwt-whisper-sk-snapdragon-SM8750-split8.zip` de 1,89 GB que la app descarga y verifica por sha256. La etiqueta "tester" indica que es una build de prueba: velocidad, consumo de memoria y precision en un telefono real aun no se han medido, y el paquete puede fallar o ser reemplazado en cualquier momento.

Su relevancia es acotada pero clara: ejemplifica el patron de llevar Whisper large-v3-turbo a NPU moviles con cuantizacion y empaquetado especifico por SoC, algo poco comun en el ecosistema open source, donde la mayoria de despliegues on-device se quedan en CPU con llama.cpp o whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) segun el modelo base `kinit/whisper-large-v3-turbo-sk`; inferencia via LiteRT / QNN en NPU |
| Parametros totales | no disponible (el modelo base es Whisper large-v3-turbo; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la ficha) |
| Tipos de cuantizacion | fp16 o int8 en almacenamiento de pesos; paquete "split8" precompilado para QNN |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT (misma que el modelo base) |
| Formato de pesos | LiteRT / sherpa-onnx empaquetado en `wwt-whisper-sk-snapdragon-SM8750-split8.zip` (1,89 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo, un modelo encoder-decoder transformer para ASR, en su variante afinada al eslovaco por `kinit`. BrnCorp no realiza entrenamiento adicional: convierte los pesos del modelo base a un formato ejecutable en dispositivo (LiteRT / sherpa-onnx) y los precompila para el backend QNN de la NPU del Snapdragon 8 Elite (SM8750).

El autor indica que los pesos son los del modelo base, almacenados en fp16 o int8, y que la unica validacion realizada hasta la fecha es que el texto de un clip de prueba en el simulador QNN coincide con el del modelo original. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO), ya que corresponden al modelo base y no se detallan en esta ficha.

## Capacidades

- Transcripcion de voz a texto en eslovaco (speech-to-text), sin generacion de resumenes.
- Ejecucion completamente offline en el dispositivo: el audio no sale del telefono.
- Inferencia acelerada por NPU (Qualcomm QNN) en Snapdragon 8 Elite (SM8750).
- Empaquetado con verificacion de integridad mediante sha256.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion.
- No hay modo "thinking" ni capacidades multimodales declaradas.
- El autor advierte que la salida puede aparecer en minusculas y sin puntuacion cuando el modelo base fue entrenado con texto normalizado.

## Casos de uso

- Transcripcion offline de llamadas telefonicas en Android: la app "What was that?" graba y transcribe llamadas en el propio dispositivo usando la NPU, sin subir audio a la nube, lo que reduce riesgo de privacidad y permite uso sin conectividad.
- Transcripcion de reuniones presenciales: grabaciones de reuniones en eslovaco procesadas localmente en un telefono Snapdragon 8 Elite, con el paquete descargado una sola vez y verificado por sha256.
- Notas de voz a texto en entornos sin red: periodistas, tecnicos de campo o personal sanitario que necesitan convertir dictados en eslovaco a texto sin conexion.
- Integracion en apps Android de terceros: el paquete LiteRT/sherpa-onnx puede cargarse desde una app propia para ASR en eslovaco en dispositivos SM8750, siempre que se respete la licencia MIT y la atribucion al modelo base.
- Prototipado de ASR on-device para investigacion: util como referencia de como empaquetar Whisper large-v3-turbo para QNN y medir latencia y memoria en hardware real.
- Evaluacion comparativa de backend NPU frente a CPU: permite contrastar el rendimiento del mismo modelo base ejecutado en QNN frente a whisper.cpp en CPU en el mismo telefono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que velocidad, consumo de memoria y precision en un telefono real aun no se han medido; la unica comprobacion es que el texto de un clip de prueba en el simulador QNN coincide con el del modelo original.

## Requisitos de hardware

- NPU Qualcomm del Snapdragon 8 Elite (SM8750) exclusivamente; el paquete esta precompilado para ese SoC y no es portable a otros.
- 8 GB de RAM o mas en el dispositivo, segun la ficha del autor.
- Tamano del paquete descargado: 1,89 GB (`wwt-whisper-sk-snapdragon-SM8750-split8.zip`).
- No cabe en GPU de consumo (RTX 4090, etc.) en el formato distribuido: el artefacto es LiteRT/QNN para Android, no safetensors ni GGUF.
- Opciones de despliegue: la app "What was that?" en Android; para otros entornos habria que usar el modelo base `kinit/whisper-large-v3-turbo-sk` con sherpa-onnx, whisper.cpp o vLLM/TGI (no probado con este paquete).
- Latencia y throughput: no disponibles (no medidos en telefono real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwt-tester-transcript-whisper-sk-sm8750` | no disponible (base Whisper large-v3-turbo) | no disponible | no medido en dispositivo | MIT | Hugging Face, solo SM8750 |
| `kinit/whisper-large-v3-turbo-sk` | no disponible | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| Whisper large-v3-turbo (OpenAI) | 809 M | ventana de audio de 30 s | benchmarks publicados por OpenAI | MIT | Hugging Face, ampliamente soportado |
| whisper.cpp / sherpa-onnx builds de Whisper | variable segun cuantizacion | ventana de audio de 30 s | depende del backend | MIT | Multiples repositorios |

La comparativa se limita a modelos de la misma familia porque el paquete es una conversion del modelo base; no se dispone de datos de rendimiento propios para comparar numericamente.

## Limitaciones y advertencias

- Build de pruebas ("tester"): el autor advierte que puede fallar o ser reemplazada en cualquier momento; no es apta para produccion sin validacion previa.
- Sin mediciones en telefono real: velocidad, memoria y precision en hardware SM8750 no estan verificadas.
- Restriccion de hardware: solo funciona en Snapdragon 8 Elite (SM8750); no hay variante para otros SoC ni para CPU/GPU de escritorio.
- Idioma unico: solo eslovaco; no se garantiza comportamiento en otros idiomas.
- Salida potencialmente en minusculas y sin puntuacion por el entrenamiento del modelo base con texto normalizado.
- Riesgo de alucinacion y errores de transcripcion inherente a Whisper, especialmente en audio ruidoso o con acentos marcados.
- Licencia MIT: permite uso comercial, pero exige atribucion a los autores del modelo base (`kinit/whisper-large-v3-turbo-sk`) y a BrnCorp.ie.
- El paquete se distribuye como zip de 1,89 GB; la app debe verificar el sha256 `11698756bbf0c81b75d9251ad8c320ee90b6335fd4a0ce4b4f81aebcd49b73ce` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-sk-sm8750
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- App "What was that?" (BrnCorp.ie): no disponible (no se proporciona URL en la informacion)
- LiteRT: no disponible (no se proporciona URL en la informacion)
- sherpa-onnx: no disponible (no se proporciona URL en la informacion)
