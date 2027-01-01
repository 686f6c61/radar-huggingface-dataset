# csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr

## Resumen

`sherpa-onnx-tiny-asr-zipformer-fr` es un paquete de modelos ONNX para reconocimiento automatico del habla (ASR) en frances, exportado por el desarrollador csukuangfj a partir del checkpoint desquantizado `fr-de` de la familia TinyASR de TelegramMessenger. La arquitectura subyacente es Zipformer, un codificador de tipo transformer con conexiones recurrentes por bloques, adaptada al paradigma transducer (encoder, decoder y joiner) habitual en ASR en streaming. El objetivo del paquete es ofrecer un modelo de reconocimiento de voz ligero, listo para ejecutarse con la libreria sherpa-onnx en entornos sin GPU.

La relevancia de esta publicacion radica en que traduce un checkpoint de investigacion a un formato de despliegue portable: los grafos FP32 se exportan con `scripts/tiny_asr/export_onnx.py` y se cuantizan dinamicamente a INT8 con ONNX Runtime, de modo que el repositorio ocupa unos 0,5 GB y puede ejecutarse en CPU, movil o dispositivos embebidos. El modelo esta especializado en frances y se distribuye bajo licencia Apache 2.0.

Conviene tener en cuenta que el repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que se trata de un artefacto reciente y poco validado por la comunidad. No se dispone de datos publicados de tamano de parametros, ventana de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer: encoder, decoder y joiner), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de ASR en streaming; no se publica la ventana de audio) |
| Tipos de cuantizacion | FP32 y cuantizacion dinamica INT8 de ONNX Runtime; el decoder recurrente se mantiene en FP32 |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder`, `decoder`, `joiner`; variantes `*.int8.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento

La model card indica que los modelos ONNX derivan del checkpoint desquantizado frances y aleman (`fr-de/model.dequantized.safetensors`, SHA-256 `19893e6e4377780f2636779680c6eedee512498f2fb7038c7a78d9e093e5c70b`) publicado en `TelegramMessenger/TinyASR`. La exportacion la realiza sherpa-onnx mediante `scripts/tiny_asr/export_onnx.py`, que separa la red en tres grafos: encoder, decoder y joiner. Sobre los grafos FP32 se aplica cuantizacion dinamica de ONNX Runtime para generar los ficheros `*.int8.onnx`, y se convierte el `tokens.json` original en `tokens.txt`.

El autor recomienda una combinacion concreta de ficheros: `decoder.onnx` en FP32 junto con `encoder.int8.onnx` y `joiner.int8.onnx`, lo que indica que la cuantizacion del decoder recurrente degrada la calidad y se evita deliberadamente. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (mas alla de mencionar un checkpoint conjunto fr-de), ni si se aplicaron tecnicas de RLHF, DPO u otras.

## Capacidades

- Reconocimiento automatico del habla en frances a partir de audio convertido a PCM de 16 bits.
- Inferencia en streaming mediante la arquitectura transducer (encoder, decoder y joiner).
- Ejecucion con sherpa-onnx en CPU y plataformas sin GPU, gracias a los grafos ONNX cuantizados a INT8.
- Soporte nativo en la libreria sherpa-onnx a traves del PR 4641, que anade soporte de TinyASR Zipformer.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, deteccion de idioma ni reconocimiento multilingue: el modelo esta etiquetado solo para `fr`.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de ASR).

## Casos de uso

- Subtitulado y transcripcion de audio en frances: el paquete permite transcribir ficheros de audio o flujos en directo con sherpa-onnx, y su naturaleza transducer lo hace apto para streaming con baja latencia en CPU.
- Asistentes de voz embebidos: al ejecutarse como ONNX en CPU, puede integrarse en dispositivos sin GPU (Raspberry Pi, moviles, electrodomesticos) para comandos de voz en frances.
- Procesado por lotes de grabaciones en servidores sin GPU: la cuantizacion INT8 reduce el consumo de memoria y permite levantar varias instancias en paralelo en un mismo servidor.
- Transcripcion de reuniones o llamadas en entornos empresariales franceses: se puede desplegar detras de un servicio HTTP y procesar audio PCM de 16 bits sin dependencias de CUDA.
- Pipelines de investigacion y evaluacion: al derivar de un checkpoint concreto de TinyASR, sirve para reproducir comparaciones entre el modelo original y su version ONNX/INT8 sobre corpus como Google FLEURS.
- Prototipado rapido de aplicaciones de voz: la disponibilidad de ficheros encoder, decoder y joiner separados facilita experimentar con distintas combinaciones de precision sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica referencia de evaluacion es un audio de prueba derivado de `10043298898524273336.wav` del split de test `fr_fr` de Google FLEURS (CC BY 4.0), sin transcripcion ni metrica (WER) reportada.

## Requisitos de hardware

- VRAM estimada: no disponible. Los grafos ONNX cuantizados a INT8 y el repo de 0,5 GB apuntan a una huella de memoria de cientos de MB en RAM, ejecutable en CPU.
- GPU recomendadas: no se indica ninguna; el diseno del paquete esta orientado a CPU mediante ONNX Runtime.
- GPU de consumo: no aplica estrictamente, aunque los grafos ONNX pueden ejecutarse con el provider de CUDA de ONNX Runtime si la libreria lo soporta.
- Opciones de despliegue: sherpa-onnx (opcion prevista y documentada, requiere una build con soporte de TinyASR Zipformer, ver PR 4641); ONNX Runtime directamente con los grafos `encoder`/`decoder`/`joiner`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada (tamano de parametros, WER ni latencia) para este paquete ni para sus alternativas. La unica referencia estructural es el checkpoint de origen `TelegramMessenger/TinyASR`, del que este repositorio es una exportacion ONNX cuantizada; no se han encontrado en la informacion disponible otros modelos ONNX para ASR en frances con los que contrastar cifras.

## Limitaciones y advertencias

- El modelo esta especializado unicamente en frances; no hay evidencia de soporte para otros idiomas, pese a derivar de un checkpoint conjunto fr-de.
- La cuantizacion dinamica INT8 puede introducir perdida de precision en la transcripcion; el propio autor recomienda mantener el decoder en FP32 (`decoder.onnx`) y cuantizar solo encoder y joiner.
- Riesgo de alucinacion en audio ruidoso o con habla superpuesta, comportamiento habitual en modelos transducer, no cuantificado en la informacion disponible.
- Requiere una build de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); versiones anteriores no podran cargar estos ficheros.
- El requisito de audio en PCM de 16 bits obliga a preprocesar la entrada (resampleo y conversion de formato) antes de la inferencia.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse tambien las condiciones del modelo base `TelegramMessenger/TinyASR` y del dataset de evaluacion Google FLEURS (CC BY 4.0) si se redistribuyen derivados.
- Popularidad muy baja (0 descargas, 1 like) y fecha de creacion reciente: existe poco valoracion externa de su calidad en produccion.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint desquantizado fr-de: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/fr-de/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba Google FLEURS (fr_fr): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/fr_fr/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
