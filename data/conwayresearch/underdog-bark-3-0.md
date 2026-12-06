# ConwayResearch/Underdog-Bark-3.0

## Resumen

Underdog Bark 3.0 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por ConwayResearch, afinado a partir de nvidia/parakeet-tdt-0.6b-v3. Su propuesta central es la eficiencia extrema: con 0,6 mil millones de parámetros y un archivo de pesos de 163 MB, alcanza un error de palabra (WER) medio del 4,94 % sobre los siete conjuntos ingleses del Open ASR Leaderboard, situándose en la frontera de precisión para su tamaño.

El modelo se distribuye en un formato propietario compacto (`model.bark`) que se descomprime en memoria y se ejecuta mediante un runtime nativo en Swift sobre MLX en Apple Silicon, sin necesidad de Python en producción. Los pesos descomprimidos son idénticos bit a bit a los que produce el cargador de referencia, lo que permite reproducir exactamente las métricas publicadas.

Su relevancia actual radica en que iguala o supera a modelos mucho mayores —Parakeet TDT 0.6B v3 (2,5 GB), Whisper large-v3 (9,3 GB) o Voxtral Small 24B (97 GB)— con una huella de descarga decenas o cientos de veces menor, lo que lo hace apto para dictado y transcripción en dispositivo. La licencia es no comercial (CC BY-NC 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR con decodificacion TDT (Token-and-Duration Transducer), heredada de nvidia/parakeet-tdt-0.6b-v3 |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada en la informacion) |
| Tipos de cuantizacion | Pesos de baja precision ("low-bit") empaquetados en formato `model.bark`; no se detallan esquemas GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | `model.bark` (contenedor propietario comprimido) y carpeta MLX (`mlx/`) |
| Tamano de pesos | 163 MB |
| Tamano del repo | 0,6 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 (fine-tune) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Parakeet TDT 0.6B v3, un transducer TDT (Token-and-Duration Transducer) que combina un encoder acústico con un decodificador que predice conjuntamente tokens y duraciones, lo que acelera la decodificación frente a CTC o attention encoder-decoder clásicos. Sobre esa base, ConwayResearch aplica un afinado y una compresión de pesos de baja precisión que reduce el artefacto a 163 MB manteniendo una precisión casi idéntica a la del modelo original (4,937 % frente a 4,941 % en la media de tres decimales).

La innovación destacable no está tanto en el entrenamiento como en el empaquetado y el runtime: el archivo `model.bark` se descomprime en memoria en unos 2 segundos en Apple Silicon y los pesos resultantes son bit-idénticos a los del cargador Python de referencia (`bark_loader.py`). El modelo está pensado para ejecutarse sobre MLX con `mlx-audio` en macOS, y también admite ejecución en CPU y CUDA vía el cargador Python. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y transcripción literal (incluye muletillas como "um" y "uh", reinicios y repeticiones).
- Reconocimiento robusto en habla espontánea y conversacional: 7,82 % de WER en AMI (reuniones) y 2,05 % en VoxPopuli (discurso parlamentario).
- Manejo de habla disfluente: 3,15 % de WER en DisfluencySpeech con transcripciones verbatim.
- Ejecución en dispositivo sin que el audio salga del equipo (privacidad por diseño en el runtime Underdog).
- Inferencia en Apple Silicon vía MLX (unos 41x tiempo real en un M2) y en CPU/CUDA mediante el cargador Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene capacidades multimodales más allá del audio de entrada ni modo de razonamiento extendido.
- Sin soporte multilingüe: únicamente inglés.

## Casos de uso

- Dictado en dispositivo en macOS: el runtime nativo en Swift sobre MLX transcribe audio localmente sin enviar datos a la nube, adecuado para aplicaciones de escritura por voz con requisitos de privacidad.
- Transcripción de reuniones: con 7,82 % de WER en AMI y capacidad de mantener las muletillas, sirve para actas literales de sesiones de trabajo donde se necesita fidelidad al original.
- Subtitulado y transcripción de audio largo en local: a 41x tiempo real en un M2, una hora de audio se procesa en torno a 1,5 minutos, viable para pipelines batch en portátiles.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real para personas con movilidad reducida, con la ventaja de que el modelo cabe en 163 MB y no requiere GPU dedicada.
- Análisis de llamadas y atención al cliente: transcripción de grabaciones telefónicas o de soporte para su posterior procesamiento de NLP, con coste de infraestructura mínimo.
- Investigación en ASR eficiente: punto de referencia para estudiar compresión de pesos de baja precisión y despliegue en Apple Silicon, dado que los pesos descomprimidos son reproducibles bit a bit.
- Transcripción de discurso parlamentario y material radiofónico: el 2,05 % de WER en VoxPopuli lo hace apto para archivos de audio institucional con habla formal.

## Benchmarks y rendimiento

WER (%) sobre los siete conjuntos ingleses del Open ASR Leaderboard (menor es mejor). Filas de Bark calculadas con el código de puntuación del leaderboard.

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Bark 3.0 Pro | 1.254 MB | 1,38 | 3,11 | 7,16 | 5,65 | 7,46 | 3,54 | 1,70 | 4,29 |
| Bark 3.0 Plus | 180 MB | 1,71 | 3,82 | 7,76 | 6,70 | 7,77 | 3,64 | 1,92 | 4,76 |
| **Bark 3.0** | **163 MB** | 1,89 | 4,08 | 7,82 | 7,05 | 7,95 | 3,72 | 2,05 | **4,94** |
| Phonon-2 | 164 MB | 1,73 | 3,92 | 9,32 | 6,96 | 8,35 | 3,70 | 2,46 | 5,21 |
| Parakeet TDT 0.6B v3 | 2.508 MB | 1,52 | 3,13 | 9,42 | 5,85 | 7,99 | 3,63 | 3,05 | 4,94 |
| Qwen3-ASR-0.6B | 1.876 MB | 1,70 | 4,01 | 9,33 | 7,83 | 7,62 | 2,74 | 2,90 | 5,16 |
| Whisper large-v3 | 9.261 MB | 1,56 | 3,52 | 13,63 | 7,99 | 8,35 | 2,71 | 4,53 | 6,04 |
| Whisper large-v3-turbo | 1.618 MB | 2,13 | 3,71 | 13,88 | 8,09 | 8,47 | 2,79 | 7,02 | 6,58 |

Habla disfluente (DisfluencySpeech, 250 clips, WER %):

| Modelo | WER (%) |
|---|--:|
| Bark 3.0 Pro | 2,95 |
| Bark 3.0 | 3,15 |
| Bark 3.0 Plus | 3,21 |
| Phonon-2 | 3,39 |

Rendimiento de inferencia: aproximadamente 1,5 segundos por minuto de audio en un Apple M2 (41x tiempo real) con `mlx-audio`.

## Requisitos de hardware

- VRAM estimada: muy baja; el artefacto pesa 163 MB y los pesos descomprimidos caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA para el cargador Python; en Apple Silicon se ejecuta sobre MLX (M1, M2, M3 y posteriores).
- Cabe en GPU de consumo: sí, en cualquier modelo con al menos 1-2 GB de memoria libre; también funciona en CPU.
- Opciones de despliegue: runtime nativo Underdog (Swift + MLX), `bark_mlx.py` con `mlx-audio` en macOS, y `bark_loader.py` con `transformers`, `torch` y `constriction` en CPU/CUDA. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41x tiempo real en Apple M2; descompresión del archivo en unos 2 segundos en Apple Silicon.
- Dependencias fijadas: `transformers==5.19.0`, `torch==2.8.0`, `mlx==0.32.2`, `mlx-audio==0.5.3`, `constriction==0.5.0`, `numpy==2.4.6`, `soundfile==0.14.0`, `soxr==1.1.0`, `librosa==0.11.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Descarga | WER medio | Idiomas | Licencia |
|---|---|--:|--:|---|---|
| Underdog Bark 3.0 | 0,6B | 163 MB | 4,94 % | Ingles | CC BY-NC 4.0 |
| Phonon-2 | no disponible | 164 MB | 5,21 % | no disponible | no disponible |
| Parakeet TDT 0.6B v3 | 0,6B | 2.508 MB | 4,94 % | no disponible | no disponible |
| Qwen3-ASR-0.6B | 0,6B | 1.876 MB | 5,16 % | no disponible | no disponible |
| Whisper large-v3 | 1,55B | 9.261 MB | 6,04 % | Multilingue | MIT (modelo original) |

Frente a Phonon-2, Bark 3.0 ofrece prácticamente el mismo tamaño con 0,27 puntos menos de WER. Frente a su modelo base Parakeet TDT 0.6B v3, iguala la precisión con una decimoquinta parte de la descarga. Frente a Whisper large-v3, mejora 1,1 puntos de WER con un archivo 57 veces menor, aunque pierde el soporte multilingüe.

## Limitaciones y advertencias

- Solo inglés: no admite otros idiomas, lo que descarta su uso en productos multilingües sin un modelo adicional.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin acuerdo con el autor.
- Formato propietario `model.bark`: requiere el cargador o runtime de ConwayResearch; no hay pesos en safetensors ni GGUF estándar, lo que limita la portabilidad a ecosistemas como llama.cpp u Ollama.
- Transcripción literal: incluye muletillas y reinicios; para dictado limpio hay que usar la variante Underdog Bark 3.0 Clean.
- Riesgo de alucinación en audio ruidoso o con acentos no representados en el entrenamiento; no se documentan sesgos específicos en la información disponible.
- No se especifican la ventana máxima de audio ni el comportamiento con entradas muy largas.
- Dependencias de versión fijadas (transformers 5.19.0, torch 2.8.0) que pueden entrar en conflicto con entornos existentes.
- El runtime nativo de producción es específico de Apple Silicon; en otras plataformas hay que usar el cargador Python.
- Los resultados de Bark no están aún publicados en el Open ASR Leaderboard, aunque se calculan con su código de puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0
- Variante limpia: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Clean
- Runtime Underdog: https://underdog.ai
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
