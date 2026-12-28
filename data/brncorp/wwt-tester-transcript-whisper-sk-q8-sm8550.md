# BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8550

## Resumen

El modelo `BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8550` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco, empaquetado para ejecucion en el NPU de Qualcomm en Android mediante LiteRT y QNN. Lo publica BrnCorp.ie como build de prueba para su aplicacion "What was that?", orientada a transcripcion offline de llamadas y reuniones sin que los datos salgan del dispositivo. No es un modelo entrenado desde cero: deriva de `kinit/whisper-large-v3-turbo-sk`, un Whisper large-v3-turbo adaptado al eslovaco, cuyos pesos se convierten para inferencia on-device sin entrenamiento adicional.

La relevancia practica del paquete es la cuantizacion y el precompilado por hardware: los pesos del encoder se almacenan en 8 bits con activaciones de 16 bits y el resultado se compila exclusivamente para Snapdragon 8 Gen 2 (SM8550). El repositorio ocupa 1,2 GB y contiene un ZIP descargable que la app verifica por sha256. La licencia MIT del modelo base se mantiene, lo que facilita su reutilizacion, aunque el alcance real del articulo es limitado: es un tester, nunca medido en telefono, con precision y velocidad pendientes de validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) adaptado al eslovaco y convertido a LiteRT |
| Parametros totales | no disponible (modelo base: Whisper large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | 8-bit en pesos del encoder y 16-bit en activaciones (sufijo `-q8`); weights fp16 o int8 |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | paquete LiteRT/QNN precompilado en ZIP (`wwt-whisper-sk-snapdragon-SM8550-q8.zip`, 1,18 GB); no se indica si expone safetensors o GGUF |
| Recursos requeridos | NPU Qualcomm Snapdragon 8 Gen 2 (SM8550), 8 GB de RAM o mas |

## Arquitectura y entrenamiento

El modelo base `kinit/whisper-large-v3-turbo-sk` pertenece a la familia Whisper large-v3-turbo, un encoder-decoder transformer disenado para ASR con ventanas de audio de 30 segundos y soporte multilingue. Segun la model card, los autores han adaptado dicho modelo al eslovaco mediante normalizacion de texto y un ajuste sobre el idioma; el detalle exacto de la composicion del dataset, numero de tokens y el procedimiento de entrenamiento no aparece en la informacion disponible.

La aportacion de BrnCorp en este repositorio es puramente de despliegue: los pesos heredados se cuantizan (8 bits en encoder con activaciones de 16 bits para los paquetes `-q8`) y se compilan con LiteRT y QNN para ejecutar en el NPU del Snapdragon. No hay entrenamiento adicional ni ajuste de la arquitectura; la libreria declarada es `litert` y el pipeline se declara `automatic-speech-recognition`. El paquete se compila y precompila para una unica plataforma (SM8550), lo cual explica parte del peso de 1,18 GB.

## Capacidades

- Transcripcion de voz a texto en eslovaco, orientada a llamadas y reuniones.
- Ejecucion totalmente offline en el dispositivo, sin envio de audio a servidores.
- Inferencia acelerada por el NPU Qualcomm (QNN) en Snapdragon 8 Gen 2 (SM8550).
- Inicializada la salida en minusculas y sin puntuacion cuando el texto de entrenamiento estaba normalizado, segun la model card.
- Uso directo desde la app "What was that?" mediante descarga y verificacion sha256 del paquete.
- No dispone de tool calling, modo thinking, vision ni audio adicional no declarado.
- No se documenta soporte multilingue distinto del eslovaco, pese a que el base Whisper es multilingue.

## Casos de uso

- Transcripcion de llamadas privadas en Android: la app graba y transcribe en local usando el NPU, evitando salida a la nube por motivos de confidencialidad y cumplimiento (RGPD/DSA) en el contexto de llamadas.
- Notas de reuniones offline: el paquete permite generar el transcript en dispositivos con Snapdragon 8 Gen 2 sin conexion, util para campos, hospitales o zonas sin cobertura.
- Aplicaciones accesibles: transcripcion en tiempo real de conversaciones presenciales para usuarios con discapacidad auditiva, aprovechando el offline y la privacidad.
- Automatizacion de captura de audio en interiores: integracion de transcripcion en apps de grabacion de telefonos o smartwatch (si el hardware soporta QNN), sin enviar datos a servidores.
- Prototipado de ASR en eslovaco: uso por desarrolladores que necesitan un modelo cuantizado para pruebas on-device antes de desplegar en produccion, comprobando calidad con el ZIP ya empaquetado.
- Procesado en lotes de grabaciones de campo: transcripcion de entrevistas o encuestas recogidas en eslovaco en un telefono compatible, con posterior revision en escritorio.
- Como componente de prueba en apps de conformidad/transcripcion legal: el tamaño y el hash permiten una cadena de verificacion reproducible del paquete usado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que el paquete **no ha sido medido en un telefono todavia**: solo se ha verificado un clip de prueba en el simulador QNN. Se menciona que el mismo paquete para Snapdragon 8 Elite paso en un telefono real, pero no se facilitan metricas (WER, CER, latencia ni memoria).

## Requisitos de hardware

- VRAM estimada: no disponible. En telefono se recomienda 8 GB de RAM o mas; el repositorio ocupa 1,2 GB, lo cual da una cota inferior del paquete mas overhead de ejecucion.
- GPU/NPU: exclusivamente Snapdragon 8 Gen 2 (SM8550) con NPU Qualcomm; el paquete esta precompilado para ese SoC con LiteRT + QNN. No se documenta ejecucion en GPU de escritorio.
- Consumer GPU: no aplica / no disponible; el paquete no esta pensado para ejecucion en GPU de escritorio.
- Opciones de despliegue: LiteRT + QNN en Android dentro de la app "What was that?"; la model card menciona `sherpa-onnx` para la conversion en general, pero no detalla un binario distribuible aparte.
- Latencia y throughput: no disponibles (sin mediciones publicadas en dispositivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-whisper-sk-q8-sm8550 | no disponible (base: Whisper large-v3-turbo) | no disponible (30 s de audio Whisper) | sin mediciones publicadas | MIT | ZIP LiteRT/QNN para SM8550, 1,18 GB |
| kinit/whisper-large-v3-turbo-sk | no disponible | no disponible | no disponible | MIT | repositorio HF original del base |
| Whisper large-v3-turbo (OpenAI) | ~809 M (referencia de la familia; no verificado en esta ficha) | 30 s de audio | benchmarks publicados ampliamente pero no citados aqui | MIT | safetensors, GGUF, etc. |
| Otros modelos ASR cuantizados para Android | no disponible | no disponible | no disponible | depende del modelo | GGUF / LiteRT |

La comparativa cuantitativa no puede cerrarse porque faltan datos especificos en la ficha: ni siquiera hay resultados de WER del base `kinit/whisper-large-v3-turbo-sk` en la informacion proporcionada.

## Limitaciones y advertencias

- Es un **tester**: la model card advierte que puede fallar o cambiar en cualquier momento y que el rendimiento real en telefono no esta medido.
- Compilado exclusivamente para Snapdragon 8 Gen 2 (SM8550); no funciona en otros Snapdragon ni en otros dispositivos.
- Requiere 8 GB de RAM o mas; telefonos con menos memoria no cumplen el minimo documentado.
- Solo eslovaco declarado (idioma `sk`); no hay garantia de transcripcion correcta de otros idiomas.
- La salida puede salir en minusculas y sin puntuacion por la normalizacion del entrenamiento, lo que limita su uso como texto final legible.
- Riesgo habitual de alucinacion de Whisper en silencios, ruido o acentos no vistos; no hay evaluacion de sesgo publicada.
- La licencia MIT permite uso comercial, pero el caracter de "tester" implica que no hay garantias de disponibilidad, estabilidad ni exactitud.
- No hay benchmarking publico que permita dimensionar WER, latencia ni consumo de memoria; en produccion conviene validar con un corpus propio antes de confiar en el paquete.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8550
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Aplicacion del autor: BrnCorp.ie ("What was that?", no se proporciona URL directa en la informacion disponible)
