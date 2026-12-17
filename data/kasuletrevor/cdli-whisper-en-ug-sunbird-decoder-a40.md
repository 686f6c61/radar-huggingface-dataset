# KasuleTrevor/cdli-whisper-en-ug-sunbird-decoder-a40

## Resumen

`KasuleTrevor/cdli-whisper-en-ug-sunbird-decoder-a40` es un ajuste fino (fine-tuning) de un modelo Whisper large-v3 orientado a reconocimiento automático del habla (ASR) para inglés ugandés con habla atípica. Lo publica el usuario KasuleTrevor en diciembre de 2026 y parte del checkpoint `Sunbird/asr-whisper-large-v3-salt`, adaptado sobre el conjunto de datos `cdli/ugandan_english_nonstandard_speech_v1.0`.

La particularidad técnica es que el ajuste es solo del decodificador: el codificador (encoder) de Whisper permanece congelado y se entrenan el decoder y la capa `proj_out`. Con 1.543.490.560 parámetros y un repositorio de 3,1 GB en formato safetensors, el modelo busca mejorar la transcripción de variantes no estándar del inglés hablado en Uganda, un dominio con alta variabilidad fonética y acústica que los Whisper genéricos suelen transcribir mal.

Es relevante ahora porque los modelos ASR generalistas tienen un rendimiento notablemente peor en acentos y patrones de habla atípicos; este tipo de adaptaciones de bajo coste (congelar el encoder y entrenar solo el decoder) permiten especializar modelos grandes con presupuesto computacional reducido y medir el impacto por subgrupos de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer); adaptacion decoder-only sobre encoder congelado |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la decodificacion final usa longitud maxima de 448 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (ingles; orientado a ingles ugandes) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper large-v3 de su base `Sunbird/asr-whisper-large-v3-salt`: un codificador que procesa la señal de audio y un decodificador autorregresivo que genera tokens de transcripción. En esta adaptación el codificador se congela y solo se entrenan el decodificador y la proyección de salida `proj_out`, lo que reduce drásticamente el coste de ajuste y conserva las representaciones acústicas aprendidas por el modelo base.

La configuración de entrenamiento documentada incluye un máximo de 2500 pasos, tasa de aprendizaje 2e-05, tamaño de lote efectivo 16, 150 pasos de warmup, validación cada 250 pasos y semilla 42. Se aplicó SpecAugment con enmascaramiento temporal y de características (probabilidad 0,05, longitud 10, mínimo 2 máscaras). La generación durante evaluación de entrenamiento usó longitud 225 tokens; la decodificación final empleó 1 haz (beam) y longitud máxima de 448 tokens. El conjunto de datos es `cdli/ugandan_english_nonstandard_speech_v1.0`, centrado en habla atípica en inglés ugandés.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés.
- Especialización en inglés ugandés y en habla atípica (variantes no estándar, posiblemente asociadas a trastornos o discapacidades del habla).
- Ajuste fino del decodificador que mejora la generación de texto a partir de representaciones acústicas del encoder congelado.
- Salida de transcripción con normalización de texto (`BasicTextNormalizer`) para el cálculo de métricas.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de ASR.
- Compatible con el pipeline `automatic-speech-recognition` de la librería transformers.

## Casos de uso

- Transcripción de audio de hablantes de inglés ugandés con patrones de habla atípica: el modelo está ajustado específicamente sobre ese dominio y reporta un WER normalizado de corpus del 29,11%, lo que lo hace adecuado para investigación y prototipos en ese nicho.
- Evaluación de sistemas ASR en entornos clínicos o educativos: sirve como referencia para medir cuánto mejora la transcripción de habla no estándar frente a Whisper genérico, desglosando resultados por subgrupos de hablantes.
- Investigación en accesibilidad: permite construir herramientas de subtitulado o dictado para personas con alteraciones del habla, siempre con revisión humana dado el nivel de error.
- Generación de datasets etiquetados: puede usarse para preanotar audio y acelerar la creación de corpus de inglés ugandés, con posterior corrección manual.
- Análisis comparativo de adaptaciones decoder-only: sirve como caso de estudio de congelar el encoder y entrenar solo el decodificador, replicable en otros dominios de bajo recurso.
- Integración en pipelines de transformers: al ser compatible con `automatic-speech-recognition`, puede desplegarse en servicios de transcripción por lotes para investigación.

## Benchmarks y rendimiento

Resultados de test reportados por el autor (métricas normalizadas con `BasicTextNormalizer`):

| Metrica | Valor |
|---|---|
| Corpus WER normalizado | 29,11% |
| Corpus CER normalizado | 17,52% |
| WER normalizado medio por enunciado (capped) | 23,21% |
| CER normalizado medio por enunciado (capped) | 14,61% |

Las métricas de corpus agregan ediciones sobre todo el conjunto de test; las métricas medias por enunciado son promedios macro por muestra con tope del 100%. No se proporcionan comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.543.490.560 parámetros en fp32 se requieren aproximadamente 6,2 GB solo para pesos; en fp16/bf16 unos 3,1 GB; en cuantización de 8 bits alrededor de 1,5-2 GB (estimación orientativa, no documentada por el autor).
- GPU recomendadas: el sufijo `a40` del nombre del repositorio sugiere entrenamiento o ejecución en NVIDIA A40; también cabe en A100, H100 o GPUs consumer de gama alta.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090, RTX 4090 o superiores en fp16; en GPUs con menos VRAM requeriría cuantización.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (Whisper no es un modelo de solo texto, por lo que las opciones habituales de LLM no aplican directamente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / decodificacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KasuleTrevor/cdli-whisper-en-ug-sunbird-decoder-a40 | 1.543.490.560 | decodificacion hasta 448 tokens | WER corpus 29,11% en su dominio | other | Hugging Face |
| Sunbird/asr-whisper-large-v3-salt (base) | no disponible en la informacion | Whisper large-v3 | no disponible | no disponible | Hugging Face |
| Whisper large-v3 (OpenAI) | ~1.550 M | decodificacion hasta 448 tokens | no disponible en la informacion | no disponible | Hugging Face / OpenAI |

La comparativa se limita a los datos disponibles; no hay cifras de rendimiento de los modelos de referencia en el mismo conjunto de test.

## Limitaciones y advertencias

- El rendimiento varía sustancialmente según el hablante, la gravedad de la alteración y el tipo de trastorno; el autor recomienda consultar los CSV de subgrupos.
- El WER de corpus del 29,11% implica un nivel de error alto para producción sin revisión humana.
- Sesgos conocidos: no se documentan, pero el dominio de entrenamiento es específico (inglés ugandés, habla atípica), por lo que el rendimiento fuera de ese dominio no está garantizado.
- Licencia `other`: no se especifican los términos de uso comercial; es necesario consultar los términos completos antes de usarlo en producción.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Al ser un ajuste decoder-only con encoder congelado, las limitaciones acústicas del modelo base persisten.
- No se documentan cuantizaciones oficiales ni métricas de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/KasuleTrevor/cdli-whisper-en-ug-sunbird-decoder-a40
- Modelo base: https://huggingface.co/Sunbird/asr-whisper-large-v3-salt
- Dataset: https://huggingface.co/datasets/cdli/ugandan_english_nonstandard_speech_v1.0
