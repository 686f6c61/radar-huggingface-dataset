# Allinsama/nvidia__Nemotron-3-Diarization

## Resumen

Nemotron 3 Diarization es un modelo de diarizacion de hablantes (determinar "quien habla y cuando") desarrollado por NVIDIA y publicado como pesos abiertos. A diferencia de los sistemas clasicos basados en embeddings y clustering, el modelo formula la tarea como una clasificacion de tramas de audio en hasta ocho canales de hablante simultaneos, siguiendo el enfoque Sortformer. Resuelve el problema de la permutacion de hablantes ordenando los canales de salida segun el orden de primera aparicion de cada voz en el audio.

Su relevancia actual radica en que un unico checkpoint soporta tanto inferencia offline como en streaming, con latencias de buffer de entrada configurable desde 80 ms (aunque la configuracion recomendada minima es de 0,32 s) hasta 30,4 s en modo offline. Para el modo streaming incorpora el Arrival-Order Speaker Cache (AOSC) y una cola FIFO que preservan la identidad de los hablantes entre fragmentos. El modelo se distribuye con licencia OpenMDW 1.1 y esta pensado para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (clasificacion de tramas de audio con canales de hablante y cache de hablantes AOSC + cola FIFO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Buffer de entrada configurable: 80 ms minimo, 0,32 s recomendado en streaming, 30,4 s en configuracion offline; con inferencia por fragmentos la duracion maxima no esta limitada |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y GGUF) |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors, GGUF, formato nativo NeMo (.nemo) |

## Arquitectura y entrenamiento

El modelo sigue la linea Sortformer: en lugar de generar embeddings por segmento y agruparlos, predice directamente una matriz de actividad de hablante por trama de audio. La permutacion de hablantes se resuelve ordenando los canales de salida segun la primera aparicion de cada voz, lo que elimina la ambiguedad de etiquetado tipica de los sistemas de clustering. Para streaming, se anaden dos mecanismos: el Arrival-Order Speaker Cache (AOSC), que retiene informacion de hablantes de fragmentos anteriores para mantener la identidad a lo largo del tiempo, y una cola FIFO que aporta contexto reciente de tramas en cada paso de procesamiento.

La resolucion de salida es configurable en multiplos de 10 ms. La configuracion de streaming se define mediante parametros medidos en tramas de 80 ms: `SPKCACHE_LEN` (tamano de la cache de hablantes), `FIFO_LEN` (tramas previas adjuntadas desde la cola FIFO), `CHUNK_LEN` (tramas por fragmento), `RIGHT_CONTEXT` (tramas futuras adjuntadas tras el fragmento) y `UPDATE_PERIOD`. El modelo admite hasta ocho hablantes simultaneos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card remite al paper de investigacion (arXiv:2611.12246) para los detalles de arquitectura, entrenamiento y evaluacion.

## Capacidades

- Diarizacion de hablantes ("quien habla y cuando") en audio del mundo real, con soporte para hasta ocho hablantes simultaneos.
- Inferencia en streaming y offline con el mismo checkpoint.
- Latencia de buffer de entrada configurable: desde 80 ms en aplicaciones criticas en latencia, con 0,32 s como minimo recomendado, hasta 30,4 s en modo offline.
- Resolucion temporal de salida configurable en multiplos de 10 ms.
- Duracion de audio ilimitada mediante inferencia por fragmentos.
- Etiquetado de hablante a nivel de palabra cuando se combina con transcripcion (via `nemo-speech transcribe --diarize`).
- Deteccion de actividad de voz (pipeline declarado: voice-activity-detection).
- Entrada flexible: ficheros WAV individuales, listas de ficheros, arrays de numpy (requiere indicar `sample_rate`, por defecto 16000) o manifiestos JSONL con `audio_filepath`, `offset` y `duration`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo exclusivamente de audio.

## Casos de uso

- Transcripcion de reuniones con atribucion de hablante: el modelo etiqueta cada segmento de voz con el hablante correspondiente y, combinado con un ASR en streaming, permite generar actas con intervenciones identificadas por persona en tiempo real.
- Sistemas de subtitulado en directo: con una latencia de buffer de 0,32 s y resolucion de salida de 10 ms, es adecuado para subtitular conferencias o retransmisiones indicando quien habla en cada momento.
- Analisis forense de grabaciones: el modo offline con buffer de 30,4 s y duracion ilimitada por fragmentos permite procesar grabaciones largas de llamadas o interrogatorios separando hasta ocho voces.
- Asistentes de voz y salas de reunion: la deteccion de actividad de voz y la diarizacion en streaming permiten segmentar turnos de palabra y activar el reconocimiento solo cuando hay habla, reduciendo coste computacional.
- Atencion al cliente telefónica: el modelo separa agente y cliente en llamadas grabadas para analitica de calidad, cumplimiento y generacion de resumenes por participante.
- Investigacion en procesamiento de audio: al ser de pesos abiertos y con licencia permisiva, sirve como base para fine-tuning en dominios especificos (audio medico, entornos ruidosos) o como componente de referencia en experimentos de diarizacion.
- Integracion en pipelines de transcripcion con marcas de hablante: mediante `nemo-speech transcribe meeting.wav --diarize --json` se obtiene una transcripcion JSON con etiquetas de hablante a nivel de palabra, util para indexacion y busqueda de reuniones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de investigacion (arXiv:2611.12246) para la evaluacion detallada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,7 GB, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: NVIDIA NeMo Speech (`nemo-toolkit[asr]`, Python 3.12 o superior, Cython y PyTorch reciente) y el runtime nativo en C++ NeMo-Speech.cpp (`nemo-speech diarize meeting.wav`), pensado para ejecucion local ligera.
- Latencia y throughput estimados: no se publican cifras de throughput; la latencia de buffer de entrada es configurable desde 80 ms (0,32 s recomendado) hasta 30,4 s en modo offline.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas como los sistemas de diarizacion basados en clustering (por ejemplo, pipelines con embeddings de hablante). La principal diferencia cualitativa documentada frente a esos enfoques es que Nemotron 3 Diarization resuelve la permutacion de hablantes por orden de llegada y soporta streaming nativo con el mismo checkpoint.

## Limitaciones y advertencias

- Maximo de ocho hablantes simultaneos: audio con mas voces solapadas no se representa correctamente.
- La latencia minima de 80 ms es experimental; la configuracion recomendada minima es de 0,32 s, por lo que aplicaciones que exijan menos latencia deben asumir menor calidad.
- La identidad de hablante se mantiene mediante la cache AOSC; en grabaciones muy largas o con cambios de acustica severos puede degradarse el seguimiento de identidades.
- No se dispone de informacion sobre sesgos, dominios de entrenamiento ni idiomas del audio evaluados.
- Riesgo de confusion en solapamientos de voz y en audio ruidoso: no se publican tasas de error (DER) en la informacion disponible.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar los terminos completos de la licencia antes de redistribuir o integrar en productos.
- El recuento de parametros del repositorio no esta verificado; no deben hacerse estimaciones de VRAM basadas en el tamano del repo.
- La fecha de creacion del repositorio (2026-12-25) y la fecha de lanzamiento declarada (23 de septiembre de 2026) deben verificarse en la fuente original antes de citarlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Allinsama/nvidia__Nemotron-3-Diarization
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization (referenciado en la model card)
- Blog de NVIDIA sobre el modelo: https://huggingface.co/blog/nvidia/nemotron-diarization
- Paper de investigacion: https://arxiv.org/abs/2611.12246
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-diarization
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Guia de diarizacion de NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp/blob/main/docs/cli.md#diarize-audio
- NVIDIA NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
