# DictionLabs/tinyasr-hu-engine-coreml

## Resumen

TinyASR Hungarian for Core ML es una conversión no oficial del paquete multilingüe `hu-fi-et` de TinyASR (desarrollado por Telegram) al formato Core ML de Apple, publicada por DictionLabs. El modelo realiza reconocimiento automático del habla (ASR) en húngaro sobre iPhone, iPad y Mac, ocupando aproximadamente 85 MB. Se trata de un modelo pequeno de tipo conformador con decodificador CTC y busqueda por haces (beam search) implementada en el propio dispositivo.

La relevancia de esta ficha radica en que permite ejecutar ASR local en el Neural Engine de Apple sin conexion, lo que resulta util para aplicaciones de dictado o transcripcion en dispositivos con recursos limitados. La conversión mantiene los pesos del empaquetado original de 4 bits (expandidos), con el codificador almacenado en 8 bits y el resto de componentes en coma flotante de 32 bits.

El repositorio incluye un clip de verificacion (`check.wav`) de 7,9 segundos para comprobar que el dispositivo calcula correctamente el modelo tras la carga. No se ha entrenado ningun parametro; es una conversion de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformador con decodificador CTC y busqueda por haces (beam search) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de audio de 15 s (procesamiento por ventanas de ~9 s con solapamiento de 2 s en grabaciones largas) |
| Tipos de cuantizacion | Codificador en 8 bits (computo en 16 bits); resto de componentes en coma flotante de 32 bits; pesos originales de 4 bits expandidos |
| Idiomas soportados | Hungaro (medido); el paquete original incluye tambien finlandes y estonio |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`), con `vocab.json` de 3.103 tokens |

## Arquitectura y entrenamiento

El modelo base es `TelegramMessenger/TinyASR` en su empaquetado `hu-fi-et` de 4 bits. La arquitectura es un conformador (encoder) que transforma caracteristicas acusticas en representaciones por trama (una fila cada 40 ms), seguido de modulos de prediccion y conjuncion que generan el siguiente token, su probabilidad y los fotogramas a saltar. La decodificacion es por busca de haces con lectura voraz (greedy), con reglas de avance: un token en blanco avanza al menos un fotograma, y como maximo cinco tokens pueden permanecer en un mismo fotograma.

En cuanto a los datos de entrenamiento, segun indica Telegram, el modelo se entreno principalmente con YODAS v3 (corpus de audio de YouTube bajo licencia Creative Commons de ESPnet). No se han documentado procesos de RLHF o DPO en la informacion disponible. La conversion realizada por DictionLabs expandio los pesos de 4 bits, almaceno el codificador en 8 bits con computo en 16 bits y el resto en 32 bits, y no incluyo la busqueda por haces, deteccion de voz ni finalizacion de texto del runtime de Telegram.

## Capacidades

- Reconocimiento automatico del habla en hungaro sobre audio de 16 kHz mono.
- Procesamiento de ventanas de hasta 15 s, con encadenado de grabaciones largas mediante cortes en zonas silenciosas y solapamiento.
- Deteccion de silencio y ruido: en 92 de 95 clips sin habla no genero texto; en 3 produjo unas pocas palabras.
- Vocabulario de 3.103 tokens, con token en blanco en la posicion 3103.
- Lectura voraz (greedy) implementada en el propio dispositivo con reglas de avance de fotogramas.
- Ejecucion en Neural Engine de Apple (16 bits) y en CPU/GPU para el resto de modulos.
- No incluye tool calling, agentes, capacidades multilingues verificadas ni vision/audio mas alla del reconocimiento.

## Casos de uso

- Dictado off-line en aplicaciones de notas para iOS: el modelo se ejecuta en el Neural Engine de iPhone/iPad con ventanas de 15 s y permite transcribir habla en hungaro sin conexion a red, con un peso de 85 MB.
- Transcripcion de reuniones o grabaciones en Mac: mediante el encadenado de ventanas de ~9 s con solapamiento de 2 s, se pueden procesar grabaciones largas localmente, manteniendo la privacidad de los datos.
- Asistentes de voz locales en húngaro: integracion en apps de reconocimiento de comandos con ventana corta de audio (hasta 15 s) y baja latencia por ejecucion en Neural Engine.
- Subtitulado o transcripcion de podcasts o videos en húngaro con procesamiento por lotes en Mac, aprovechando la lectura voraz y las reglas de union de ventanas.
- Verificacion de integridad en despliegues de modelos: la app puede leer `check.wav` al cargar y comparar la salida esperada para validar que el dispositivo calcula correctamente el modelo.
- Aplicaciones de accesibilidad para personas con dificultades motrices en dispositivos Apple: dictado local en húngaro sin dependencia de servicios en la nube.
- Procesamiento de audio de campo sin conectividad (por ejemplo, en entornos industriales o remotos) con equipos Apple compatibles (iOS 17 / macOS 14 o superior).

## Benchmarks y rendimiento

Medido en el Neural Engine de un Mac, con palabras erroneas en porcentaje y lectura voraz:

| Prueba | Esta version | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 15.6 | 13.5 |
| FLEURS, 10 grabaciones de 90 s o mas, clips unidos | 15.6 | 77.4 |

Nota: el runtime de Telegram leyo cada grabacion en una sola pieza sin deteccion de voz; esta version usa ventanas para grabaciones largas. Ademas, en 92 de 95 clips sin habla no se genero texto; en 3 se produjeron unas pocas palabras. En 75 grabaciones de mas de 11 s, faltaban 11 fragmentos de 8 o mas letras consecutivas, mayoritariamente en las uniones entre ventanas de lectura.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el paquete ocupa aproximadamente 85 MB en disco, con el codificador en 8 bits y el resto en 32 bits, lo que implica un uso de memoria reducido.
- GPU/dispositivos recomendados: Neural Engine de Apple (Mac, iPhone, iPad). La conversion esta orientada a Core ML, por lo que no aplica a GPU NVIDIA.
- Cabe en dispositivos de consumo: si, en cualquier dispositivo Apple compatible con Core ML; no se ha probado en iPhone ni en dictado real, solo en Mac.
- Opciones de despliegue: Core ML (`.mlmodelc`), integrado en aplicaciones iOS/macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de sistema: iOS 17 o macOS 14.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la unica referencia es el runtime de Telegram con el mismo paquete, cuyos resultados aparecen en la seccion de benchmarks. Comparativa con alternativas (por ejemplo, otros ASR en Core ML o Whisper) no disponible.

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha probado en iPhone ni con dictado real.
- Los resultados corresponden a habla leida; la conversacion libre producira mas errores.
- En 75 grabaciones de mas de 11 s se pierden 11 fragmentos de 8 o mas letras consecutivas, sobre todo en las uniones entre ventanas de lectura.
- Requiere iOS 17 o macOS 14.
- La conversion no es oficial de Telegram y no ha sido revisada ni respaldada por Telegram.
- No incluye la busqueda por haces, deteccion de voz ni finalizacion de texto del runtime original.
- Solo se ha medido el hungaro (idioma 0); el paquete incluye finlandes y estonio, pero no se han evaluado en este repositorio.
- Riesgo de alucinacion en audio sin habla: en 3 de 95 clips sin habla se generaron unas pocas palabras.
- Licencia Apache-2.0 para los archivos del modelo; `check.wav` es CC BY 4.0 y los datos de entrenamiento son CC BY 3.0 (YODAS v3), por lo que conviene revisar las atribuciones si se redistribuye.
- No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DictionLabs/tinyasr-hu-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
