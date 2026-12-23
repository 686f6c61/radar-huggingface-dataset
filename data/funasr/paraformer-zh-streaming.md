# funasr/paraformer-zh-streaming

## Resumen

Paraformer-zh-streaming es un modelo de reconocimiento automatico del habla (ASR) en modo streaming desarrollado por el equipo FunASR de Alibaba (DAMO Academy), disenado para transcribir flujo de audio en tiempo real en mandarin, con soporte secundario de ingles. Con 220 millones de parametros y una arquitectura Paraformer-Streaming de tipo non-autoregressive, el modelo procesa audio a 16 kHz por bloques incrementales manteniendo un estado de cache entre segmentos, lo que permite transcripcion online con baja latencia en lugar de esperar a la locucion completa.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en formato PyTorch (`model.pt`) y se integra a traves de la libreria FunASR, que expone una API de generacion por chunks con parametros de control como `chunk_size`, `encoder_chunk_look_back` y `decoder_chunk_look_back`. Su relevancia actual radica en que cubre un caso de uso muy demandado (ASR en tiempo real para aplicaciones interactivas) con un modelo ligero, ejecutable en CPU, y con un esquema de versionado inmutable que facilita despliegues auditables en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer-Streaming (ASR non-autoregressive con cache de estado) |
| Parametros totales | 220M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks; ejemplo con `chunk_size=[0, 10, 5]`, paso de 9600 muestras = 600 ms a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), acompanado de `config.yaml`, `configuration.json`, `am.mvn`, `seg_dict`, `tokens.json` |

## Arquitectura y entrenamiento

Paraformer-Streaming es una variante en modo online del modelo Paraformer, un sistema ASR non-autoregressive que predice la secuencia completa de tokens de transcripcion en lugar de generar token a token. La variante streaming introduce un mecanismo de cache que preserva el estado del encoder y del decoder entre chunks de audio, de modo que cada segmento se procesa de forma incremental sin reprocesar el audio anterior. El modelo opera sobre audio mono a 16 kHz y utiliza parametros de look-back (`encoder_chunk_look_back=4`, `decoder_chunk_look_back=1` en el ejemplo de la model card) para controlar cuanta informacion futura y pasada se consulta en cada paso.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El repositorio incluye ficheros auxiliares de normalizacion y segmentacion (`am.mvn`, `seg_dict`) propios del pipeline FunASR, y la metrica declarada en los metadatos es CER (character error rate).

## Capacidades

- Transcripcion de voz a texto en mandarin y, de forma secundaria, en ingles.
- Modo streaming (online): procesa el audio por chunks incrementales con un estado de cache persistente por flujo.
- Control de latencia mediante `chunk_size` (el ejemplo usa `[0, 10, 5]`, equivalente a pasos de 600 ms a 16 kHz).
- Gestion de chunk final con `is_final=True`, incluso si es mas corto que un paso completo.
- Ejecucion en CPU con PyTorch y TorchAudio, sin requerir GPU.
- Integracion con la libreria FunASR mediante `AutoModel` y `model.generate(...)`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas: el modelo consume el audio por chunks de 600 ms y emite texto parcial acumulable, lo que permite mostrar subtitulos con latencia baja en aplicaciones de conferencia en mandarin.
- Atencion al cliente por voz: integrado en un pipeline de telefonia o VoIP, transcribe la intervencion del usuario en tiempo real para alimentar un bot conversacional o un sistema de enrutamiento de llamadas.
- Transcripcion de retransmisiones y eventos en vivo: al ejecutarse en CPU y con 220M de parametros, puede desplegarse en servidores modestos para generar subtitulos de streams en mandarin sin infraestructura GPU dedicada.
- Asistentes de voz embebidos: su tamano reducido y su soporte de inferencia en CPU lo hacen apto para dispositivos edge o entornos con recursos limitados que requieran ASR online.
- Analitica de audio en tiempo real: transcripcion incremental de llamadas o grabaciones para deteccion de palabras clave, moderacion o generacion de indices de busqueda sobre el contenido hablado.
- Pipeline de dictado y notas de voz: captura de audio del usuario por bloques y transcripcion progresiva en aplicaciones de productividad o mensajeria, con control del chunk final para cerrar la frase.
- Pruebas reproducibles sin microfono: el repositorio incluye un audio de ejemplo (`example/asr_example.wav`) que permite validar el pipeline streaming alimentando el fichero chunk a chunk.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los metadatos declaran la metrica CER, pero no se proporcionan valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 220M de parametros en precision estandar el modelo ocupa del orden de 0,9 GB en disco (tamano del repo), y la model card demuestra ejecucion en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ligero es viable en cualquier GPU consumer (por ejemplo RTX 3060 o superiores) y tambien en CPU.
- Cabe en GPU consumer: si, aunque el caso de uso documentado es CPU.
- Opciones de despliegue: libreria FunASR (`AutoModel` + `generate`), con dependencias `funasr`, `torch`, `torchaudio`, `huggingface_hub` y `soundfile`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el ejemplo fija pasos de 600 ms (9600 muestras a 16 kHz) con `chunk_size=[0, 10, 5]`, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni especificaciones de modelos alternativos en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia de categoria, el modelo compite en el segmento de ASR streaming ligero para mandarin, pero no se dispone de cifras de CER, latencia ni parametros de los competidores en esta ficha.

## Limitaciones y advertencias

- Solo se documentan chino e ingles; el rendimiento en otros idiomas no esta garantizado.
- Al ser un modelo streaming, la calidad de la transcripcion depende de la eleccion de `chunk_size` y de los parametros de look-back; configuraciones agresivas de baja latencia pueden degradar la precision.
- El estado de cache debe gestionarse por flujo: reutilizar una cache entre streams distintos o no enviar el ultimo chunk con `is_final=True` produce transcripciones incorrectas.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones en dominios acusticos dificiles (ruido, acentos, habla solapada).
- La revision historica `45df2405b92dfeb21e01ea4465954677005ae370` no contenia el fichero de licencia referenciado por su model card; para despliegues auditables se recomienda usar la etiqueta inmutable `apache-2.0-20260804` (commit `fd2af606b37d7fb8b3b8a218c5be5b07b53ef6ba`) y registrar el SHA y los checksums en los metadatos de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que ningun fichero individual del repositorio incluya un aviso distinto.
- No se documentan requisitos de cuantizacion ni soporte de formatos GGUF/ONNX, lo que limita las opciones de optimizacion fuera del ecosistema FunASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funasr/paraformer-zh-streaming
- Repositorio FunASR en GitHub: https://github.com/modelscope/FunASR
- Guia de implementacion streaming y VAD: https://www.funasr.com/en/docs/streaming-vad.html
