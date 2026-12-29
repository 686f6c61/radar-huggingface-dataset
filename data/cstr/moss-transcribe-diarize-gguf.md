# cstr/MOSS-Transcribe-Diarize-GGUF

## Resumen

MOSS-Transcribe-Diarize-GGUF es la conversion a formato GGUF del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize, un sistema de reconocimiento automatico del habla (ASR) de 0,9B parametros que realiza en una sola pasada transcripcion con marcas temporales, etiquetado de hablantes (diarizacion) y reconocimiento de texto. El repositorio lo mantiene el usuario cstr y esta pensado para su uso con CrispASR, un runtime de inferencia de ASR en C++.

La relevancia de este modelo radica en que unifica tres tareas que tradicionalmente requieren pipelines separados (transcribir, alinear tiempos y separar hablantes) en un unico modelo de menos de mil millones de parametros. La version GGUF permite ejecutarlo en CPU y en GPUs de consumo, con cuantizaciones de 4 y 8 bits que reducen el peso a 1,2-1,4 GB. El modelo base esta publicado bajo licencia Apache-2.0 y soporta ingles, chino y otros idiomas multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper (24 capas, 80 mel, Conv1d) con fusion temporal 4x, VQAdaptor, marcadores temporales cada 5 s y decoder LM Qwen3-0.6B |
| Parametros totales | 908.529.760 (aproximadamente 0,9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (1,7 GB), Q8_0 (1,4 GB), Q4_K (1,2 GB, recomendada) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo combina un encoder Whisper estandar de 24 capas con extraccion de 80 caracteristicas mel y una capa Conv1d inicial, seguido de una fusion temporal 4x y un adaptador VQAdaptor que proyecta las representaciones acusticas hacia el espacio del decoder. El decoder es un modelo de lenguaje Qwen3-0.6B que genera la salida en el formato `[timestamp][Sxx]text[timestamp]`, con etiquetas de hablante y marcas temporales insertadas cada 5 segundos. Esta arquitectura permite emitir transcripcion, diarizacion y alineacion temporal de forma conjunta en una unica pasada autoregresiva.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del repositorio GGUF indica que la conversion solo modifica la representacion numerica de los pesos (formato y cuantizacion), sin reentrenamiento, fine-tuning ni cambios en arquitectura o vocabulario. Se incluye un arnes de verificacion (diff harness) que confirma coincidencia coseno de 1,000 en las cuatro etapas del pipeline (mel_spectrogram, conv_stem_out, encoder_output, audio_embeds) tanto en F32 como en Q4_K.

## Capacidades

- Reconocimiento automatico del habla (ASR) en una sola pasada.
- Diarizacion de hablantes integrada, con etiquetas del tipo `(Speaker 1)`, `(Speaker 2)`.
- Marcas temporales por segmento en formato `[HH:MM:SS.mmm --> HH:MM:SS.mmm]`.
- Salida directamente en formato SRT mediante la opcion `-osrt` de CrispASR.
- Soporte de hotwords para sesgar el reconocimiento hacia terminos especificos (por ejemplo, nombres propios o jerga tecnica).
- Capacidad multilingue con enfasis en ingles y chino.
- Inferencia en CPU y GPU mediante el runtime CrispASR.

## Casos de uso

- Transcripcion de reuniones con multiples participantes: el modelo etiqueta cada intervencion con el hablante y marca temporal, lo que permite generar actas o resumenes atribuidos a cada persona sin un pipeline de diarizacion separado.
- Generacion de subtitulos SRT para video: la salida `-osrt` produce archivos de subtitulos listos para usar, con tiempos alineados y, si hay varios hablantes, etiquetas de hablante.
- Analisis de llamadas de atencion al cliente: la diarizacion integrada permite separar agente y cliente en grabaciones de call center y calcular tiempos de habla por participante.
- Transcripcion de entrevistas y periodismo: el modelo funciona en CPU con la cuantizacion Q4_K (1,2 GB), lo que facilita el procesamiento local de grabaciones sin enviar audio a servicios externos.
- Indexacion y busqueda de archivos de audio: las marcas temporales por segmento permiten construir indices de texto con referencia al instante exacto del audio, util para busqueda semantica sobre grabaciones.
- Sesiones clinicas o legales con dos o mas interlocutores: la combinacion de diarizacion y timestamps exactos facilita la revision posterior y la atribucion de declaraciones.
- Integracion en pipelines de transcripcion en produccion: el formato GGUF y el runtime CrispASR permiten desplegar el modelo en servidores sin GPU o con GPUs de consumo, con latencias y huella de memoria reducidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento documentada es la verificacion numerica del arnes de conversion (diff harness), que compara las salidas del modelo convertido frente a la referencia:

| Etapa | cos_min | max_abs |
|---|---|---|
| mel_spectrogram | 1.000000 | 1.20e-04 |
| conv_stem_out | 1.000000 | 6.11e-05 |
| encoder_output | 1.000000 | 1.24e-04 |
| audio_embeds | 1.000000 | 1.35e-02 |

Ademas, la model card reporta que una version anterior del archivo `q4_k` (anterior al 2026-12-29) presentaba errores temporales de hasta 7,6 segundos, mientras que el archivo corregido reduce el error maximo a 1,8 segundos. Los pesos son identicos; solo cambia la metadata del archivo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con Q4_K, 1,4 GB con Q8_0 y 1,7 GB con F16 (solo pesos; el overhead del runtime es adicional).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.), asi como en Apple Silicon.
- Opciones de despliegue: CrispASR (runtime principal soportado), con backend `moss-diarize`. No se documentan otras opciones de despliegue en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Diarizacion integrada | Licencia | Formato |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-GGUF | 0,9B | no disponible | Si | Apache-2.0 | GGUF |
| Whisper large-v3 | 1,55B | 30 s por ventana | No (requiere pipeline externo) | MIT | safetensors, GGUF |
| Whisper small | 244M | 30 s por ventana | No | MIT | safetensors, GGUF |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja principal frente a Whisper es la diarizacion y las marcas temporales integradas en una sola pasada, a cambio de un soporte de idiomas mas limitado (ingles y chino como idiomas principales). No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el numero de tokens; existe una laguna documental en el modelo upstream sobre contenido de entrenamiento.
- El soporte de idiomas se centra en ingles y chino; el rendimiento en otros idiomas multilingues no esta cuantificado.
- Riesgo de alucinacion en segmentos de audio con ruido, musica o habla solapada, comun en modelos ASR autoregresivos.
- La cuantizacion Q4_K anterior al 2026-12-29 tenia errores temporales de hasta 7,6 segundos; es imprescindible usar el archivo actualizado.
- La salida depende del runtime CrispASR; no se documentan integraciones con vLLM, llama.cpp u otros motores.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio no otorga derechos adicionales a los del modelo base.
- Bajo el Reglamento (UE) 2024/1689, los autores upstream siguen siendo el proveedor del modelo; la conversion de formato no convierte a este repositorio en proveedor de un nuevo modelo de IA de proposito general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/MOSS-Transcribe-Diarize-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
