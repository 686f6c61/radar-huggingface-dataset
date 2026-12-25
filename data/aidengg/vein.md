# AidenGG/vein

## Resumen

Vein es un repositorio de pesos cuantizados de `CohereLabs/cohere-transcribe-2.0`, un modelo de reconocimiento automático del habla (ASR) multilingüe, empaquetado por AidenGG para su uso exclusivo con Vein, un transcriptor para Macs con Apple Silicon. El paquete no entrena nada nuevo: toma la revisión `e7a14c47621a0b2f905fe22e42f601ac0e218201` del modelo original de Cohere y la convierte a un formato propietario optimizado para los núcleos GPU de Vein, con cuantización en 8 bits para la mayoría de matrices del codificador y 4 bits para las del decodificador.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0. Además de los pesos para GPU (2,2 GB), el repositorio incluye dos variantes del codificador en formato Core ML para la Neural Engine: una para chips M4, M5 y A18 Pro (1,8 GB) y otra con entradas fp16 para M1 a M3 (1,8 GB), lo que permite repartir la carga entre GPU y Neural Engine en equipos Apple.

Su relevancia práctica es acotada pero clara: las métricas publicadas por el autor muestran una degradación mínima frente al modelo original en fp32 (por ejemplo, 4,48 % de tasa de error de palabras en inglés FLEURS frente a 4,39 %, y 3,98 % en coreano frente a 4,00 %), lo que lo convierte en una opción viable para transcripción local en Mac sin depender de la nube. El principal caveat es que los pesos solo son legibles por Vein.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (codificador de 48 capas y decodificador según la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (las transcripciones de prueba llegan a fragmentos de 35 s) |
| Tipos de cuantización | 8 bits (pesos del codificador, una escala por fila), 4 bits (decodificador, escala y offset por cada 32 pesos), fp16 y fp32 en el resto; Core ML con pesos de 8 bits en el codificador |
| Idiomas soportados | Árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model/weights.bin` con `index.json` y `vocab.json` (formato propio de Vein); Core ML (`encoder/model0`–`model4`, `encoder-fp16/model0`–`model4`) |

## Arquitectura y entrenamiento

La model card describe un codificador de 48 capas y un decodificador, con una cabeza de alineación palabra-sonido que se elimina en esta conversión. No se indica el número de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento en la información disponible. Tampoco se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones como decodificación especulativa o atención lineal.

Lo relevante de este repositorio es el proceso de conversión, no el entrenamiento. El autor tomó la revisión `e7a14c47621a0b2f905fe22e42f601ac0e218201` de `CohereLabs/cohere-transcribe-2.0` y aplicó cuantización selectiva: 8 bits con una escala por fila en la mayoría de matrices del codificador, 4 bits con escala y offset por bloque de 32 pesos en la mayoría de matrices del decodificador, dejando el resto en fp16 o fp32. Para la Neural Engine se duplican las 45 primeras capas del codificador como modelos Core ML con pesos de 8 bits, y en la variante para M4/M5/A18 Pro la mitad de sus matrices aceptan entradas de 8 bits. Vein deja los clips de menos de 15 s a la GPU.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas, con pipeline `automatic-speech-recognition`.
- Transcripción bilingüe con mezcla de idiomas: la evaluación HiKE (coreano con inglés) reporta 13,84 % / 13,92 % de error, lo que indica manejo de cambio de idioma dentro de una misma grabación.
- Procesamiento local en Apple Silicon, con reparto opcional entre GPU y Neural Engine.
- Ejecución por fragmentos: los datos de evaluación incluyen partes de hasta 35 s y clips de hasta 9 minutos en el conjunto de verificación (`clip.flac`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo de pensamiento ni audio de salida.

## Casos de uso

- Transcripción de reuniones en Mac: grabar una reunión en cualquier idioma de los 14 soportados y transcribirla localmente en un Apple Silicon, sin enviar audio a servicios externos; el conjunto de verificación de 9 minutos con coreano e inglés indica que el modelo aguanta clips largos divididos en fragmentos.
- Subtitulado de vídeo personal: generar subtítulos en inglés o coreano con tasas de error cercanas a las del modelo fp32 (4,46 % y 4,00 % respectivamente en FLEURS test), útil para creadores que trabajan en local.
- Apuntes de clase o conferencias: la evaluación sobre 177 partes de clases en coreano, de hasta 35 s, con 20,18 % de error en letras, sitúa al modelo como herramienta de primera pasada para material docente que luego se revisa manualmente.
- Dictado bilingüe en coreano e inglés: el resultado de 13,92 % en HiKE muestra que puede transcribir conversaciones con cambio de idioma dentro de la misma frase, adecuado para equipos multilingües.
- Investigación en ASR multilingüe: los pesos cuantizados y las métricas publicadas (FLEURS inglés y coreano, HiKE, clases en coreano) permiten reproducir la evaluación con `python -m eval.speech` y comparar cuantizaciones.
- Transcripción offline para privacidad: al ejecutarse con `build/vein transcribe FILE --model ../model`, el audio no sale del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Aprovechamiento de la Neural Engine en M4/M5/A18 Pro: con `--layers 36 --neural ../encoder` se descarga parte del trabajo a la Neural Engine, útil para reducir consumo cuando la GPU está ocupada.

## Benchmarks y rendimiento

Datos publicados en la model card del autor. Las cifras son tasas de error (%), menores es mejor.

| Prueba | Original (fp32) | Vein, GPU solo | Vein, Neural Engine y GPU |
|---|---|---|---|
| Inglés, FLEURS test, 647 clips, palabras | 4,39 | 4,48 | 4,46 |
| Coreano, FLEURS test, 382 clips, letras | 4,00 | 3,98 | 4,00 |
| Coreano con inglés, HiKE, 1.121 clips, ambos mezclados | 13,95 | 13,84 | 13,92 |
| Clases en coreano, 177 partes de hasta 35 s, letras | 20,19 | 20,11 | 20,18 |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla. El autor advierte que las transcripciones de las clases están retocadas, por lo que esa fila sirve para comparar columnas y no refleja el error real del modelo. La última columna ejecutó 45 capas de cada clip en la Neural Engine; Vein deja los clips de menos de 15 s a la GPU.

## Requisitos de hardware

- Equipo obligatorio: Apple Silicon Mac. Los pesos están en un formato propio (`weights.bin` + `index.json` + `vocab.json`) que solo lee Vein, según el autor.
- Tamaño en disco: 2,2 GB de pesos para GPU; 1,8 GB adicionales por cada variante de codificador Core ML (se descarga una de las dos, y `model4` solo en chips con GPU pequeña). Tamaño total del repositorio: 4,1 GB.
- Memoria para construir el paquete: 5 GB de RAM libre y 13 GB de disco, según las instrucciones del autor.
- GPU y Neural Engine: el codificador Core ML se divide en cinco modelos (`model0` a `model4`, nueve capas cada uno). La variante `encoder/` está pensada para M4, M5 y A18 Pro; `encoder-fp16/` para M1 a M3.
- Aceleración: `--layers 36 --neural ../encoder` reparte capas a la Neural Engine; los clips de menos de 15 s se quedan en la GPU.
- Opciones de despliegue: solo Vein (`build/vein transcribe FILE --model ../model`). Para vLLM, llama.cpp, Ollama, TGI u otros marcos, el autor remite al modelo original de Cohere.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AidenGG/vein | No disponible | No disponible | 14 | Apache 2.0 | Solo Vein (formato propietario) |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | No disponible en la información | Apache 2.0 (según el repositorio derivado) | Hugging Face, formato estándar |
| Otros modelos ASR multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos numéricos es con el modelo base: en inglés FLEURS, Vein pierde 0,09 puntos (4,48 frente a 4,39) en GPU y 0,07 con Neural Engine; en coreano FLEURS mejora ligeramente (3,98 frente a 4,00); en HiKE mejora 0,11 puntos (13,84 frente a 13,95). No se han publicado comparaciones con otros modelos ASR en la información disponible.

## Limitaciones y advertencias

- Formato propietario: la model card indica explícitamente que ningún otro programa lee estos pesos; para cualquier uso fuera de Vein hay que recurrir a `CohereLabs/cohere-transcribe-2.0`.
- Exclusivo de Apple Silicon: no hay soporte documentado para GPU NVIDIA, CPU genérica ni plataformas no Mac.
- Cuantización con pérdida: se elimina la cabeza de alineación palabra-sonido y se pasa a 8 y 4 bits; las métricas de error muestran una degradación pequeña pero real en algunos idiomas.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Alucinación y errores de transcripción: el 20,18 % de error en las clases en coreano (con transcripciones retocadas) y el 13,92 % en audio mezclado coreano-inglés indican que en condiciones acústicas difíciles o con cambio de idioma la salida necesita revisión humana.
- Cobertura lingüística: solo 14 idiomas; no se documentan dialectos ni variantes regionales del español u otros idiomas.
- Licencia: Apache 2.0, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de evaluación incluidos (el clip de verificación usa FLEURS, CC BY 4.0).
- El clip incluido (`clip.flac`) procede de FLEURS y se usa para verificar y ajustar la salida; no es audio de entrenamiento del modelo.
- No hay historial de descargas ni «likes» (0 y 0 en el momento de la consulta), por lo que no existe validación comunitaria del paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AidenGG/vein
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Proyecto Vein en GitHub: https://github.com/AidenGeunGeun/Vein
- Instrucciones de compilación de Vein: https://github.com/AidenGeunGeun/Vein/blob/main/CONTRIBUTING.md#building
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
