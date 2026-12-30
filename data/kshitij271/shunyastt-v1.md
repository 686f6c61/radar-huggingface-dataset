# Kshitij271/ShunyaSTT-v1

## Resumen
ShunyaSTT-v1 es un sistema de reconocimiento automático del habla (ASR) desarrollado por Kshitij271 (Shunya Studio) para inglés, hindi y marathi. Está diseñado para ejecutarse completamente en CPU, sin GPU y de forma offline, con un peso total de 24,1 MB repartido en varios modelos ONNX: el reconocedor principal, un detector de idioma, un modelo de puntuación y un bigram LM para búsqueda por haz.

El modelo principal es un U-Net Conformer de 14,1 millones de parámetros con CTC auto-condicionado y pesos atados. Se ha entrenado desde cero, sin pesos preentrenados ni modelos profesor, usando únicamente GPUs gratuitas de Kaggle y aproximadamente 250 horas de audio abierto (LibriSpeech, IndicVoices, Rasa y Kathbath).

Su relevancia actual reside en que ofrece una alternativa ligera y totalmente abierta (licencia Apache 2.0) para transcripción multilingüe en entornos sin GPU, alcanzando entre 67,6 y 167 veces el tiempo real en un MacBook Air. No pretende competir con Whisper-large, sino cubrir el nicho de despliegue en CPU con un consumo de memoria mínimo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net Conformer con CTC auto-condicionado (pesos atados); pipeline adicional con Conv1d para LID y Transformer de 4 capas para puntuación |
| Parametros totales | 14,1 M (ASR) + 2,7 M (puntuación) + 567 K (LID) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, ventana dependiente del chunking interno) |
| Tipos de cuantizacion | INT8 (ONNX), y los pesos disponibles están en int8 |
| Idiomas soportados | Inglés (en), hindi (hi), marathi (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8), más tokenizer SentencePiece (BPE) y bigram LM en JSON gzipped |

## Arquitectura y entrenamiento
El componente principal ShunyaSTT v1 es un Conformer con estructura U-Net (factor de escalado 4× → 8× → 4×) de 14,1 millones de parámetros. Utiliza CTC auto-condicionado con pesos atados, lo que reduce el número de parámetros respecto a una implementación estándar. El sistema incluye además un detector de idioma ShunyaLID (Conv1d + attentive pooling, 567 K parámetros), un modelo de puntuación ShunyaPunct (Transformer de 4 capas, 2,7 M parámetros) que restaura `. , ? ! ।` y mayúsculas, y un bigram LM compacto (2,0 MB) para búsqueda por haz.

El entrenamiento se realizó completamente desde cero sin pesos preentrenados ni modelos profesor, sobre aproximadamente 250 horas de audio (alrededor de 120 h de inglés de LibriSpeech train-clean-100 + train-clean-360, más hindi y marathi de IndicVoices, Rasa y Kathbath). La puntuación se entrenó con textos de Wikipedia (en, hi, mr). El tokenizer es un SentencePiece BPE de 2.048 tokens compartido entre alfabeto latino y devanagari. No se menciona el uso de RLHF ni DPO.

## Capacidades
- Reconocimiento de voz en inglés, hindi y marathi con detección automática de idioma o selección forzada.
- Pipeline integrado en un único comando que incluye ASR, detección de idioma, bigram LM y puntuación/mayúsculas.
- Modos de decodificación: greedy (`--fast`, ~150× tiempo real) y búsqueda por haz con bigram LM.
- Opción `--no-punct` para salida en minúsculas sin puntuación.
- Detección de idioma con 97,97 % de precisión en validación sobre EN/HI/MR.
- Puntuación y capitalización con 97,97 % de precisión por token.
- Ejecución offline en CPU sin GPU, con modelos ONNX INT8.
- API Python (`ShunyaSTT.transcribe_file`) y CLI (`shunya_stt.py`).
- No dispone de visión, tool calling ni capacidades de agentes.

## Casos de uso
- Transcripción offline en portátiles de gama baja: el pipeline de 24 MB corre a 67-167× tiempo real en CPU, útil para transcribir grabaciones en máquinas sin GPU ni conexión a internet.
- Subtitulado automático para vídeos en hindi y marathi: la detección automática de idioma permite procesar contenido multilingüe sin configurar el idioma manualmente.
- Procesado por lotes de entrevistas o notas de voz en inglés: con 15,71 % WER en LibriSpeech dev-clean y modo `--fast`, es adecuado para transcripción masiva donde el coste en GPU no está justificado.
- Integración en aplicaciones de escritorio o móviles que necesiten dictado local para hindi o marathi, aprovechando el modelo ONNX INT8 de 18,4 MB.
- Preprocesado de corpora para investigación NLP en lenguas indias: el sistema entrega texto con puntuación y mayúsculas restauradas (ShunyaPunct), lo que simplifica la normalización posterior.
- Reconocimiento de comandos o audio embebido en dispositivos con recursos muy limitados, dado el reducido tamaño del conjunto de modelos (24,1 MB totales).
- Experimentación educativa en entrenamiento de ASR desde cero con GPUs gratuitas (Kaggle) y datos abiertos, ya que el código está disponible en GitHub.
- Procesamiento local de audio sensitivo sin enviar datos a servicios en la nube, gracias a la operación offline.

## Benchmarks y rendimiento

Evaluado en 600 clips de validación (200 por idioma) sobre un MacBook Air con modelo ONNX INT8:

| Idioma | Conjunto de validación | Greedy CTC | Con bigram LM |
|---|---|---|---|
| Inglés | LibriSpeech dev-clean | 19,00 % WER · 8,17 % CER | 15,71 % WER · 6,99 % CER |
| Hindi | AI4Bharat Rasa | 24,40 % WER · 8,47 % CER | 19,51 % WER · 7,12 % CER |
| Marathi | AI4Bharat IndicVoices (espontáneo) | 44,25 % WER · 19,48 % CER | 40,10 % WER · 18,25 % CER |

Métricas adicionales del pipeline:
- Velocidad en MacBook Air CPU: 67,6× tiempo real (pipeline completo de 4 modelos); 86-167× tiempo real en modo `--fast`.
- Language ID (ShunyaLID): 97,97 % de precisión en validación EN/HI/MR.
- Puntuación (ShunyaPunct): 97,97 % de precisión por token.

## Requisitos de hardware
- RAM estimada: por encima de 50 MB para el conjunto de modelos ONNX INT8 (24,1 MB en disco), despreciable frente a cualquier equipo moderno.
- VRAM: no requiere GPU; ejecuta en CPU. No hay cifra de VRAM publicada.
- GPU recomendadas: no aplica; el autor indica que no necesita GPU para ejecutarse.
- Cabe en cualquier consumer CPU, incluido un MacBook Air.
- Opciones de despliegue: ONNX Runtime (CLI Python incluido), `onnxruntime-web` está previsto para v2; no se mencionan vLLM, llama.cpp ni TGI (no aplicable a un modelo ASR ONNX).
- Latencia y throughput: 67,6× tiempo real en pipeline completo en MacBook Air; hasta 167× tiempo real con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER inglés | Licencia | Ejecución CPU |
|---|---|---|---|---|---|
| ShunyaSTT-v1 | 14,1 M (ASR) | en, hi, mr | 15,71 % (LibriSpeech dev-clean) | Apache 2.0 | Sí, ~68-167× tiempo real |
| Whisper-tiny | ~39 M | multilingüe (99 idiomas) | ~7,5 % según el autor | MIT | Sí, pero más lento |
| Whisper-large | ~1,55 B | multilingüe | No comparable (no datos presentes) | MIT | No práctico |

El autor indica explícitamente que Whisper-tiny (~7,5 % WER) supera a ShunyaSTT-v1 en inglés. No se proporcionan cifras de modelos comparables para hindi o marathi en la información disponible.

## Limitaciones y advertencias
- Ortografía en inglés en palabras poco frecuentes: entrenado solo con ~120 h de LibriSpeech, con 15,71 % WER, inferior a Whisper-tiny.
- Marathi conversacional rápido y con ruido de fondo: 40,10 % WER en IndicVoices espontáneo; limpio es mucho más preciso.
- No entrenado con ruido de calle ni audio ruidoso; la augmentación con ruido no-speech está prevista para v2.
- Sesgo de dominio: los datos son libros leídos (LibriSpeech) e IndicVoices; puede generalizar peor a otros dominios.
- No soporta tool calling, ni agentes, ni visión, ni audio más allá de transcripción.
- Solo tres idiomas; no es multilingüe general.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo es v1 y el autor lo publica "para aprender e mejorar en v2".
- Riesgo de alucinación y errores ortográficos propios de un modelo ASR pequeño; no se han publicado evaluaciones sobre datos out-of-domain.

## Enlaces
- Hugging Face: https://huggingface.co/Kshitij271/ShunyaSTT-v1
- Repositorio GitHub: https://github.com/Shunya2003/Shunya-STT
- Demo en Colab: https://colab.research.google.com/github/Shunya2003/Shunya-STT/blob/main/demo_colab.ipynb
- Proyecto TTS relacionado (ShunyaVoice): https://github.com/Shunya2003/Shunya-audio
- LibriSpeech: https://www.openslr.org/12/
- IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Wikipedia dataset: https://huggingface.co/datasets/wikimedia/wikipedia
