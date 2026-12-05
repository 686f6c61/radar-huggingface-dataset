# FermionResearch/Phonon-2-CoreML

## Resumen

Phonon-2 CoreML es la conversión al formato Core ML del modelo de reconocimiento automático del habla Phonon-2, desarrollado por FermionResearch. Está empaquetado específicamente para ejecutarse en el Apple Neural Engine de los chips de la serie M de Apple, lo que permite transcripción de voz completamente en el dispositivo, sin conexión a la nube y liberando la GPU para otras tareas. El modelo deriva de parakeet-tdt-0.6b-v3 de NVIDIA, del que conserva el tokenizador y las convenciones de salida (puntuación, mayúsculas, numerales).

El paquete incluye un codificador de 332 MB en formato `.mlpackage` y un decodificador de 13 MB, con un tamaño total de repositorio de 1,0 GB. Según la model card, alcanza un 5,21 % de tasa de error de palabra (WER) de media en los siete conjuntos de prueba en inglés del Open ASR Leaderboard, con 1,73 % en LibriSpeech test-clean y 3,91 % en test-other. En un MacBook Air con M5 procesa una hora de audio en 6 segundos (606 veces tiempo real) y devuelve el texto de grabaciones cortas en unos 11 ms una vez cargado el modelo.

La relevancia actual reside en que ofrece una alternativa de ASR de alta precisión y baja latencia que se ejecuta íntegramente en hardware de consumo Apple, con marcas de tiempo por palabra y sin coste de inferencia en servidor. Está pensado para aplicaciones de dictado y transcripción en macOS e iOS, y es el motor que impulsa la aplicación Detta de FermionResearch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: parakeet-tdt-0.6b-v3 de NVIDIA; codificador + decodificador TDT) |
| Parámetros totales | no disponible (modelo base de 0,6 mil millones según el nombre del modelo origen) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (acepta audio de cualquier duración; segmentación automática en pausas) |
| Tipos de cuantización | no disponible (pesos convertidos a Core ML; el codificador se ejecuta en Neural Engine) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 (pesos); Apache 2.0 (código Swift y Python) |
| Formato de pesos | Core ML (`.mlpackage`) + `decoder.bin` |

## Arquitectura y entrenamiento

El paquete es una conversión a Core ML del modelo Phonon-2, que a su vez deriva de parakeet-tdt-0.6b-v3 de NVIDIA. La arquitectura concreta no se detalla en la información disponible, aunque la referencia al decodificador TDT (Token-and-Duration Transducer) en el nombre del modelo base y en la librería `libphonon_tdt.dylib` sugiere un esquema transducer con predicción conjunta de tokens y duraciones. El paquete separa el codificador (332 MB, ejecutado en el Neural Engine) del decodificador y vocabulario (13 MB, ejecutado en la CPU).

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino. La model card indica que los pesos conservan el tokenizador y las convenciones de salida de parakeet-tdt-0.6b-v3 (puntuación, mayúsculas y numerales), y que el archivo `NOTICE` documenta los cambios realizados respecto al modelo original. La conversión incluye un frontend de audio, un segmentador (`segmenter_np.py`) que divide audio largo en pausas y un decodificador nativo.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación, mayúsculas y numerales.
- Marcas de tiempo de inicio y fin para cada palabra, exportables en texto plano o JSON.
- Procesamiento de audio de cualquier duración: los runners dividen grabaciones largas en pausas y unen las palabras sin cortes en los límites.
- Ejecución completamente en el dispositivo (on-device) en el Neural Engine, sin conexión a red y sin enviar audio a servidores externos.
- Soporte de múltiples formatos de audio: wav, m4a, mp3, aiff, caf y flac en el runner Swift; wav y flac en el runner Python, a cualquier frecuencia de muestreo.
- API programática en Swift (`PhononCoreML`) y Python (`coremltools`), además de una herramienta de línea de comandos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio multilingüe.

## Casos de uso

- Dictado en aplicaciones de macOS e iOS: integración del paquete Core ML en un editor de texto para convertir voz en texto con latencia de milisegundos y marcas de tiempo por palabra, sin depender de servicios en la nube.
- Transcripción de reuniones y entrevistas: el segmentador divide audio largo en pausas y el modelo procesa horas de grabación a cientos de veces tiempo real, adecuado para generar actas o subtítulos posteriormente.
- Subtitulado y alineación temporal: las marcas de inicio y fin por palabra permiten generar subtítulos sincronizados sin un paso adicional de alineación forzada.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real en el dispositivo para usuarios con dificultades de escritura, manteniendo la privacidad del audio.
- Procesamiento por lotes de archivos de audio: el runner Python permite transcribir carpetas completas de grabaciones (wav, flac) en un Mac sin GPU dedicada, liberando la GPU para otras tareas.
- Investigación en ASR: evaluación reproducible sobre los conjuntos del Open ASR Leaderboard con el código del propio leaderboard, útil para comparar conversiones Core ML frente al motor MLX de referencia.
- Herramientas de desarrollo y CI: los clips de LibriSpeech incluidos en `ci/` permiten verificar la instalación y la integridad del paquete en pipelines de integración continua.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %, menor es mejor) sobre los siete conjuntos de prueba en inglés del Open ASR Leaderboard, evaluados con el código del leaderboard:

| Conjunto | Core ML, Neural Engine | Motor MLX de Phonon-2 |
|---|---:|---:|
| LibriSpeech clean | 1,73 | 1,72 |
| LibriSpeech other | 3,91 | 3,92 |
| AMI | 9,33 | 9,37 |
| Earnings-22 | 6,99 | 6,96 |
| GigaSpeech | 8,33 | 8,35 |
| SPGISpeech | 3,70 | 3,70 |
| VoxPopuli | 2,46 | 2,46 |
| **Media de los siete** | **5,21** | **5,21** |

Rendimiento en un MacBook Air con M5 (codificador en Neural Engine, decodificador en CPU, modelo cargado):

| Audio | Tiempo | Veces tiempo real |
|---|---:|---:|
| Una hora de LibriSpeech como archivo único | 6,0 s | 606× |
| 158 horas de audio de test, utterance por utterance | 31 min | 305× |
| 20 grabaciones de 2 s a 2 min (797 s) | 2,0 s | 400× |
| Grabación de 3 a 5 s, modelo cargado (mediana de 20) | 11 ms | — |

## Requisitos de hardware

- Ejecución en Apple Neural Engine: requiere chips de la serie M de Apple; la model card cita un MacBook Air con M5 como referencia de rendimiento.
- Sistemas operativos: macOS 15 o iOS 18 y posteriores para el paquete Swift; el runner Python requiere Python 3.10 a 3.13 (coremltools no tiene wheels para 3.14 y el python3 del sistema en macOS es 3.9).
- Espacio en disco: repositorio de 1,0 GB; codificador de 332 MB y decodificador de 13 MB.
- Primera carga: la preparación del paquete para el Neural Engine puede tardar uno o dos minutos; la copia compilada se conserva y las cargas posteriores tardan menos de un segundo.
- Despliegue: paquete Core ML con API Swift (`PhononCoreML`), runner Python con `coremltools`, `numpy`, `soundfile` y `scipy`, y herramienta de línea de comandos `phonon-coreml-cli`.
- Alternativa fuera de Apple Silicon: el modelo Phonon-2 original se ejecuta mediante la herramienta `fermion` en Apple silicon, Linux, Windows y GPUs NVIDIA.
- VRAM: no aplica en el Neural Engine; no se dispone de estimaciones de memoria unificada consumida en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER medio (7 sets EN) | Licencia | Ejecución |
|---|---|---|---|---|---|
| Phonon-2 CoreML | no disponible (base 0,6 B) | en | 5,21 | CC-BY-4.0 | Neural Engine (Apple) |
| Phonon-2 (MLX) | no disponible (base 0,6 B) | en (y otros según su card) | 5,21 | CC-BY-4.0 | Apple silicon (MLX) |
| parakeet-tdt-0.6b-v3 (NVIDIA) | 0,6 B | no disponible | no disponible | no disponible | GPU NVIDIA / CPU |
| Whisper large-v3 (OpenAI) | 1,55 B | multilingüe | no disponible en esta información | MIT | GPU / CPU |

Los datos de WER de Whisper y parakeet-tdt-0.6b-v3 no se han incluido porque no aparecen en la información proporcionada; consúltese el Open ASR Leaderboard para una comparación homogénea.

## Limitaciones y advertencias

- Solo transcribe inglés; la model card remite a la card de Phonon-2 para precisión en otros idiomas.
- Requiere hardware Apple con Neural Engine y versiones recientes de macOS o iOS; no es desplegable en Linux, Windows ni GPUs NVIDIA en este formato (para ello existe el modelo Phonon-2 original con la herramienta `fermion`).
- El WER es notablemente superior en audio conversacional y con ruido (AMI 9,33 %, GigaSpeech 8,33 %) que en lectura limpia (LibriSpeech clean 1,73 %); conviene validar en el dominio objetivo antes de producción.
- Riesgo de errores en nombres propios, jerga, acentos no estándar y audio con ruido de fondo; no se documentan evaluaciones específicas de sesgo en la información disponible.
- La licencia CC-BY-4.0 exige atribución; el código Swift y Python se distribuye bajo Apache 2.0. Verificar el archivo `NOTICE` para las condiciones derivadas de parakeet-tdt-0.6b-v3.
- La primera ejecución requiere preparar el paquete para el Neural Engine (uno o dos minutos), lo que afecta al arranque en frío en aplicaciones interactivas.
- El runner Python solo lee wav y flac; para otros formatos hay que usar el runner Swift o convertir previamente.
- No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni evaluaciones de robustez ante audio adversario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Phonon-2-CoreML
- Modelo base Phonon-2: https://huggingface.co/FermionResearch/Phonon-2
- Aplicación Detta: https://www.fermionresearch.com/products/detta
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
