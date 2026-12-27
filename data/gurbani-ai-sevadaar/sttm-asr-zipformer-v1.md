# Gurbani-AI-sevadaar/sttm-asr-zipformer-v1

## Resumen

`sttm-asr-zipformer-v1` es un modelo de reconocimiento automático del habla (ASR) en streaming desarrollado por Gurbani-AI-sevadaar, especializado en recitación gurbani en escritura gurmukhi (punyabí). Está construido sobre la arquitectura Zipformer, un codificador de tipo transformer eficiente pensado para ASR en tiempo real, y se distribuye en formato ONNX y sherpa-onnx, con pesos también en PyTorch.

El modelo aborda un problema concreto y poco cubierto por los ASR generalistas: la transcripción de kirtan, sehaj path y nitnem, donde el vocabulario, la fonética y las convenciones ortográficas del gurmukhi se alejan de los corpus de voz habituales. Se ha entrenado con varios datasets propios del autor centrados en estas prácticas (kirtan, sehaj path y nitnem), además de un dataset externo de grabaciones de habla.

Su relevancia radica en que habilita subtitulado en vivo y transcripción de bajo coste computacional en un dominio de nicho, con métricas declaradas por el autor que van desde un WER del 22,3 % en el conjunto de evaluación de kirtan hasta valores inferiores al 1 % en otros subconjuntos. El repositorio ocupa 0,9 GB y el acceso está restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer RNNT con decodificador CTC en icefall/k2), en streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX cuantizado) y FP32 (PyTorch) |
| Idiomas soportados | pa (punyabi), escritura gurmukhi; dominio gurbani/kirtan |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (sherpa-onnx), safetensors/checkpoint de PyTorch (no especificado), GGUF no disponible |

## Arquitectura y entrenamiento

El modelo emplea Zipformer, la arquitectura de codificador introducida en la librería icefall (k2) de Next-gen Kaldi, diseñada para reducir el coste computacional y la memoria frente a transformers convencionales mediante estructuras de downsampling y atención eficiente. El pipeline es un transducer (RNNT) con decodificación por haz y soporte de CTC, configurado en modo streaming para la transcripción incremental. Se distribuye empaquetado para sherpa-onnx, lo que permite ejecución en CPU y dispositivos de borde.

Los datos de entrenamiento proceden de varios conjuntos del propio autor, según las etiquetas del repositorio: `gurbani-kirtan-v4-sgpc`, `gurbani-kirtan-v4-mixed`, `gurbani-kirtan-v3`, `gurbani-kirtan-v2`, `gurbani-sehaj-path-v3-pangati`, `gurbani-sehajpath-v2` y `gurbani-nitnem-bani-v4`, más `baniguru/speech_data_recordings` como fuente externa. No se ha publicado en la información disponible el número de horas de audio, la composición exacta de los datos ni si se empleó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en gurmukhi, orientado a kirtan, sehaj path y nitnem.
- Decodificación en streaming con actualizaciones incrementales del texto, apta para subtitulado en directo.
- Modelo transducer (RNNT) con búsqueda por haz (beam) y soporte de CTC.
- Ejecución con sherpa-onnx y ONNX Runtime, incluyendo variantes cuantizadas en int8.
- Transcripción de audio en idioma punyabí (código `pa`).
- No dispone de capacitades de generación de texto, razonamiento, codigo, visión, audio-audio ni tool calling: es un modelo ASR puro.

## Casos de uso

- Subtitulado en vivo de kirtan: el decodificador en streaming permite generar texto gurmukhi a medida que avanza la recitación, con latencia reducida y sin requerir grabaciones completas.
- Transcripción de sehaj path: el modelo se ha entrenado específicamente sobre corpus de sehaj path pangati, por lo que sirve para segmentar y transcribir sesiones largas de lectura.
- Transcripción de nitnem: útil para registros de recitación diaria y para la creación de corpus por parte de comunidades.
- Archivado y búsqueda de grabaciones: al convertir audio en texto se habilita la búsqueda por pangati dentro de colecciones históricas de kirtan.
- Aplicaciones en el dispositivo: al ejecutarse con sherpa-onnx en CPU, el modelo puede integrarse en aplicaciones móviles o de escritorio sin dependencia de la nube.
- Investigación lingüística y fonética en gurmukhi: como modelo de referencia para medición de inteligibilidad y para comparar variantes dialectales de kirtan.
- Evaluación de otros modelos ASR en dominio religioso: el conjunto de evaluación `gurbani-asr-v4-eval` actúa como testbench para medir el rendimiento de sistemas generalistas en este vocabulario.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos marcados como `verified: false`). Corresponden a decodificación en streaming con beam 4:

| Dataset | Formato | WER | CER |
|---|---|---|---|
| gurbani-asr-v4-eval (Kirtan, test split) | int8 ONNX | 22,30 % | 14,70 % |
| gurbani-asr-v4-eval (Kirtan, test split) | PyTorch | 21,30 % | 13,70 % |
| Subconjunto no identificado | int8 ONNX | 13,60 % | 7,70 % |
| Subconjunto no identificado | PyTorch | 12,80 % | 7,00 % |
| Subconjunto no identificado | int8 ONNX | 0,89 % | 0,59 % |
| Subconjunto no identificado | PyTorch | 0,96 % | 0,60 % |

Las métricas se presentan a partir de una misma estructura de resultados; el model-index no discrimina el subconjunto al que pertenecen las tres últimas parejas más allá del nombre del dataset. No hay comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,9 GB (incluye pesos ONNX y PyTorch). El peso del modelo permite ejecución en CPU con el build int8 de sherpa-onnx.
- GPU recomendadas: no disponibles; el modelo está orientado a comercio y ejecución en CPU. Se recomienda ejecución en GPU solo para lotes grandes o transcripción offline.
- Consumer GPU: cabe con holgura en GPUs de gama media, dado que el paquete completo es de 0,9 GB.
- Opciones de despliegue: sherpa-onnx (biblioteca del repositorio), ONNX Runtime, PyTorch; vLLM no aplica (no es un modelo de lenguaje generativo). No se mencionan conversiones a GGUF ni integración con Ollama o TGI.
- Latencia y throughput: no disponibles; el modo streaming sugiere latencia por debajo del segundo por segmento, pero no se documenta cuantitativamente.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sttm-asr-zipformer-v1 (este) | ASR gurbani/gurmukhi en streaming | no disponible | no disponible | WER 22,3 % kirtan int8; hasta <1 % en otros subconjuntos | Apache-2.0 | Gated en HF |
| Whisper small/medium | ASR multilingüe general | 244M / 769M | 30 s por ventana | No evaluado en gurbani | MIT (código) / MIT (pesos) | Abierto |
| MMS / wav2vec2 punyabi | ASR punyabi | no disponible | no disponible | No evaluado en gurbani | Varía | Abierto |

No se han documentado comparativas oficiales frente a Whisper u otros sistemas en la información disponible; la tabla anterior es orientativa y no contiene métricas verificadas de los modelos alternativos.

## Limitaciones y advertencias

- El acceso al repositorio es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Las métricas de WER/CER están marcadas como `verified: false`; proceden del propio autor y no han sido auditadas externamente.
- El dominio es muy específico (gurbani, kirtan, nitnem): el rendimiento en punyabi coloquial o en otros dialectos no está evaluado.
- El WER del 22,3 % en kirtan int8 indica que la precisión en canto y con ruido musical puede ser insuficiente para usos que requieran transcripción textual fiable.
- La cuantización int8 reduce la precisión en kirtan (22,3 % frente a 21,3 % en PyTorch), por lo que en producción conviene validar el formato.
- No se documentan sesgos, datos de entrenamiento exactos, tokens de audio vistos, ni límites de contexto del decoder.
- La int8 podría degradar el reconocimiento de tonos o alargamientos propios del canto kirtan; se recomienda prueba en el dominio concreto.
- La licencia Apache-2.0 permite uso comercial, pero debe comprobarse si los datasets subyacentes (algunos de terceros, como `baniguru/speech_data_recordings`) imponen restricciones adicionales no reflejadas en la ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-zipformer-v1
- Dataset de evaluación: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v4-sgpc
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v4-mixed
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v3
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v2
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-sehaj-path-v3-pangati
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-sehajpath-v2
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-nitnem-bani-v4
  - https://huggingface.co/datasets/baniguru/speech_data_recordings
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- icefall (k2/Next-gen Kaldi): https://github.com/k2-fsa/icefall
