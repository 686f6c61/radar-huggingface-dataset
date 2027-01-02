# FermionResearch/Phonon-2.5

## Resumen

Phonon-2.5 es un modelo de reconocimiento automático del habla (ASR) multilingue desarrollado por FermionResearch como una cuantizacion de baja precision del modelo nvidia/parakeet-tdt-0.6b-v3. Se distribuye con un peso de descarga de 156,2 MB (frente a los 2.508 MB del modelo original) y es capaz de transcribir voz en 25 idiomas europeos con un promedio de 11,71 % de tasa de error de palabras (WER) en los conjuntos de prueba FLEURS.

Su relevancia radica en que ejecuta inferencia en Apple Silicon (a traves de MLX) y directamente en CPU de Linux y Windows, sin necesidad de GPU. A pesar de ser una cuantizacion agresiva, su WER medio en FLEURS supera al del modelo completo original (13,26 %) y al de Parakeet Redux (12,18 %), otro modelo de baja precision del mismo tamano, al que supera en 14 de los 25 idiomas.

La arquitectura subyacente es parakeet_tdt_five_value (Transducer TDT), heredada del modelo base de NVIDIA, con tokenizer y convenciones de salida identicas a las del original. El paquete esta disponible en Hugging Face con licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | parakeet_tdt_five_value (Transducer TDT, derivada de nvidia/parakeet-tdt-0.6b-v3) |
| Parametros totales | no disponible (modelo base de 0,6B cuantizado; 156,2 MB en disco) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Baja precision (low-bit); no se especifica el esquema exacto |
| Idiomas soportados | 25: en, es, fr, de, it, pt, nl, pl, ru, uk, ro, cs, sk, bg, hr, sv, da, fi, et, lv, lt, hu, sl, mt, el |
| Licencia | CC-BY-4.0 (codigo del repositorio y CLI: Apache 2.0) |
| Formato de pesos | MLX (libreria mlx); tamano de repo 0,3 GB |

## Arquitectura y entrenamiento

Phonon-2.5 es una cuantizacion de baja precision del modelo nvidia/parakeet-tdt-0.6b-v3, que emplea la arquitectura parakeet_tdt_five_value (Transducer TDT). El modelo no ha sido entrenado desde cero por FermionResearch: deriva del modelo base de NVIDIA y mantiene su tokenizer y sus convenciones de salida (puntuacion, uso de mayusculas, numerales). El archivo NOTICE del repositorio lista los cambios realizados respecto al original.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La innovacion principal es la compresion: 156,2 MB frente a los 2.508 MB del original, lo que reduce el peso en aproximadamente un 94 % y permite la ejecucion en dispositivos sin GPU, manteniendo e incluso mejorando en promedio la tasa de error frente al modelo completo en FLEURS.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 25 idiomas europeos.
- Transcripcion multilingue con puntuacion, mayusculas y numerales heredados del modelo base.
- Salida con marcas temporales a nivel de palabra mediante la opcion `--json` (inicio y fin de cada palabra).
- Ejecucion en Apple Silicon con aceleracion por GPU via MLX.
- Ejecucion en CPU en Linux (x86-64 y Arm), Windows e Intel Macs sin necesidad de GPU.
- Servidor compatible con OpenAI (`/v1/audio/transcriptions`) para integracion en aplicaciones existentes.
- Interfaz de linea de comandos (`fermion transcribe`) para uso directo.
- No soporta generacion de texto, vision, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de transcripcion de audio a texto.

## Casos de uso

- **Transcripcion de reuniones en portatil**: ejecucion local en un MacBook con Apple Silicon, sin GPU dedicada ni conexion a la nube, para transcribir reuniones multilingues con las marcas temporales de `--json`.
- **Subtitulado automatico multilingue**: generacion de subtitulos para contenido en cualquiera de los 25 idiomas soportados, aprovechando las marcas de tiempo por palabra para sincronizacion.
- **Servicio de transcripcion self-hosted**: despliegue con `fermion serve phonon-2.5 --port 8010` para exponer un endpoint compatible con OpenAI que permite sustituir llamadas a APIs externas en una infraestructura propia.
- **Aplicaciones de dictado en escritorio**: integracion del modelo en aplicaciones de escritorio en Linux, Windows y macOS con 156,2 MB de descarga y sin requisitos de GPU.
- **Procesado por lotes en servidores CPU**: transcripcion masiva de archivos de audio en granjas de servidores Linux con CPU, donde la reduccion de peso y la ausencia de GPU reducen el coste operativo.
- **Transcripcion en dispositivos con recursos restringidos**: entornos on-device donde no es viable cargar el modelo original de 2,5 GB, con un WER medio de 11,71 % en FLEURS que supera al del modelo completo en promedio.
- **Cumplimiento de privacidad de datos**: procesamiento local de audio sensible sin salida de datos a servicios externos, en entornos donde se exige residencia de datos.

## Benchmarks y rendimiento

Tasa de error de palabras (WER) en % sobre los conjuntos de prueba FLEURS completos, medidos con el mismo harness y normalizacion de texto. Menor es mejor.

| Idioma | Phonon-2.5 (156,2 MB) | Parakeet Redux (178 MB) | Parakeet TDT 0.6B v3 (2.508 MB) |
|---|--:|--:|--:|
| Ingles | 6,58 | 7,32 | **6,53** |
| Espanol | 4,80 | 4,99 | **4,69** |
| Frances | 8,12 | 9,03 | **6,61** |
| Aleman | 6,67 | 7,57 | **5,96** |
| Italiano | 5,21 | 5,12 | **4,75** |
| Portugues | 6,53 | 6,44 | **6,27** |
| Neerlandes | 9,21 | 9,45 | **7,93** |
| Polaco | 10,20 | 10,19 | **8,55** |
| Ruso | 8,67 | 9,01 | **7,21** |
| Ucraniano | 7,89 | 8,05 | **7,27** |
| Rumano | **11,88** | 11,89 | 13,13 |
| Checo | **10,40** | 11,41 | 11,93 |
| Eslovaco | 8,89 | **8,17** | 9,72 |
| Bulgaro | 13,34 | **13,02** | 13,48 |
| Croata | 12,24 | **11,43** | 13,21 |
| Sueco | **14,53** | 14,70 | 15,44 |
| Danes | 18,20 | **17,91** | 19,05 |
| Finés | 12,02 | **11,84** | 13,08 |
| Estonio | 11,91 | **10,29** | 14,34 |
| Leton | 14,92 | **14,76** | 23,66 |
| Lituano | **17,94** | 18,05 | 21,68 |
| Hungaro | 15,45 | 15,81 | **15,38** |
| Esloveno | **18,53** | 18,88 | 24,70 |
| Maltes | 17,91 | **16,02** | 20,86 |
| Griego | **20,83** | 33,25 | 36,11 |
| **Media de 25** | **11,71** | 12,18 | 13,26 |

En el Open ASR Leaderboard (siete conjuntos en ingles: LibriSpeech clean y other, AMI, Earnings-22, GigaSpeech, SPGISpeech y VoxPopuli, evaluados con el codigo del leaderboard sobre los conjuntos de prueba completos), Phonon-2.5 obtiene una media de 5,06 % de WER: 1,60, 3,41, 9,12, 6,72, 8,04, 3,31 y 3,23 respectivamente. Para comparar, Phonon-2 obtiene 5,21 % en los mismos conjuntos y Phonon-2.5 English obtiene 4,82 %.

## Requisitos de hardware

- **VRAM / memoria**: al tratarse de un modelo de 156,2 MB (repositorio de 0,3 GB), la huella en memoria es reducida; no se publican cifras exactas de memoria pico en la informacion disponible.
- **GPU**: no requiere GPU. En Apple Silicon ejecuta el modelo en la GPU a traves de MLX; en Linux, Windows e Intel Macs usa un motor de CPU basado en PyTorch.
- **CPU**: compatible con x86-64 y Arm en Linux, Windows e Intel Macs.
- **Apple Silicon**: requisito de Python 3.10 o superior (el python3 integrado en macOS es 3.9).
- **Opciones de despliegue**: MLX (extra `fermion-research[mlx]`) para Apple Silicon; PyTorch y transformers en CPU (extra `fermion-research[speech]`) para Linux, Windows e Intel Macs; servidor compatible con OpenAI (`fermion serve phonon-2.5 --port 8010`); CLI (`fermion transcribe`).
- **Latencia y throughput**: no se publican cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tamano de descarga | Parametros | Contexto | WER medio FLEURS (25 idiomas) | Licencia |
|---|---|---|---|---|---|
| Phonon-2.5 | 156,2 MB | modelo base 0,6B cuantizado | no disponible | 11,71 % | CC-BY-4.0 |
| Parakeet Redux | 178 MB | modelo base 0,6B cuantizado | no disponible | 12,18 % | no disponible |
| Parakeet TDT 0.6B v3 | 2.508 MB | 0,6B | no disponible | 13,26 % | CC-BY-4.0 (original) |
| Phonon-2.5 English | 156,2 MB (mismo tamano) | modelo base 0,6B cuantizado | no disponible | 4,82 % en Open ASR Leaderboard (ingles) | no disponible |

Phonon-2.5 ofrece el menor tamano de los tres modelos comparados y el mejor WER medio en FLEURS. Frente a Parakeet TDT 0.6B v3, gana en rumano, checo, sueco, lituano, esloveno y griego, y pierde en el resto de idiomas. Frente a Parakeet Redux, gana en 14 de los 25 idiomas.

## Limitaciones y advertencias

- **Idiomas no latinos o fuera de la lista**: el modelo solo cubre los 25 idiomas listados; no se garantiza el rendimiento en otros idiomas.
- **Mayor WER en idiomas minoritarios**: las tasas de error son notablemente elevadas en maltes (17,91 %), danes (18,20 %), esloveno (18,53 %) y griego (20,83 %), lo que limita su uso en produccion en esos idiomas sin revision humana.
- **Rendimiento inferior al modelo completo en la mayoria de idiomas**: aunque la media mejora, en 20 de los 25 idiomas el modelo completo de 2,5 GB obtiene mejor WER; si el idioma principal de la aplicacion es ingles, frances, aleman, neerlandes, polaco o ruso, la cuantizacion penaliza la precision.
- **Riesgo de alucinacion en ASR**: no se publican datos especificos sobre alucinaciones de transcripcion en la informacion disponible; como en todo modelo ASR cuantizado, se recomienda validar sobre audio de dominio propio.
- **Licencia CC-BY-4.0**: exige atribucion; la redistribucion y el uso comercial estan permitidos con las obligaciones de atribucion pertinentes. El codigo del repositorio y la CLI son Apache 2.0.
- **Requisito de Python 3.10+**: el python3 del sistema en macOS es 3.9 y no es compatible.
- **Motor CPU en Linux**: el extra `[speech]` usa PyTorch y transformers; el indice de wheels CPU de PyTorch omite la compilacion de GPU en Linux.
- **Sin datos de contexto ni latencia**: no se publican la longitud de contexto ni metricas de latencia o throughput, lo que dificulta dimensionar despliegues en produccion.

## Enlaces

- [Hugging Face: FermionResearch/Phonon-2.5](https://huggingface.co/FermionResearch/Phonon-2.5)
- [Hugging Face: FermionResearch/Phonon-2.5-English](https://huggingface.co/FermionResearch/Phonon-2.5-English)
- [Modelo base: nvidia/parakeet-tdt-0.6b-v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- [Documentacion de speech de Fermion Research](https://www.fermionresearch.com/docs/speech/)
- [Paquete fermion-research en PyPI](https://pypi.org/project/fermion-research/)
- [Imagen de la model card](https://huggingface.co/FermionResearch/Phonon-2.5/resolve/main/phonon-2.5-card.jpg)
