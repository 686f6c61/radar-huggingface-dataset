# litert-community/tiny-voca

## Resumen

tiny-voca es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado originalmente por n4ze3m y redistribuido por litert-community como conversión a LiteRT para su ejecución en dispositivos Android. Se trata de un modelo extremadamente compacto, con solo 4,5 millones de parámetros, que genera audio a 24 kHz con dos voces disponibles (F2 femenina y M2 masculina). Su reducido tamaño lo hace apto para inferencia en CPU de teléfonos móviles, sin necesidad de aceleración por GPU.

La relevancia de esta versión concreta reside en su empaquetado: el repositorio contiene tres ficheros `.tflite` que encapsulan el modelo completo (incluido el generador de forma de onda) con operadores nativos de LiteRT, lo que permite integrarlo en aplicaciones Android sin dependencias de PyTorch. Cada llamada al grafo sintetiza una emisión de hasta 16,4 segundos con el fichero de 256 ids de fonema, o emisiones más cortas (9,6 s y 6,8 s) con las variantes reducidas, que además son más rápidas.

El modelo no incluye el front-end de texto a fonemas: la conversión la realiza el paquete Python `dizione` en el host, fuera de los ficheros `.tflite`. Por tanto, el despliegue requiere un paso previo de fonemización antes de invocar el grafo. La licencia es Apache 2.0 y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; el repositorio no detalla la topología interna) |
| Parametros totales | 4,5 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; límite por llamada: 256 ids de fonema y 1536 frames (16,4 s) en el fichero principal; 128 ids/896 frames (9,6 s) y 64 ids/640 frames (6,8 s) en las variantes |
| Tipos de cuantizacion | float32 únicamente (los tres ficheros son fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (tres grafos); modelo base original en PyTorch |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces | 2 (0 = F2 femenina, 1 = M2 masculina) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo original más allá de describirlo como un modelo TTS con generador de forma de onda integrado. La conversión a LiteRT encapsula todo el pipeline de síntesis (desde los ids de fonema hasta la forma de onda de 24 kHz) en un único grafo con firma `serving_default` y operadores nativos de LiteRT. Las entradas del grafo son `tokens` (ids de fonema, int32, tamaño fijo), `stress` (valores de acentuación por id), `voice` (selector de voz), `speed` (velocidad), `pitch_shift` (desplazamiento de F0 en escala logarítmica; 0,058 equivale aproximadamente a un semitono), `pitch_range` (escala del movimiento de F0) y `noise` (ruido normal estándar para el generador de forma de onda). Las salidas son `audio` (forma de onda float32), `durations` (frames por fonema) y `total_frames`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El front-end de fonemización (`dizione`) es externo a los ficheros `.tflite` y debe ejecutarse en el host; convierte el texto en ids de fonema con tokens de inicio y fin, más un valor de acentuación por id. La innovación técnica destacable es la compilación a LiteRT con tamaños de tensor fijos, lo que permite una inferencia determinista y reproducible en CPU móvil.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con audio de salida a 24 kHz.
- Dos voces seleccionables: F2 (femenina) y M2 (masculina).
- Control de velocidad de habla mediante el parámetro `speed`.
- Control de tono: desplazamiento de F0 (`pitch_shift`) y rango de entonación (`pitch_range`).
- Generación determinista dado un ruido de entrada fijo, lo que facilita la reproducibilidad.
- Segmentación automática de texto largo en frases y, si es necesario, en fragmentos por puntuación o por palabras.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingüe: únicamente inglés.
- No dispone de modo de razonamiento, visión ni audio de entrada.

## Casos de uso

- Lectura de notificaciones y mensajes en aplicaciones Android: el modelo cabe en el repositorio de 0,1 GB y se ejecuta en CPU, por lo que puede integrarse como motor TTS local sin conexión a red, con latencias de 40 a 148 ms por llamada en un Snapdragon Galaxy S26 con 8 hilos.
- Accesibilidad para personas con discapacidad visual: la síntesis local en el dispositivo permite leer texto de la pantalla sin depender de servicios en la nube, con dos voces y control de velocidad para adaptarse a preferencias del usuario.
- Asistentes de voz embebidos: el modelo puede generar respuestas habladas en inglés dentro de un asistente local, con control de tono y velocidad para dar naturalidad, siempre que el texto se fonemice previamente en el host o en el dispositivo.
- Audiolibros y contenido largo: el script `speak_tiny_voca.py` segmenta el texto en frases y las sintetiza secuencialmente, uniendo el audio en un WAV; es adecuado para generar narraciones en inglés de forma por lotes.
- Pruebas de integración continua de pipelines TTS: al ser determinista con un ruido fijo y reproducible en CPU, sirve para validar regresiones en sistemas de síntesis sin depender de GPUs.
- Prototipado rápido de interfaces de voz en Android: los tres ficheros `.tflite` permiten elegir el equilibrio entre duración máxima por llamada y latencia (148,4 ms, 64,7 ms y 40,0 ms en el Snapdragon Galaxy S26 con 8 hilos), lo que facilita ajustar la experiencia de usuario.
- Generación de avisos pregrabados en aplicaciones de domótica o automoción: con frases cortas que caben en el fichero de 64 ids (6,8 s), la latencia de 40 ms en el dispositivo permite respuestas casi instantáneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye mediciones de latencia y fidelidad de audio, que se recogen a continuación:

| Metrica | Snapdragon Galaxy S26 (8 hilos) | Pixel 11 Pro (1 hilo) |
|---|---|---|
| `tiny-voca_fp32.tflite` (256 ids) | 148,4 ms | 464,2 ms |
| `tiny-voca_fp32_128.tflite` (128 ids) | 64,7 ms | 204,4 ms |
| `tiny-voca_fp32_64.tflite` (64 ids) | 40,0 ms | 127,2 ms |

En las 32 emisiones de prueba (30 con hasta 128 ids y 16 con hasta 64 ids), el audio generado en ambos teléfonos coincide con el del modelo PyTorch del publicador para el mismo ruido de entrada: cada fonema tiene la misma duración y la relación señal-ruido frente al audio del publicador es de al menos 50,8 dB.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los ficheros están pensados para CPU. El tamaño de cada `.tflite` es de aproximadamente 22-23 MB, por lo que la memoria necesaria es del orden de decenas de MB.
- GPU recomendadas: no se requiere GPU. De hecho, con LiteRT 2.3.0 el acelerador GPU no ejecutó `tiny-voca_fp32.tflite` en ninguno de los dos teléfonos probados (falló la creación del `CompiledModel` con el acelerador GPU); los ficheros reducidos no se probaron en GPU. Se recomienda ejecutar en CPU.
- Cabe en cualquier GPU de consumo y en dispositivos móviles; no se necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: LiteRT (ai-edge-litert) en Android y en Python; el script `speak_tiny_voca.py` usa `ai-edge-litert` y `dizione` para la fonemización. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: según la tabla anterior, entre 40 y 148 ms por llamada en un Snapdragon Galaxy S26 con 8 hilos y entre 127 y 464 ms en un Pixel 11 Pro con 1 hilo. El throughput depende del tamaño de la emisión y del número de hilos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es `n4ze3m/tiny-voca`, del que esta versión es una conversión cuantizada a LiteRT. No se han encontrado en la información disponible otros modelos TTS de tamaño y licencia comparables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El front-end de texto a fonemas (`dizione`) no está incluido en los ficheros `.tflite`; debe ejecutarse en el host, lo que añade una dependencia externa al despliegue.
- Cada llamada tiene un límite fijo de duración: 16,4 s con el fichero principal, 9,6 s y 6,8 s con las variantes reducidas. Las frases más largas deben segmentarse; una sola palabra que exceda el límite provoca un error en el script.
- Con LiteRT 2.3.0, la GPU no funciona con el fichero principal en los dispositivos probados; es necesario usar la CPU.
- El modelo es determinista con un ruido fijo, pero la calidad y naturalidad del audio no se han evaluado con métricas subjetivas (MOS) en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la fonemización incorrecta de palabras ambiguas puede producir pronunciaciones erróneas.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo entrenado únicamente en inglés, la pronunciación de nombres propios o términos extranjeros puede ser incorrecta.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el fichero de licencia del publicador incluido en el repositorio.
- El repositorio tiene solo 52 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.
- No se dispone de información sobre el proceso de entrenamiento, los datos utilizados ni posibles sesgos demográficos en las voces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/tiny-voca
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Repositorio del front-end dizione: https://github.com/n4ze3m/dizione/tree/8cd889e4de7be6bd1dd2e6891344a0729fa14dd4
- Configuración del modelo base (vocabulario): https://huggingface.co/n4ze3m/tiny-voca/blob/5fe06641d0afecb3c04bc9faca2cf64d9b2b1600/config.json
