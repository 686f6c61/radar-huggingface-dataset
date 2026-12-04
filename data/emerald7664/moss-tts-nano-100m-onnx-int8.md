# Emerald7664/MOSS-TTS-Nano-100M-ONNX-int8

## Resumen

MOSS-TTS-Nano-100M-ONNX-int8 es una version cuantizada a int8 dinamico del modelo de sintesis de voz MOSS-TTS-Nano-100M de OpenMOSS, reexportada a ONNX con pesos externos compartidos entre los grafos de prefill y decode. La publica el usuario Emerald7664 (referenciado como REALBITS en la model card) y su objetivo es reducir el peso del modelo de lenguaje de 640 MB en fp32 a unos 196 MB, manteniendo el codec de audio original en fp32. Esta pensada para inferencia en dispositivo (ONNX Runtime Mobile en Android) y logra tiempos de ejecucion por debajo del tiempo real en hardware movil de gama alta.

El modelo resuelve el problema de desplegar TTS neuronal de calidad en entornos con memoria y computo limitados, como telefonos o navegadores, sin renunciar a un pipeline autoregresivo completo con cache KV. La arquitectura combina un LM global (prefill y paso de decodificacion) con un LM local que muestrea frames de audio, mas un tokenizador de audio RVQ separado. El contexto y el tamano exacto en parametros no se detallan en la informacion disponible, aunque el nombre del modelo indica 100M de parametros.

Es relevante ahora porque demuestra que la cuantizacion dinamica int8 con deduplicacion de pesos compartidos puede reducir un 69 por ciento el tamano de descarga y acelerar un 40 por ciento la inferencia en Snapdragon 8 Gen 3, con una degradacion espectral de aproximadamente 2 dB sobre el ruido de fondo del fp32. La licencia Apache 2.0 y el soporte de tres idiomas (ingles, chino y japones) lo hacen apto para integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (LM global + LM local de muestreo) con codec de audio RVQ; exportado a ONNX |
| Parametros totales | 100M (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (quantize_dynamic de onnxruntime); codec en fp32 |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con datos externos (.onnx + .data), tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo es una reexportacion cuantizada del MOSS-TTS-Nano-100M original de OpenMOSS. La arquitectura sigue un esquema de dos niveles: un LM global que procesa el contexto completo en prefill y luego avanza token a token con cache KV en decode_step, y un LM local que genera los frames de audio con muestreo incorporado (top-p, top-k y penalizacion de repeticion). La salida se decodifica mediante un codec de audio RVQ independiente (MOSS-Audio-Tokenizer-Nano-ONNX), que se mantiene en fp32 porque la cuantizacion estatica int8 solo de convoluciones resulto aproximadamente el doble de lenta y con una ganancia de tamano despreciable.

La cuantizacion se realizo con `onnxruntime.quantization.quantize_dynamic` y `use_external_data_format=True`. Un paso posterior identifica que los grafos de prefill y decode_step comparten los mismos pesos del transformer global, conserva una unica copia como `moss_tts_global_shared_int8.data` (111 MB) y reescribe las referencias de datos externos de ambos grafos para que mapeen el mismo blob en memoria. No se anaden datos de entrenamiento ni se modifica el codec; los pesos provienen integramente del modelo base. No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Sintesis de voz a partir de texto (text-to-speech) en ingles, chino y japones.
- Generacion autoregresiva de audio con cache KV y decodificacion por frames.
- Streaming de audio mediante `decode_step.onnx`, con 49 tensores de estado nombrados.
- Muestreo configurable dentro del grafo local (top-p, top-k, penalizacion de repeticion).
- 18 voces integradas precodificadas como codigos RVQ en `browser_poc_manifest.json`.
- Ejecucion en dispositivo con ONNX Runtime Mobile y tokenizador SentencePiece como custom-op.
- No incluye clonacion de voz por microfono de serie; requiere codificar audio de referencia con el encoder del codec upstream.

## Casos de uso

- Lectura de notificaciones y accesibilidad en Android: el modelo cabe en ~196 MB de LM y logra 123 ms de tiempo hasta el primer audio en caliente en Snapdragon 8 Gen 3, adecuado para respuestas habladas inmediatas en lectores de pantalla.
- Asistentes de voz sin conexion: al ejecutarse con ONNX Runtime Mobile en CPU, permite sintesis local sin enviar texto a la nube, util en entornos con privacidad estricta o conectividad intermitente.
- Narracion de contenido en aplicaciones moviles: el streaming por frames con `decode_step.onnx` permite reproducir audio conforme se genera, reduciendo la latencia percibida en articulos o mensajes largos.
- Pruebas de concepto en navegador: el manifest incluye plantillas de prompt y voces precodificadas, lo que facilita demos web con los mismos grafos ONNX.
- Localizacion de interfaces para en, zh y ja: las 18 voces integradas cubren los tres idiomas soportados sin necesidad de entrenamiento adicional.
- Integracion en pipelines de CI para validacion de TTS: el reducido tamano del repo (0,2 GB) y la separacion clara entre LM y codec simplifican pruebas automatizadas de sintesis en contenedores.
- Prototipado de agentes conversacionales embebidos: combinado con un ASR y un LLM pequeno, el TTS int8 permite cerrar el bucle de voz en un solo dispositivo.

## Benchmarks y rendimiento

Los datos disponibles son medidas de eficiencia del autor, no benchmarks academicos estandar (MMLU, HumanEval, etc.).

| Metrica | fp32 (upstream) | int8 (este modelo) | Variacion |
|---|---:|---:|---:|
| Descarga del LM | 640 MB | ~196 MB | -69 % |
| RTF en CPU x86 de 4 hilos | 0,35 | 0,25 | -29 % |
| RTF en Snapdragon 8 Gen 3 | 0,60 | 0,36 | -40 % |
| Tiempo hasta primer audio (S8G3, streaming) | no disponible | 123 ms en caliente | nuevo |
| MAE de envolvente espectral vs fp32 | 0 dB (referencia) | ~2 dB sobre el ruido de fondo del fp32 | aceptable |

No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparativas con otros sistemas TTS en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 196 MB para el LM int8 mas unos 42 MB del codec fp32; en total en torno a 240 MB de pesos, mas el estado KV y buffers de runtime.
- GPU recomendadas: no se documenta uso de GPU; el objetivo es CPU. En x86 de 4 hilos se obtiene RTF 0,25.
- Cabe en GPU consumer y en moviles: si, el diseno apunta a Snapdragon 8 Gen 3 con ONNX Runtime Mobile; tambien funciona en CPU de escritorio.
- Opciones de despliegue: ONNX Runtime (CPU y Mobile), onnxruntime-extensions-android para el tokenizer; NNAPI funciona con una mejora marginal (~9 %) por las formas dinamicas; QNN requeriria compilacion AOT con formas fijas.
- Latencia y throughput: RTF 0,25 en x86 4 hilos y 0,36 en S8G3 (por debajo del tiempo real); 123 ms de tiempo hasta el primer audio en caliente en S8G3.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MOSS-TTS-Nano-100M-ONNX-int8 (este) | 100M | en, zh, ja | ONNX int8 + codec fp32 | Apache 2.0 | Optimizado para movil, RTF 0,36 en S8G3 |
| OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX (base) | 100M | en, zh, ja | ONNX fp32 | Apache 2.0 | Referencia de calidad, 640 MB de LM |
| Otros TTS ligeros (p. ej. Piper, VITS) | no disponible | variable | ONNX | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparativas de calidad (MOS) frente a alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles, chino y japones; no se anadieron datos para otros idiomas.
- No incluye clonacion de voz por microfono de serie; hay que usar las 18 voces integradas o codificar audio de referencia con el encoder upstream.
- El codec permanece en fp32; la cuantizacion int8 del codec se descarto por ser aproximadamente el doble de lenta.
- La cuantizacion int8 introduce un MAE de envolvente espectral de unos 2 dB sobre el ruido de fondo del fp32, lo que puede ser perceptible en material exigente.
- No hay aceleracion NPU asumida; NNAPI aporta solo ~9 % y QNN requiere formas fijas.
- Riesgo de alucinacion o artefactos en la sintesis no cuantificado en la informacion disponible; conviene validar con las voces y textos objetivo.
- Sesgos linguisticos y de voz no documentados; las 18 voces integradas condicionan la diversidad de habla.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar al equipo MOSS original segun el repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emerald7664/MOSS-TTS-Nano-100M-ONNX-int8
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX
- Codec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Repositorio upstream: https://github.com/OpenMOSS/MOSS-TTS-Nano
- Runtime ONNX de referencia: https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/main/onnx_tts_runtime.py
- Prototipo Android: https://github.com/dev-realbits/Fictures/tree/main/mobile/moss-tts-nano-prototype
- Informes de validacion (M9/M10/M14): https://github.com/dev-realbits/Fictures/tree/main/mobile/moss-tts-nano-prototype/_dryrun
- Script de cuantizacion: https://github.com/dev-realbits/Fictures/blob/main/mobile/moss-tts-nano-prototype/_dryrun/09_quantize_shared.py
