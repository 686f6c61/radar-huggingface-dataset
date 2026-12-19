# chienhsinlin/helioslm-native-0.5b-base

## Resumen

HeliosLM native 0.5B base es un modelo de lenguaje de tipo decoder denso con 496 millones de parametros, publicado por Bitstar Inc. bajo el identificador `chienhsinlin/helioslm-native-0.5b-base`. Se trata de un modelo base (preentrenado desde cero, sin ajuste por instrucciones ni alineamiento) entrenado sobre aproximadamente 10.000 millones de tokens de texto publico en ingles y chino. Su interes principal radica en que documenta de forma completa y reproducible todo el proceso de entrenamiento: arquitectura, datos, hiperparametros, hardware y evaluacion con lm-evaluation-harness.

La arquitectura es un transformer decoder denso con 36 capas, anchura de 1024, FFN SwiGLU de 3328, atencion con 16 cabezas de consulta y 4 de clave/valor (grouped-query attention), RoPE con theta de 1.000.000, RMSNorm pre-norm y vocabulario de 32.768 tokens con BPE a nivel de byte entrenado especificamente para esta familia. La longitud de contexto de entrenamiento es de 1.024 tokens, lo que limita su uso a entradas cortas.

Es relevante como referencia de entrenamiento de bajo coste: se completo en una unica GPU de 24 GB durante 121 horas a unos 23.500 tokens por segundo, con licencia Apache 2.0. No obstante, al ser un modelo base sin alineamiento, no es apto para despliegue directo ante usuarios finales sin un ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (pre-norm, RMSNorm, SwiGLU, RoPE, GQA) |
| Parametros totales | 496.051.200 (embedding de entrada y cabeza de salida compartidos) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles y chino (chino limitado, procedente solo de Wikipedia) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (float32) |

## Arquitectura y entrenamiento

El modelo es un decoder denso de 36 capas con anchura de 1024 y FFN SwiGLU de 3328. La atencion usa 16 cabezas de consulta y 4 cabezas de clave/valor (grouped-query attention), con embeddings rotatorios RoPE de theta 1.000.000. La normalizacion es RMSNorm en configuracion pre-norm. El vocabulario es de 32.768 tokens mediante BPE a nivel de byte entrenado para esta familia de modelos, y los pesos de embedding de entrada y la cabeza de salida estan atados. La arquitectura se define en `modeling_helioslm_native.py`, equivalente a `examples/native_05b.py` del repositorio `helioslm`.

El entrenamiento partio de inicializacion aleatoria y consumio 7,24B tokens unicos en 1,38 epocas (9,99B tokens en total). La composicion del dataset fue: FineWeb-Edu (69,5%), DCLM-baseline (13,8%), una muestra de Dolma v1.6 (9,3%) y Wikipedia en chino del 2023-11-01 (7,5%). Los documentos pasaron por filtrado heuristico y descontaminacion de 13-gramas frente a los prompts de evaluacion del proyecto. Se ejecutaron 305.000 pasos de AdamW (beta 0,9/0,95, weight decay 0,1), con batch de 32.768 tokens, secuencia de 1.024, LR pico de 6e-4, 2.000 pasos de warmup y decaimiento coseno hasta 6e-5, en bf16 autocast y semilla 20261213. El entrenamiento se realizo en una unica GPU de 24 GB durante 121 horas a unos 23.500 tokens/s. La validacion held-out fue de 0,934 bits por byte. No se documenta RLHF, DPO ni ninguna fase de alineamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles y, de forma limitada, en chino.
- Continuacion de texto y modelado de lenguaje de siguiente token (es un modelo base, no un asistente conversacional).
- Capacidad de razonamiento y conocimiento factual emergente de escala pequena, evaluada mediante tareas zero-shot de lm-evaluation-harness (ARC, HellaSwag, LAMBADA, Winogrande, PIQA).
- No soporta tool calling ni function calling de forma nativa (no hay ajuste por instrucciones).
- No soporta agentes ni razonamiento multi-paso estructurado.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada: el chino representa solo el 7,5% de los datos y proviene unicamente de Wikipedia.

## Casos de uso

- Investigacion y reproduccion de entrenamientos: el modelo sirve como referencia reproducible de un pipeline completo de preentrenamiento desde cero, con scripts, hiperparametros y datos documentados, util para validar metodologias de entrenamiento a pequena escala.
- Experimentos de ajuste fino (fine-tuning) como punto de partida: al ser un modelo base Apache 2.0 de 496M parametros, es adecuado para probar tecnicas de SFT, LoRA o DPO en entornos academicos con recursos limitados antes de escalar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion y despliegue: su tamano permite medir el impacto de cuantizaciones (por ejemplo, a int8 o int4) en perplejidad y latencia en GPUs de consumo, aunque el autor no publica cuantizaciones oficiales.
- Generacion de texto para tareas de continuacion y autocompletado en dominios acotados: con un contexto de 1.024 tokens, puede emplearse en tareas de completado de fragmentos cortos en ingles, siempre que se valide la calidad de salida.
- Filtrado y puntuacion de datos: el modelo puede usarse para calcular probabilidades de secuencias y puntuar o filtrar corpus en pipelines de curación de datos, aprovechando su naturaleza de modelo de lenguaje base.
- Base para modelos especializados en dominios concretos: tras un ajuste fino supervisado, puede adaptarse a tareas de clasificacion de texto corto o extraccion de informacion en ingles, aunque requerira validacion exhaustiva por su escala reducida.
- Docencia y formacion: por su documentacion detallada y su bajo coste de entrenamiento (121 horas en una GPU de 24 GB), es un caso practico para explicar el ciclo completo de preentrenamiento de un LLM.

## Benchmarks y rendimiento

Resultados zero-shot con lm-evaluation-harness 0.4.13 (adaptador `helioslm`, batch size 1). La segunda columna corresponde al modelo previo del proyecto, un MoE de 380M (B2), entrenado con los mismos datos y tokenizador.

| Tarea (metrica) | native 0.5B | B2 380M MoE |
|---|---|---|
| ARC-Easy (acc) | 58,1 | 54,0 |
| ARC-Challenge (acc_norm) | 27,4 | 25,9 |
| HellaSwag (acc_norm) | 42,6 | 38,2 |
| LAMBADA OpenAI (acc) | 38,2 | 34,1 |
| Winogrande (acc) | 53,3 | 51,2 |
| PIQA (acc) | 66,2 | 66,3 |

Validacion held-out: 0,934 bits por byte. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2 GB para los pesos (496M parametros x 4 bytes), mas el estado de la cache KV y overhead del runtime; el repositorio ocupa 2,0 GB.
- En bf16: aproximadamente 1 GB para los pesos, segun indica la propia model card (`dtype=torch.bfloat16` para GPU).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo se entreno en una unica GPU de 24 GB, pero la inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors segun el script `generate.py` del repositorio; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI. El autor menciona un adaptador `helioslm` para lm-evaluation-harness.
- Latencia y throughput estimados: no disponible para inferencia; el unico dato de rendimiento es el del entrenamiento (unos 23.500 tokens/s en una GPU de 24 GB).

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos externos en la informacion disponible. La unica referencia del autor es su propio modelo previo B2 380M MoE, incluido en la tabla de benchmarks. Como referencia de categoria (modelos base de ~0,5B parametros con licencia permisiva), podrian citarse alternativas como Qwen2.5-0.5B o SmolLM2-360M, pero no hay datos de comparacion directa en la informacion proporcionada, por lo que no se incluyen cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HeliosLM native 0.5B base | 496M | 1.024 | Apache 2.0 | Hugging Face |
| B2 380M MoE (mismo proyecto) | 380M (MoE) | no disponible | no disponible | no disponible |
| Alternativas externas de ~0,5B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni alineamiento de seguridad: puede generar texto incorrecto, sesgado u ofensivo. No debe desplegarse ante usuarios finales sin ajuste y filtrado adicionales.
- Riesgo de alucinacion elevado por su escala (496M parametros) y por el volumen de entrenamiento (10B tokens); los benchmarks zero-shot no miden fiabilidad factual.
- La mayor parte de los datos es inglesa; el chino representa solo el 7,5% y proviene unicamente de Wikipedia, por lo que su habilidad en chino (incluido el chino tradicional) es limitada y puede mezclar caracteres simplificados o contener errores factuales.
- El contexto de entrenamiento es de 1.024 tokens: las entradas mas largas quedan fuera de la distribucion de entrenamiento y la calidad se degrada.
- Los pesos se publican en float32; no hay cuantizaciones oficiales documentadas, lo que obliga a convertir o cuantizar por cuenta propia para despliegues optimizados.
- Restricciones de licencia: los pesos y el codigo son Apache 2.0, pero los datos de entrenamiento tienen sus propias condiciones (FineWeb-Edu ODC-By 1.0, DCLM-baseline CC-BY 4.0, Dolma v1.6 ODC-By 1.0, Wikipedia en chino CC BY-SA 4.0), que deben respetarse en caso de redistribucion o atribucion.
- No hay soporte nativo de tool calling, agentes ni modo de razonamiento estructurado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/chienhsinlin/helioslm-native-0.5b-base
- Repositorio helioslm: https://github.com/tonythetiger168/helioslm
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DCLM-baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dolma v1.6: https://huggingface.co/datasets/allenai/dolma
- Wikipedia (zh): https://huggingface.co/datasets/wikimedia/wikipedia
