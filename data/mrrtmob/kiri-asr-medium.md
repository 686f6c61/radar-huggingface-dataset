# mrrtmob/kiri-asr-medium

## Resumen

Kiri ASR Medium es un modelo de reconocimiento automático del habla (ASR) en streaming desarrollado por mrrtmob, diseñado específicamente para transcribir audio en jemer (khmer) e inglés en tiempo real. Con 66,4 millones de parámetros, emplea una arquitectura Zipformer transducer causal que procesa el audio en fragmentos de 320 ms con un contexto izquierdo de 2,56 s, generando una salida cada 40 ms de audio. Su rasgo diferencial es que escribe la transcripción mientras la persona habla, sin necesidad de esperar al final de la grabación, y lo hace sobre CPU de portátil a una velocidad aproximadamente 10 veces superior al tiempo real.

El modelo se distribuye en formato ONNX y cuenta con una implementación en Python (paquete `kiri-asr`) y otra en JavaScript (`kiri-asr-js`) que permite ejecutarlo íntegramente en el navegador o en Node, decodificando el audio en el dispositivo sin enviar datos a ningún servidor. Es la versión "community" de la familia Kiri ASR, publicada bajo licencia Apache 2.0; existe una versión Pro en kiritts.com orientada a producción.

Se posiciona como el hermano mayor del Kiri ASR Small: ofrece tasas de error inferiores en ambos idiomas a cambio de aproximadamente la mitad de velocidad y el triple de tamaño de descarga. Es relevante para desarrolladores que necesitan ASR de baja latencia para jemer, un idioma con escasa cobertura en modelos convencionales, y que quieren desplegar en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer causal (streaming) |
| Parametros totales | 66,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | chunk de 320 ms con contexto izquierdo de 2,56 s |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada | audio mono a 16 kHz, features log-mel de 80 bins a 100 fps |
| Encoder | Zipformer causal, 6 stacks de 2, 2, 3, 4, 3, 2 capas |
| Anchuras del encoder | 192, 256, 384, 512, 384, 256 |
| Anchuras feed-forward | 512, 768, 1024, 1536, 1024, 768 |
| Salida del encoder | un vector cada 40 ms |
| Decoder | stateless, ve los ultimos 2 tokens |
| Unidades de salida | 500 piezas SentencePiece compartidas km/en (conjunto propio, distinto del Small) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

Kiri ASR Medium es un transducer Zipformer con encoder causal organizado en seis stacks de profundidades 2, 2, 3, 4, 3 y 2 capas, con anchuras de 192, 256, 384, 512, 384 y 256 canales respectivamente. El audio se trocea en frames cortos descritos por 80 números (log-mel a 100 fps); el encoder los lee en bloques de 320 ms manteniendo memoria de lo ya escuchado y emite un vector por cada 40 ms de audio. Para cada vector, el joiner lo combina con la salida de un decoder stateless que resume los dos últimos tokens escritos y puntúa todos los posibles tokens siguientes, incluido el token de "nada todavía". Un paso de búsqueda selecciona los tokens y cada uno se realimenta al decoder, de modo que el texto aparece mientras se habla sin necesidad de ver el final de la grabación.

El vocabulario de salida lo componen 500 piezas SentencePiece compartidas entre jemer e inglés, con un conjunto propio distinto del utilizado por el modelo Small. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La decodificación admite búsqueda greedy y búsqueda por haz (beam search), con mejoras medibles en la tasa de error de caracteres.

## Capacidades

- Reconocimiento de voz en streaming con salida incremental: el texto crece a medida que se procesa el audio, sin esperar al final de la grabación.
- Transcripción de ficheros completos en formatos wav, flac, ogg y mp3, con cualquier frecuencia de muestreo (el modelo remuestrea internamente a 16 kHz).
- Procesamiento de audio en vivo desde micrófono, llamada telefónica o websocket mediante una API de stream con `feed()` y `finish()`.
- Reconocimiento bilingüe jemer e inglés con un vocabulario compartido de 500 piezas SentencePiece.
- Ejecución en CPU de portátil a aproximadamente 10 veces el tiempo real.
- Inferencia en el navegador y en Node mediante `kiri-asr-js`, con decodificación local sin envío de audio a servidores.
- Decodificación con búsqueda greedy o beam search.
- No soporta tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado en vivo de reuniones y eventos en jemer e inglés: el modelo emite parciales cada pocos cientos de milisegundos gracias al encoder causal con chunk de 320 ms, lo que permite mostrar subtítulos sincronizados sin esperar a que termine la intervención.
- Transcripción de llamadas telefónicas o de atención al cliente: la API de stream acepta chunks PCM int16 o float32 desde un websocket, de modo que puede conectarse a un sistema de telefonía y generar la transcripción en tiempo real para su registro o análisis.
- Dictado por voz en aplicaciones web: mediante `kiri-asr-js`, el audio se decodifica en el propio navegador y no se envía a ningún servidor, lo que resulta adecuado para aplicaciones con requisitos de privacidad o con conectividad limitada.
- Indexación y búsqueda de archivos de audio: la transcripción por lotes de ficheros wav, flac, ogg o mp3 con `transcribe()` permite generar texto buscable a partir de archivos de audio existentes sin infraestructura de GPU.
- Asistentes de voz para usuarios jemer: al cubrir jemer e inglés con un único modelo de 66,4 M de parámetros, puede integrarse en dispositivos de gama baja o en entornos sin GPU para comandos de voz y transcripción de notas.
- Herramientas de accesibilidad: generación de subtítulos en tiempo real en aplicaciones de videoconferencia o reproducción multimedia ejecutándose en la CPU del propio equipo del usuario, sin depender de servicios en la nube.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse aproximadamente 10 veces más rápido que el tiempo real en CPU, un único núcleo puede transcribir horas de audio en minutos para tareas de archivado o minería de datos.

## Benchmarks y rendimiento

Tasas de error de caracteres (CER) medidas sobre el split de test de FLEURS en modo streaming, eliminando espacios y puntuación antes de puntuar.

| Conjunto de test | Clips | Greedy | Beam search |
|---|---|---|---|
| FLEURS Khmer (`km_kh`) test | 771 | 9,83 % | 9,21 % |
| FLEURS English (`en_us`) test | 647 | 10,83 % | 10,41 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Tampoco se proporcionan comparaciones numéricas con el modelo Small más allá de la afirmación cualitativa de menores tasas de error en ambos idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecutarse en CPU. El repo ocupa 0,3 GB en disco.
- GPU recomendadas: no se especifican; el modelo se ejecuta en CPU de portátil a aproximadamente 10 veces el tiempo real, por lo que no requiere GPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el requisito práctico es disponer de CPU suficiente y 0,3 GB de almacenamiento.
- Opciones de despliegue: paquete Python `kiri-asr` (instalable desde el repositorio de GitHub), `kiri-asr-js` para navegador y Node, y ONNX Runtime como backend subyacente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: procesa audio a aproximadamente 10 veces el tiempo real en CPU de portátil; la latencia de los parciales viene determinada por el chunk de 320 ms y el contexto izquierdo de 2,56 s.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / streaming | Licencia | Formato |
|---|---|---|---|---|---|
| Kiri ASR Medium | 66,4 M | jemer, ingles | chunk 320 ms, contexto izq. 2,56 s | Apache 2.0 | ONNX |
| Kiri ASR Small | no disponible | jemer, ingles | streaming (misma familia) | Apache 2.0 | ONNX |
| Whisper (variantes pequenas) | no disponible en la informacion | multilingue | no streaming nativo | MIT (tipicamente) | no disponible en la informacion |

La model card solo ofrece una comparación cualitativa con Kiri ASR Small: el Medium logra menores tasas de error en ambos idiomas a cambio de aproximadamente la mitad de velocidad y el triple de tamaño de descarga. No se proporcionan datos numéricos de otros modelos ASR comparables en la información disponible.

## Limitaciones y advertencias

- Solo cubre jemer e inglés; no admite otros idiomas.
- El vocabulario de 500 piezas SentencePiece es propio de este modelo y distinto del usado por Kiri ASR Small, por lo que no son intercambiables a nivel de tokens.
- El decoder es stateless y solo ve los dos últimos tokens, lo que puede limitar la coherencia en secuencias largas o con vocabulario técnico poco frecuente.
- El contexto izquierdo limitado a 2,56 s implica que el modelo no aprovecha audio muy anterior para desambiguar; es una limitación inherente al diseño streaming.
- No se detallan en la model card los datos de entrenamiento ni posibles sesgos; al ser un modelo comunitario con 0 descargas y 0 likes, no hay evidencia de uso en producción ni validación independiente.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados en el corpus de entrenamiento o solapamiento de hablantes; las CER publicadas (9,21 % en jemer, 10,41 % en inglés con beam search) deben interpretarse como referencia en condiciones de FLEURS, no en dominios ruidosos.
- La versión publicada es la "community"; el autor remite a la versión Pro en kiritts.com para uso en producción, sin que se detallen en la información disponible las diferencias técnicas entre ambas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones de la versión Pro si se requiere soporte o garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrrtmob/kiri-asr-medium
- Modelo hermano (Small): https://huggingface.co/mrrtmob/kiri-asr-small
- Demo en vivo (ejecuta Kiri ASR Small en el navegador): https://kiriasr.blizzer.tech/
- Repositorio de código: https://github.com/mrrtmob/kiri-asr
- Versión Pro (producción): https://www.kiritts.com
