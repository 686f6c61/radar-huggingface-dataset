# hpal007/tinyasr-utter

## Resumen

TinyASR-Utter es un paquete de reconocimiento automático del habla (ASR) en CPU para hindi, inglés y Hinglish (code-switching entre ambos en una misma frase), publicado por el usuario hpal007 sobre el motor TinyASR de dkaraush. El modelo transcribe hindi en escritura devanagari e inglés en alfabeto latino, y se distribuye empaquetado para la aplicación de dictado Utter en binarios para macOS con Apple silicon y Windows 10/11 x64.

Se trata de un modelo de voz de tamano reducido (el paquete completo pesa unos 71 MB y el repositorio de Hugging Face 0,1 GB) pensado para ejecutarse íntegramente en el dispositivo sin GPU. Incluye dos modelos internos (`en.tzf` de TinyASR y `hi.tzf` reentrenado), un detector de actividad de voz Silero VAD y un programa auxiliar (`tinyasr-helper`) que lee audio por stdin y escribe texto por stdout.

Su relevancia radica en cubrir un nicho poco atendido: dictado local y sin conexión para hablantes de Hinglish, con una mejora medida sobre TinyASR base en llamadas grabadas (21,8 % frente a 26,0 % de palabras erróneas). La información disponible no detalla la arquitectura interna ni el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (motor TinyASR; no se especifica el tipo de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (devanagari), ingles (latin) y Hinglish (code-switching) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | `.tzf` (formato propio de TinyASR: `en.tzf` y `hi.tzf`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de red, capas, dimensiones ni mecanismo de atencion). El paquete se apoya en el motor TinyASR de dkaraush, al que se anade un detector de actividad de voz Silero VAD y un parche denominado `greedy-words.patch` aplicado en la biblioteca que modifica la generacion de palabras.

El entrenamiento del modelo de hindi se realizo sobre 20 horas de audio: 8 horas de Hinglish, 6 horas de hindi y 6 horas de ingles. De esas 20 horas, 6,8 proceden del dataset publico VAANI (ARTPARK-IISc), mientras que el resto de datos de habla no se ha publicado. El modelo `hi.tzf` fue reentrenado en diciembre de 2026. No se indica si se aplicaron tecnicas de RLHF, DPO ni datos sinteticos.

## Capacidades

- Transcripcion de voz a texto en hindi, ingles y Hinglish en una misma frase (code-switching).
- Salida de hindi en escritura devanagari e ingles en alfabeto latino.
- Ejecucion completamente local en CPU, sin conexion y sin GPU.
- Deteccion de actividad de voz mediante Silero VAD para segmentar el audio.
- Integracion mediante linea de comandos: `tinyasr-helper` lee audio por stdin y escribe texto por stdout, con protocolo documentado en el codigo fuente.
- Empaquetado multiplataforma para macOS con Apple silicon y Windows 10/11 x64, con codigo fuente completo incluido.
- No se indica soporte de tool calling, agentes, vision ni otras modalidades.

## Casos de uso

- Dictado de texto en escritorio: el paquete esta disenado para la aplicacion Utter, de modo que el usuario puede dictar en hindi, ingles o Hinglish y obtener la transcripcion en la escritura correcta de cada idioma sin enviar audio a la nube.
- Notas de reunion privadas: al ejecutarse en CPU y sin red, resulta adecuado para entornos donde el audio no puede salir del dispositivo, como despachos legales o sanitarios.
- Transcripcion de llamadas de atencion al cliente en India: el caso medido por el autor en llamadas grabadas (21,8 % de palabras erróneas) apunta a un uso viable para recuperar el contenido de conversaciones grabadas en Hinglish.
- Subtitulado o transcripcion de video en moviles y portatiles sin GPU: el peso de 71 MB del paquete permite incluirlo en instaladores sin incrementar significativamente la distribucion.
- Procesamiento por lotes en pipelines de audio: el protocolo stdin/stdout de `tinyasr-helper` facilita encadenarlo con scripts en servidores sin acelerador.
- Prototipado de asistentes de voz bilingues: los modelos `en.tzf` y `hi.tzf` por separado permiten construir una capa de idioma propio sobre el motor TinyASR, siempre que se asuma la licencia GPL.

## Benchmarks y rendimiento

Metrica: porcentaje de palabras erroneas (WER aproximado), menor es mejor; no se cuentan diferencias de escritura.

| Prueba | TinyASR | TinyASR-Utter |
|---|---|---|
| Llamadas grabadas, 297 clips | 26,0 % | 21,8 % |
| Dictado Hinglish, 40 clips | 25,8 % | 24,2 % |
| Dictado en ingles, 199 clips, con el modelo de hindi | 22,5 % | 23,0 % |

El autor advierte que las diferencias en dictado Hinglish (1,6 puntos) y en dictado en ingles (0,5 puntos negativos) no superan la variacion aleatoria, y que la unica mejora estadisticamente significativa es la de llamadas grabadas. Ademas, la transcripcion de referencia de esas llamadas proviene de otra aplicacion de voz y no fue verificada a oido. Los conjuntos de prueba son pequenos y no publicos. No se han publicado resultados en otros benchmarks estandar (MMLU, GSM8K, etc.) porque no son aplicables a un modelo ASR.

## Requisitos de hardware

- Inferencia en CPU, sin GPU; el paquete completo ocupa unos 71 MB, lo que permite ejecutarlo en equipos de gama baja.
- Ordenadores Mac con Apple silicon (binario incluido en `tinyasr-utter-2026-12-26-macos.tar.bz2`) y Windows 10/11 x64 (`tinyasr-utter-2026-12-26-windows.tar.bz2`).
- Cabe en cualquier PC consumo actual al no requerir VRAM; no se publica una estimacion de_menu VRAM para GPU porque no hay soporte GPU documentado.
- Opciones de despliegue: el binario `tinyasr-helper` del propio paquete o compilacion desde `source/`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato `.tzf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Ejecucion local | Licencia | Rendimiento |
|---|---|---|---|---|---|
| TinyASR-Utter | ~71 MB empaquetado (parametros no disponibles) | hi, en, Hinglish | CPU, on-device | GPL-3.0-or-later | 21,8 % en llamadas; 24,2 % en Hinglish |
| TinyASR base | no disponible | en (incluye modelo hi) | CPU, on-device | GPL-3.0-or-later | 26,0 % en llamadas; 25,8 % en Hinglish |
| Whisper (variantes pequenas) | no disponible | multilingue | CPU/GPU | MIT | no disponible en esta ficha |
| Wav2Vec2/MMS (variantes) | no disponible | multilingue | CPU/GPU | mit/cc-by (segun variante) | no disponible en esta ficha |

La informacion disponible solo permite comparar con TinyASR base; no se han proporcionado mediciones propias frente a Whisper o MMS, por lo que no se ofrecen cifras no verificadas.

## Limitaciones y advertencias

- Suelta palabras ocasionalmente o aniade una palabra al final de cada clip.
- Los nombres propios poco frecuentes se escriben mal con frecuencia; el modelo puede acertar mas con los nombres presentes en su audio de entrenamiento por un posible sobreajuste.
- Las mejoras en dictado Hinglish y dictado en ingles frente a TinyASR no son estadisticamente significativas segun el propio autor.
- Los conjuntos de evaluacion son pequenos y privados, y la referencia de las llamadas no fue revisada por un hablante humano.
- Licencia GPL-3.0-or-later para el programa y los modelos: cualquier distribucion o integracion en producto propietario exigiria cumplir las obligaciones de copyleft.
- La mayoria del entrenamiento (13,2 de 20 horas) proviene de habla no publicada, lo que impide auditar el origen y los sesgos de esos datos.
- No se documentan sesgos especificos, longitud de contexto util, ni limites de duracion del audio procesado.
- Riesgo de alucinacion de palabras al final de clips cortos o con ruido de fondo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hpal007/tinyasr-utter
- TinyASR (motor original): https://github.com/dkaraush/tinyasr
- Dataset VAANI (IISc Bangalore y ARTPARK, CC BY 4.0): https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Silero VAD: https://github.com/snakers4/silero-vad
