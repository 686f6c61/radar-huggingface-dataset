# diarizeapp/granite-speech-5.0-470m-turboctc-onnx-qnn

## Resumen

Granite Speech 5.0 470M TurboCTC es un modelo de reconocimiento automatico del habla (ASR) basado en arquitectura conformer y decodificacion CTC, desarrollado originalmente por IBM dentro de la familia Granite. Esta ficha concreta corresponde a una compilacion precompilada en formato QNN `EPContext` realizada por el usuario `diarizeapp`, orientada a ejecutar el modelo sobre la NPU Hexagon (HTP v73, SoC model 60) de los chips Qualcomm Snapdragon X Elite.

El modelo resuelve transcripcion de voz multilingue (ingles, frances, aleman, espanol, portugues, italiano y japones) con una ventana de entrada de 4,0 segundos a 50 Hz y una salida de logits de 16.384 clases, decodificada de forma voraz con CTC. La relevancia de esta variante radica en que permite inferencia en NPU local con una latencia medida de 35,9 ms por ventana, lo que habilita ASR en tiempo real en portatiles con Snapdragon X Elite sin depender de la nube.

El modelo base tiene 470 millones de parametros y se distribuye bajo licencia Apache 2.0. Esta build concreta pesa 2,0 GB en el repositorio y esta atada a la version de QAIRT (2.53.0.261127142438) y a la arquitectura HTP indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificacion CTC (turboCTC) |
| Parametros totales | 470 M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de entrada fija de 4,0 s a 50 Hz (`input_features` [1, 200, 320]) |
| Tipos de cuantizacion | Compilacion QNN `EPContext` para NPU Hexagon; no se detallan niveles de cuantizacion |
| Idiomas soportados | en, fr, de, es, pt, it, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_qnn_ctx.onnx` + ficheros `*_qnn.bin` de contexto QNN) |
| Modelo base | ibm-granite/granite-speech-5.0-470m-turboctc |
| Entrada / salida | `input_features` [1, 200, 320] -> `logits` [1, 50, 16384] |
| Decodificacion | CTC voraz, blank id 0, tokenizer en `tokenizer.json` |
| Toolchain | QAIRT 2.53.0.261127142438, onnxruntime 1.32.0, onnxruntime-qnn 2.9.0 |
| Latencia medida | 35,9 ms por ventana; coseno 0,9999053552746773 frente a CPU |
| Tamano del repo | 2,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura conformer, un hibrido de bloques de atencion y convolucion muy habitual en ASR moderno, con cabeza de decodificacion CTC. La variante "TurboCTC" del modelo base de IBM emplea decodificacion CTC voraz sobre una salida de 16.384 clases con blank id 0, lo que elimina la necesidad de un decodificador autoregresivo y reduce drasticamente la latencia de inferencia. La entrada se organiza como ventanas de 4,0 segundos muestreadas a 50 Hz (200 frames de 320 dimensiones) y produce 50 pasos de salida con 16.384 logits cada uno.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Esta build concreta no ha sido reentrenada: es una compilacion del modelo base de IBM para el plugin EP de `onnxruntime-qnn`, con el grafo exportado a `EPContext` y un binario de contexto QNN asociado. La innovacion tecnica destacable de esta variante es precisamente esa compilacion para NPU Hexagon, que fija la ventana de entrada y la salida de logits y permite ejecutar el modelo con el plugin QNN sin fallback a CPU (`session.disable_cpu_ep_fallback=1`).

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en siete idiomas: ingles, frances, aleman, espanol, portugues, italiano y japones.
- Decodificacion CTC voraz con blank id 0, sin decodificador autoregresivo, lo que simplifica el pipeline de inferencia.
- Procesamiento por ventanas fijas de 4,0 segundos a 50 Hz, adecuado para transcripcion en streaming por fragmentos.
- Ejecucion en NPU Hexagon (HTP v73) de Snapdragon X Elite mediante el plugin `onnxruntime-qnn`.
- No se mencionan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripcion en tiempo real en portatiles Snapdragon X Elite: el modelo procesa ventanas de 4,0 s en 35,9 ms sobre NPU, lo que permite transcripcion continua con margen de sobra respecto al tiempo real y sin consumo de GPU ni de nube.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse en NPU local con licencia Apache 2.0, se integra en editores, notas o clientes de correo sin enviar audio a servidores externos.
- Subtitulado de reuniones y videollamadas: la ventana fija de 4,0 s y la decodificacion CTC voraz facilitan la generacion de subtitulos por fragmentos con baja latencia.
- Asistentes de voz offline en entornos sin conectividad: al no requerir red, es adecuado para aplicaciones de campo, sanidad o industria donde el audio no puede salir del dispositivo.
- Transcripcion multilingue en atencion al cliente: cubre siete idiomas con un unico modelo de 470 M, lo que simplifica el despliegue en comparacion con mantener un modelo por idioma.
- Pipelines de analitica de audio en edge: la salida de logits [1, 50, 16384] puede alimentar etapas posteriores de diarizacion, puntuacion o extraccion de palabras clave en el mismo dispositivo.
- Prototipado de ASR en Windows on ARM: al estar compilado para QAIRT y `onnxruntime-qnn` concretos, sirve como referencia reproducible para validar el rendimiento de la NPU Hexagon en tareas de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es la latencia medida de 35,9 ms por ventana de 4,0 s en NPU Hexagon, con una similitud coseno de 0,9999053552746773 frente a la ejecucion en CPU, lo que indica una fidelidad numerica practicamente identica a la version de referencia.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v73, SoC model 60, correspondiente a Qualcomm Snapdragon X Elite.
- No cabe en GPU consumer convencionales en esta build: el binario `*_qnn.bin` esta atado a la arquitectura HTP y a la version de QAIRT indicadas.
- Para otros dispositivos o SDKs es necesario recompilar con `granite_pipeline.py` a partir de los pesos ONNX portables (`diarizeapp/granite-speech-5.0-470m-turboctc-onnx`).
- Despliegue: `onnxruntime` 1.32.0 con `onnxruntime-qnn` 2.9.0, registrando el plugin EP QNN, seleccionando el `OrtEpDevice` de NPU y abriendo `model_qnn_ctx.onnx`. No se deben pasar `soc_model` ni `htp_arch` en tiempo de ejecucion.
- Los ficheros `model_qnn_ctx.onnx` y `*_qnn.bin` deben mantenerse juntos, ya que la ruta al binario de contexto es relativa.
- Latencia estimada: 35,9 ms por ventana de 4,0 s (dato medido por el autor). No se proporciona throughput agregado ni consumo energetico.
- VRAM estimada: no disponible; el modelo se ejecuta en NPU, no en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| diarizeapp/granite-speech-5.0-470m-turboctc-onnx-qnn | 470 M | 4,0 s a 50 Hz | en, fr, de, es, pt, it, ja | Apache 2.0 | ONNX + QNN EPContext | Compilado para NPU Hexagon HTP v73 |
| ibm-granite/granite-speech-5.0-470m-turboctc | 470 M | no disponible | en, fr, de, es, pt, it, ja | Apache 2.0 | no disponible | Modelo base original de IBM |
| diarizeapp/granite-speech-5.0-470m-turboctc-onnx | 470 M | 4,0 s a 50 Hz | en, fr, de, es, pt, it, ja | Apache 2.0 | ONNX portable | Pesos ONNX portables del mismo autor |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en calidad de transcripcion frente a alternativas de la misma categoria (por ejemplo, otros modelos ASR conformer o CTC de tamano similar), por lo que la comparativa se limita a parametros, licencia, formato y disponibilidad.

## Limitaciones y advertencias

- El binario QNN esta atado a la version de QAIRT 2.53.0.261127142438 y a la arquitectura HTP v73 (SoC model 60); no funcionara en otros dispositivos o SDKs sin recompilacion.
- La ventana de entrada es fija de 4,0 s a 50 Hz; audio de duracion distinta requiere troceado o padding por parte del pipeline.
- La decodificacion CTC voraz no incorpora modelo de lenguaje externo, lo que puede penalizar la precision en audio ruidoso o con vocabulario tecnico.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones por idioma en la informacion disponible.
- El campo `language` del repositorio aparece como `en` en los metadatos de Hugging Face, aunque la model card declara siete idiomas; conviene verificar el comportamiento real por idioma antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de componentes de Qualcomm (QAIRT, plugin QNN) puede introducir condiciones adicionales que no se detallan en la informacion disponible.
- El modelo tiene un numero reducido de descargas (62) y cero likes en el momento de la consulta, lo que sugiere poca validacion comunitaria de esta build concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/granite-speech-5.0-470m-turboctc-onnx-qnn
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Pesos ONNX portables: https://huggingface.co/diarizeapp/granite-speech-5.0-470m-turboctc-onnx
