# alphaedge-ai/whisper-base-hat-32768

## Resumen

`whisper-base-hat-32768` es una variante podada (*trimmed*) de `openai/whisper-base`, publicada por `alphaedge-ai`, especializada en criollo haitiano (`ht`). Se ha obtenido reduciendo el vocabulario del tokenizador de 51.865 a 32.768 tokens mediante la técnica de trimming, lo que elimina los tokens poco frecuentes en el idioma objetivo y reduce el tamaño del modelo un 13,47 % (de 72.593.920 a 62.816.256 parámetros).

El modelo mantiene la arquitectura encoder-decoder transformer de Whisper base y la tarea de reconocimiento automático del habla (`automatic-speech-recognition`), pero con una huella de memoria menor y, en principio, un rendimiento equivalente en criollo haitiano al del modelo original. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita transcripción en ese idioma.

La poda se realizó a partir de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`. El modelo se distribuye en formato `safetensors` bajo licencia Apache 2.0 y es compatible con la librería `transformers` y con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 62.816.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | criollo haitiano (`ht`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-base`: un transformer encoder-decoder entrenado para transcripción y traducción de voz, con entrada de audio muestreada a 16 kHz y ventanas de 30 segundos. No se ha reentrenado desde cero; la modificación consiste en la reducción del vocabulario del tokenizador de 51.865 a 32.768 tokens (un 36,82 % menos), lo que reduce el número de parámetros totales un 13,47 %.

La selección de tokens a eliminar se hizo mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservando los tokens más relevantes para el criollo haitiano. No se documenta en la información disponible si hubo ajuste fino posterior, RLHF/DPO ni datos de entrenamiento adicionales. La innovación técnica principal es, por tanto, el propio método de trimming aplicado al vocabulario.

## Capacidades

- Reconocimiento automático del habla (transcripción) en criollo haitiano.
- Tarea de transcripción configurable mediante `generate_kwargs` (`language: "haitian creole"`, `task: "transcribe"`).
- Entrada de audio a 16 kHz, procesada con el feature extractor de Whisper.
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción estándar de Whisper.

## Casos de uso

- Transcripción de audio en criollo haitiano en entornos con memoria limitada: el modelo reduce el tamaño un 13,47 % respecto a `whisper-base`, lo que permite desplegarlo en dispositivos o contenedores con menos VRAM sin perder la cobertura del idioma.
- Subtitulado y accesibilidad para contenido en criollo haitiano: se puede integrar en un pipeline de `transformers` que reciba audio a 16 kHz y genere texto para subtítulos.
- Procesamiento por lotes de grabaciones (entrevistas, llamadas, radio): la menor huella de memoria facilita ejecutar lotes en GPU de gama media.
- Servicios de atención al ciudadano en Haití: transcripción de llamadas o mensajes de voz para su posterior análisis o archivado.
- Investigación lingüística y creación de corpus: generación de transcripciones para construir datasets de criollo haitiano.
- Integración en aplicaciones móviles o edge: al ser un modelo base podado, es candidato para despliegues con recursos restringidos mediante `transformers` o conversión a formatos ligeros.
- Evaluación comparativa de técnicas de trimming: sirve como caso de estudio para medir el impacto de la reducción de vocabulario en un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "debería rendir de forma similar al original" en criollo haitiano, sin cifras de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~62,8 M de parámetros en `safetensors`, la huella en precisión completa es de aproximadamente 0,25 GB de pesos; con overhead de activaciones y feature extractor, cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; compatible con endpoints de inferencia del Hub. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-base-hat-32768` | 62.816.256 | no disponible (ventana 30 s) | criollo haitiano | apache-2.0 | Hugging Face |
| `openai/whisper-base` | 72.593.920 | no disponible (ventana 30 s) | multilingue | apache-2.0 | Hugging Face |
| `openai/whisper-small` | no disponible en la informacion | no disponible (ventana 30 s) | multilingue | apache-2.0 | Hugging Face |

La comparativa se limita a los modelos base de la familia Whisper; no se dispone de datos de rendimiento (WER) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para criollo haitiano; el propio autor advierte de que puede rendir mal en otros idiomas porque se eliminaron tokens del vocabulario.
- No se han publicado métricas de evaluación (WER) que confirmen el rendimiento real frente al modelo original.
- Riesgo de alucinación propio de los modelos Whisper en segmentos de audio con ruido o silencios.
- La reducción de vocabulario puede afectar a la cobertura de nombres propios, préstamos lingüísticos o términos técnicos poco frecuentes en criollo haitiano.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantías de precisión.
- El modelo tiene pocas descargas (30) y ningún like, por lo que no hay validación comunitaria extensa.
- No se documenta soporte de cuantización ni de formatos alternativos a `safetensors`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hat-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
