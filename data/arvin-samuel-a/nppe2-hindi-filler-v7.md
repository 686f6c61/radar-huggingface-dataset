# arvin-samuel-a/nppe2-hindi-filler-v7

## Resumen

NPPE-2 v7 (nppe2-hindi-filler-v7) es un sistema de restauración de disfluencias en hindi para tareas de reconocimiento automático del habla (ASR), desarrollado por el usuario arvin-samuel-a. No se trata de un modelo único, sino de un ensemble multi-encoder que combina cinco familias de modelos base (IndicWav2Vec-Hindi, WavLM, Whisper-large-v3-turbo, e Indic-Transcribe-core/flex de Bodhan AI) con clasificadores GBDT en dos etapas. El objetivo es detectar y reparar disfluencias (muletillas, alargamientos, repeticiones) en transcripciones de audio en hindi, mejorando la calidad de la transcripción final.

El repositorio contiene 5 folds de validación cruzada para cada componente, con pesos en bfloat16 y adaptadores LoRA, lo que resulta en un tamaño total de 11,9 GB. El sistema reporta un WER OOF (out-of-fold) de 0,1620 sobre 900 filas, con métricas desglosadas para reparación de HA (0,0135) y clips vacíos (0,0626). Es relevante para investigadores que trabajan en ASR para lenguas indias y necesitan limpiar transcripciones con disfluencias del habla espontánea.

La licencia declarada es Apache-2.0, aunque los modelos base tienen licencias propias (Indic Open Model License para los de Bodhan AI, Apache-2.0 para IndicWav2Vec-Hindi, y las correspondientes de Microsoft y OpenAI), lo que introduce restricciones adicionales que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble multi-encoder: CTC (IndicWav2Vec-Hindi), AudioSpanModel (IndicWav2Vec-Hindi y WavLM-base-plus), WhisperTopSpanModel (Whisper-large-v3-turbo), PhoneticFillerModel (WavLM-base-plus, 19 clases + rep), LoRA contrastivo sobre Indic-Transcribe-core/flex, y clasificadores HistGradientBoosting |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 y float32 para cabezas/LoRA) |
| Idiomas soportados | hindi |
| Licencia | Apache-2.0 (con licencias adicionales de los modelos base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema es un ensemble de dos etapas. La primera etapa agrupa múltiples encoders de audio: un CTC fine-tuned de IndicWav2Vec-Hindi, dos modelos AudioSpanModel (uno sobre IndicWav2Vec-Hindi y otro sobre WavLM-base-plus), un modelo de tipo fonético de filler con 19 clases sobre WavLM-base-plus, un modelo de spans top-4 sobre las capas del encoder de Whisper-large-v3-turbo, y dos variantes de LoRA contrastivo (r=16, con y sin noop) sobre Indic-Transcribe-core y una sobre Indic-Transcribe-flex. La segunda etapa la forman clasificadores HistGradientBoostingClassifier (scikit-learn 1.9.1) entrenados con 5 folds × 3 semillas.

El entrenamiento se realizó mediante el notebook `train.ipynb` con precisión Option-2 (bfloat16 AMP + float32 en cabezas y adaptadores LoRA). No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. Los umbrales de decodificación documentados son `two_stage_delta=0.10`, `ha_tau=1.0` y `max_r=3`. El sistema se evalúa con validación cruzada de 5 folds y métricas OOF sobre 900 filas.

## Capacidades

- Restauración de disfluencias en hindi: detección y reparación de muletillas, alargamientos y repeticiones en transcripciones ASR.
- Reconocimiento automático del habla (ASR) en hindi mediante el componente CTC de IndicWav2Vec-Hindi.
- Clasificación fonética de fillers en 19 clases más una clase de repetición.
- Detección de spans de audio mediante modelos AudioSpanModel sobre dos backbones distintos.
- Extracción de representaciones con las capas superiores del encoder de Whisper-large-v3-turbo.
- Adaptación contrastiva mediante LoRA sobre modelos Indic-Transcribe.
- Clasificación final en dos etapas con GBDT.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del procesamiento de habla.

## Casos de uso

- Limpieza de transcripciones de entrevistas en hindi: el ensemble detecta y repara disfluencias del habla espontánea, produciendo transcripciones más legibles para análisis cualitativo.
- Preprocesamiento para pipelines de ASR en hindi: se puede aplicar como etapa de post-proceso sobre la salida de un ASR base para reducir el WER efectivo en habla con muletillas.
- Investigación en lingüística computacional del hindi: el modelo fonético de fillers de 19 clases permite estudiar patrones de disfluencia en corpus orales.
- Generación de datasets de habla limpia: a partir de audio con disfluencias, el sistema puede identificar segmentos reparables para construir corpus paralelos.
- Evaluación de sistemas ASR en lenguas indias: las métricas OOF por fold permiten comparar el impacto de la restauración de disfluencias frente a un ASR sin post-proceso.
- Desarrollo de asistentes de voz en hindi: integrado como capa de normalización antes de la comprensión del lenguaje natural, reduce el ruido en la entrada textual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER ordinario (OOF, 900 filas) | 0,0859 |
| WER de reparación HA | 0,0135 |
| WER de clips vacíos | 0,0626 |
| WER total OOF (900 filas) | 0,1620 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 11,9 GB en disco e incluye pesos en bfloat16 de todos los componentes y folds, por lo que la inferencia completa requiere cargar varios modelos simultáneamente.
- GPU recomendadas: no disponible. Por el tamaño del ensemble (múltiples encoders, incluido Whisper-large-v3-turbo), se necesita una GPU con VRAM suficiente para cargar varios modelos a la vez; una A100 o H100 son opciones razonables, pero no se documenta.
- Cabeza en GPU de consumo: no confirmado; probablemente no en configuraciones de gama media debido al número de componentes.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el sistema se distribuye como artefactos de PyTorch/safetensors y clasificadores scikit-learn.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de restauración de disfluencias para hindi con características equivalentes.

## Limitaciones y advertencias

- El modelo está especializado únicamente en hindi; no se documenta soporte para otras lenguas.
- El WER total OOF de 0,1620 sobre 900 filas indica que la restauración no es perfecta y puede introducir errores en la transcripción final.
- La licencia Apache-2.0 del repositorio convive con licencias restrictivas de los modelos base (Indic Open Model License de Bodhan AI, licencias de Microsoft y OpenAI), que deben revisarse para uso comercial.
- El ensemble requiere cargar múltiples modelos, lo que implica un coste computacional y de memoria elevado.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un sistema de post-proceso ASR, el riesgo principal es la reparación incorrecta de segmentos.
- El repositorio incluye pesos base para evitar credenciales gated de Hugging Face, pero esto no elimina las obligaciones de atribución de las licencias originales.
- No hay información sobre el dataset de entrenamiento, lo que limita la evaluación de su cobertura y posibles sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvin-samuel-a/nppe2-hindi-filler-v7
- IndicWav2Vec-Hindi (AI4Bharat): https://huggingface.co/ai4bharat/indicwav2vec-hindi
- WavLM (Microsoft): https://huggingface.co/microsoft/wavlm-base-plus
- Whisper-large-v3-turbo (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- Indic-Transcribe-core (Bodhan AI): https://huggingface.co/bodhan-ai/indic-transcribe-core
- Indic-Transcribe-flex (Bodhan AI): https://huggingface.co/bodhan-ai/indic-transcribe-flex
