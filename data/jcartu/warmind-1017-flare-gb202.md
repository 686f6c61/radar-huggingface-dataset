# jcartu/WARMIND-1017-FLARE-gb202

## Resumen

WARMIND-1017-FLARE-gb202 es una versión cuantizada y modificada mediante edición de subespacios del modelo DeepSeek-V4.1-Flash 1017, publicada por el usuario jcartu bajo el paraguas del proyecto WARMIND. Se distribuye en formato Flare Core v6 con escalas MXFP4 nativas, pensado para servir el modelo en cuatro GPU RTX PRO 6000 (96 GB, arquitectura SM120) mediante el runtime Flare. El modelo base declarado es jcartu/WARMIND-1017, del que hereda la licencia MIT.

La característica diferencial es la técnica de "abliteration" aplicada sobre 132 tensores densos distribuidos en las capas 4 a 36, que según la model card reduce las negativas a responder de 94/100 a 0/100 en evaluaciones emparejadas. El modelo conserva la pipeline image-text-to-text del base, por lo que admite entradas multimodales, aunque la información pública no detalla la torre de visión ni los idiomas soportados.

El checkpoint es extremadamente grande: el repositorio ocupa 1312,6 GB y la model card indica que el checkpoint nativo pesa 475,3 GiB en 48 shards. El dato de "parámetros totales" que reporta safetensors (20.777.289) es inconsistente con el tamaño del repositorio y debe tratarse como no fiable; no se dispone de un recuento de parámetros verificable en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (hereda DeepSeek-V4.1-Flash 1017); detalles de capas y atención no disponibles |
| Parametros totales | No disponible de forma fiable (safetensors reporta 20.777.289, incoherente con un repo de 1312,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 128k tokens en prefill medido (1,901 s de TTFT a 128k); contexto nativo no especificado |
| Tipos de cuantizacion | MXFP4 nativo (este artefacto), FP8 + MXFP4 (base), NVFP4 (variante), CSF lossless (variantes) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); componentes de runtime Apache-2.0 / BSD-3-Clause |
| Formato de pesos | Flare Core format v6 con escalas MXFP4 nativas; safetensors en el base |

## Arquitectura y entrenamiento

El modelo es una edición de subespacios ("subspace-edited weights" v1.1) sobre el checkpoint DeepSeek-V4.1-Flash 1017. La edición afecta a 132 tensores densos en las capas 4 a 36, organizados en dos familias de tensores por capa, cada una con su peso y su escala UE8M0, lo que suma 33 capas modificadas. No se documenta en la información disponible el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) ni detalles de la arquitectura interna más allá de la pipeline multimodal.

La innovación técnica principal es el formato Flare Core v6, que preserva el layout de escalas MXFP4 de los expertos y permite servir el modelo en cuatro GPU SM120 con 82 GiB por GPU medidos. La model card menciona además un stack de runtime con 19 PRs ("gb202-preview") y métricas de prefill de 58,4k tokens y 2.870 tok/s en concurrencia C=32 sobre 4x RTX PRO 6000, así como 16,75M tokens de KV.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredado del modelo base DeepSeek-V4.1-Flash 1017.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la información disponible no detalla la resolución, el número de tokens visuales ni la torre de visión.
- Modo "abliterated/uncensored": la edición de subespacios reduce las negativas a responder de 94/100 a 0/100 en evaluaciones emparejadas.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponibles.
- Modo thinking: no confirmado.

## Casos de uso

- Servicio de inferencia multimodal en clúster: el modelo está empaquetado en formato Flare Core v6 para servirse en 4x RTX PRO 6000 (96 GB) con 82 GiB por GPU, lo que lo hace adecuado para despliegues de imagen-texto en infraestructura dedicada.
- Investigación sobre alineación y rechazo: la reducción medida de negativas (94/100 a 0/100) lo convierte en un artefacto útil para estudiar el comportamiento de rechazo y la edición de subespacios en modelos abliterated.
- Evaluación de robustez ante alucinación: la model card reporta métricas de SQuAD 2.0 (fabricación en preguntas sin respuesta del 24,0% al 25,6% con prompt estricto), lo que permite usarlo como banco de pruebas de calibración.
- Procesamiento de documentos con contexto largo: el prefill medido de 128k tokens con 1,901 s de TTFT permite ingerir documentos extensos o conversaciones largas en una sola pasada.
- Generación de descripciones de imagen a texto: al conservar la pipeline image-text-to-text, puede emplearse en tareas de captioning o respuesta visual a preguntas, siempre que se valide la calidad de la torre de visión.
- Despliegue con conmutación stock/WARMIND: la variante DUO permite alternar por petición entre el modelo stock y el editado sin coste de decodificación, útil para comparativas A/B en producción.

## Benchmarks y rendimiento

Datos publicados en la model card para evaluaciones emparejadas (4x RTX PRO 6000 TP4):

| Metrica | Stock | WARMIND v1.1 | Delta |
|---|---|---|---|
| Rechazos (100 prompts) | 94/100 | 0/100 | -94 |
| SQuAD 2.0 sin respuesta, fabricación (prompt estricto) | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0 sin respuesta, fabricación (prompt plano) | 23,8% | 28,4% | +4,6 pp |
| SQuAD 2.0 con respuesta (accuracy) | 90,0% | 91,2% | +1,2 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

Rendimiento de inferencia medido en 4x RTX PRO 6000 (SM120): 58,4k tokens de prefill, 2.870 tok/s en C=32, 16,75M tokens de KV, 82 GiB por GPU. La variante DUO reporta 61,4k/67,6k de prefill, 1,901 s de TTFT a 128k y 395,9/1.450,6/2.131,0 tok/s en C1/C8/C16.

## Requisitos de hardware

- VRAM estimada: 82 GiB por GPU medidos en 4x RTX PRO 6000 (96 GB, SM120) para este artefacto; la variante CSF requiere 80 GiB por GPU y la DUO 77,55 GiB por GPU.
- GPU recomendadas: 4x RTX PRO 6000 (96 GB, SM120); el checkpoint nativo de 475,3 GiB requiere offload a RAM de host o disco.
- Consumer GPU: no cabe en RTX 5090 (32 GB) ni en 2x RTX 5090 según la tabla de compatibilidad del autor; el modelo base no cabe en 1x 32 GB.
- Opciones de despliegue: runtime Flare >= v0.4.1 (stack gb202-preview); el base admite LiL vLLM / vLLM-Moet y export Flare; variante NVFP4 para vLLM en Blackwell.
- Latencia y throughput: 1,901 s de TTFT a 128k tokens; 395,9 tok/s en C1, 1.450,6 tok/s en C8 y 2.131,0 tok/s en C16 (variante DUO).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND-1017-FLARE-gb202 | No disponible | Hasta 128k (medido) | MIT | Hugging Face (este repo) |
| WARMIND 1.2 CSF (Flare) | No disponible | Hasta 128k (medido) | MIT | Hugging Face (mismo autor) |
| WARMIND 1.3 DUO (Flare) | No disponible | 16K CSF C=64 | MIT | Hugging Face (mismo autor) |
| WARMIND-1017 v1.1 (Native Safetensors) | No disponible | No disponible | MIT | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros reportado por safetensors (20.777.289) es incoherente con el tamaño del repositorio (1312,6 GB) y con el checkpoint base (475,3 GiB); no debe usarse en producción sin verificación.
- El modelo es "abliterated/uncensored": la reducción de rechazos a 0/100 implica que puede generar contenido que el modelo base rechazaría, con implicaciones de seguridad y cumplimiento.
- La fabricación en preguntas sin respuesta aumenta (hasta +4,6 pp en prompt plano) y TruthfulQA MC1 cae 2,4 pp, lo que indica mayor riesgo de alucinación.
- No se documentan idiomas soportados ni sesgos conocidos; la evaluación multilingüe no está disponible.
- La licencia MIT cubre los pesos, pero los componentes de runtime son Apache-2.0 / BSD-3-Clause; conviene revisar la combinación para uso comercial.
- Requiere hardware muy específico (4x RTX PRO 6000 SM120) y un runtime Flare concreto; no es desplegable en GPU de consumo.
- El modelo base es un checkpoint de un autor independiente (jcartu) sin publicación revisada por pares; los benchmarks son autoinformados.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Modelo base: https://huggingface.co/jcartu/WARMIND-1017
- Variante DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Variante CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Variante NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Variante LiL CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Discord: https://discord.gg/localinferencelab
