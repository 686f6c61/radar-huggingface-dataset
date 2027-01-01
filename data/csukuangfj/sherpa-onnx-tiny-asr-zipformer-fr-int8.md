# csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr-int8

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr-int8` es un paquete de modelos ONNX para reconocimiento automatico del habla (ASR) en frances, derivado del checkpoint bilingue frances-aleman de `TelegramMessenger/TinyASR`. El autor, csukuangfj, lo exporta y cuantiza a INT8 mediante el proyecto sherpa-onnx, con el objetivo de ofrecer inferencia ligera y portable en CPU y dispositivos de borde sin necesidad de GPUs dedicadas.

El modelo emplea la arquitectura Zipformer, un transformer eficiente para ASR de extremo a extremo con encoder, decoder y joiner (esquema transducer/RNN-T). El repositorio ocupa aproximadamente 0,1 GB e incluye los grafos ONNX en FP32 y cuantizados a INT8, junto con el vocabulario en `tokens.txt`.

Su relevancia actual radica en que permite desplegar ASR en frances con un footprint muy reducido, integrarlo en aplicaciones nativas mediante sherpa-onnx y ejecutarlo en entornos con recursos limitados, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer encoder-decoder-joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 e INT8 (cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `joiner.int8.onnx`, `decoder.onnx` en FP32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer, un diseno de transducer para reconocimiento automatico del habla que combina un encoder jerarquico con atencion eficiente, un decoder recurrente y un joiner que calcula las probabilidades de emision. Los grafos se exportan desde el checkpoint de `TelegramMessenger/TinyASR` mediante `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx.

Durante la exportacion se aplica cuantizacion dinamica de ONNX Runtime para generar los ficheros `*.int8.onnx` a partir de los grafos FP32. El decoder recurrente se mantiene en FP32 (`decoder.onnx`) para preservar la precision, mientras que el encoder y el joiner se usan en INT8. El vocabulario original `tokens.json` se convierte a `tokens.txt`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en frances a partir de audio convertido a PCM de 16 bits.
- Inferencia de extremo a extremo con esquema transducer (encoder, decoder y joiner).
- Ejecucion en CPU y dispositivos de borde mediante sherpa-onnx, sin requerir GPU.
- Empleo de modelos cuantizados INT8 para reducir memoria y latencia.
- Compatibilidad con builds nativos de sherpa-onnx que incluyan soporte de TinyASR Zipformer.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado y transcripcion de audio en frances en aplicaciones de escritorio o moviles: el paquete ONNX INT8 puede integrarse en un binario nativo con sherpa-onnx y transcribir voz sin conexion a la red.
- Asistentes de voz embebidos en dispositivos de borde: su tamano reducido (repositorio de 0,1 GB) y la ejecucion en CPU lo hacen adecuado para raspberry Pi o dispositivos IoT que necesiten comandos de voz en frances.
- Transcripcion de notas de voz en aplicaciones de mensajeria: el modelo puede procesar audio PCM de 16 bits y devolver texto en frances en un pipeline local.
- Generacion de subtitulos para contenido audiovisual en frances: se puede usar en herramientas de postproduccion que requieran transcripcion rapida sin dependencias de la nube.
- Sistemas de atencion al cliente con reconocimiento de voz en frances: sirve como primera etapa ASR en un pipeline que luego pase el texto a un modelo de lenguaje.
- Prototipado e investigacion en ASR de bajo coste: permite experimentar con Zipformer en frances y comparar el efecto de la cuantizacion INT8 frente a FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse sobre ONNX Runtime en CPU, no requiere VRAM dedicada.
- GPU recomendadas: no disponible; el paquete esta orientado a ejecucion en CPU.
- Cabida en GPU de consumo: no aplica para el flujo previsto; puede ejecutarse en CPU de consumo general.
- Opciones de despliegue: sherpa-onnx (build con soporte de TinyASR Zipformer), ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base `TelegramMessenger/TinyASR` es el origen del checkpoint; no se dispone de cifras de parametros, contexto ni rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo solo soporta frances; no se documenta cobertura multilingue.
- No se dispone de datos sobre sesgos, dominios de entrenamiento ni calidad en audio ruidoso.
- Riesgo de alucinacion en transcripciones no evaluado en la informacion disponible.
- La cuantizacion INT8 puede introducir perdida de precision frente al checkpoint FP32; el decoder se mantiene en FP32 por este motivo.
- Requiere una build de sherpa-onnx con soporte especifico de TinyASR Zipformer; versiones sin ese soporte no podran cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el `LICENSE` del modelo base para confirmar condiciones aplicables.
- El test de audio de referencia proviene de Google FLEURS (CC BY 4.0), por lo que su uso debe respetar esa licencia.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint dequantizado: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/fr-de/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Pull request de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
