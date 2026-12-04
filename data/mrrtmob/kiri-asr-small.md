# mrrtmob/kiri-asr-small

## Resumen

Kiri ASR Small es un modelo de reconocimiento automático del habla (ASR) en streaming desarrollado por mrrtmob, diseñado específicamente para transcribir audio en jemer (khmer) e inglés en tiempo real. Con tan solo 23,8 millones de parámetros, el modelo escribe la transcripción mientras la persona sigue hablando, lo que lo hace adecuado para aplicaciones de dictado, subtitulado en vivo y asistentes de voz de baja latencia. Se distribuye en formato ONNX y puede ejecutarse tanto en CPU de portátil (unas 20 veces más rápido que tiempo real) como dentro de un navegador web sin necesidad de servidor.

El modelo emplea una arquitectura de transductor Zipformer causal con seis stacks de dos capas, un decodificador sin estado y un joiner que puntúa el siguiente token en cada paso. Procesa audio mono a 16 kHz con características log-mel de 80 bins y genera una salida cada 40 ms, con un contexto izquierdo de 2,56 segundos y fragmentos de 320 ms, lo que permite una transcripción incremental sin esperar al final de la grabación.

La relevancia actual del modelo radica en su enfoque en un idioma de bajos recursos como el jemer, para el que existen pocos sistemas ASR abiertos y de calidad. Su licencia Apache 2.0, su tamaño reducido y su capacidad de ejecución en el navegador lo convierten en una opción atractiva para desarrolladores que necesiten integrar ASR bilingüe jemer-inglés en entornos con recursos limitados o en aplicaciones del lado del cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer causal en streaming (encoder + decoder sin estado + joiner) |
| Parametros totales | 23,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 2,56 s; fragmentos de 320 ms |
| Tipos de cuantizacion | no disponible (formato ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | Jemer (km) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Kiri ASR Small es un transductor Zipformer en streaming. La entrada de audio se convierte en características log-mel de 80 bins a 100 fotogramas por segundo. El encoder es causal y consta de seis stacks de dos capas cada uno, con anchuras de encoder de 192, 256, 256, 256, 256 y 256, y anchuras de feed-forward de 512, 768, 768, 768, 768 y 768. El encoder procesa fragmentos de 320 ms manteniendo memoria de lo ya escuchado y produce un vector por cada 40 ms de audio. El decodificador es sin estado y resume los últimos dos tokens escritos; el joiner combina el vector del encoder con el del decodificador y puntúa cada posible siguiente token, incluido el token de "nada todavía". Un paso de búsqueda selecciona los tokens y cada uno se retroalimenta al decodificador, lo que permite generar texto de forma incremental sin necesidad de ver el final de la grabación.

La salida utiliza 500 piezas SentencePiece compartidas entre jemer e inglés. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye en formato ONNX y cuenta con una implementación en Python (`kiri-asr`) y otra en JavaScript (`kiri-asr-js`) que ejecuta los mismos archivos en navegador y en Node.

## Capacidades

- Reconocimiento de voz en streaming para jemer e inglés, con transcripción incremental mientras se habla.
- Generación de transcripciones parciales en tiempo real mediante la API `stream_file` o `create_stream`.
- Procesamiento de audio en múltiples formatos (wav, flac, ogg, mp3) y cualquier frecuencia de muestreo en la API de Python.
- Ejecución en CPU de portátil a unas 20 veces más rápido que tiempo real.
- Ejecución en navegador web sin servidor mediante la versión JavaScript, con decodificación de audio en el dispositivo.
- Soporte de audio en vivo desde micrófono, llamada telefónica o websocket.
- Modelo bilingüe con vocabulario compartido jemer-inglés.
- No se ha documentado soporte de tool calling, function calling, agentes ni modos de razonamiento multi-paso.
- No se ha documentado soporte de visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en vivo para reuniones y eventos: el modelo genera transcripciones incrementales con un contexto izquierdo de 2,56 s y fragmentos de 320 ms, lo que permite mostrar texto mientras los participantes hablan, tanto en jemer como en inglés.
- Dictado por voz en aplicaciones de escritorio: gracias a su ejecución en CPU a 20 veces tiempo real, puede integrarse en herramientas de productividad que transcriban notas de voz sin depender de la nube.
- Transcripción de llamadas telefónicas en centros de atención: la API `create_stream` acepta fragmentos de audio PCM o float32 y devuelve el texto acumulado, lo que facilita la integración con pasarelas de telefonía o websockets.
- Aplicaciones web de accesibilidad sin servidor: la versión `kiri-asr-js` decodifica el audio en el dispositivo y no envía datos a ningún servidor, lo que es adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Procesamiento por lotes de archivos de audio: la API `transcribe` acepta wav, flac, ogg y mp3 con cualquier frecuencia de muestreo, lo que simplifica la transcripción de archivos históricos en jemer e inglés.
- Asistentes de voz bilingües para jemer-inglés: el vocabulario compartido de 500 piezas SentencePiece permite manejar mezclas de ambos idiomas en una misma conversación, útil en entornos educativos o de atención al ciudadano en Camboya.
- Investigación en ASR de bajos recursos: al ser un modelo abierto con licencia Apache 2.0 y formato ONNX, sirve como base para experimentos de ajuste fino o comparación en jemer, un idioma con pocos recursos ASR públicos.

## Benchmarks y rendimiento

Resultados de CER (tasa de error de caracteres) medidos en el split de test de FLEURS en modo streaming, con espacios y puntuación eliminados antes de la evaluación.

| Test set | Clips | Greedy | Beam search |
|---|---|---|---|
| FLEURS Khmer (`km_kh`) test | 771 | 11,50 % | 10,74 % |
| FLEURS English (`en_us`) test | 647 | 14,80 % | 14,69 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU y en navegador, con un tamaño de repositorio de 0,1 GB.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU de portátil y ejecución en navegador, por lo que no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; no se han documentado requisitos mínimos de VRAM.
- Opciones de despliegue: ONNX Runtime (formato nativo), Python (`kiri-asr`), JavaScript (`kiri-asr-js`) en navegador y Node. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput: aproximadamente 20 veces más rápido que tiempo real en CPU de portátil, según la model card. No se proporcionan cifras de latencia absoluta ni de throughput en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han publicado datos de otros modelos ASR en streaming para jemer e inglés en la información disponible, por lo que no es posible establecer una comparativa con parámetros, contexto, rendimiento, licencia y disponibilidad de alternativas.

## Limitaciones y advertencias

- El modelo solo soporta jemer e inglés; no se ha documentado cobertura de otros idiomas.
- El contexto izquierdo es de 2,56 s y los fragmentos de 320 ms, lo que limita la cantidad de historia acústica disponible en comparación con modelos de contexto completo.
- La evaluación se ha realizado únicamente en el split de test de FLEURS; no se han publicado resultados en otros dominios (llamadas telefónicas, audio con ruido, acentos regionales), por lo que el rendimiento fuera de FLEURS es desconocido.
- El CER en inglés (14,69 % con beam search) es notablemente superior al de jemer (10,74 %), lo que sugiere un rendimiento desigual entre idiomas.
- No se ha documentado el proceso de entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos potenciales en acentos, géneros o variedades dialectales del jemer.
- Riesgo de alucinación en ASR: como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas, especialmente en audio con ruido o habla solapada.
- La licencia Apache 2.0 permite uso comercial, pero la model card distingue entre una versión comunitaria (este modelo) y una versión Pro en kiritts.com para uso en producción, sin detallar las diferencias funcionales entre ambas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han documentado mecanismos de puntuación de confianza ni de detección de fin de turno, relevantes para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrrtmob/kiri-asr-small
- Demo en vivo: https://kiriasr.blizzer.tech/
- Código fuente: https://github.com/mrrtmob/kiri-asr
- Versión Pro: https://www.kiritts.com
