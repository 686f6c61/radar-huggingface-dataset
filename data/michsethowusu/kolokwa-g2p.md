# michsethowusu/kolokwa-g2p

## Resumen

El modelo `kolokwa-g2p` es un sistema de conversión grafema-a-fonema (G2P, Grapheme-to-Phoneme) desarrollado por el autor michsethowusu para inglés liberiano y kolokwa, una variedad criolla del inglés hablada en Liberia. Se trata de un transformer "forward" no autorregresivo, construido sobre la arquitectura DeepPhonemizer a través de la librería `arcosoph/phonemize`, que transforma texto ortográfico en transcripción fonética IPA. Con unos 59 MB de pesos, está diseñado para ser ligero y rápido, con velocidades declaradas de aproximadamente 98.000 palabras por segundo en GPU y 25.000 en CPU.

El modelo no es un generador de texto ni un TTS completo, sino un componente fonetizador pensado para integrarse como etapa previa en pipelines de síntesis de voz (TTS), reconocimiento de voz (ASR) o sistemas de pronunciación. Su relevancia radica en cubrir una variedad lingüística de bajos recursos (kolokwa, código `kqr`) para la que no existen herramientas G2P específicas en ecosistemas como eSpeak o modelos generalistas de inglés estándar.

Se entrenó exclusivamente sobre el dataset `michsethowusu/kolokwa-text-ipa-jw`, que contiene 58.897 enunciados alineados con audio, de los cuales se extrajeron 12.161 pares palabra-fonema mediante alineamiento dinámico monótono. Forma parte de la iniciativa Liberia Speech & Kolokwa Corpus del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Forward Transformer no autorregresivo (DeepPhonemizer) |
| Parametros totales | no disponible (checkpoint de ~59 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo a nivel de palabra/grafema) |
| Tipos de cuantizacion | no disponible (se distribuye en `best_model.pt` en FP32) |
| Idiomas soportados | en (inglés liberiano), kqr (kolokwa), lir (liberian english) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pt`) |

## Arquitectura y entrenamiento

Se trata de un Forward Transformer no autorregresivo con 6 capas, dimensión oculta (`d_model`) de 512, dimensión de feed-forward (`d_fft`) de 1024 y 4 cabezas de atención. Esta configuración sigue el diseño de DeepPhonemizer, orientado a la predicción directa de secuencias de fonemas alineadas monótonamente con la secuencia de grafemas, lo que permite inferencia en paralelo y alta velocidad. El modelo incorpora un diccionario de pronunciación integrado (`lexicon.tsv`) con 12.161 pares palabra-fonema seleccionados por moda empírica de frecuencia.

El entrenamiento se realizó sobre un léxico extraído mediante alineamiento dinámico monótono paralelo a partir de los 58.897 enunciados del dataset `kolokwa-text-ipa-jw`. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales fuera de ese corpus. El repositorio incluye scripts reproducibles (`prepare_data.py`, `train.py`, `train_kolokwa_jw_g2p.py`) para reentrenar el modelo desde cero.

## Capacidades

- Conversión grafema-a-fonema (G2P) a transcripción IPA para inglés liberiano y kolokwa.
- Fonemización a nivel de palabra con soporte para diacríticos (nasalización, aspiración, vibrantes róticas).
- Manejo de léxico de pronunciación integrado para palabras conocidas.
- Inferencia por lotes de alta velocidad (decenas de miles de palabras por segundo).
- Integración como componente en pipelines de TTS y ASR.
- Uso mediante API Python (`phonemize.Phonemizer`) y CLI (`inference.py`).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz (TTS) para inglés liberiano y kolokwa: el modelo actúa como etapa de fonemización previa a un sintetizador acústico, convirtiendo texto en IPA que el TTS consume para generar audio con pronunciación local.
- Sistemas de pronunciación asistida: aplicaciones educativas que muestran la transcripción IPA de palabras o frases kolokwa, útil para aprendices y lingüistas.
- ASR con léxico fonético: generar léxicos de pronunciación para decodificadores de reconocimiento de voz en inglés liberiano, mejorando la cobertura de variantes locales.
- Investigación lingüística y documentación: transcripción fonética automatizada de corpus orales o textos escritos en kolokwa para estudios de fonología.
- Localización de asistentes de voz: adaptar asistentes comerciales (basados en inglés estándar) a la pronunciación liberiana mediante un paso G2P específico.
- Preprocesamiento en pipelines de datos de voz: normalizar y fonemizar grandes volúmenes de texto para alinear con audio en la construcción de datasets de TTS/ASR.
- Herramientas de accesibilidad: lectura en voz alta con pronunciación regionalizada para usuarios de Liberia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara velocidades de inferencia aproximadas (~98.000 palabras/s en GPU, ~25.000 palabras/s en CPU) y ejemplos cualitativos de salida IPA, sin métricas como PER (Phoneme Error Rate) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: mínima; el checkpoint ocupa ~59 MB, por lo que cabe holgadamente en cualquier GPU consumer (incluso integradas) y en CPU.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Una RTX 4090 o A100 solo aportan ventaja en throughput masivo.
- Cabe en GPU consumer: sí, en todas (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: librería `phonemize` (Python), CLI `inference.py`, integración en pipelines TTS/ASR personalizados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: ~98.000 palabras/s en GPU y ~25.000 palabras/s en CPU según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kolokwa-g2p | G2P Forward Transformer | en (liberiano), kqr | ~59 MB | MIT | Hugging Face |
| DeepPhonemizer (base) | G2P Forward Transformer | multilingüe (según entrenamiento) | variable | MIT | GitHub |
| eSpeak NG | G2P basado en reglas | >100 idiomas (sin kolokwa específico) | ~10 MB | GPLv3 | Repositorio público |
| ByT5 G2P (modelos G2P multilingües) | seq2seq | multilingüe | cientos de MB | Apache 2.0 / MIT | Hugging Face |

No se dispone de comparaciones cuantitativas de rendimiento (PER) entre estos sistemas en la información proporcionada; la comparativa es cualitativa y basada en características públicas conocidas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en G2P; no genera texto, audio ni realiza razonamiento.
- Cobertura limitada al léxico de 12.161 entradas y a las variedades inglés liberiano y kolokwa; el rendimiento fuera de dominio (palabras OOV, otros dialectos) no está documentado.
- Riesgo de pronunciaciones incorrectas en palabras no vistas o préstamos, al depender de un léxico finito más el transformer.
- No se han publicado métricas objetivas (PER, WER fonético) que permitan evaluar su precisión real.
- Sesgos derivados del corpus de entrenamiento (58.897 enunciados de una única fuente), lo que puede infrarepresentar variantes regionales o sociolectos.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del dataset de origen (`kolokwa-text-ipa-jw`) antes de redistribuir derivados.
- La fecha de creación indicada (2026-11-20) resulta anómala y podría reflejar un error de metadatos; verificar antes de citar.
- No apto para producción crítica sin validación previa en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/michsethowusu/kolokwa-g2p
- Dataset de entrenamiento: https://huggingface.co/datasets/michsethowusu/kolokwa-text-ipa-jw
- Corpus de voz liberiano: https://huggingface.co/datasets/michsethowusu/liberian-english-speech
- Librería `arcosoph/phonemize`: https://github.com/arcosoph/phonemize
