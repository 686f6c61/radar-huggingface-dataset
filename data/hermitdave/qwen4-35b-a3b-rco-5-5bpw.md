# hermitdave/Qwen4-35B-A3B-RCO-5.5bpw

## Resumen

Qwen4-35B-A3B-RCO-5.5bpw es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. Se trata de un checkpoint de 57.077.541.523 parametros reales en safetensors (nominalmente 35B totales con ~3B activos, mas una cabeza MTP de una capa) que emplea la tecnica RCO (mixed-precision affine con refit LSQ ponderado por imatrix) para comprimir el modelo base a una media de 5,5062 bits por peso. El resultado se distribuye en formato MLX packed affine, con layout de runtime oMLX, y esta pensado para ejecutarse en Apple Silicon.

El modelo base Qwen4-35B-A3B es un VLM de arquitectura MoE (`qwen4_exp`, `qwen4_moe` para generacion condicional) con 256 expertos enrutados y top-8, 40 capas mas una capa MTP, hidden size 2048 y soporte de entrada image-text-to-text. Esta cuantizacion preserva esa capacidad multimodal: carga en oMLX 0.8.5+ como modelo vision-lenguaje con Lightning MTP, y en mlx-lm (linea del PR #2140) como modelo de texto.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion mixta orientada a preservar fidelidad en modelos MoE de gran tamano; por otro, ofrece mediciones concretas de perplejidad, divergencia KL y rendimiento (tok/s) frente a una alternativa de la comunidad (oQ4e-mtp), lo que permite evaluar el compromiso entre tamano y calidad en hardware Apple. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` VLM (`qwen4_moe` conditional generation), transformer MoE con cabeza MTP de 1 capa |
| Parametros totales | 57.077.541.523 (safetensors reales); nominal 35B totales |
| Parametros activos | ~3B (256 expertos enrutados, top-8) + cabeza MTP de 1 capa |
| Longitud de contexto | no disponible (la model card no la declara; las evaluaciones usan contexto 2048) |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), imatrix-weighted LSQ refit; media 5,5062 bpw; proyecciones de atencion a 8-bit/g64; escalas y biases en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX packed affine (safetensors), layout de runtime oMLX; tambien cargable en mlx-lm |
| Capas | 40 (+1 MTP) |
| Hidden size | 2048 |
| Tamano del repo | 47,6 GB |
| Libreria | mlx-lm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo `qwen4_exp` con 40 capas, hidden size 2048 y 256 expertos enrutados con activacion top-8, lo que da lugar a unos 3B parametros activos sobre un total nominal de 35B. Incorpora una cabeza MTP (multi-token prediction) de una capa, que en esta cuantizacion se conserva y se expone como `mtp_enabled` en oMLX con profundidad fija 1. La variante es multimodal: incluye un `vision_tower` y un procesador `Qwen4VLProcessor` (`processing_qwen4.py`) para peticiones de imagen a traves de la API compatible con OpenAI.

La cuantizacion RCO aplica un patron de asignacion mixta: los expertos reciben un ancho uniforme de 5 bits, mientras que los modulos no-expertos se benefician de un refit LSQ ponderado por una matriz de importancia (imatrix) y de un aumento de sensibilidad. Las proyecciones de atencion se recuantizan a 8-bit con group size 64 (205 tensores) para corregir el fallback por defecto a 4 bits. Las escalas y biases se almacenan en BF16 nativo, lo que habilita la elegibilidad de `hc_fused` (el dtype de escalas debe coincidir con el `hc_norm` en BF16). El layout de runtime renombra tensores (`model.layers.*` a `language_model.model.layers.*`, `lm_head.*` a `language_model.lm_head.*`, `model.visual.*` a `vision_tower.*`) y reorganiza los shards PLE en 384 tensores. No se documenta en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano, con ~3B parametros activos por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision y procesador dedicado; validado con sondas de color solido rojo y azul de 224x224 respondidas correctamente.
- Prediccion multi-token (MTP) con profundidad fija 1, que acelera la decodificacion en oMLX.
- Carga como modelo de texto en mlx-lm (linea PR #2140) y como VLM en oMLX 0.8.5+.
- Soporte de peticiones multimodales via `/v1/chat/completions` con partes `image_url` de OpenAI.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en MLX packed affine y disenado para oMLX 0.8.5+ y mlx-lm, de modo que puede ejecutarse en un Mac con memoria unificada suficiente sin GPU dedicada, aprovechando el formato nativo de MLX.
- Asistentes multimodales en escritorio: al cargar como VLM en oMLX, admite peticiones con `image_url` a traves de la API compatible con OpenAI, lo que permite construir asistentes que describan o razonen sobre imagenes enviadas por el usuario.
- Evaluacion de tecnicas de cuantizacion: las mediciones de PPL, KL y top-1 frente al profesor BF16 y frente a oQ4e-mtp hacen de este checkpoint un banco de pruebas reproducible para investigar el compromiso calidad/tamano en MoE.
- Generacion de texto de proposito general en local: con una perplejidad WikiText-2 de 7,3971 y un top-1 del 88,24% frente al profesor, es adecuado para tareas de continuacion y redaccion donde se prioriza la privacidad y la ejecucion offline.
- Servicio de inferencia con MTP en oMLX: la decodificacion asistida por MTP alcanza una mediana de 98,935 tok/s (frente a 87,601 tok/s sin MTP) en un prompt fijo de 213 tokens, lo que lo hace util para servicios de chat locales con baja latencia.
- Prototipado de pipelines VLM: la inclusion de `qwen4_detector.py`, `processor_config.json` y `preprocessor_config.json` permite integrar el modelo en flujos de deteccion y procesamiento de imagen sin reimplementar el preprocesado.
- Investigacion sobre MoE con expertos enrutados: la preservacion de los 256 expertos y del enrutamiento top-8 permite estudiar el comportamiento de modelos MoE cuantizados a 5,5 bpw en tareas de razonamiento zero-shot (ARC, HellaSwag, WinoGrande, MMLU).

## Benchmarks y rendimiento

Fidelidad medida por el autor (WikiText-2 full corpus a contexto 2048; KL y top-1 frente al profesor BF16 en 8 filas de 510 tokens; zero-shot con limite 400):

| Metrica | Esta cuantizacion (RCO 5.5bpw) | oQ4e-mtp |
|---|---|---|
| PPL (WikiText-2 completo) | 7,3971 | 7,3605 |
| KL vs BF16 | 0,0743 | 0,0827 |
| Top-1 agreement | 88,24% | 88,53% |
| ARC-Challenge | 0,5675 | 0,5800 |
| ARC-Easy | 0,8350 | 0,8275 |
| HellaSwag | 0,5075 | 0,5150 |
| WinoGrande | 0,5425 | 0,5625 |
| MMLU | 0,5700 | 0,5825 |

El autor senala que la prueba McNemar pareada sobre ejemplos discordantes no muestra diferencias significativas en ninguna tarea con alfa de Bonferroni 0,01 (p minimo 0,302 en MMLU), por lo que las diferencias zero-shot a n=400 estan dentro del ruido; en cambio, la ventaja de oQ4e en PPL y KL es sistematica a lo largo de los tokens. El profesor BF16 obtuvo PPL 9,3727 frente a 9,4723 de la cuantizacion en la medicion de KL.

Rendimiento medido en servidor oMLX 0.8.5 (prompt fijo de 213 tokens con prefix caching, greedy, 256 tokens de decodificacion, 3 ejecuciones, motor VLM, MTP a profundidad fija 1):

| MTP | Mediana tok/s | Generacion tok/s (ejecuciones) |
|---|---|---|
| On | 98,935 (asistido por copia; ver nota) | 99,8 / 100,1 / 100,0 |
| Off | 87,601 | 88,7 / 88,5 / 88,6 |

El autor advierte que las ejecuciones con MTP activado pueden estar infladas por emisiones de copia en este prompt repetitivo, y que las primeras ejecuciones son el analogo limpio. Los datos crudos estan en `validation/tps_mtp.json`.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 47,6 GB en safetensors; en Apple Silicon se necesita memoria unificada suficiente para cargar el checkpoint completo mas el contexto (no se especifica un minimo exacto en la informacion disponible).
- GPU recomendadas: el formato MLX packed affine esta orientado a Apple Silicon; no se documentan GPU NVIDIA (A100, H100, RTX 4090) en la informacion proporcionada.
- Cabe en consumer GPU: no disponible para GPU dedicadas; en equipos Apple, la viabilidad depende de la memoria unificada del chip (no declarada).
- Opciones de despliegue: oMLX 0.8.5+ (runtime VLM con `model_type_override: vlm`, `trust_remote_code: true`, `mtp_enabled: true`) y mlx-lm con soporte Qwen4 MoE (linea PR #2140) y carga de shards por indice. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 98,935 tok/s con MTP y 87,601 tok/s sin MTP en el escenario descrito (prompt de 213 tokens, 256 tokens de decodificacion, motor VLM de oMLX).
- Requiere `trust_remote_code=True` tanto para el modelo como para el tokenizer, ya que el codigo de procesamiento y tokenizacion se distribuye dentro del repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-RCO-5.5bpw (este) | 57,08B reales / 35B nominales, ~3B activos | no disponible | 7,3971 | 0,0743 | Apache-2.0 | Hugging Face (mlx-lm, oMLX) |
| oQ4e-mtp (mlx-community) | no disponible | no disponible | 7,3605 | 0,0827 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B nominales, ~3B activos | no disponible | 9,3727 (profesor en la medicion de KL) | referencia | Apache-2.0 | Hugging Face |

La comparativa se limita a estas tres referencias porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos medidos. La alternativa oQ4e-mtp obtiene mejor PPL y KL, mientras que esta cuantizacion gana en top-1 de ARC-Easy; las diferencias zero-shot no son significativas segun el analisis pareado del autor.

## Limitaciones y advertencias

- Es una compresion con perdida, no un fine-tune: la cuantizacion introduce degradacion respecto al modelo base BF16 (PPL 9,4723 frente a 9,3727 del profesor en la medicion de KL).
- La carga en mlx-lm exige una build con soporte `qwen4_exp` (linea PR #2140) y carga de shards por indice; no funciona en versiones estandar sin ese soporte.
- Requiere `trust_remote_code=True` para modelo y tokenizer, ya que el repo incluye codigo personalizado (`encoding_qwen4.py`, `tokenization_qwen4.py`, `processing_qwen4.py`, `qwen4_detector.py`); esto implica ejecutar codigo de terceros.
- El autor no midio lineas base zero-shot en BF16, por lo que no reclama recuperacion ni resultados McNemar frente al modelo sin cuantizar.
- Las mediciones de tok/s con MTP activado pueden estar infladas por emisiones de copia en el prompt repetitivo empleado; deben interpretarse con cautela.
- No se declaran idiomas soportados ni longitud de contexto en la model card; las evaluaciones se realizaron a contexto 2048.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: la licencia es Apache-2.0, que permite uso comercial, pero el codigo remoto incluido debe revisarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-05, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-5.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.5bpw por defecto: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- Dataset de calibracion imatrix: https://huggingface.co/datasets/hermitdave/Qwen4-35B-A3B-imatrix
- PR de mlx-lm con soporte Qwen4 MoE (linea #2140): no disponible como URL directa en la informacion proporcionada
- Repositorio de oMLX: no disponible en la informacion proporcionada
