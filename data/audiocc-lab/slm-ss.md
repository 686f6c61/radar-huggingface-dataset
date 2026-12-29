# AudioCC-Lab/SLM-SS

## Resumen

SLM-SS es un modelo de separacion de habla (speech separation) generativo desarrollado por AudioCC-Lab, que emplea un modelo de lenguaje de audio (Speech Language Model) para separar voces en mezclas de audio. A diferencia de los enfoques discriminativos clasicos, SLM-SS combina un codificador WavLM Large con un decodificador autorregresivo de tokens de audio y el codec de un solo codebook WavTokenizer, y se publica en dos variantes (`l_s` y `l_l`).

El modelo se enmarca en dos publicaciones: T-ASLP 2027 ("Token-Based Speech Separation With Speech Language Models") e ICASSP 2026 ("Speech Language Model for Generative Speech Separation"). El repositorio incluye checkpoints en PyTorch, configuraciones YAML, pesos convertidos para WebGPU (aproximadamente 862 MB en FP16) y un conjunto de scripts de inferencia y evaluacion que calculan siete metricas (WER, UTMOS, DNSMOS, PESQ, LPS, SBS y SpkSim).

Su relevancia radica en que aplica la formulacion generativa basada en tokens discretos al problema de la separacion de fuentes de voz, una tarea tradicionalmente abordada con redes separativas. El modelo esta orientado a audio en ingles y no dispone de datos publicados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador WavLM Large + decodificador autorregresivo de tokens de audio; codec WavTokenizer de un solo codebook |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en FP32; version WebGPU en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`) con configuraciones `.yaml`; pesos WebGPU convertidos |

Detalle de variantes:

| Variante | Codificador | Capas AR | Tamano oculto AR | Checkpoint |
|---|---|---:|---:|---|
| `l_s` | WavLM Large | 10 | 512 | `SLM-SS/checkpoints/l_s.ckpt` |
| `l_l` | WavLM Large | 12 | 1024 | `SLM-SS/checkpoints/l_l.ckpt` |

## Arquitectura y entrenamiento

SLM-SS es un separador de habla autorregresivo que procesa la mezcla de audio mediante un codificador WavLM Large (con parametros afinados que se incluyen en los checkpoints) y genera la salida como una secuencia de tokens de audio discretos. La decodificacion autorregresiva se realiza con 10 capas y tamano oculto 512 en la variante `l_s`, y con 12 capas y tamano oculto 1024 en la variante `l_l`. Los tokens se convierten de vuelta a forma de onda mediante el codec WavTokenizer (de un solo codebook), concretamente los pesos `novateur/WavTokenizer-large-speech-75token`.

Los checkpoints publicados contienen tensores de modelo y configuracion, incluidos los parametros de WavLM afinados, pero no incluyen estado de optimizador ni del planificador de tasa de aprendizaje. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La inferencia usa busqueda por haz (beam size 10 en la demo con `l_s`).

## Capacidades

- Separacion de habla generativa: dado un audio mezcla, genera las senales separadas de los hablantes mediante decodificacion autorregresiva de tokens de audio.
- Codificacion y decodificacion de audio a traves del codec WavTokenizer de un solo codebook.
- Inferencia en entorno Python con PyTorch sobre CUDA (NVIDIA) y MPS (Apple).
- Inferencia en navegador mediante WebGPU, con pesos en FP16 y ejecucion local (el audio no sale del dispositivo).
- Evaluacion integrada con siete metricas: WER (Whisper), UTMOS, DNSMOS, PESQ, LPS, SBS y SpkSim.
- Soporte de procesamiento por lotes mediante manifiestos JSONL.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; no es un modelo de lenguaje textual.

## Casos de uso

- Limpieza de grabaciones de reuniones: el modelo separa las voces de una mezcla de dos hablantes para facilitar la transcripcion posterior con Whisper u otro ASR, reduciendo el WER de la transcripcion conjunta.
- Preprocesado para sistemas de reconocimiento de hablante: al separar las fuentes, se mejora la similitud de hablante (medida con SpkSim) en pipelines de diarizacion y verificacion.
- Produccion de podcasts y contenido audiovisual: separacion de voces superpuestas en entrevistas para editar pistas individuales y aplicar procesado de audio por hablante.
- Investigacion en habla: banco de pruebas reproducible para comparar enfoques generativos frente a separativos usando las siete metricas incluidas en el evaluador.
- Demos interactivas en navegador: la version WebGPU permite probar la separacion sin subir audio a la nube, adecuada para casos con requisitos de privacidad.
- Generacion de datos de entrenamiento: a partir de mezclas sinteticas (como la incluida en `examples/2mix`) se pueden producir pares separados para entrenar otros modelos de ASR o de habla.
- Evaluacion de calidad de audio: el pipeline de evaluacion deja servir para medir UTMOS, DNSMOS y PESQ de sistemas de separacion en general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 4.4 GB en Hugging Face, lo que condiciona el espacio en disco necesario.
- Inferencia Python: pesos originales en FP32; ejecutable en NVIDIA CUDA y Apple MPS. La VRAM estimada no esta publicada, pero por el tamano del repo sera del orden de varios GB.
- Version WebGPU: aproximadamente 862 MB de pesos en FP16, pensada para navegadores de escritorio compatibles con WebGPU.
- GPU recomendadas: no disponible de forma explicita; se mencionan CUDA (NVIDIA) y MPS (Apple) como plataformas soportadas.
- Opciones de despliegue: script `SLM-SS/inference.py` del repositorio GitHub, entorno Conda `slmss`, y demo en navegador con WebGPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Los modelos de terceros citados (WavTokenizer, UTMOS22, DNSMOS, Whisper, mHuBERT-147, wavlm-base-plus-sv) son dependencias o evaluadores, no alternativas directas de separacion generativa con las que comparar.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar si se permite uso comercial.
- El modelo esta orientado a ingles; no se documenta soporte multilingue.
- La informacion disponible no indica sesgos conocidos, pero al depender de WavLM y de un ASR ingles (Whisper base) para la evaluacion, los resultados pueden estar condicionados a dominios anglosajones.
- Riesgo de alucinacion en la generacion autorregresiva de tokens de audio: la decodificacion por haz podria producir artefactos o contenido no presente en la mezcla original.
- Los checkpoints no incluyen optimizador ni scheduler, lo que impide reanudar entrenamiento directamente desde ellos.
- La evaluacion requiere descargar y preparar modelos de terceros (WavTokenizer, UTMOS, DNSMOS, Whisper, wav2vec2, mHuBERT, wavlm-base-plus-sv) sujetos a sus propias licencias.
- La version WebGPU esta en FP16 y puede diferir numericamente de la version FP32 en Python.
- No hay datos publicados de benchmarks que permitan validar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AudioCC-Lab/SLM-SS
- arXiv: https://arxiv.org/abs/2610.27785
- GitHub: https://github.com/AudioCC-Lab/SLM-SS
- Demo en navegador: https://audiocc-lab.github.io/SLM-SS/
- Demo Python local: https://github.com/AudioCC-Lab/SLM-SS/tree/main/demo
- T-ASLP 2027 (DOI): https://doi.org/10.1109/TASLPRO.2026.3751943
- ICASSP 2026 (DOI): https://doi.org/10.1109/ICASSP55912.2026.11463173
- BibTeX: https://audiocc-lab.github.io/SLM-SS/slm-ss.bib
- Pesos WebGPU: https://huggingface.co/AudioCC-Lab/SLM-SS/tree/main/webgpu
- Aviso de licencia WavTokenizer: https://huggingface.co/AudioCC-Lab/SLM-SS/blob/main/webgpu/WavTokenizer-LICENSE.txt
- WavTokenizer: https://github.com/jishengpeng/WavTokenizer
- WavTokenizer (modelo): https://huggingface.co/novateur/WavTokenizer-large-speech-75token
- UTMOS22: https://github.com/sarulab-speech/UTMOS22
- DNSMOS: https://github.com/microsoft/DNS-Challenge/tree/master/DNSMOS
- Whisper: https://github.com/openai/whisper
- ESPnet / OWSM: https://github.com/espnet/espnet
- wav2vec2-lv-60-espeak-cv-ft: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- mHuBERT-147: https://huggingface.co/utter-project/mHuBERT-147
- DiscreteSpeechMetrics: https://github.com/Takaaki-Saeki/DiscreteSpeechMetrics
- wavlm-base-plus-sv: https://huggingface.co/microsoft/wavlm-base-plus-sv
- Microsoft WavLM: https://github.com/microsoft/unilm/tree/master/wavlm
- Fairseq wav2vec 2.0: https://github.com/facebookresearch/fairseq/tree/main/examples/wav2vec
