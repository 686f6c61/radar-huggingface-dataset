# mrrtmob/kiri-asr-medium

## Resumen

Kiri ASR Medium es un modelo de reconocimiento automático del habla (ASR) en streaming desarrollado por el autor independiente mrrtmob. Se trata de un transductor Zipformer causal de 66,5 millones de parámetros que reconoce khmer e inglés en tiempo real, generando la transcripción mientras la persona habla. Está pensado como la versión de mayor precisión de la familia Kiri ASR, siendo el hermano "grande" de Kiri ASR Small, con tasas de error menores en ambos idiomas a cambio de aproximadamente la mitad de velocidad y el triple de tamaño de descarga.

El modelo resuelve el problema del ASR en streaming de bajo coste computacional: según la model card, funciona en la CPU de un portátil unas 10 veces más rápido que el tiempo real. Incorpora puntuación y mayúsculas en la propia salida (marcas de frase en khmer como `។`, `៕` y `៖`, además de `?`, `!`, `,` y `.`, y mayúsculas en inglés), lo que reduce el postprocesado necesario.

Es relevante ahora porque cubre un nicho poco atendido: el reconocimiento de khmer, un idioma con escasos recursos, con un modelo pequeño, desplegable en navegador y en CPU. La versión publicada es la "community", gratuita para uso personal e investigación, mientras que el uso comercial requiere una licencia de pago a través de la versión Pro del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer causal en streaming (encoder Zipformer de 6 stacks, decoder stateless, joiner) |
| Parametros totales | 66.475.102 (66,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Chunk de 320 ms con 2,56 s de contexto izquierdo |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX y safetensors) |
| Idiomas soportados | Khmer (km) e inglés (en) |
| Licencia | CC BY-NC 4.0 (uso comercial no cubierto; requiere licencia de pago) |
| Formato de pesos | ONNX y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Kiri ASR Medium es un transductor Zipformer en streaming. La entrada de audio se convierte en características log-mel de 80 bins a 100 fotogramas por segundo, a partir de audio mono de 16 kHz. El encoder es un Zipformer causal organizado en 6 stacks con 2, 2, 3, 4, 3 y 2 capas respectivamente, y anchos de encoder de 192, 256, 384, 512, 384 y 256; los anchos de feed-forward son de 512, 768, 1024, 1536, 1024 y 768. El encoder procesa el audio en chunks de 320 ms manteniendo memoria de lo ya escuchado y produce un vector por cada 40 ms de audio.

El decoder es stateless y solo observa los dos últimos tokens escritos. El joiner combina el vector del encoder con el del decoder y puntúa el siguiente token, incluida la opción "nada todavía"; un paso de búsqueda selecciona los tokens y cada uno se realimenta al decoder. La salida tiene 542 unidades: 500 piezas SentencePiece compartidas entre khmer e inglés, 16 signos de puntuación y las 26 letras mayúsculas. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible.

## Capacidades

- Reconocimiento de voz en streaming con salida incremental: la transcripción crece mientras se habla, sin necesidad de ver el final de la grabación.
- Reconocimiento bilingüe khmer e inglés con un vocabulario SentencePiece compartido.
- Generación de puntuación y mayúsculas integrada en la salida (marcas de frase en khmer y signos occidentales).
- Procesamiento de audio en distintos tamaños de chunk (320 ms por defecto; también 160, 640 y 1.280 ms, y contexto completo), con mayor precisión a mayor chunk y mayor latencia.
- Entrada de audio flexible: WAV, FLAC, OGG o MP3, a cualquier frecuencia de muestreo (se remuestrea a 16 kHz).
- Ejecución en CPU de portátil a unas 10 veces el tiempo real, y en navegador o Node mediante `kiri-asr-js`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de reuniones en tiempo real: el modelo procesa audio en chunks de 320 ms y emite texto parcial mientras se habla, adecuado para actas en vivo en entornos con hablantes de khmer e inglés.
- Subtitulado en directo de emisiones o clases: su baja latencia y su funcionamiento en CPU permiten generar subtítulos sin GPU dedicada, con puntuación incluida que mejora la legibilidad.
- Atención al cliente en centros de llamadas: al aceptar PCM int16 o float32 por chunks, puede conectarse a un websocket o flujo telefónico y transcribir conversaciones bilingües sobre la marcha.
- Aplicaciones web de dictado sin servidor: mediante `kiri-asr-js`, el audio se decodifica en el dispositivo y no se envía a ningún servidor, lo que resulta útil por privacidad y coste.
- Investigación en ASR de bajos recursos: el modelo sirve como referencia para khmer, con CER publicados en FLEURS y khm-asr-open que permiten comparaciones reproducibles.
- Prototipado y evaluación de pipelines de voz: su reducido tamaño (66,5 M) y su empaquetado ONNX facilitan integrarlo en pruebas de concepto y en entornos con recursos limitados antes de pasar a la versión Pro.
- Indexación y búsqueda de archivos de audio: la transcripción con puntuación y mayúsculas facilita el procesamiento posterior del texto para búsqueda o resumen.

## Benchmarks y rendimiento

La model card publica tasas de error en modo streaming. En las tablas de CER/WER se eliminan espacios, puntuación y mayúsculas antes de puntuar. Los datos son los siguientes:

| Test set | Clips | Metrica | Resultado |
|---|---|---|---|
| Dev (held-out, in-domain) | 500 | CER (greedy) | 3,40 % |
| FLEURS Khmer (`km_kh`) test | 771 | CER greedy / beam | 8,91 % / 8,75 % |
| FLEURS English (`en_us`) test | 647 | WER greedy / beam | 9,94 % / 9,33 % |

Rendimiento por tamaño de chunk (greedy; khmer por CER y inglés por WER):

| Test set | Clips | Metrica | Full context | 1.280 ms | 640 ms | 320 ms | 160 ms |
|---|---|---|---|---|---|---|---|
| Dev (in-domain) | 500 | CER | 3,03 | 3,17 | 3,32 | 3,54 | 3,79 |
| FLEURS Khmer test | 771 | CER | 7,57 | 8,03 | 8,47 | 8,91 | 10,10 |
| khm-asr-open test | 771 | CER | 7,58 | 8,03 | 8,50 | 8,93 | 10,14 |
| FLEURS English test | 647 | WER | 16,18 | 18,37 | 19,22 | 21,36 | 23,78 |
| LibriSpeech test-clean | 2.620 | WER | 3,34 | 3,84 | 4,28 | 4,85 | 5,75 |
| LibriSpeech test-other | 2.939 | WER | 7,94 | 9,61 | 10,57 | 12,01 | 13,94 |

La propia model card advierte que la tabla por chunk se midió con un segundo decoder, por lo que su columna de 320 ms difiere de las tablas anteriores hasta en 0,15 puntos, y que el chunk de 160 ms no se usó en entrenamiento. No se publican comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 66,5 M de parámetros y pesos en ONNX/safetensors, el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaría con enorme margen, pero el diseño apunta a CPU.
- Cabe en GPU de consumo: sí, con amplio margen; también funciona en CPU de portátil, donde según la model card corre unas 10 veces más rápido que el tiempo real.
- Opciones de despliegue: paquete Python `kiri-asr` (instalable desde GitHub), `kiri-asr-js` para navegador y Node, y pesos ONNX y safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput: con chunk de 320 ms y 2,56 s de contexto izquierdo, la latencia es de unos 320 ms más el contexto; el throughput en CPU es de aproximadamente 10x tiempo real según el autor. No se publican cifras de latencia exacta ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kiri ASR Medium | 66,5 M | 320 ms (configurable hasta full context) | km, en | CC BY-NC 4.0 | Mayor precisión de la familia; ~10x tiempo real en CPU |
| Kiri ASR Small | No disponible | No disponible | km, en | No disponible en la información | Según el autor, más rápido (~2x) y un tercio del tamaño, con mayor error |
| Alternativas ASR open source generalistas (p. ej. Whisper) | No disponible en la información | No disponible en la información | Multilingüe (no confirmado para khmer) | No disponible en la información | No se aportan datos comparativos en la información disponible |

La información proporcionada solo permite comparar con Kiri ASR Small, del mismo autor. No se han publicado comparaciones con otros modelos ASR en la documentación disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: el uso comercial no está cubierto; para productos o servicios de pago se requiere una licencia comercial a través de la versión Pro del autor.
- Puntuación incompleta: las marcas de fin de frase son las más fiables, pero las comas dentro de frase a menudo se pierden, y el habla coloquial y parte del inglés pueden salir con poca o ninguna puntuación.
- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado principalmente para khmer e inglés, el rendimiento en otros idiomas o acentos no está caracterizado.
- Riesgo de alucinación: no se cuantifica en la model card; como todo modelo generativo de transcripción, puede producir texto incorrecto en audio ruidoso o con solapamiento de hablantes.
- Limitaciones de contexto: el chunk de 160 ms no se usó en entrenamiento y degrada la precisión; los chunks mayores mejoran la exactitud a costa de latencia.
- Caveat de producción: la versión publicada es la "community"; el autor remite a la versión Pro para uso en producción.
- El modelo solo procesa voz; no se documentan capacidades multimodales ni de razonamiento más allá del ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrrtmob/kiri-asr-medium
- Modelo hermano (Small): https://huggingface.co/mrrtmob/kiri-asr-small
- Repositorio de código: https://github.com/mrrtmob/kiri-asr
- Demo en vivo: https://kiriasr.blizzer.tech/
- Versión Pro / licencia comercial: https://www.kiritts.com
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
