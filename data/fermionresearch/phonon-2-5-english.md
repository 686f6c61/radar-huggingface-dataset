# FermionResearch/Phonon-2.5-English

## Resumen

Phonon-2.5-English es un modelo de reconocimiento automatico del habla (ASR) en ingles, desarrollado por FermionResearch, que cuantiza el modelo nvidia/parakeet-tdt-0.6b-v3 de NVIDIA para ejecutarse en dispositivos con recursos limitados. Su principal valor es el tamano: un unico archivo de 157,6 MB que corre tanto en Apple silicon (via MLX) como en CPU de Linux, Windows e Intel Mac, sin necesidad de GPU.

El modelo esta disenado para cargas de trabajo que solo requieren texto en ingles, como dictado, subtitulado, cumplimiento normativo y pipelines de busqueda. Segun los datos del autor, promedia un 4,82 % de tasa de errores de palabra (WER) en los siete conjuntos de ingles del Open ASR Leaderboard, frente al 5,21 % de Phonon-2 y el 4,94 % de Underdog Bark 3.0, y queda cerca del Parakeet TDT 0.6B v3 original (4,96 %), que ocupa 2.508 MB.

Se apoya en la arquitectura TDT de Parakeet (transducer con decodificacion de cinco valores) heredada del modelo base, con el tokenizador y las convenciones de salida originales (puntuacion, mayusculas, numerales). La cuantizacion de bajo bit ("low-bit") es la innovacion central: reduce el tamano del modelo mas de 15 veces respecto al base manteniendo un WER competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer con decodificacion de cinco valores, heredada del modelo base) |
| Parametros totales | 0,6B (modelo base; el conteo exacto tras cuantizacion no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Bajo bit ("low-bit"); esquema exacto no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | MLX (biblioteca `mlx`); archivo unico de 157,6 MB |

## Arquitectura y entrenamiento

Phonon-2.5-English es una cuantizacion de bajo bit de nvidia/parakeet-tdt-0.6b-v3, un modelo ASR de la familia Parakeet de NVIDIA que usa una arquitectura TDT (transducer) con decodificacion de cinco valores. El modelo base tiene 0,6B parametros y se distribuye originalmente en ~2.508 MB; Phonon-2.5-English lo reduce a 157,6 MB manteniendo el tokenizador y las convenciones de salida del original (puntuacion, mayusculas, numerales).

No se ha publicado informacion sobre el proceso de cuantizacion en detalle (datos de calibracion, algoritmo, numero de bits), ni sobre datos de entrenamiento adicional, RLHF o ajuste fino. El autor indica que el modelo se evaluo con el codigo del Open ASR Leaderboard sobre los conjuntos de test completos, con Earnings-22 en su version chunked, y que el archivo `NOTICE` del repositorio lista los cambios respecto al original.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- Generacion de transcripciones con puntuacion, mayusculas y numerales segun las convenciones del modelo base.
- Salida JSON con marcas de tiempo de inicio y fin por palabra (`--json`).
- Servidor compatible con la API de OpenAI (`/v1/audio/transcriptions`) mediante `fermion serve`.
- Ejecucion en Apple silicon via MLX (GPU) y en CPU de Linux, Windows e Intel Mac via PyTorch/transformers.
- No se indican capacidades de vision, audio u otras modalidades; es exclusivamente ASR.

## Casos de uso

- Dictado en ingles en dispositivos Apple silicon: el modelo corre en GPU via MLX con 157,6 MB de descarga, lo que permite transcripcion local de reuniones o notas de voz sin conexion a la nube.
- Subtitulado y generacion de captions: la salida JSON con marcas de tiempo por palabra (`--json`) facilita la creacion de subtitulos sincronizados para videos o retransmisiones en ingles.
- Pipelines de cumplimiento normativo: para workloads que exigen transcripcion exclusivamente en ingles (grabaciones de atencion al cliente, llamadas reguladas), un modelo solo-ingles reduce el riesgo de mezcla de idiomas y facilita la auditoria.
- Busqueda sobre audio: transcripcion previa de archivos de audio en ingles para indexar y buscar por texto en repositorios de llamadas, podcasts o reuniones.
- Despliegue en CPU sin GPU: el modelo funciona en Linux, Windows e Intel Mac con el extra `[speech]` de PyTorch, adecuado para servidores sin acelerador o entornos de escritorio.
- Servicio de transcripcion compatible con OpenAI: `fermion serve phonon-2.5-en --port 8010` expone un endpoint `/v1/audio/transcriptions`, lo que permite sustituir llamadas a la API de OpenAI en aplicaciones existentes.
- Transcripcion en el borde (on-device): con 157,6 MB cabe en dispositivos de almacenamiento y memoria reducidos, util para aplicaciones moviles o embebidas que procesan audio localmente.

## Benchmarks y rendimiento

Word error rate (%), menor es mejor; los datos provienen de la model card del autor.

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **Phonon-2.5 English** | **157,6 MB** | 1,64 | 3,56 | 8,76 | 6,22 | 7,99 | **3,31** | 2,28 | **4,82** |
| Phonon-2.5 (25 idiomas) | 156,2 MB | 1,60 | 3,41 | 9,12 | 6,72 | 8,04 | **3,31** | 3,23 | 5,06 |
| Phonon-2 | 158 MB | 1,72 | 3,92 | 9,37 | 6,96 | 8,35 | 3,70 | 2,46 | 5,21 |
| Underdog Bark 3.0 | 163 MB | 1,89 | 4,08 | **7,82** | 7,05 | **7,95** | 3,72 | **2,05** | 4,94 |
| Parakeet TDT 0.6B v3 | 2.508 MB | **1,52** | **3,13** | 9,42 | **5,85** | 7,99 | 3,63 | 3,19 | 4,96 |
| Parakeet Redux | 178 MB | 1,94 | 4,35 | 9,16 | 7,90 | 8,62 | 4,01 | 3,87 | 5,69 |

Nota del autor: la fila de Parakeet TDT 0.6B v3 es la publicada en el Open ASR Leaderboard; el resto se puntuo con el codigo de dicho leaderboard sobre los conjuntos de test completos, con Earnings-22 en su version chunked. La fila de Phonon-2 es la publicada en su lanzamiento.

## Requisitos de hardware

- Inferencia en Apple silicon: ejecucion en GPU via MLX con el extra `[mlx]`; el archivo pesa 157,6 MB, por lo que cabe en cualquier Mac con chip de la serie M.
- Inferencia en CPU: soporte en Linux (x86-64 y Arm), Windows e Intel Mac con el extra `[speech]` (PyTorch y transformers); no requiere GPU.
- VRAM estimada: no disponible de forma explicita; por el tamano del archivo (157,6 MB) el consumo de memoria debe ser del orden de cientos de MB, pero el autor no publica cifras.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion on-device sin GPU, y en Apple silicon usa la GPU integrada via MLX.
- Opciones de despliegue: paquete `fermion-research` con CLI (`fermion transcribe`) y servidor compatible con OpenAI (`fermion serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | WER medio (7 sets EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phonon-2.5 English | 157,6 MB | Ingles | 4,82 % | CC-BY-4.0 | HF (mlx) |
| Phonon-2.5 | 156,2 MB | 25 idiomas | 5,06 % | No disponible en la informacion | HF |
| Phonon-2 | 158 MB | Ingles (segun la comparativa) | 5,21 % | No disponible en la informacion | HF |
| Underdog Bark 3.0 | 163 MB | No disponible | 4,94 % | No disponible en la informacion | No disponible |
| Parakeet TDT 0.6B v3 | 0,6B / 2.508 MB | Multilingue (segun el base) | 4,96 % | CC-BY-4.0 (heredada) | HF (NVIDIA) |

Phonon-2.5 English mejora a Phonon-2 en los siete conjuntos y supera a Underdog Bark 3.0 en media (4,82 % frente a 4,94 %), aunque Underdog Bark 3.0 es mejor en AMI y VoxPopuli y Phonon-2.5 English es mejor en SPGISpeech, LS clean y LS other. Frente al Parakeet TDT 0.6B v3 original, el WER medio es ligeramente mejor (4,82 % frente a 4,96 %), con un tamano 15,9 veces menor (157,6 MB frente a 2.508 MB).

## Limitaciones y advertencias

- Solo ingles: no transcribe otros idiomas; para 25 idiomas el autor remite a Phonon-2.5.
- Alucinacion y errores: como todo modelo ASR, puede producir transcripciones incorrectas, especialmente en audio ruidoso o con acentos; el WER en AMI (8,76 %) y GigaSpeech (7,99 %) es notablemente peor que en LS clean (1,64 %).
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Longitud de contexto y limites de audio: no disponibles; se desconoce la duracion maxima de audio por inferencia.
- Licencia: CC-BY-4.0 (igual que el modelo base), que exige atribucion; el codigo del repositorio y la CLI son Apache 2.0. El archivo `NOTICE` lista los cambios respecto al original.
- Ausencia de datos de cuantizacion: no se detalla el esquema de bajo bit ni el impacto de la cuantizacion por conjunto de datos.
- Dependencia del modelo base: el tokenizador y las convenciones de salida son las de nvidia/parakeet-tdt-0.6b-v3, por lo que cualquier limitacion del base en esos aspectos se hereda.

## Enlaces

- Hugging Face: https://huggingface.co/FermionResearch/Phonon-2.5-English
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Version multilingue Phonon-2.5: https://huggingface.co/FermionResearch/Phonon-2.5
- Documentacion de la CLI y servidor: https://www.fermionresearch.com/docs/speech/
- Paquete PyPI: https://pypi.org/project/fermion-research/
- Imagen de la model card: https://huggingface.co/FermionResearch/Phonon-2.5-English/resolve/main/phonon-2.5-english-card.jpg
