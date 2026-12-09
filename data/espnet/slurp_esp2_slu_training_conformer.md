# espnet/slurp_esp2_slu_training_conformer

## Resumen

El modelo `espnet/slurp_esp2_slu_training_conformer` es un sistema de comprensión del habla (spoken language understanding, SLU) desarrollado dentro del ecosistema ESPnet3, la nueva generación del toolkit de procesamiento de voz de código abierto mantenido por la comunidad ESPnet. El modelo combina reconocimiento automático del habla (ASR) y clasificación de intenciones en un único sistema `esp2_asr`, entrenado sobre el corpus SLURP, un conjunto de datos de referencia para asistentes de voz orientados a dominios de tareas.

Con aproximadamente 110 millones de parámetros (109.994.960 exactamente), el modelo emplea una arquitectura encoder-decoder clásica: un encoder Conformer de 12 bloques con atención relativa y módulo convolucional, y un decoder Transformer de 6 bloques. El modelo predice la etiqueta de intención como primer token de la secuencia decodificada, seguida de la transcripción, de modo que una sola hipótesis codifica tanto la intención como el texto reconocido.

Es relevante para investigadores y desarrolladores que necesitan un sistema SLU ligero y de código abierto que pueda ejecutarse en hardware modesto, sirviendo como línea base reproducible para experimentos de comprensión del habla en el dominio de asistentes de voz. El bundle está empaquetado para inferencia directa mediante `espnet3.publication.InferenceModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Conformer (encoder) + Transformer (decoder) |
| Parametros totales | 109.994.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable, sin límite explícito documentado) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el corpus SLURP es predominantemente en inglés, pero no se declara explícitamente) |
| Licencia | no disponible |
| Formato de pesos | Pesos PyTorch (bundle ESPnet3, 439,98 MB en float32) |

## Arquitectura y entrenamiento

El encoder es un Conformer con 12 bloques, `output_size` de 512, 8 cabezas de atención, 2048 unidades lineales en el feed-forward, atención relativa (`rel_selfattn`), estilo macaron, módulo convolucional con kernel 31 y activación Swish. La entrada pasa por un frontend con `n_fft=512`, `win_length=400`, `hop_length=160` (ventanas de 25 ms y salto de 10 ms a 16 kHz) y una capa de entrada `conv2d`. El decoder es un Transformer de 6 bloques con 8 cabezas y 2048 unidades lineales. La normalización es `utterance_mvn` y se aplica SpecAugment (time warp, 2 máscaras de frecuencia de hasta 30 bins y 2 máscaras de tiempo de hasta 40 frames).

El entrenamiento usa una pérdida híbrida CTC/attention con `ctc_weight=0.3`, `lsm_weight=0.1` y `length_normalized_loss=false`, optimizador Adam (lr 1e-3, weight decay 1e-6) y scheduler WarmupLR con 5000 pasos de calentamiento. El tokenizador es BPE con vocabulario de 1000 tokens, y las etiquetas de intención se incorporan como símbolos definidos por el usuario. Los datos provienen de los splits `train` y `train_synthetic` del corpus SLURP, con `devel` para validación; el criterio de mejor modelo es `valid/acc`. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un sistema SLU supervisado).

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio a 16 kHz.
- Clasificación de intenciones (intent classification) en el dominio de asistentes de voz del corpus SLURP.
- Salida conjunta de intención y transcripción en una sola hipótesis, separadas por `SLUInferenceRunner` en `hyp_intent` y `hyp_transcript`.
- Configuración de dos pasadas (two-pass) que acepta una transcripción de entrada codificada por el post-decoder.
- Decodificación híbrida CTC/attention.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR/SLU.
- Capacidades multilingües: no disponibles (no declaradas).

## Casos de uso

- Asistentes de voz de dominio cerrado: el modelo clasifica la intención del usuario y transcribe la frase en una sola pasada, adecuado para enrutar comandos en sistemas de atención al cliente o domótica.
- Transcripción con etiquetado de intención para analítica: procesar grabaciones de call centers y obtener pares (intención, transcripción) para análisis de motivos de contacto.
- Línea base reproducible para investigación en SLU: al estar empaquetado con configuración de entrenamiento completa, sirve para comparar nuevas arquitecturas sobre SLURP.
- Prototipado rápido de interfaces de voz: el tamaño de 110 M parámetros y 440 MB permite desplegar en una sola GPU o CPU para demos.
- Evaluación de pipelines ASR+NLU end-to-end: la configuración two-pass permite medir el impacto de usar transcripciones de primera pasada frente a transcripciones de referencia.
- Filtrado y enrutamiento de comandos de voz en dispositivos con recursos limitados, dado el reducido tamaño del modelo.
- Generación de datos etiquetados para entrenar clasificadores de intención de texto a partir de audio no anotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas no se incluyeron en el bundle y que debe ejecutarse la etapa `measure` antes de `pack_model` para incorporar resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en float32 para los 440 MB de pesos más activaciones y buffers; cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no requiere GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por utterance.
- Opciones de despliegue: `espnet3.publication.InferenceModel` con `trust_user_code=True` (requerido porque ejecuta un backend de sistema ESPnet3); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de voz de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/slurp_esp2_slu_training_conformer | 109,99 M | no disponible | ASR + SLU (SLURP) | no disponible | Hugging Face (ESPnet3) |
| Otros modelos ESPnet sobre SLURP | no disponible | no disponible | ASR + SLU | no disponible | no disponible |
| Alternativas comerciales de SLU | no disponible | no disponible | SLU | propietaria | API |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor; tratar como restrictiva por defecto.
- El modelo está entrenado sobre el corpus SLURP, por lo que su dominio de intenciones está limitado a las clases de ese corpus y no generaliza a dominios arbitrarios.
- Idioma no declarado explícitamente; SLURP es mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación en la transcripción y de errores de clasificación de intención en audio ruidoso o con acentos no representados.
- La puntuación de la hipótesis bruta contra una transcripción de referencia contabiliza la etiqueta de intención como error de palabra; debe usarse `SLUInferenceRunner` para separar `hyp_intent` y `hyp_transcript`.
- La configuración two-pass debe evaluarse con la misma condición de entrenamiento (hipótesis de primera pasada, no transcripciones de referencia) para evitar mediciones engañosas.
- Requiere `trust_user_code=True` en la carga, lo que implica ejecutar código del publicador; solo apto si se confía en el origen.
- No se incluyen métricas de evaluación en el bundle, por lo que el rendimiento real debe medirse localmente.
- Sin soporte documentado de tool calling, agentes ni multimodalidad más allá de audio.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_training_conformer
- Repositorio de origen del autor: https://github.com/KimHaeri/espnet
- ESPnet (organización en Hugging Face): https://huggingface.co/espnet
- Corpus SLURP: no disponible en la información proporcionada
- Paper de referencia de ESPnet3: no disponible en la información proporcionada
