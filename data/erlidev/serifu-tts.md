# erlidev/serifu-tts

## Resumen

Serifu TTS es un modelo de sintesis de voz (text-to-speech) en japones de 30 millones de parametros desarrollado por erlidev. Su rasgo diferencial es el control explicito del acento tonal (pitch accent): el usuario puede proporcionar una palabra junto con su lectura en kana y el indice de mora donde cae el acento, de modo que el modelo pronuncia de forma distinguible palabras homofonas como 橋 (puente), 箸 (palillos) y 端 (borde). Para frases completas, dos redes auxiliares (un lector de acentos y un selector de lecturas) determinan automaticamente las lecturas de los kanji y la posicion del acento.

El modelo se distribuye exclusivamente en formato ONNX (unos 150 MB) y funciona en CPU sin necesidad de PyTorch ni GPU, con latencias de aproximadamente 20 ms por palabra y 60 ms por una frase de 5 segundos. Incluye seis voces (Shiori, Nagi, Koharu, Rin, Toya y Gen) a 24 kHz. Su relevancia actual reside en que ofrece una alternativa ligera, desplegable en entornos sin acelerador, para aplicaciones de voz en japones donde la prosodia correcta es critica, como lectura de nombres propios, asistentes o doblaje de bajo coste.

La generacion de audio se realiza mediante flow matching en 4 pasos sobre latentes derivados de fonemas y acentos, seguido de un decodificador de audio de Aratako convertido a ONNX. El entrenamiento se baso en 156 horas de voz sintetica generada por Irodori-TTS v5-Small en seis voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre latentes de fonemas y acentos (red principal de 21,8M parametros) + decodificador de audio DACVAE + redes auxiliares de lectura y acento |
| Parametros totales | 30M (segun model card); 21,8M en la red de voz |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 (decodificador `models/decoder.onnx` bajo MIT) |
| Formato de pesos | ONNX (`text.onnx`, `step.onnx`, `decoder.onnx`, `reader.onnx`, `reading.onnx`) + JSON de configuracion |

## Arquitectura y entrenamiento

El pipeline consta de cinco redes ONNX. La red de voz (`text.onnx` de 17 MB y `step.onnx` de 70 MB, 21,8M parametros) convierte fonemas y acentos en latentes de audio mediante flow matching en 4 pasos. El decodificador (`decoder.onnx`, 44 MB) transforma esos latentes en audio a 24 kHz; se trata del Semantic-DACVAE-Japanese-32dim-Fast-Decoder de Aratako convertido a ONNX. Dos redes auxiliares completan el sistema: `reader.onnx` (7 MB) detecta donde cae el acento y donde terminan las frases acentuales, y `reading.onnx` (13 MB) elige la lectura de cada palabra kanji entre las que ofrece el diccionario. El analisis de texto previo (tokenizacion, separacion de palabras) se delega en la libreria Haqumei, de la que se exige exactamente la version 0.12.4 porque las dos redes auxiliares se entrenaron con su salida.

El modelo de voz se entreno con 156 horas de habla sintetica generada por Irodori-TTS v5-Small leyendo textos japoneses en seis voces. La red de seleccion de lectura se destilo a partir de `ku-nlp/deberta-v2-base-japanese-char-wwm`, y los datos lexicos proceden de JMdict. Los textos de entrenamiento incluyen RealPersonaChat, JMultiWOZ, Wikipedia, SNOW T15/T23, MASSIVE, Aozora Bunko, Wikinews y otros corpus bajo licencias abiertas. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz en japones a 24 kHz con seis voces diferenciadas (tres femeninas y tres masculinas).
- Control explicito del acento tonal por palabra: se proporciona la grafia, la lectura y el indice de mora donde cae el acento.
- Determinacion automatica de lecturas y acentos para frases completas mediante las redes `reading` y `reader`.
- Control de velocidad de habla (`speed`).
- Generacion determinista mediante semilla (`seed`).
- Inferencia en CPU con numpy y ONNX Runtime, sin dependencias de PyTorch ni CUDA.
- No soporta clonacion de voz ni control de emociones.
- No es un modelo de lenguaje: no realiza tool calling, razonamiento ni generacion de texto.

## Casos de uso

- Lectura de nombres propios y homofonos: al pasar grafia, lectura y acento de forma explicita, el modelo pronuncia correctamente palabras como 橋, 箸 o 端, algo relevante en sistemas de anuncios, navegacion o lectura de direcciones.
- Asistentes de voz en dispositivos sin GPU: con 150 MB en ONNX y latencias de decenas de milisegundos en CPU, es viable embarcar el modelo en Raspberry Pi o contenedores sin acelerador para respuestas habladas en japones.
- Generacion de audiolibros y locuciones: las frases completas se procesan con lecturas y acentos automaticos, con seis voces para alternar narradores y control de velocidad para ajustar el ritmo.
- Doblaje de bajo coste en produccion de video: la latencia de 60 ms por frase de 5 segundos permite generar pistas de voz en lotes para subtitulados o videos corporativos en japones.
- Datos sinteticos para entrenamiento de ASR: el modelo puede generar corpus de voz etiquetados con la prosodia controlada, util para aumentar datasets de reconocimiento de habla japonesa.
- Pruebas de prosodia en investigacion linguistica: el control explicito del acento permite generar pares minimos (misma secuencia fonetica con distinto acento) para experimentos de percepcion o evaluacion de reconocedores.
- Integracion en pipelines de accesibilidad: lectura de contenido textual en japones para usuarios con discapacidad visual en aplicaciones de escritorio o web, ejecutandose en el propio servidor sin GPU.

## Benchmarks y rendimiento

Evaluacion sobre 200 palabras y 100 frases, verificada automaticamente con un reconocedor de fonemas y un clasificador de acento. La comparacion con Irodori-TTS v5-Small debe leerse con cautela, ya que Serifu TTS recibe los fonemas y acentos como entrada mientras que Irodori debe inferirlos del texto.

| Metrica | Serifu TTS | Irodori v5-Small |
|---|---|---|
| Palabras con todos los sonidos correctos | 94,5% | 82% |
| Palabras con acento correcto | 92% | 83% |
| Frases con todos los sonidos correctos | 93% | 83% |
| Calidad (UTMOSv2) | 2,70 | 2,69 |

Segun el autor, Irodori v5-Small sigue produciendo audio de mayor calidad y mas natural. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros no aplicables) en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB; el modelo esta disenado para ejecutarse en CPU mediante ONNX Runtime y numpy.
- GPU recomendadas: no son necesarias; el modelo no requiere acelerador grafico.
- Cabe en cualquier equipo con CPU moderna; el repositorio completo ocupa 0,2 GB y los archivos ONNX suman unos 150 MB.
- Opciones de despliegue: ONNX Runtime (unica libreria de inferencia documentada) junto con la libreria Haqumei 0.12.4 para el analisis de texto. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI al no ser un modelo autoregresivo de texto.
- Latencia estimada: aproximadamente 20 ms por palabra y 60 ms por frase de 5 segundos en una CPU de escritorio.
- Script de referencia en `reference/serifu_voice.py` con modo `--check` que compara la salida del equipo con 13 ejemplos almacenados en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Serifu TTS | 30M | fonemas + acentos o texto japones | 94,5% palabras correctas, UTMOSv2 2,70 | CC BY-SA 4.0 (decodificador MIT) | ONNX, Hugging Face |
| Irodori-TTS v5-Small | no disponible (descrito como "mucho mas grande") | texto japones | 82% palabras correctas, UTMOSv2 2,69 | MIT con reglas de uso | Hugging Face |
| Semantic-DACVAE-Japanese-32dim-Fast-Decoder | no disponible | latentes de audio | no aplica (solo decodificador) | MIT | Hugging Face |

Irodori-TTS v5-Small es el unico modelo TTS comparable documentado en la informacion disponible; otros alternativos no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Solo japones: palabras en alfabeto latino y kanji desconocidos dependen por completo de Haqumei.
- Pueden aparecer voces ligeramente rasposas o con chasquidos en frases, con mayor frecuencia en las voces graves.
- Los acentos y lecturas de frases completas son estimaciones automaticas y pueden ser incorrectos.
- No dispone de clonacion de voz ni de control de emociones.
- La licencia CC BY-SA 4.0 permite uso comercial, pero obliga a dar credito y a compartir las versiones modificadas bajo la misma licencia; el decodificador queda exento bajo MIT.
- La dependencia de Haqumei 0.12.4 es estricta: otras versiones pueden degradar la calidad porque las redes auxiliares se entrenaron con esa salida.
- El modelo esta recien publicado (0 descargas, 0 likes) y no cuenta con validacion de la comunidad.
- El audio de entrenamiento es sintetico, generado por Irodori-TTS v5-Small, lo que puede introducir artefactos heredados del modelo docente.
- El repositorio de datos de entrenamiento menciona reglas de uso de Irodori-TTS v5-Small que conviene revisar antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erlidev/serifu-tts
- Irodori-TTS v5-Small: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Semantic-DACVAE-Japanese-32dim-Fast-Decoder: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder
- Haqumei: https://github.com/o24s/haqumei
- ku-nlp/deberta-v2-base-japanese-char-wwm: https://huggingface.co/ku-nlp/deberta-v2-base-japanese-char-wwm
- JMdict: https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project
- Licencia de EDRDG: https://www.edrdg.org/edrdg/licence.html
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- JMultiWOZ: https://github.com/nu-dialogue/jmultiwoz
- Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- SNOW: https://huggingface.co/datasets/SNOW-NLP/snow_simplified_japanese_corpus
- MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Aozora Bunko clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Wikinews: https://huggingface.co/datasets/izumi-lab/wikinews-ja-20230728
- Ejemplos de audio: https://huggingface.co/erlidev/serifu-tts/resolve/main/examples/08-Shiori.wav
