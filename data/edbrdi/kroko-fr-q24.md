# edbrdi/kroko-fr-q24

## Resumen

Kroko FR in 2 and 4 bits es una distribucion cuantizada del modelo de reconocimiento automatico del habla Kroko, original de Banafo, adaptado al frances por Boumedine Billal y redistribuido por edbrdi. El modelo resuelve la transcripcion de voz en frances en modo streaming con un consumo de memoria muy reducido: 65,7 millones de parametros comprimidos en 2 y 4 bits que ocupan 26,66 MB, lo que permite ejecutarlo en el navegador mediante el motor pieasr compilado a WebAssembly.

La relevancia de esta ficha radica en su caracter de ejemplo extremo de despliegue en el borde: un sistema ASR de tipo transducer con arquitectura Zipformer, pensado para entornos con recursos muy limitados y para inferencia en cliente sin servidor. No se trata de un modelo de proposito general ni de un LLM, sino de un componente especializado de voz a texto para un unico idioma.

El repositorio no contiene los pesos en formatos convencionales (safetensors o GGUF), sino un unico fichero binario en formato propietario KRK1 que solo puede leer el motor pieasr. Esta copia es identica al fichero original, sin modificacion de pesos, y se publica bajo la misma licencia CC-BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (streaming) |
| Parametros totales | 65,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa chunks de streaming de 1,28 s) |
| Tipos de cuantizacion | 2 bits y 4 bits |
| Idiomas soportados | frances (fr) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | KRK1 (binario propietario, legible solo por pieasr); incluye config.json descriptivo |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Zipformer con cabeza transducer, el esquema habitual en ASR de bajo coste computacional y orientado a streaming. Zipformer es una variante de conformer con atencion multi-escala y capas de downsampling que reduce el coste por fotograma manteniendo la precision. La cabeza transducer permite decodificacion incremental sin ventana de atencion completa, lo que encaja con el procesamiento por chunks de 1,28 segundos descrito en la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado mas alla del modelo base BoumedineBillal/esp32-pie-asr-kroko-fr. La innovacion tecnica destacable de esta distribucion es la cuantizacion a 2 y 4 bits junto con un formato de fichero propio (KRK1) y un motor (pieasr) compilado a WebAssembly, que permite ejecutar el reconocimiento en el navegador. El autor indica que los pesos no han sido modificados respecto al fichero original kroko-fr-q24-v1.bin, con SHA-256 3d0465368a670bb6f6a7555aa374d54935d82aeac2fc7f334e1a4bc995dfe9f6.

## Capacidades

- Reconocimiento automatico del habla en frances en modo streaming, con chunks de 1,28 segundos.
- Decodificacion con beam search de 4 hipotesis, segun la model card.
- Ejecucion en el navegador mediante WebAssembly con el motor pieasr.
- Inferencia con huella de memoria muy reducida (26,66 MB en disco) apta para dispositivos embebidos y cliente.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico.
- No dispone de capacidades de vision, audio generativo ni modo thinking.
- Cobertura multilingue limitada al frances.

## Casos de uso

- Transcripcion en el navegador sin servidor: el modelo se carga como WebAssembly y procesa el audio del microfono localmente, lo que evita enviar voz a un backend y reduce costes de infraestructura.
- Asistentes de voz embebidos en dispositivos con poca memoria: los 26,66 MB y la cuantizacion a 2 y 4 bits permiten integrarlo en firmware o aplicaciones de escritorio ligeras.
- Subtitulado en tiempo real de reuniones o clases en frances: el modo streaming con chunks de 1,28 s encaja con la generacion incremental de subtitulos.
- Aplicaciones de accesibilidad offline: dictado por voz en frances que funciona sin conexion, util en entornos con red limitada.
- Prototipado de interfaces de voz en web: sirve como base para demos y pruebas de concepto de dictado en navegador sin depender de APIs de terceros.
- Procesamiento por lotes de audio frances en entornos de borde: transcripcion de notas de voz o grabaciones cortas en dispositivos de bajo consumo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| FLEURS frances (test), WER | 13,10 % | Beam search, 4 hipotesis; el autor cita 13,11 % publicado |
| Parametros | 65,7 M | En 2 y 4 bits |
| Tamano del fichero | 26,66 MB | Formato KRK1 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 26,66 MB, por lo que el consumo de memoria es del orden de decenas de MB.
- GPU recomendadas: no aplica; el modelo esta pensado para ejecucion en CPU y en navegador via WebAssembly.
- Cabe en GPU consumer: si, aunque su objetivo no es la GPU sino el despliegue en cliente y en dispositivos embebidos.
- Opciones de despliegue: motor pieasr (compilado a WebAssembly para navegador); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| edbrdi/kroko-fr-q24 (este) | 65,7 M | Streaming, chunks de 1,28 s | Frances | CC-BY-SA 4.0 | KRK1 (pieasr) |
| BoumedineBillal/esp32-pie-asr-kroko-fr | 65,7 M | Streaming | Frances | CC-BY-SA 4.0 (segun modelo base) | KRK1 |
| Banafo/Kroko-ASR | no disponible | no disponible | Multiples | CC-BY-SA 4.0 | no disponible |

La comparativa con otros modelos ASR ligeros (por ejemplo variantes de Whisper tiny o modelos de wav2vec2 pequenos) no esta disponible en la informacion proporcionada, y no se han aportado datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo reconoce frances; no hay soporte multilingue.
- El formato KRK1 es propietario y solo lo lee el motor pieasr, lo que limita la portabilidad frente a safetensors o GGUF.
- La licencia CC-BY-SA 4.0 exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar el uso comercial.
- El modelo es una copia sin cambios de pesos; cualquier problema de calidad del original se hereda.
- No hay informacion publica sobre sesgos acusticos, robustez ante ruido o acentos distintos del estandar.
- Riesgo de alucinacion en transcripcion: como todo ASR, puede generar texto plausible en segmentos de silencio o ruido.
- No dispone de tool calling, agentes ni razonamiento; no debe emplearse como sustituto de un LLM.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/edbrdi/kroko-fr-q24
- Modelo base: https://huggingface.co/BoumedineBillal/esp32-pie-asr-kroko-fr
- Modelo original Kroko (Banafo): https://huggingface.co/Banafo/Kroko-ASR
- Motor pieasr: https://github.com/BoumedineBillal/esp32-pie-asr
