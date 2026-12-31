# kiritts/kiri-asr-small

## Resumen

Kiri ASR Small es un modelo de reconocimiento automático del habla (ASR) de tipo Zipformer transducer en streaming, desarrollado por el autor kiritts. Con 23,8 millones de parámetros, está diseñado para transcribir audio en tiempo real en jemer (khmer) e inglés mientras la persona aún sigue hablando, funcionando en CPU de portátil a aproximadamente 20 veces la velocidad real y también dentro del navegador sin servidor.

El modelo resuelve el problema de la transcripción en tiempo real de bajo coste computacional para idiomas con pocos recursos como el jemer, con una ventana de contexto izquierdo de 2,56 segundos y un chunk de 320 ms. Su relevancia actual radica en que se distribuye en formato ONNX (y con pesos PyTorch en safetensors), lo que permite despliegues locales y en el navegador vía `kiri-asr-js`, con licencia Apache 2.0 y una versión comunitaria gratuita frente a una versión Pro de pago en kiritts.com.

La arquitectura es un encoder Zipformer causal de 6 stacks de 2 capas cada uno, con anchos de 192-256 y anchos feed-forward de 512-768, un decoder stateless que observa los últimos 2 tokens y un joiner que puntúa el siguiente token, incluyendo la opción de "nada todavía". El vocabulario de salida tiene 542 unidades: 500 piezas SentencePiece compartidas entre jemer e inglés, 16 marcas de puntuación y 26 letras mayúsculas inglesas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer en streaming (encoder causal de 6 stacks de 2 capas; decoder stateless; joiner) |
| Parametros totales | 23.842.558 (23,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 2,56 s; chunk de 320 ms; salida de un vector cada 40 ms |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | Jemer (km) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors (PyTorch, `model.safetensors`, origen de la exportación ONNX) |

Datos adicionales de la model card: entrada de audio mono a 16 kHz con características log-mel de 80 bins a 100 frames por segundo; anchos del encoder 192, 256, 256, 256, 256, 256; anchos feed-forward 512, 768, 768, 768, 768, 768; 542 unidades de salida (500 piezas SentencePiece compartidas jemer/inglés, 16 marcas de puntuación, 26 mayúsculas inglesas).

## Arquitectura y entrenamiento

Kiri ASR Small es un transducer Zipformer en streaming. El audio se corta en frames cortos descritos por 80 números cada uno (log-mel). El encoder lee esos frames en bloques de 320 ms manteniendo memoria de lo ya escuchado y produce un vector cada 40 ms de audio. Para cada vector, el joiner lo combina con un vector del decoder (que resume los últimos dos tokens escritos) y puntúa cada posible siguiente token, incluida la opción de "nada todavía". Una etapa de búsqueda selecciona los tokens y cada token escrito se realimenta al decoder. Al no necesitar ver el final de la grabación, el texto aparece mientras se habla.

El encoder es un Zipformer causal de 6 stacks de 2 capas cada uno, con anchos 192/256/256/256/256/256 y anchos feed-forward 512/768/768/768/768/768. El decoder es stateless y ve los últimos 2 tokens. La salida usa 542 unidades: 500 piezas SentencePiece compartidas entre jemer e inglés, 16 marcas de puntuación y 26 letras mayúsculas inglesas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en jemer e inglés con transcripción incremental en streaming (el texto crece mientras se habla).
- Procesamiento de audio a 16 kHz mono con características log-mel de 80 bins; la librería acepta wav, flac, ogg o mp3 a cualquier frecuencia de muestreo.
- Modo de transcripción de fichero completo (`transcribe`), modo de streaming sobre fichero (`stream_file`) y modo de audio en vivo con chunks (`create_stream`, `feed`, `finish`) para micrófono, llamada telefónica o websocket.
- Ejecución en CPU de portátil a aproximadamente 20 veces la velocidad real según la model card.
- Ejecución en navegador y en Node mediante `kiri-asr-js`, con decodificación de audio en el dispositivo y sin envío de datos a un servidor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del reconocimiento del habla.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas: el modelo produce transcripciones parciales con chunks de 320 ms y un contexto izquierdo de 2,56 s, lo que permite mostrar subtítulos mientras se habla con una latencia baja en CPU.
- Transcripción en el navegador sin servidor: mediante `kiri-asr-js`, la decodificación del audio ocurre en el dispositivo, lo que resulta adecuado para aplicaciones web o de escritorio donde no se pueden enviar grabaciones a la nube por motivos de privacidad.
- Atención al cliente y centros de llamadas en jemer: el modelo puede alimentar un stream desde un websocket o una llamada telefónica y generar texto incremental para agentes o sistemas de análisis posterior.
- Indexación y búsqueda de archivos de audio: la función `transcribe` acepta wav, flac, ogg y mp3 a cualquier frecuencia de muestreo, lo que facilita convertir archivos existentes en texto indexable.
- Aplicaciones móviles o de borde (edge) de bajo coste: con 23,8 M de parámetros y ejecución a ~20x tiempo real en CPU, el modelo cabe en dispositivos sin GPU dedicada.
- Investigación en ASR de bajos recursos para jemer: el modelo y su código en `github.com/mrrtmob/kiri-asr` sirven como punto de partida reproducible con licencia Apache 2.0 para experimentos de streaming y evaluación con CER.

## Benchmarks y rendimiento

Resultados de CER publicados en la model card, medidos sobre el split de test de FLEURS en modo streaming, con espacios y puntuación eliminados antes de puntuar:

| Conjunto de test | Clips | Greedy | Beam search |
|---|---|---|---|
| FLEURS Khmer (`km_kh`) test | 771 | 9,64 % | 9,22 % |
| FLEURS English (`en_us`) test | 647 | 11,52 % | 10,83 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en la model card; con 23,8 M de parámetros el modelo es del orden de decenas de MB en punto flotante y considerablemente menor en formatos ONNX, por lo que no requiere VRAM dedicada para ejecutarse en CPU.
- GPU recomendadas: no se listan; el modelo está orientado a CPU de portátil (según la model card, una laptop CPU lo ejecuta a ~20 veces la velocidad real) y a navegadores.
- Compatibilidad con GPU de consumo: no se documenta; por tamaño (23,8 M de parámetros) cabría en cualquier GPU de consumo, pero no hay requisitos publicados.
- Opciones de despliegue: ejecución en Python con `kiri_asr` (`pip install git+https://github.com/mrrtmob/kiri-asr.git`) y en JavaScript con `kiri-asr-js` en navegador y Node; los pesos están en ONNX y safetensors.
- Latencia y throughput estimados: la model card indica ~20x tiempo real en CPU de portátil; no se publican cifras de latencia ni throughput por GPU.
- Tamaño del repositorio en el Hub: 0,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Kiri ASR Small | 23,8 M | Contexto izquierdo 2,56 s; chunk 320 ms | km, en | Apache 2.0 | CER FLEURS km 9,22 %; en 10,83 % | Hub (ONNX y safetensors), PyPI git, npm (`kiri-asr-js`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con datos verificables de parámetros, contexto, rendimiento y licencia, por lo que no se presenta una comparativa con cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado principalmente en jemer e inglés, el comportamiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación: no se cuantifica en la model card; como todo ASR transducer, puede generar transcripciones plausibles pero incorrectas en audio con ruido, solapamiento de voces o acentos no vistos.
- Limitaciones de contexto e idioma: solo cubre jemer e inglés; el contexto izquierdo es de 2,56 s y el chunk de 320 ms, lo que limita la precisión en streaming frente a modos no incrementales (el CER publicado se mide en modo streaming).
- Licencia: Apache 2.0, permite uso comercial, pero la model card indica que esta es la **versión comunitaria** y que la versión Pro se encuentra en kiritts.com, sin detallar qué funciones adicionales incluye Pro.
- Caveat de producción: el autor indica que para uso en producción existe la versión Pro; no se documentan garantías,服务水平, ni soporte para la versión comunitaria. No se detallan versiones cuantizadas ni métricas de rendimiento por hardware para planificar un despliegue a escala.
- No se dispone de información sobre el conjunto de entrenamiento, por lo que no se puede evaluar la cobertura de dominios (acentos regionales del jemer, vocabulario técnico, ruido de fondo, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiritts/kiri-asr-small
- Demo en vivo: https://kiriasr.blizzer.tech/
- Código en GitHub: https://github.com/mrrtmob/kiri-asr
- Versión Pro / sitio del autor: https://www.kiritts.com
- Librería JavaScript: `kiri-asr-js` (citada en la model card, sin URL directa en la información disponible)
- Arquitectura (figura `architecture.svg`): referenciada en la model card
