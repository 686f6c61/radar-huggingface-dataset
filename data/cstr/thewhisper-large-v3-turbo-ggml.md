# cstr/thewhisper-large-v3-turbo-GGML

## Resumen

TheWhisper Large v3 Turbo GGML es una coleccion de conversiones al formato GGML del modelo de reconocimiento automatico del habla TheWhisper Large v3 Turbo, desarrollado originalmente por TheStageAI y convertido por el usuario cstr para su uso con CrispASR. Se trata de un checkpoint derivado de Whisper large-v3-turbo (32 capas de encoder, 4 capas de decoder, 128 bins mel), reempaquetado en tres niveles de cuantizacion (F16, Q8_0 y Q4_K) sin reentrenamiento alguno.

El modelo resuelve transcripcion de audio multilingue en entornos donde no se dispone de GPU de gran capacidad o donde se requiere un despliegue ligero en CPU o dispositivos con poca memoria. Su relevancia radica en que reduce el peso del checkpoint desde 1,62 GB (F16) hasta 0,47 GB (Q4_K), manteniendo una fidelidad numerica muy alta respecto al modelo original en fp32: la similitud coseno de los logits del primer paso es de 0,999466 en Q4_K y el WER en el sample JFK es 0,000 en las tres cuantizaciones.

Al estar publicado bajo licencia CC-BY-4.0, es utilizable en proyectos comerciales con atribucion, lo que lo convierte en una opcion practica para pipelines de transcripcion embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), variante large-v3-turbo: 32 capas de encoder, 4 capas de decoder, 128 bins mel |
| Parametros totales | no disponible (el repo ocupa 3,0 GB en total; el fichero F16 pesa 1,62 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K |
| Idiomas soportados | multilingue |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGML (.bin) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper en su variante large-v3-turbo: un encoder de 32 capas y un decoder de 4 capas, con 128 bins mel como representacion de entrada. Esta reduccion del decoder respecto a Whisper large-v3 (32 capas de encoder y 32 de decoder) es la principal diferencia de la variante turbo, que busca acelerar la inferencia a costa de una menor profundidad en la parte generativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base TheStageAI/thewhisper-large-v3-turbo. Las conversiones GGML se generaron con `models/convert-h5-to-ggml.py` y las cuantizaciones Q8_0 y Q4_K con `crispasr-legacy-quantize`; segun la model card, los pesos solo se castean o cuantizan, sin reentrenamiento. La validacion se realizo contra `transformers` `WhisperForConditionalGeneration` en fp32 sobre `samples/jfk.wav` (11 s) y `samples/multispeaker.wav` (31 s).

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue.
- Transcripcion de audio con ventanas de hasta 30 segundos por segmento, propias de Whisper.
- Ejecucion en CPU y en entornos con memoria limitada gracias a las cuantizaciones Q8_0 y Q4_K.
- Integracion con CrispASR mediante backend `whisper` o `thewhisper`.
- API C (`crispasr_session_open` + `crispasr_session_transcribe`) verificada sobre Q4_K.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas en local: con Q4_K (0,47 GB) se puede ejecutar en portatiles sin GPU dedicada, procesando audio por segmentos de hasta 30 s.
- Subtitulado automatico multilingue: el soporte multilingue permite generar subtitulos en distintos idiomas a partir de una misma pista de audio, integrandolo en pipelines de postproduccion.
- Atencion al cliente con transcripcion de llamadas: el modelo puede transcribir grabaciones de call centers para analitica y control de calidad, desplegado en CPU con Q8_0 (0,87 GB) para equilibrar precision y memoria.
- Aplicaciones de accesibilidad: dictado y transcripcion en tiempo casi real en dispositivos de gama media, usando el fichero Q4_K por su baja huella de memoria.
- Pipelines de CI/CD para procesado de audio: la API C de CrispASR permite integrar la transcripcion en herramientas nativas o scripts de automatizacion sin dependencias de Python.
- Investigacion en ASR: como punto de partida cuantizado para comparar el impacto de la cuantizacion en WER y latencia frente al checkpoint fp32 original.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de grabaciones para indexacion y busqueda textual, donde el coste por hora de audio se reduce al ejecutar en CPU.

## Benchmarks y rendimiento

Datos de validacion publicados en la model card frente a `transformers` `WhisperForConditionalGeneration` en fp32:

| Metrica | F16 | Q8_0 | Q4_K |
|---|---|---|---|
| Similitud coseno de logits (primer paso, JFK) | 0,999995 | 0,999988 | 0,999466 |
| WER en JFK (`-l en`) | 0,000 | 0,000 | 0,000 |
| Tamano del fichero | 1,62 GB | 0,87 GB | 0,47 GB |
| SHA256 | `8f2db078...` | `7607eb47...` | `b1cf4562...` |

No se han publicado resultados de benchmarks estandar (por ejemplo, LibriSpeech, Common Voice o FLEURS) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,47 GB (Q4_K), 0,87 GB (Q8_0) y 1,62 GB (F16) solo para los pesos, mas el overhead de runtime de CrispASR.
- GPU recomendadas: no disponible; el modelo esta orientado a ejecucion en CPU mediante GGML, aunque puede ejecutarse en GPU con los backends compatibles de CrispASR.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM en Q4_K, y en CPU de escritorio o portatil.
- Opciones de despliegue: CrispASR (`crispasr --backend whisper` o `--backend thewhisper`), con descarga automatica del Q4_K mediante `-m auto`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheWhisper Large v3 Turbo GGML (este) | no disponible (F16 1,62 GB) | ventana de audio de 30 s | WER 0,000 en JFK (F16/Q8_0/Q4_K); similitud coseno >= 0,9994 | CC-BY-4.0 | Hugging Face, formato GGML |
| TheStageAI/thewhisper-large-v3-turbo (base) | no disponible | ventana de audio de 30 s | referencia fp32 | CC-BY-4.0 | Hugging Face |
| Whisper large-v3-turbo (OpenAI) | no disponible | ventana de audio de 30 s | no disponible en esta ficha | MIT (segun publicacion original) | Hugging Face, multiples formatos |
| Whisper large-v3 (OpenAI) | no disponible | ventana de audio de 30 s | no disponible en esta ficha | MIT (segun publicacion original) | Hugging Face, multiples formatos |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un derivado de Whisper, hereda los sesgos del modelo base en acentos, ruido y dominios especificos.
- Riesgo de alucinacion: Whisper puede generar texto plausible en segmentos de silencio o audio de baja calidad; no se han publicado evaluaciones especificas para esta conversion.
- Limitaciones de contexto o idioma: la ventana de audio es de 30 s por segmento; el soporte multilingue es generico y no se detalla la lista exacta de idiomas ni su calidad relativa.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion a TheStageAI y a cstr; es obligatorio mantener la atribucion y la licencia en redistribuciones.
- Caveats para produccion: las cuantizaciones Q8_0 y Q4_K introducen una perdida minima de fidelidad (similitud coseno 0,999988 y 0,999466 respectivamente); el modelo no ha sido reentrenado, por lo que su calidad depende integramente del checkpoint TheStageAI. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/thewhisper-large-v3-turbo-GGML
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Repositorio CrispASR: https://github.com/CrispStrobe/CrispASR
