# EvolutiveX/parakeet-tdt-0.6b-v3-onnx-int8

## Resumen

EvolutiveX/parakeet-tdt-0.6b-v3-onnx-int8 es una version cuantizada a INT8 y exportada a ONNX del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v3, publicada por el usuario EvolutiveX. El modelo original es un sistema ASR de NVIDIA basado en arquitectura TDT (Token-and-Duration Transducer) con unos 0,6 mil millones de parametros, y esta derivado de la exportacion ONNX de istupakov/parakeet-tdt-0.6b-v3-onnx. Su proposito es ejecutar transcripcion de voz en CPU, en concreto en procesadores x86-64 con AVX2 o AVX-512 pero sin VNNI, donde la exportacion INT8 convencional produce texto sin sentido por desbordamiento de las sumas intermedias.

La aportacion principal de esta variante es doble: por un lado, los pesos INT8 se almacenan como enteros sin signo (UINT8 con punto cero 128), lo que evita los desbordamientos en hardware sin VNNI; por otro, se anade una tercera entrada `language` al codificador para forzar el idioma de transcripcion (0 para espanol, 1 para ingles), mitigando el problema del modelo original de escribir en ingles grabaciones en espanol cuando hay ruido de sala o audios largos. Segun las mediciones del autor, esto reduce la tasa de palabras erroneas en espanol con ruido de sala del 9,87 % al 4,87 %.

Es relevante ahora porque demuestra que se puede desplegar un ASR de 0,6B en CPU sin GPU con una calidad aprovechable para espanol e ingles, algo critico para aplicaciones de voz locales y privadas, como el proyecto EvolutiveX Voice-InterConnector para el que fue creada la variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder de 24 capas con convoluciones puntuales y decodificador recurrente |
| Parametros totales | ~0,6B (modelo base nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 / UINT8 (pesos enteros sin signo, punto cero 128) |
| Idiomas soportados | espanol e ingles (la variante solo admite estos dos; el modelo original reconoce 25) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | ONNX (incluye extractor de caracteristicas `nemo128.onnx`) |

## Arquitectura y entrenamiento

El modelo base NVIDIA Parakeet TDT 0.6B v3 es un sistema de reconocimiento del habla de tipo Token-and-Duration Transducer, con un codificador de 24 capas numeradas de 0 a 23, un decodificador con red recurrente y un mecanismo TDT que predice tanto el token emitido como la duracion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni fases de ajuste (RLHF, DPO u otras). La variante no se ha reentrenado: solo cambia la cuantizacion, el metodo de calculo y la entrada de idioma.

Los cambios tecnicos de esta variante son cinco: (1) los pesos INT8 de las multiplicaciones de matrices y de la red recurrente del decodificador pasan a UINT8 con punto cero 128, representando los mismos valores; (2) las 48 convoluciones puntuales del codificador se calculan como multiplicaciones INT8 por canal en vez de descomprimir sus pesos en cada ejecucion; (3) el extractor de caracteristicas `nemo128.onnx` recorta su salida a la longitud util; (4) el codificador anade una tercera entrada `language` de tipo int64 con forma [1] (0 espanol, 1 ingles); y (5) un mecanismo de control de idioma: una copia de las capas 19 y 20 calcula la direccion de cada tramo sin ayuda, y si la media de 10 s se aleja del idioma indicado se suma a la salida de las capas 18, 19 y 20 un desplazamiento fijo igual a la mitad de la distancia media entre ambos idiomas, con un coste anadido del 6,6 % de tiempo de calculo. El autor indica que el idioma se decide en las capas 20 a 23 y que hasta la capa 19 las representaciones de espanol e ingles son casi iguales. El autor indica ademas que conviene reiniciar el estado del decodificador (estados a cero y token en blanco) tras 2 s sin texto para evitar que omita frases enteras.

## Capacidades

- Reconocimiento automatico del habla (ASR) para espanol e ingles, con transcripcion de audio de duracion variable (el autor informa de tramos de hasta 28 s en sus pruebas).
- Seleccion explicita del idioma de salida mediante la entrada `language`, lo que reduce las mezclas de idioma en grabaciones ruidosas o largas.
- Ejecucion en CPU sin GPU, compatible con procesadores x86-64 con AVX2 o AVX-512 (con o sin VNNI), ARM64 y Apple Silicon.
- El modelo original reconoce 25 idiomas, pero esta variante solo admite espanol e ingles porque la entrada `language` no da soporte a otros.
- No se documentan capacidades de puntuacion por diarizacion, marcas de tiempo a nivel de palabra ni traduccion; no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion local de voz en aplicaciones de escritorio o servicios sin GPU: el modelo esta pensado para ejecutarse en CPU en entornos x86-64 sin VNNI, lo que permite integrarlo en herramientas locales de dictado o asistentes de voz con privacidad de datos.
- Atencion al cliente automatizada por voz: el sistema puede transcribir conversaciones en espanol o ingles fijando el idioma con la entrada `language` para evitar mezclas, con un modelo de 0,6B que cabe en memoria de CPU.
- Subtitulado y transcripcion de reuniones en espanol: sirve para procesar fragmentos de audio de hasta decenas de segundos; el autor recomienda reiniciar el estado del decodificador tras 2 s de silencio para no omitir frases.
- Pipelines de voz de codigo abierto como EvolutiveX Voice-InterConnector, para el que se creo esta variante, donde actua como motor de transcripcion espanol/ingles.
- Transcripcion en entornos con hardware antiguo o servidores sin VNNI: segun las mediciones del autor, reduce la tasa de palabras erroneas del 100,00 % (exportacion de partida con WER catastronica) al 3,16 % en espanol sobre Ryzen 7 5825U con AVX2.
- Procesamiento de audio en dispositivos ARM64 o Apple Silicon: el autor reporta tasas de palabras erroneas del 3,82 % / 5,34 % (es/en) en ARM64 Linux y 3,65 % / 5,15 % en Apple M4 Pro.
- Analisis de grabaciones con hablantes de espanol en ingles (codigo-switching): reporta un 15,05 % de palabras erroneas en el conjunto EdAcc frente al 18,85 % de la exportacion original, lo que lo hace util como linea base para audios bilingues.

## Benchmarks y rendimiento

Palabras erroneas (WER) con ONNX Runtime 1.28.0 en AMD Ryzen 7 5825U (AVX2 sin VNNI). «INT8 de 2025» es la exportacion previa del mismo repositorio (revision 30888a17aa193ffcca9f8c9348bc03cee370bcc5); «Este modelo» son cifras de la revision anterior d9c9243e, sin la entrada de idioma.

| Conjunto | Palabras | INT8 de 2025 | Este modelo |
|---|---:|---:|---:|
| FLEURS es_419, 600 grabaciones de test | 15.501 | 3,70 % | 2,96 % |
| FLEURS en_us, 75 grabaciones de dev | 1.605 | 7,41 % | 5,42 % |
| EdAcc, 120 fragmentos de hablantes de espanol en ingles | 2.053 | 18,85 % | 15,05 % |

Lecturas largas en espanol de Multilingual LibriSpeech (particion test): 40 tramos de 28 s de 20 lectores. «Sin idioma» es la revision anterior d9c9243e. «Este modelo» se midio con el idioma indicado y con el reinicio del decodificador.

| Conjunto | INT8 de 2025 | Sin idioma | Este modelo |
|---|---:|---:|---:|
| Con ruido | 9,87 % | 25,99 % | 4,87 % |
| Con ruido, tramos con texto en ingles | 1 de 40 | 10 de 40 | 0 de 40 |
| Sin ruido | 5,24 % | 4,87 % | 4,11 % |

En grabaciones cortas el autor informa de cambios apreciables nulos respecto a d9c9243e: 0,00 puntos en 600 frases de FLEURS en espanol, -0,10 en 300 fragmentos de lecturas y +0,06 en 235 frases de FLEURS en ingles.

Comparacion entre procesadores con 48 grabaciones de FLEURS (24 por idioma) sobre d9c9243e:

| Procesador | Exportacion de partida, es / en | Este modelo, es / en |
|---|---:|---:|
| AMD Ryzen 7 5825U (AVX2), Windows | 100,00 % / 98,47 % | 3,16 % / 4,96 % |
| Intel Xeon Platinum 8223CL (AVX-512 sin VNNI), Linux | 100,00 % / 98,47 % | 3,16 % / 4,96 % |
| Intel Xeon, familia 6 modelo 85 revision 7, Windows | 3,32 % / 5,53 % | 3,16 % / 4,96 % |
| ARM64, Linux | 3,49 % / 4,58 % | 3,82 % / 5,34 % |
| Apple M4 Pro, macOS | 3,32 % / 4,96 % | 3,65 % / 5,15 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo esta pensado para ejecucion en CPU; el tamano del repo es de 0,7 GB, lo que da una idea del espacio en disco necesario para los pesos ONNX INT8.
- GPU recomendadas: no disponible; la model card no menciona requisitos de GPU y las pruebas se hicieron en CPU.
- Cabe en hardware de consumo: si, el autor lo probo en un AMD Ryzen 7 5825U (portatil), un Apple M4 Pro y un ARM64 Linux, entre otros.
- Procesadores probados: AMD Ryzen 7 5825U (AVX2, sin VNNI), Intel Xeon Platinum 8223CL (AVX-512 sin VNNI), Intel Xeon familia 6 modelo 85 revision 7, ARM64 Linux y Apple M4 Pro.
- Opciones de despliegue: ONNX Runtime (version 1.28.0 en las pruebas del autor); el proyecto EvolutiveX Voice-InterConnector lo integra.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que la entrada de idioma anade un 6,6 % de tiempo de calculo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| EvolutiveX/parakeet-tdt-0.6b-v3-onnx-int8 | ~0,6B | es, en | ONNX UINT8 | CC-BY 4.0 | Esta variante; anade entrada de idioma y peso sin signo para CPU sin VNNI |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6B | 25 (segun modelo original) | ONNX INT8 | CC-BY 4.0 | Exportacion de partida; falla de forma catastronica en CPU sin VNNI (WER 100 % en espanol en las pruebas del autor) |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | 25 | PyTorch | CC-BY 4.0 | Modelo original; sin control de idioma, puede transcribir en ingles audio en espanol con ruido |
| Revision d9c9243e del mismo repositorio | ~0,6B | es, en | ONNX UINT8 | CC-BY 4.0 | Version previa sin entrada de idioma; 25,99 % de palabras erroneas con ruido frente al 4,87 % de esta version |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite espanol e ingles: la entrada `language` no acepta otros idiomas, aunque el modelo original reconoce 25.
- El idioma indicado debe coincidir con el hablado; si no, el texto puede salir mezclado.
- Riesgo de omision de frases si no se reinicia el estado del decodificador tras pausas de 2 s o mas.
- El modelo no se ha reentrenado: hereda los sesgos y limitaciones del modelo base NVIDIA Parakeet TDT 0.6B v3.
- La model card se corta en la seccion de limites («Solo sirve para español e inglés... Donde la exportacion de pa...»), por lo que puede haber advertencias adicionales no visibles.
- En entornos ARM64 el WER empeora ligeramente respecto a la exportacion de partida (3,82 % frente a 3,49 % en espanol), aunque sigue siendo util.
- Licencia CC-BY 4.0: permite uso comercial con atribucion; es obra derivada del modelo de NVIDIA y de la exportacion de istupakov, por lo que hay que mantener atribucion a NVIDIA, a istupakov y a EvolutiveX.
- Rendimiento en espanol con hablantes de espanol en ingles: 15,05 % de palabras erroneas en EdAcc, lo que implica revisar el resultado en audios con codigo-switching.

## Enlaces

- Hugging Face: https://huggingface.co/EvolutiveX/parakeet-tdt-0.6b-v3-onnx-int8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportacion ONNX de partida: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Proyecto EvolutiveX Voice-InterConnector: https://github.com/EvolutiveX/Voice-InterConnector
- Documentacion de cuantizacion de ONNX Runtime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Multilingual LibriSpeech: https://www.openslr.org/94/
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
