# davolu/modcluster-offline-audio-suite

## Resumen

ModCluster Offline Audio & Voice Suite v1 es un paquete de pesos publicado por el usuario davolu que agrupa cuatro modelos especialistas de audio entrenados desde cero: un sistema de reconocimiento automatico del habla (ASR), un aislador de voz (speech enhancement), un modelo de preguntas y respuestas sobre llamadas con extraccion de action items y un modelo de sintesis de voz (TTS). Todos ellos estan exportados en formato ONNX y disenados para ejecutarse exclusivamente en CPU, con cuantizacion int8 e int4, sin dependencia de GPU ni de servicios en la nube.

El paquete ocupa 0,3 GB en el repositorio de Hugging Face y cada componente individual pesa entre 19 MB y 63 MB, lo que lo hace adecuado para entornos con recursos muy limitados, despliegues en el borde o procesamiento por lotes offline. El autor reporta metricas medidas en benchmarks publicos (LibriSpeech, VoiceBank-DEMAND) y en un conjunto sintetico de llamadas, con velocidades de procesamiento superiores a 30x tiempo real en CPU con 4 hilos.

La relevancia actual del paquete radica en su enfoque de "suite completa offline": ASR, mejora de voz, analisis de llamadas y TTS en un unico repositorio con licencia Apache 2.0 (con un caveat GPL en el componente TTS por dependencias de codigo), lo que facilita pipelines de audio privados sin salida de datos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cuatro modelos especialistas independientes; el autor no detalla la arquitectura interna de cada uno) |
| Parametros totales | no disponible (tamanos de pesos: ASR 53,51 MB; aislador de voz 19,32 MB; call-QA 63,44 MB; TTS 63,52 MB fp32 / 19,33 MB int8) |
| Parametros activos | no aplica (no se indica que sean modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4 (y fp32 en el componente TTS y en evaluacion GPU) |
| Idiomas soportados | no disponible (el autor no declara idiomas; el ASR se evalua en LibriSpeech, que es ingles) |
| Licencia | apache-2.0 (el componente TTS arrastra un flag GPL por codigo Piper y espeak-ng) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El autor describe cuatro modelos especialistas entrenados desde cero ("from-scratch") y empaquetados como pesos ONNX. No se proporciona informacion sobre el tipo de arquitectura interna (transformer, CNN, híbrido, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye scripts de entrenamiento (carpeta `train/` con scripts de Modal), datos generados para el modelo de call-QA (carpeta `gen/`) y un runtime en C (`runtime/cr4gen`) junto con exportadores y un script `finalize.sh`.

El componente de call-QA se entrena sobre llamadas sinteticas etiquetadas por un modelo profesor ("synthetic teacher-labelled calls"), no sobre llamadas reales. El componente TTS se entrena "from scratch on one speaker", es decir, con una unica voz, y en el momento de la publicacion estaba en la epoca 81 de 85 de entrenamiento (resultado interino). El ASR se evalua sobre LibriSpeech completo y el aislador de voz sobre VoiceBank-DEMAND. No se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras; la innovacion principal es la cuantizacion agresiva (int8/int4) para ejecucion en CPU con factores de tiempo real muy altos.

## Capacidades

- Reconocimiento automatico del habla (ASR) en CPU con cuantizacion int8: WER de 6,28 % en LibriSpeech test-clean y 15,39 % en test-other, con RTF de 0,0332 y 0,0364 (aproximadamente 30,2x tiempo real con 4 hilos).
- Aislamiento y mejora de voz (speech enhancement): mejora SI-SNR de 8,446 dB a 18,059 dB y PESQ-wb de 1,971 a 2,37 en VoiceBank-DEMAND, con RTF de 0,0113 (88,5x tiempo real con 2 hilos).
- Analisis de llamadas: genera resumenes y extrae action items y compliance flags a partir de transcripciones; salida bien formada en el 100 % de los casos evaluados.
- Sintesis de voz (TTS) local: 57,9x tiempo real en fp32 y 34,2x en int8 con 4 hilos en CPU, con pico de RSS de 574,8 MB.
- Ejecucion completamente offline en CPU, sin GPU ni servicios externos.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada adicional ni modo de pensamiento (thinking mode); estas capacidades no estan documentadas.

## Casos de uso

- Transcripcion offline de reuniones y llamadas: el componente ASR procesa audio a 30x tiempo real en CPU con 4 hilos, lo que permite transcribir horas de grabaciones en minutos sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Limpieza de audio para grabaciones telefonicas o de campo: el aislador de voz mejora la relacion senal-ruido (SI-SNR de 8,4 a 18,1 dB) y la calidad percibida (PESQ-wb de 1,97 a 2,37) antes de pasar el audio al ASR o a un sistema de analisis, con un coste de computo minimo (88,5x tiempo real).
- Analisis automatizado de llamadas de atencion al cliente: el componente call-QA genera resumenes (ROUGE-L de 0,4723), detecta sentimiento del cliente (precision de 0,8077) y marca compliance flags (micro F1 de 0,7815), lo que permite clasificar y priorizar llamadas en un pipeline offline.
- Extraccion de action items en reuniones o llamadas de ventas: el modelo produce salidas estructuradas bien formadas en el 100 % de los casos evaluados, con una F1 de action items de 0,3355, util como primer filtro que luego revisa un humano.
- Generacion de voz para avisos y respuestas en sistemas embebidos: el TTS en int8 pesa 19,33 MB y sintetiza a 34,2x tiempo real en CPU, lo que permite integrar respuestas de voz en dispositivos con poca memoria (pico de RSS de 574,8 MB en la configuracion medida).
- Pipeline completo de voz a texto y texto a voz en el borde: combinando ASR, aislamiento y TTS en un mismo dispositivo se puede construir un asistente de voz local sin conexion, con latencias de milisegundos por segundo de audio procesado.
- Evaluacion y prototipado de modelos de audio sin GPU: al estar en ONNX con cuantizacion int8/int4, el paquete sirve para validar ideas de investigacion en portatiles o servidores sin acelerador.

## Benchmarks y rendimiento

| Modelo / componente | Benchmark | Resultado |
|---|---|---|
| audio-offline-asr | LibriSpeech test-clean | WER 6,28 % (CPU int8); 6,27 % (GPU fp32) |
| audio-offline-asr | LibriSpeech test-other | WER 15,39 % (CPU int8); 15,24 % (GPU fp32) |
| audio-offline-asr | RTF (4 hilos) | 0,0332 / 0,0364 (30,2x tiempo real) |
| audio-voice-isolator | VoiceBank-DEMAND (824 clips) | SI-SNR 8,446 -> 18,059 dB; PESQ-wb 1,971 -> 2,37; STOI 0,921 -> 0,915 |
| audio-voice-isolator | RTF (2 hilos) | 0,0113 (88,5x tiempo real) |
| audio-call-qa-action-items | 428 llamadas sinteticas | bien formado 100 %; action-item F1 0,3355; compliance-flag micro F1 0,7815; sentimiento acc 0,8077; ROUGE-L 0,4723 |
| audio-call-qa-action-items | Decodificacion | 36,4 tok/s; mediana 2,404 s por transcripcion |
| audio-local-tts | Epoca 81/85 (interino) | 57,9x tiempo real fp32 (34,2x int8) con 4 hilos; pico RSS 574,8 MB; round-trip WER 0,3579 (0,0721 en grabaciones reales) |

No se han publicado resultados comparativos frente a modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; todos los componentes estan disenados para ejecutarse en CPU. El TTS en fp32 alcanza un pico de RSS de 574,8 MB; el resto de componentes, al pesar entre 19 y 63 MB, requieren mucha menos memoria.
- GPU: no se requiere GPU. El autor reporta resultados en GPU fp32 para el ASR (WER 6,27 % / 15,24 %), pero el diseno objetivo es CPU.
- GPU de consumo: no aplica; el paquete cabe en cualquier CPU moderna.
- Opciones de despliegue: runtime ONNX; el repositorio incluye un servicio FastAPI (`app/`) que se lanza con `uvicorn server:app --app-dir app --host 127.0.0.1 --port 8090` y un runtime en C (`runtime/cr4gen`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelos).
- Latencia y throughput: ASR a 30,2x tiempo real (4 hilos, CPU int8); aislador de voz a 88,5x tiempo real (2 hilos); TTS a 57,9x tiempo real fp32 y 34,2x int8 (4 hilos); call-QA a 36,4 tok/s con una mediana de 2,404 s por transcripcion.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos externos en la informacion disponible. Como referencia de categoria, el paquete se posiciona frente a soluciones como Whisper (ASR), Demucs o DeepFilterNet (mejora de voz) y Piper o Coqui TTS (sintesis), pero el autor no proporciona datos comparativos directos con ninguno de ellos.

## Limitaciones y advertencias

- Los numeros de call-QA se obtuvieron sobre llamadas sinteticas etiquetadas por un profesor, no sobre llamadas reales, por lo que su generalizacion a trafico real es incierta.
- La F1 de action items es debil (0,3355) y tres compliance flags obtuvieron puntuacion 0; no es fiable para extraccion automatica sin revision humana.
- El aislador de voz mejora SI-SNR y PESQ pero no STOI en VoiceBank-DEMAND (0,921 -> 0,915), es decir, puede degradar ligeramente la inteligibilidad.
- El TTS esta entrenado con un unico hablante y en el momento de la publicacion estaba en la epoca 81 de 85 (resultado interino); su round-trip WER via el propio ASR es alto (0,3579), aunque baja a 0,0721 en grabaciones reales.
- El componente TTS arrastra un flag GPL por el uso de codigo Piper y espeak-ng, lo que puede afectar a la distribucion comercial aunque la licencia del repositorio sea Apache 2.0.
- No se declaran idiomas soportados; el ASR se evalua unicamente en LibriSpeech (ingles), por lo que el rendimiento en castellano u otros idiomas es desconocido.
- No hay informacion sobre sesgos, riesgo de alucinacion en los resumenes de llamadas ni limites de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-offline-audio-suite
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
