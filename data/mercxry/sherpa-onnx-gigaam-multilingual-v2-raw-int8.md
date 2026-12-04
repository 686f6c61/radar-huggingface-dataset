# mercxry/sherpa-onnx-gigaam-multilingual-v2-raw-int8

## Resumen

GigaAM-Multilingual-v2 (RNN-T, raw head) para sherpa-onnx en int8 es un modelo de reconocimiento automatico del habla (ASR) exportado desde el modelo original ai-sage/GigaAM-Multilingual-v2, en su revision `rnnt`, al formato de transducer offline de NeMo que consume sherpa-onnx. El modelo base lo desarrolla ai-sage (Sber), y esta version la publica el usuario mercxry como artefacto listo para inferencia en produccion. Resuelve el problema de desplegar un ASR multilingue de cobertura amplia (22 idiomas, con enfasis en ruso y lenguas de la orbita postsovietica) sin necesidad de PyTorch ni de la pila NeMo completa.

Tecnicamente es un RNN-T (transducer con joiner y predictor) con encoder de contexto completo (offline), es decir, procesa el audio entero de una vez en lugar de en streaming. La cabeza exportada es la "raw": salida en minusculas y sin puntuacion, con 2026 tokens BPE mas blank. El encoder se cuantiza a int8 dinamico (QUInt8) mientras que decoder y joiner permanecen en fp32. La condicion de idioma queda fijada a `auto` dentro del grafo del encoder.

Es relevante ahora porque ofrece una via de despliegue ligera (repo de 0,8 GB, licencia MIT, formato ONNX) para un ASR que cubre idiomas poco atendidos por los modelos comerciales habituales, y porque el ecosistema sherpa-onnx permite integrarlo en CPU sin GPU. La limitacion practica clave es que el modelo upstream restringe la entrada de contexto completo a 30 segundos, por lo que audio mas largo debe segmentarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer NeMo: encoder + predictor + joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio por segmento (limite del modelo upstream de contexto completo) |
| Tipos de cuantizacion | encoder int8 dinamico (QUInt8); decoder y joiner en fp32 |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (22 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T en el sentido de NeMo, con un encoder que consume caracteristicas log-mel de 64 bins especificas de GigaAM (marcadas en los metadatos del encoder con `is_giga_am=1`, de modo que sherpa-onnx las calcula sin normalizacion adicional). El encoder es de contexto completo, no streaming, y la condicion de idioma se fija a `auto` dentro del propio grafo. La cabeza "raw" emite texto en minusculas y sin puntuacion, con un vocabulario de 2026 tokens BPE mas el token blank. Existe una cabeza alternativa "e2e" (con puntuacion y mayusculas) publicada en otro repositorio con los mismos pesos de encoder.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; son datos que corresponden al modelo base ai-sage/GigaAM-Multilingual-v2 y no se detallan en la informacion proporcionada. La innovacion tecnica de esta publicacion es el propio proceso de exportacion: se convierte la revision `rnnt` de PyTorch a los tres grafos ONNX que espera sherpa-onnx, se cuantiza solo el encoder a int8 dinamico y se preserva la paridad de salida con el modelo original, verificada en ruso, ingles, aleman, espanol, frances e italiano. El script `export-onnx.py` permite regenerar los artefactos y fijar un idioma concreto en lugar de `auto`.

## Capacidades

- Reconocimiento automatico del habla offline (transcripcion de audio a texto) en 22 idiomas.
- Salida "raw": texto en minusculas y sin puntuacion, adecuada para postprocesado propio o para pipelines que aplican puntuacion aparte.
- Cobertura multilingue amplia con enfasis en ruso, ingles y lenguas de Asia Central y el Caucaso (kazajo, kirguis, uzbeko, belaruso, bashkir, georgiano, armenio, turcomano, azeri, tayiko, tartaro), ademas de frances, espanol, aleman, italiano, neerlandes, polaco y portugues.
- Condicionamiento de idioma automatico integrado en el encoder (sin necesidad de indicar el idioma en tiempo de inferencia).
- Compatible con el pipeline `automatic-speech-recognition` de Hugging Face y con la libreria sherpa-onnx.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es exclusivamente un modelo ASR.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion por lotes de reuniones y entrevistas: se segmenta el audio con el VAD de sherpa-onnx en fragmentos de hasta 30 s y se transcribe cada uno con el modelo; el texto raw se pasa despues por un puntuador externo. Adecuado por su licencia MIT y su bajo coste en CPU.
- Subtitulado de contenido audiovisual en ruso y lenguas de Asia Central: el modelo cubre idiomas para los que hay pocos ASR open source, y la salida sin puntuacion encaja con el formato de subtitulos SRT que se postprocesa aparte.
- Atencion al cliente con transcripcion de llamadas: al ejecutarse en CPU via ONNX, se puede desplegar en el mismo servidor que el backend de telefonia sin GPU dedicada, transcribiendo cada turno de menos de 30 s.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de un repositorio de grabaciones para construir un indice de texto searchable; el formato ONNX y el tamano de 0,8 GB permiten paralelizar en varios procesos.
- Investigacion en linguistica computacional de lenguas minorizadas: permite obtener transcripciones de referencia en kazajo, kirguis, bashkir o tartaro con un modelo unico y licencia permisiva, sin depender de APIs comerciales.
- Prototipado rapido de asistentes de voz: integracion en una app de escritorio o movil mediante sherpa-onnx, con el encoder int8 para reducir el uso de memoria en dispositivos con recursos limitados.
- Evaluacion comparativa de ASR: al mantener paridad con el modelo PyTorch original, sirve como referencia cuantizada para medir la perdida de precision introducida por la cuantizacion int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las salidas coinciden con el modelo PyTorch original en clips de prueba en ruso, ingles, aleman, espanol, frances e italiano, sin aportar metricas WER/CER.

## Requisitos de hardware

- VRAM/RAM estimada: el repo completo ocupa 0,8 GB; el encoder int8 es el componente mayoritario, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria, ejecutable en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Si se usa GPU, cualquier tarjeta con soporte ONNX Runtime (RTX 4090, A100, H100) acelera el proceso, pero no es un requisito.
- Cabe en cualquier equipo consumer: portatiles, Raspberry Pi y moviles con sherpa-onnx; no necesita GPU dedicada.
- Opciones de despliegue: sherpa-onnx (probado con la version 2.0.3), ONNX Runtime directamente, y cualquier runtime compatible con ONNX. No esta pensado para vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de `num_threads=4` en el ejemplo sugiere paralelizacion por hilos en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM-Multilingual-v2 raw int8 (este) | RNN-T, encoder int8 | 22 | 30 s por segmento | MIT | ONNX (sherpa-onnx) |
| GigaAM-Multilingual-v2 e2e int8 | RNN-T, encoder int8 | 22 | 30 s por segmento | MIT | ONNX (sherpa-onnx) |
| Whisper (large-v3) | Transformer encoder-decoder | ~99 | 30 s por segmento | MIT | safetensors, GGUF, ONNX |
| ai-sage/GigaAM-Multilingual-v2 (original) | RNN-T | 22 | 30 s por segmento | MIT | PyTorch |

La alternativa mas directa es la cabeza e2e del mismo modelo, que anade puntuacion y mayusculas con los mismos pesos de encoder. Frente a Whisper large-v3, este modelo es mucho mas ligero en despliegue (0,8 GB frente a varios GB) y cubre mejor lenguas de Asia Central y el Caucaso, mientras que Whisper ofrece mayor cobertura de idiomas y contexto mas amplio en la practica. No se dispone de datos de WER para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Limite de 30 segundos por segmento de audio: es obligatorio segmentar audios mas largos (por ejemplo, con el VAD de sherpa-onnx) o se perdera contenido.
- Salida sin puntuacion ni mayusculas en esta cabeza; requiere postprocesado si se necesita texto formateado.
- Modelo offline (no streaming): no apto para transcripcion en tiempo real con baja latencia sin segmentacion previa.
- Riesgo de alucinacion y errores en audio ruidoso, con acentos marcados o en idiomas con pocos datos; no se han publicado tasas de error.
- La cuantizacion int8 del encoder puede introducir degradacion respecto al modelo fp32 original, aunque el autor afirma paridad en los clips probados.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni posibles sesgos demograficos o dialectales.
- Licencia MIT permisiva para uso comercial, heredada del modelo original, pero conviene verificar los terminos del modelo base ai-sage/GigaAM-Multilingual-v2 por si impone condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mercxry/sherpa-onnx-gigaam-multilingual-v2-raw-int8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Cabeza e2e: https://huggingface.co/mercxry/sherpa-onnx-gigaam-multilingual-v2-e2e-int8
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
