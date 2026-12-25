# litert-community/tiny-voca

## Resumen

tiny-voca for LiteRT es una conversión a LiteRT (`.tflite`) del modelo de texto a voz inglés `n4ze3m/tiny-voca`, publicada por la comunidad `litert-community` para su ejecución en CPU en dispositivos Android y en macOS. El modelo original tiene 4,5 millones de parámetros, dos voces (F2 femenina y M2 masculina) y genera audio a 24 kHz, y aquí se distribuye como tres grafos float32 autocontenidos que incluyen tanto el modelo como el generador de forma de onda.

La relevancia de esta publicación no está en la calidad del modelo subyacente, sino en el empaquetado: una red TTS de 4,5 M de parámetros que ocupa 23,4 MB en disco y que sintetiza una locución en 40-148 ms (según la variante) con 8 hilos en un Snapdragon, lo que la hace apta para TTS on-device sin GPU. Los tres grafos difieren solo en los tamaños fijos de entrada: 256/128/64 ids de fonema y 1.536/896/640 tramas, para locuciones de hasta 16,4 s, 9,6 s y 6,8 s respectivamente.

La model card es explícita sobre el alcance: el front-end texto-fonema (el paquete Python `dizione`) no está incluido en los `.tflite`, debe ejecutarse en el host, y en las pruebas con LiteRT 2.3.0 el acelerador GPU falló al crear el `CompiledModel` en ambos teléfonos, por lo que la única vía soportada es CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal generadora de forma de onda con etapa de duraciones por fonema; los dos grafos LiteRT usan operadores integrados de LiteRT) |
| Parametros totales | 4,5 millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; limite por llamada segun fichero: 256 ids / 1.536 tramas = hasta 16,4 s; 128 ids / 896 tramas = hasta 9,6 s; 64 ids / 640 tramas = hasta 6,8 s) |
| Tipos de cuantizacion | no disponible; los tres ficheros publicados son float32 (`tiny-voca_fp32.tflite`, `tiny-voca_fp32_128.tflite`, `tiny-voca_fp32_64.tflite`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (grafo float32 con operadores integrados de LiteRT); el modelo base `n4ze3m/tiny-voca` esta en otro formato no detallado en la informacion disponible |

## Arquitectura y entrenamiento

Los tres ficheros publicados comparten modelo y pesos; solo cambian las dimensiones fijas del grafo. La firma de ejecucion es `serving_default` y cada llamada procesa una unica locucion con entradas de tamano constante: `tokens` (int32, ids de fonema con token de inicio y de fin), `stress` (int32, 0 sin acento, 1 primario, 2 secundario), `voice` (int32, 0 = F2 femenina, 1 = M2 masculina), `speed` (float32, 1.0 es el valor predicho), `pitch_shift` (float32, suma sobre log F0; 0,058 equivale aproximadamente a un semitono), `pitch_range` (float32, escala el recorrido de log F0 alrededor de su media en las tramas sonoras) y `noise` (float32, ruido normal estandar para el generador de forma de onda). Las salidas son `audio` (float32, 393.216 muestras a 24 kHz), `durations` (int32, tramas por fonema) y `total_frames` (int32, suma de `durations`; si supera el limite del fichero, la locucion no cabe).

En las variantes reducidas las dimensiones cambian a [1, 128] y 896 tramas, o [1, 64] y 640 tramas, con salida de audio de 229.376 o 163.840 muestras. El front-end texto-fonema es externo: `dizione`, con datos del directorio `phonemizer/` del modelo original, convierte cada frase en ids de fonema y valores de acento. No hay informacion disponible sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. Como innovaciones tecnicas destacables figuran la fijacion de tamanos para permitir un grafo estatico sin recompilacion en LiteRT y la verificacion de equivalencia numerica frente al modelo PyTorch original (ver benchmarks).

## Capacidades

- Sintesis de voz en ingles a 24 kHz a partir de texto, con salida de forma de onda mel/espectral convertida en audio en el mismo grafo (generador de forma de onda incluido en el `.tflite`).
- Dos voces seleccionables por entrada: F2 femenina (`voice=0`) y M2 masculina (`voice=1`).
- Control fino de prosodia y ritmo: factor de velocidad (`speed`), desplazamiento de tono en log F0 (`pitch_shift`) y rango de tono (`pitch_range`).
- Control determinista de la forma de onda mediante inyeccion de ruido (`noise`), de forma que una misma semilla produce el mismo audio.
- Particionado automatico de texto largo: `speak_tiny_voca.py` divide por frases y, si una frase excede los limites del fichero, por comas, punto y coma, dos puntos o raya, o en dos mitades por palabras.
- No es un modelo de conversacion ni de generacion de texto: no tiene ventana de contexto textual, ni tool calling, ni modo pensamiento, ni capacidades multimodales de entrada.
- No incluye el paso texto-fonema: `dizione` debe ejecutarse en el host.

## Casos de uso

- WhatsApp o mensajes de voz en Android: la aplicacion llama a `tiny-voca_fp32_64.tflite` o `tiny-voca_fp32_128.tflite` en la CPU del telefono y obtiene una locucion en 40-65 ms por llamada (Snapdragon con 8 hilos), sin conexion de red y con tan solo 22 MB de almacenamiento.
- Lectura de notificaciones del sistema: la duracion maxima por llamada (6,8-9,6 s) encaja con avisos cortos; el script divide automaticamente por puntuacion si el texto es mas largo.
- Interfaces de accesibilidad: salida de voz para personas con discapacidad visual, con control de velocidad y de tono para adaptar la locucion al usuario.
- Navegacion y avisos de automocion: mensajes cortos fijos con baja latencia determinista (partiendo de la misma semilla de ruido, el mismo aviso produce exactamente el mismo audio, util para pruebas y homologacion).
- Lectura de alertas de IoT o de lineas de produccion: frases generadas dinamicamente en un dispositivo embebido que solo dispone de CPU.
- Prototipado de voces en investigacion de TTS ligero: al estar el generador de forma de onda dentro del grafo y ser el ruido una entrada, sirve para estudiary comparar la sensibilidad de la prosodia a `speed`, `pitch_shift` y `pitch_range` sin dependencias de PyTorch en tiempo de ejecucion.
- Despliegue en macOS como host de pruebas: `speak_tiny_voca.py` convierte texto a WAV con un comando usando `ai-edge-litert`, lo que permite integrar la sintesis por lotes en pipelines locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, MOS, UTMOS, WEST) en la informacion disponible. La model card si reporta medidas de fidelidad frente al modelo PyTorch del autor y tiempos de ejecucion:

| Metrica | Valor |
|---|---|
| Fidelidad frente al modelo PyTorch (32 locuciones de test) | igual duracion por fonema y SNR >= 50,8 dB, en ambos telefonos probados |
| Subconjunto de 30 y 16 locuciones (<= 128 y <= 64 ids de fonema) | equivalente al modelo PyTorch con la misma entrada de ruido |
| Latencia, `tiny-voca_fp32.tflite`, Snapdragon Galaxy S26, 8 hilos | 148,4 ms por llamada (medido el 2026-11-30) |
| Latencia, `tiny-voca_fp32_128.tflite`, mismas condiciones | 64,7 ms por llamada |
| Latencia, `tiny-voca_fp32_64.tflite`, mismas condiciones | 40,0 ms por llamada |
| Equivalencia entre tramas | `total_frames` es la suma de `durations`; si supera 1.536, 896 o 640 el audio no cabe en la llamada |

No hay comparisons con otros modelos TTS en la model card.

## Requisitos de hardware

- VRAM: no aplica; la ejecucion documentada es en CPU y no requiere GPU. Tamano del repositorio completo: 0,1 GB; ficheros individuales: 23.375.628 bytes (`tiny-voca_fp32.tflite`), 22.547.396 bytes (`tiny-voca_fp32_128.tflite`) y 22.213.832 bytes (`tiny-voca_fp32_64.tflite`).
- GPU recomendadas: no disponibles; con LiteRT 2.3.0 la creacion del `CompiledModel` con el acelerador GPU fallo para `tiny-voca_fp32.tflite` en ambos telefonos probados. Las variantes reducidas no se probaron en GPU.
- Consumer GPU: el modelo no las necesita; en una RTX 4090, A100 o H100 solo tendria sentido como ejecucion CPU, no documentada.
- Dispositivos probados: dos telefonos Android (se menciona un Snapdragon Galaxy S26 con 8 hilos) y un Mac.
- Opciones de despliegue: LiteRT (`ai-edge-litert` en Python; ficheros `.tflite` con firma `serving_default` en apps Android). No hay informacion de soporte en vLLM, llama.cpp, Ollama ni TGI: no son aplicables a un grafo LiteRT de texto a voz.
- Latencia y throughput: 148,4 / 64,7 / 40,0 ms por llamada para los tres ficheros en el Snapdragon Galaxy S26 con 8 hilos. No se publica throughput sostenido ni consumo de memoria en dispositivo.
- Front-end adicional: `dizione` (paquete Python) y el directorio `phonemizer/` del modelo `n4ze3m/tiny-voca` (revision `5fe06641d0afecb3c04bc9faca2cf64d9b2b1600`) deben obtenerse por separado; en las pruebas en telefono los ids de fonema se generaron previamente en un Mac.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos TTS de la misma categoria en la informacion disponible. Los unicos dos elementos que la documentacion permite relacionar directamente son el modelo original y su version LiteRT:

| Aspecto | n4ze3m/tiny-voca | litert-community/tiny-voca |
|---|---|---|
| Parametros | 4,5 millones | 4,5 millones (mismos pesos) |
| Formato | no disponible | `.tflite` float32, grafos estaticos |
| Limites por llamada | 500 ids y 3.000 tramas (32 s) | 256/128/64 ids y 1.536/896/640 tramas (16,4 / 9,6 / 6,8 s) |
| Front-end | incluido como parte del flujo (`speak_text`) | externo (`dizione` en el host) |
| Licencia | Apache 2.0 | Apache 2.0 |
| Idiomas | ingles | ingles |

## Limitaciones y advertencias

- Solo ingles; no hay cobertura multilingue documentada.
- Solo dos voces (F2 y M2); no hay clonacion de voz, ni control de estilo, ni emocion.
- El front-end texto-fonema no va incluido en los `.tflite`: cualquier despliegue autonomo exige portar o precalcular los ids con `dizione`, cuyo comportamiento en dispositivo no esta documentado.
- Los grafos tienen tamanos fijos: una locucion que exceda los ids o las tramas del fichero no cabe en la llamada. El script de Python parte por puntuacion o por palabras, pero una sola palabra demasiado larga detiene la ejecucion con un error.
- La division en frases del modo automatico puede diferir del comportamiento por defecto del modelo original (`speak_text` permite 500 ids y 3.000 tramas, por lo que esta version puede trocear frases que el original pronuncia en una sola llamada), lo que afecta a la prosodia entre trozos.
- El acelerador GPU de LiteRT 2.3.0 no funciona para el fichero completo en los dispositivos probados: no conviene disenar despliegues que dependan de GPU.
- El audio se recorta a un pico de 0,99 cuando la senal lo supera, igual que en el codigo del autor: puede introducir ligera distorsion en locuciones con picos.
- Riesgo de alucinacion en sentido estricto no aplica (no es un modelo generativo de texto), pero si existe riesgo de errores de pronunciacion cuanto mas largo y menos comun sea el texto, sin datos cuantitativos publicados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia. El fichero `LICENSE` publicado es el del autor original, sin modificar.
- El SNR minimo reportado frente al modelo PyTorch es de 50,8 dB con la misma entrada de ruido: es una medida de equivalencia numerica, no una metrica de calidad perceptual del audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/tiny-voca
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Revision de datos del front-end (`phonemizer/`): https://huggingface.co/n4ze3m/tiny-voca/blob/5fe06641d0afecb3c04bc9faca2cf64d9b2b1600/config.json
- Paquete `dizione`: https://github.com/n4ze3m/dizione/tree/8cd889e4de7be6bd1dd2e6891344a0729fa14dd4
- Ficheros del repositorio: https://huggingface.co/litert-community/tiny-voca/tree/main
