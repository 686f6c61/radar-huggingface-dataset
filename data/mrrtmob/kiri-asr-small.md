# mrrtmob/kiri-asr-small

## Resumen

Kiri ASR Small es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por el usuario mrrtmob, disenado especificamente para jemer (khmer) e ingles. Con solo 23,8 millones de parametros, el modelo escribe la transcripcion mientras la persona sigue hablando, lo que lo hace adecuado para aplicaciones de reconocimiento en tiempo real. Su arquitectura es un transductor Zipformer causal con seis stacks de encoder, decoder sin estado y un joiner que puntua el siguiente token en cada paso.

El modelo resuelve un problema concreto: el ASR de alta calidad para jemer, un idioma con recursos limitados, en un paquete lo suficientemente pequeno como para ejecutarse en CPU de portatil (unas 20 veces mas rapido que el tiempo real) y en el navegador sin servidor. Esto es relevante porque la mayoria de los modelos ASR multilingues no cubren bien el jemer, y los que lo hacen requieren infraestructura de GPU considerable.

La version publicada es la "community version", libre bajo licencia Apache 2.0. Existe una "Pro version" de pago en kiritts.com orientada a produccion. El modelo se distribuye en formato ONNX (libreria principal) y safetensors (pesos PyTorch reconstruidos), con un tamano de repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer causal en streaming |
| Parametros totales | 23.756.374 (23,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Chunk de 320 ms con contexto izquierdo de 2,56 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (km) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors (PyTorch reconstruido) |

## Arquitectura y entrenamiento

Kiri ASR Small es un transductor Zipformer en streaming. La entrada es audio mono a 16 kHz convertido en caracteristicas log-mel de 80 bins a 100 frames por segundo. El encoder es un Zipformer causal con seis stacks de dos capas cada uno, con anchos de encoder de 192, 256, 256, 256, 256 y 256, y anchos de feed-forward de 512, 768, 768, 768, 768 y 768. El encoder procesa el audio en chunks de 320 ms manteniendo memoria de lo ya escuchado, con un contexto izquierdo de 2,56 s, y produce un vector por cada 40 ms de audio.

El decoder es sin estado y resume los ultimos dos tokens escritos. El joiner combina el vector del encoder con el del decoder y puntua cada posible siguiente token, incluida la opcion de "nada todavia". Un paso de busqueda selecciona los tokens y cada token escrito se realimenta al decoder. Como nada necesita ver el final de la grabacion, el texto aparece mientras se habla. La salida usa 500 piezas SentencePiece compartidas entre jemer e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de voz en streaming con transcripcion incremental (parciales mientras se habla).
- Transcripcion de ficheros completos en formatos wav, flac, ogg y mp3, con cualquier frecuencia de muestreo.
- Procesamiento de audio en vivo desde microfono, llamada telefonica o websocket mediante la API `create_stream`.
- Reconocimiento bilingue jemer-ingles con un vocabulario SentencePiece compartido.
- Ejecucion en navegador y en Node.js mediante la libreria `kiri-asr-js`, con decodificacion de audio en el dispositivo y sin envio a servidor.
- Inferencia en CPU de portatil a unas 20 veces el tiempo real.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado en tiempo real de reuniones y videollamadas: el modelo genera parciales mientras se habla gracias a su chunk de 320 ms y contexto izquierdo de 2,56 s, adecuado para mostrar subtitulos con latencia baja.
- Transcripcion de audio en el navegador sin servidor: con `kiri-asr-js` el audio se decodifica en el dispositivo, lo que permite ofrecer dictado o transcripcion en aplicaciones web sin costes de backend ni problemas de privacidad.
- Atencion al cliente en jemer: el modelo puede transcribir llamadas o chats de voz en jemer e ingles para su analisis posterior o para alimentar sistemas de respuesta, con un coste computacional minimo en CPU.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en directo en eventos o clases impartidas en jemer o ingles, ejecutandose en hardware de consumo.
- Procesamiento por lotes de archivos de audio: la API `transcribe` acepta multiples formatos y frecuencias, lo que facilita la transcripcion masiva de grabaciones con un throughput alto en CPU.
- Prototipado e investigacion en ASR de bajos recursos: al ser un modelo pequeno (23,8 M) con pesos PyTorch y ONNX, sirve como base para experimentacion y fine-tuning en jemer.
- Integracion en dispositivos embebidos o edge: su tamano reducido y velocidad en CPU permiten desplegarlo en entornos sin GPU.

## Benchmarks y rendimiento

Resultados de CER (tasa de error de caracteres) medidos sobre el split de test de FLEURS en modo streaming, con espacios y puntuacion eliminados antes de puntuar.

| Conjunto de test | Clips | Greedy | Beam search |
|---|---|---|---|
| FLEURS Khmer (`km_kh`) test | 771 | 11,50 % | 10,74 % |
| FLEURS English (`en_us`) test | 647 | 14,80 % | 14,69 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica; el modelo esta pensado para CPU y navegador, con 23,8 M de parametros y un repositorio de 0,2 GB.
- GPU recomendadas: no se indican; el modelo no requiere GPU y funciona en CPU de portatil a unas 20 veces el tiempo real.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (formato principal), la libreria Python `kiri-asr` (instalable desde el repositorio de GitHub) y `kiri-asr-js` para navegador y Node.
- Latencia y throughput: aproximadamente 20x tiempo real en CPU de portatil; latencia de streaming determinada por el chunk de 320 ms.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, los modelos ASR multilingues de gran tamano (tipo Whisper) cubren jemer pero requieren GPU y no ofrecen streaming nativo, mientras que Kiri ASR Small prioriza tamano reducido, streaming causal y ejecucion en CPU y navegador.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kiri ASR Small | 23,8 M | Chunk 320 ms / contexto 2,56 s | km, en | Apache 2.0 | ONNX, CPU, navegador |
| Alternativas de gran tamano (tipo Whisper) | No disponible en la informacion | No disponible | Multiples | No disponible | GPU principalmente |

## Limitaciones y advertencias

- Solo cubre jemer e ingles; no es un modelo multilingue general.
- El CER en ingles (14,69-14,80 %) es notablemente superior al de jemer, lo que limita su uso en ingles para aplicaciones sensibles a la precision.
- El decoder es sin estado y solo ve los dos ultimos tokens, lo que puede afectar a la coherencia en transcripciones largas o con vocabulario tecnico.
- La version publicada es la "community version"; el autor indica que la version de produccion es la "Pro version" de pago, por lo que pueden existir diferencias de calidad y soporte.
- Los pesos PyTorch (`model.safetensors`) se reconstruyeron a partir de los checkpoints de entrenamiento y son cercanos, pero no identicos, a los pesos ONNX, lo que puede introducir diferencias en los resultados segun el formato usado.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; no se documentan datos sobre sesgos.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que dificulta evaluar la cobertura de dominios y acentos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la version Pro si se requiere soporte o garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrrtmob/kiri-asr-small
- Demo en vivo: https://kiriasr.blizzer.tech/
- Codigo fuente: https://github.com/mrrtmob/kiri-asr
- Version Pro (produccion): https://www.kiritts.com
