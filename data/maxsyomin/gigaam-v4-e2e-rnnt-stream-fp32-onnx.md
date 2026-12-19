# maxsyomin/gigaam-v4-e2e-rnnt-stream-fp32-onnx

## Resumen

`maxsyomin/gigaam-v4-e2e-rnnt-stream-fp32-onnx` es una exportación a ONNX en precisión FP32 del cabezal E2E RNNT del modelo de reconocimiento automático del habla GigaAM-v4, desarrollado originalmente por ai-sage. El repositorio, publicado por el usuario maxsyomin, empaqueta el modelo en cuatro grafos ONNX (`frontend.onnx`, `step.onnx`, `decoder.onnx` y `joint.onnx`) junto con el vocabulario de tokens (`pieces.txt`), pensados para inferencia en modo streaming dentro de Soufflé.

La exportación emplea el exportador ONNX oficial con streaming habilitado, una ventana de contexto futuro de 160 ms y una entrada de contexto dinámica. Soufflé alimenta audio a 16 kHz en fragmentos de 160 ms y arrastra el estado del modelo entre llamadas, lo que permite transcripción parcial incremental además de la transcripción final.

Su relevancia radica en que ofrece una alternativa lista para producción en entornos sin PyTorch, con licencia MIT heredada del modelo base, orientada a pipelines de ASR en tiempo real para ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E2E RNNT (transducer) exportado a ONNX en cuatro grafos: frontend, encoder step, predictor y joiner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de contexto futuro de 160 ms en modo streaming) |
| Tipos de cuantizacion | FP32 (unica variante publicada en este repo) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`frontend.onnx`, `step.onnx`, `decoder.onnx`, `joint.onnx`) + `pieces.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es GigaAM-v4 de ai-sage, un sistema de reconocimiento automático del habla con cabezal E2E RNNT (Recurrent Neural Network Transducer). La exportación divide la inferencia en un frontend de extraccion de caracteristicas con actualizacion de cache, un paso de encoder con actualizacion de cache, un predictor RNNT y un joiner RNNT. El modo streaming procesa audio de 16 kHz en bloques de 160 ms con 160 ms de contexto futuro y una entrada de contexto dinámica, manteniendo el estado entre llamadas sucesivas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La exportacion se realizo con el exportador ONNX oficial del proyecto, segun indica la model card.

## Capacidades

- Reconocimiento automático del habla en modo streaming con transcripcion parcial incremental antes del flush.
- Transcripcion final tras el cierre del flujo de audio.
- Atribucion de hablantes en dos carriles (two-lane speaker attribution), verificada en el test de streaming del autor.
- Soporte de ruso e ingles.
- Inferencia en runtime ONNX sin dependencia de PyTorch.
- Entrada de audio a 16 kHz en fragmentos de 160 ms con gestion explicita de estado entre llamadas.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado en directo de video en ruso o ingles: el modelo emite texto parcial a medida que llegan bloques de 160 ms, lo que permite mostrar subtitulos con baja latencia en retransmisiones o videollamadas.
- Transcripcion de reuniones con separacion de hablantes: la atribucion en dos carriles permite distinguir dos interlocutores en grabaciones de dos participantes sin necesidad de diarizacion externa.
- Integracion en aplicaciones de escritorio o moviles sin PyTorch: al ser grafos ONNX, puede ejecutarse con ONNX Runtime en entornos ligeros donde no es viable desplegar un stack de deep learning completo.
- Pipelines de atencion al cliente con transcripcion en tiempo real: el streaming con estado persistente entre llamadas encaja en servidores que procesan flujos de audio continuos por sesion.
- Indexacion y busqueda de archivos de audio: la transcripcion final alimenta motores de busqueda textual sobre grabaciones historicas en ruso o ingles.
- Sistemas de accesibilidad para personas con discapacidad auditiva: la salida parcial en tiempo real permite generar avisos visuales sincronizados con el audio.
- Evaluacion y prototipado de ASR en Soufflé: el repositorio incluye los grafos y el vocabulario necesarios para reproducir el test de streaming del autor sobre grabaciones de referencia en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 1,0 GB en FP32, lo que da una referencia aproximada del peso en disco y en memoria para los cuatro grafos ONNX.
- VRAM estimada para inferencia: no disponible de forma exacta; al ser FP32 y ocupar 1,0 GB en disco, el consumo en memoria sera del orden de gigabytes, aunque no se especifica.
- GPU recomendadas: no disponible. Al ejecutarse con ONNX Runtime, puede correr en CPU o en GPU compatibles con los execution providers de ONNX Runtime (CUDA, DirectML, entre otros).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1,0 GB, aunque no hay datos confirmados de latencia ni de consumo real.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) y el runtime de Soufflé, que es el entorno para el que se preparo la exportacion.
- Latencia y throughput estimados: no disponible. La model card solo indica que el test de streaming paso sobre una grabacion de referencia en ruso, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| maxsyomin/gigaam-v4-e2e-rnnt-stream-fp32-onnx | no disponible | no disponible (streaming 160 ms) | ru, en | MIT | ONNX |
| ai-sage/GigaAM-v4 (modelo base) | no disponible | no disponible | ru, en | MIT | pesos originales (no especificado) |
| Alternativas ASR streaming comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de ASR streaming.

## Limitaciones y advertencias

- Solo se publica la variante FP32; no hay versiones cuantizadas en este repositorio, lo que limita el despliegue en entornos con poca memoria.
- El modelo esta orientado a ruso e ingles; no se documenta soporte para otros idiomas.
- La exportacion depende de un contrato concreto de Soufflé (bloques de 160 ms, contexto futuro de 160 ms, estado entre llamadas); usarla fuera de ese flujo requiere adaptar la gestion de caches.
- No se han publicado benchmarks ni cifras de latencia o precision, por lo que el rendimiento en produccion no esta cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportacion reciente y poco validada por la comunidad.
- Riesgo de alucinacion en ASR: como cualquier sistema de reconocimiento del habla, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- La licencia MIT se hereda del modelo base; conviene revisar el archivo `LICENSE` del repositorio y las condiciones del modelo original ai-sage/GigaAM-v4 antes de uso comercial.
- No se documentan sesgos especificos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maxsyomin/gigaam-v4-e2e-rnnt-stream-fp32-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Pesos RNNT oficiales referenciados: https://huggingface.co/ai-sage/GigaAM-v4/tree/9fe3ebf50c9e0cce5eed60d546938632238b6a96
