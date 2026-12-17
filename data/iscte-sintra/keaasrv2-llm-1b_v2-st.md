# Iscte-Sintra/KeaASRv2-LLM-1B_v2-ST

## Resumen

KeaASRv2-LLM-1B_v2-ST es un modelo de reconocimiento automatico del habla (ASR) para la variante santiaguense del kabuverdianu (cabo-verdiano), desarrollado por Iscte-Sintra. Se trata de un ajuste fino completo del modelo upstream de Meta `omniASR_LLM_1B_v2`, adaptado a partir de la inicializacion `KeaASRv2-LLM-1B_v2-ST-FLEURS` sobre un conjunto de datos privado en santiago.

El modelo emplea la arquitectura nativa de Omnilingual ASR `wav2vec2_llama`, de tipo autorregresivo, con 2.281.715.328 parametros totales (el sufijo "1B" corresponde al nombre de la familia upstream, no al recuento real). La adaptacion se realizo con pesos en FP32, autocast en BF16, AdamW, LR pico de 1e-5 y 3.000 actualizaciones sobre 3.399 clips de entrenamiento (7,86 horas).

Su relevancia es limitada: el propio autor indica que el rendimiento sigue siendo pobre (65,68 % WER y 39,57 % CER en validacion) y que el modelo no es adecuado para transcripcion fiable. Es un artefacto de investigacion para una lengua de bajos recursos, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Omnilingual ASR nativa `wav2vec2_llama`, autorregresiva (no CTC, no `AutoModel` de Transformers) |
| Parametros totales | 2.281.715.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; inferencia con fragmentos fijos de 40 segundos |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32, ~9,13 GB) |
| Idiomas soportados | kabuverdianu (kea), variante santiago |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint PyTorch (`checkpoint/sdp_00.pt`, state dictionary completo en FP32) |

## Arquitectura y entrenamiento

El modelo parte de `omniASR_LLM_1B_v2` de Meta y mantiene la arquitectura `wav2vec2_llama` de Omnilingual ASR, autorregresiva, con el tokenizador exacto heredado de la inicializacion ST-FLEURS. No es un modelo CTC ni es compatible con la carga generica `AutoModel` de Transformers; requiere el cargador nativo `inference.py` y la libreria `omnilingual-asr`.

El ajuste fino completo se realizo sobre el dataset privado `Iscte-Sintra/KeaASR-Dataset-ST` (revision `9ac66170ece9baf147a2938fc9c98402e3a7bbac`): 3.399 clips de entrenamiento (7,8575 horas) y 892 clips de validacion; el split de test no se descargo ni evaluo. Los datos de entrenamiento tienen procedencia mixta: 997 filas de entrenamiento confirmadas y el resto con etiquetas automaticas; en validacion, 284 filas confirmadas y 608 de otro tipo. El autor advierte que el dataset no es exclusivamente experto y que esta adaptacion no aporta nuevo alineamiento manual. Hiperparametros: FP32 con autocast BF16, AdamW, LR pico 1e-5, 3.000 actualizaciones, ocho microbatches por actualizacion, semilla 2 y limite de 60 segundos por clip (todos los clips de entrenamiento caben, maximo 52,92 s). El checkpoint seleccionado fue el paso 1.750 por menor WER.

## Capacidades

- Reconocimiento automatico del habla para kabuverdianu santiaguense (`kea_Latn`).
- Transcripcion por lotes mediante `pipeline.transcribe(..., batch_size=1)`.
- Inferencia en GPU con autocast BF16.
- No soporta CTC ni carga mediante `AutoModel` de Transformers.
- No se declaran capacidades de traduccion, diarizacion, timestamps, streaming, cambio de codigo ni cuantizacion.
- No se declara soporte de tool calling ni de agentes.

## Casos de uso

- Investigacion en ASR de bajos recursos: sirve como punto de partida reproducible (revisiones fijadas, hashes SHA-256 y registros agregados de entrenamiento y evaluacion) para experimentos con kabuverdianu.
- Generacion de transcripciones preliminares con revision humana obligatoria: el modelo puede producir borradores que un hablante nativo corrige, dado el 65,68 % de WER.
- Construccion de corpus etiquetados: util para preanotar audio y acelerar el etiquetado manual, siempre con verificacion posterior.
- Comparacion de lineas base: el autor documenta una comparacion frente al suite pretrained-ST (mejor WER 66,1156 % en el paso 2.500), lo que permite medir el efecto del ajuste fino.
- Validacion de pipelines de Omnilingual ASR: el repositorio incluye `inference.py`, `model.yaml` y el tokenizador exacto, por lo que sirve para probar la integracion de la libreria `omnilingual-asr` 0.2.0 con fairseq2 0.6.
- Docencia y demostraciones tecnicas: ejemplo de adaptacion completa de un modelo ASR grande a una lengua con datos escasos y etiquetas parcialmente automaticas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validacion `Iscte-Sintra/KeaASR-Dataset-ST` (892 clips, revision `9ac66170ece9baf147a2938fc9c98402e3a7bbac`), no verificados:

| Metrica | Valor |
|---|---:|
| WER (%) | 65,6758 |
| CER (%) | 39,5739 |
| Ediciones de palabra / palabras | 9.257 / 14.095 |
| Ediciones de caracter / caracteres | 25.617 / 64.732 |
| Clips de validacion | 892 |

El WER se calcula sobre palabras separadas por espacios y el CER sobre puntos de codigo Unicode incluyendo espacios, sin minusculas, sin eliminar acentos ni puntuacion y sin normalizacion Unicode. El autor indica que la validacion se uso para seleccionar el checkpoint, por lo que se trata de rendimiento en desarrollo y no en test retenido. La comparacion registrada con el suite pretrained-ST da un mejor WER de 66,1156 % en el paso 2.500 con LR 1e-5; la mejora de 65,6758 % es pequena y el autor no reclama significancia estadistica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con pesos FP32 de ~9,13 GB y autocast BF16, se necesita aproximadamente 10-12 GB de VRAM para el modelo mas overhead de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamano, encajan A100, H100, L40S o RTX 4090 (24 GB).
- GPU de consumo: cabe en RTX 4090 y, con margen ajustado, en GPUs de 12-16 GB; el autor no garantiza velocidad en CPU.
- Opciones de despliegue: cargador nativo `inference.py` con Python 3.10, PyTorch 2.8.0+cu128, fairseq2 0.6 y omnilingual-asr 0.2.0. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia usa fragmentos fijos de 40 segundos y los audios mas largos deben segmentarse externamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeaASRv2-LLM-1B_v2-ST | 2,28 B | no disponible (fragmentos de 40 s) | 65,68 % | Apache-2.0 | Hugging Face |
| KeaASRv2-LLM-1B_v2-ST-FLEURS | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Suite pretrained-ST (referencia del autor) | no disponible | no disponible | 66,12 % (mejor registrado) | no disponible | no disponible |

No se dispone de datos publicados de otros modelos ASR para kabuverdianu santiaguense en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de error muy alta en validacion (65,68 % WER, 39,57 % CER); el autor indica explicitamente que no es adecuado para transcripcion fiable y requiere revision humana.
- El rendimiento en el split de test es desconocido: no se descargo ni evaluo.
- Las etiquetas automaticas del dataset pueden contener errores de transcripcion y sesgos; el dataset no es exclusivamente experto.
- El resultado de validacion se uso para seleccionar el checkpoint, por lo que no es una medida held-out.
- Sin garantias para otras islas de Cabo Verde, ruido, conversacion, cambio de codigo, timestamps, diarizacion, streaming, cuantizacion ni velocidad en CPU.
- El ASR puede omitir, insertar o alucinar palabras.
- La licencia Apache-2.0 permite uso comercial, pero el rendimiento actual desaconseja produccion sin revision humana.
- Requiere consentimiento y proteccion de datos personales de voz.
- No es compatible con `AutoModel` de Transformers ni con CTC; depende de `omnilingual-asr` y fairseq2.
- El autor recomienda revisar los archivos Python incluidos antes de ejecutarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iscte-Sintra/KeaASRv2-LLM-1B_v2-ST
- Modelo base de la adaptacion: https://huggingface.co/Iscte-Sintra/KeaASRv2-LLM-1B_v2-ST-FLEURS
- Dataset de evaluacion y entrenamiento: Iscte-Sintra/KeaASR-Dataset-ST (revision `9ac66170ece9baf147a2938fc9c98402e3a7bbac`)
- Repositorio de la libreria: omnilingual-asr 0.2.0 (no se proporciona URL)
- Paper o blog del modelo: no disponible
