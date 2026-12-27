# BrnCorp/wwt-whisper-turbo-sk-npu-mediatek-ln32

## Resumen

`wwt-whisper-turbo-sk-npu-mediatek-ln32` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco derivado de `kinit/whisper-large-v3-turbo-sk`, a su vez ajuste fino de `openai/whisper-large-v3-turbo`. Lo publica BrnCorp.ie para su aplicacion Android "What was that?", orientada a transcripcion offline de llamadas y reuniones: el modelo se ejecuta integramente en el dispositivo, sin enviar audio a servidores externos.

El paquete no incorpora entrenamiento adicional: son los pesos del modelo base convertidos a LiteRT (compatible con sherpa-onnx) para ejecutarse en las NPU de MediaTek mediante la variante LiteRT correspondiente. El autor indica que las entradas de las capas LayerNorm se han reescalado para que quepan en enteros de 16 bits (de ahi el sufijo `ln32`), y que la compilacion en NPU se realiza en el propio telefono, por partes, en el primer uso.

Su relevancia es practica: demuestra un flujo de despliegue de Whisper large-v3-turbo en Android sobre aceleradores NPU de MediaTek (Dimensity 9300/9400/9500, con 8 GB de RAM o mas), con metricas medidas en un dispositivo concreto (MT6995): 5,5 % WER en audio limpio y 6,1 % en banda telefonica sobre 20 clips de FLEURS eslovaco, a 4x tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con atencion, segun el modelo base `whisper-large-v3-turbo`) |
| Parametros totales | no disponible (el modelo base es la variante turbo de Whisper large-v3; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la model card) |
| Tipos de cuantizacion | Pesos en fp16 o int8; variantes con sufijo `-q8` usan pesos de 8 bits y activaciones de 16 bits; entradas de LayerNorm reescaladas para caber en enteros de 16 bits |
| Idiomas soportados | Eslovaco (`sk`) |
| Licencia | MIT (la misma que el modelo base) |
| Formato de pesos | Paquete LiteRT para NPU MediaTek distribuido como `wwt-whisper-turbo-sk-npu-ln32.zip` (1,76 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper large-v3-turbo, un modelo encoder-decoder de transcripcion de voz con una ventana de audio de 30 segundos, heredada del modelo base `kinit/whisper-large-v3-turbo-sk`. No se ha realizado ningun entrenamiento adicional en este paso: la model card afirma explicitamente que los pesos son los del modelo base y que solo se han convertido para inferencia en dispositivo con LiteRT / sherpa-onnx.

La innovacion tecnica de este paquete es la adaptacion a la NPU de MediaTek: compilacion en el propio telefono por partes en el primer uso, escalado de las entradas de LayerNorm para que encajen en enteros de 16 bits (`ln32`) y empaquetado con verificacion de integridad mediante sha256 (`2c0fa7f091a06b2a5c595d9625a2ad8f38f6b9d3d8d04df5d4241a56b7003b91`). El autor advierte que, si el modelo base se entreno con texto normalizado, la salida puede aparecer en minusculas y sin puntuacion.

## Capacidades

- Transcripcion de voz a texto en eslovaco, en modo offline.
- Ejecucion en NPU de MediaTek (Dimensity 9300/9400/9500 con 8 GB de RAM o mas), con compilacion en el dispositivo en el primer uso.
- Integracion con la aplicacion Android "What was that?" para transcripcion de llamadas y reuniones sin salida de datos del telefono.
- Conversion y ejecucion mediante LiteRT y sherpa-onnx.
- Verificacion de integridad del paquete descargado mediante sha256.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni multilingues: el modelo esta especializado en eslovaco.
- No se documenta modo "thinking" ni otras capacidades especiales.

## Casos de uso

- Transcripcion offline de llamadas telefonicas en eslovaco: el modelo esta medido a 6,1 % WER en banda telefonica y 4x tiempo real en un MT6995, por lo que puede transcribir conversaciones en el propio telefono sin enviar audio a la nube.
- Transcripcion de reuniones en el dispositivo: la aplicacion "What was that?" usa este paquete para generar actas o notas de reuniones sin conexion, manteniendo el audio en el telefono.
- Aplicaciones Android de accesibilidad para usuarios eslovacos: dictado y subtitulado local con latencia de tiempo real (4x tiempo real medido), sin depender de conectividad.
- Cumplimiento y privacidad en entornos regulados: al ejecutarse en NPU local, permite transcribir grabaciones sensibles (sanidad, legal, RRHH) sin salida de datos, condicion habitual en despliegues con RGPD.
- Procesamiento por lotes de grabaciones en dispositivos de campo sin cobertura: el paquete es autocontenido (1,76 GB) y se puede descargar previamente y verificar su sha256 antes del despliegue.
- Prototipado de ASR eslovaco en movil: sirve como referencia para comparar el rendimiento de NPU MediaTek frente a CPU/GPU en tareas de transcripcion, dado que el autor publica WER y factor de tiempo real medidos.

## Benchmarks y rendimiento

Unicos datos publicados por el autor (FLEURS eslovaco, 20 clips, dispositivo MT6995):

| Metrica | Valor | Condiciones |
|---|---|---|
| WER | 5,5 % | Audio limpio, FLEURS sk, 20 clips |
| WER | 6,1 % | Banda telefonica, FLEURS sk, 20 clips |
| Velocidad | 4x tiempo real | MT6995 (Dimensity 9300/9400/9500) |
| Dispositivos MT6989, MT6991 y MT6993 | No medidos | Segun el autor |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR especializado.

## Requisitos de hardware

- NPU de MediaTek: Dimensity 9300/9400/9500 (MT6995 medido), con 8 GB de RAM o mas. Los modelos MT6989, MT6991 y MT6993 estan indicados como no medidos.
- VRAM/RAM estimada: el paquete ocupa 1,76 GB en disco y se carga en RAM del dispositivo; no se publica un requisito de memoria en ejecucion distinto de los 8 GB de RAM del telefono.
- GPU de escritorio: no disponible; este paquete esta orientado a NPU MediaTek en Android y LiteRT, no a GPUs de servidor.
- Opciones de despliegue: LiteRT en Android y sherpa-onnx; el zip se descarga en la aplicacion y se verifica con sha256.
- Latencia y throughput: 4x tiempo real medido en un MT6995 con 20 clips de FLEURS eslovaco. No se publican latencias absolutas ni throughput en otros dispositivos.
- Cabe en GPU de consumo: no aplica, al ser un paquete para NPU movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwt-whisper-turbo-sk-npu-mediatek-ln32` | no disponible (deriva de Whisper large-v3-turbo) | Whisper (ventana de 30 s, no confirmada) | WER 5,5 % limpio y 6,1 % banda telefonica en FLEURS sk (MT6995) | MIT | Hugging Face (BrnCorp) |
| `kinit/whisper-large-v3-turbo-sk` (modelo base) | no disponible | Whisper large-v3-turbo | No disponible en esta informacion | MIT (segun el paquete) | Hugging Face (kinit) |
| `openai/whisper-large-v3-turbo` (origen) | no disponible | Whisper large-v3-turbo | No disponible en esta informacion | MIT | Hugging Face / OpenAI |

Comparativa limitada: no se han encontrado en la informacion disponible los datos de parametros, contexto ni WER del modelo base o de alternativas eslovacas especificas.

## Limitaciones y advertencias

- La salida puede aparecer en minusculas y sin puntuacion si el modelo base se entreno con texto normalizado; conviene revisar el formateo antes de usarla en produccion.
- Especializado exclusivamente en eslovaco (`sk`); no se documenta soporte para otros idiomas.
- El rendimiento solo esta medido en un dispositivo (MT6995) con 20 clips de FLEURS; los resultados pueden diferir en otros SoC MediaTek (MT6989, MT6991 y MT6993 no se han medido).
- Dependencia fuerte del hardware: sin NPU MediaTek compatible, el paquete puede no ser utilizable; el autor no documenta fallback a CPU.
- La compilacion en NPU se realiza en el primer uso y por partes, lo que implica un coste inicial de arranque no cuantificado en la model card.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios o habla no eslovaca; no se han publicado evaluaciones especificas de este riesgo.
- Licencia MIT: permite uso comercial con atribucion, pero el autor solicita acreditar a los autores de `kinit/whisper-large-v3-turbo-sk`.
- Modelo sin descargas ni likes en Hugging Face en la fecha de creacion (2026-12-27); madurez y soporte comunitario no verificables.
- No se publican detalles sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-whisper-turbo-sk-npu-mediatek-ln32
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Aplicacion "What was that?" (BrnCorp.ie): no disponible (solo mencionada en la model card)
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible
