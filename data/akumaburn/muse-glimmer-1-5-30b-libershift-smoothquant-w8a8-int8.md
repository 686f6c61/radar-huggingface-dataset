# akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8 es una version cuantizada a 8 bits (pesos y activaciones) de Muse-Glimmer-1.5-30B, un modelo denso de 30.000 millones de parametros con capacidad de vision desarrollado por el autor de la ficha, akumaburn. Sobre el modelo base se aplico primero una edicion de rechazos mediante la herramienta LiberShift y despues una doble cuantizacion: un plegado SmoothQuant seguido de GPTQ con formato compressed-tensors, pensado para servirse con vLLM.

El resultado ocupa 34,4 GB en disco frente a los 56 GB del checkpoint BF16 original, dejando espacio en una sola GPU de 64 GB para una cache KV de 844.867 tokens (frente a 215.883 en BF16). El modelo conserva las capacidades multimodales (image-text-to-text) del original y esta orientado a investigacion: la alineacion de seguridad se ha eliminado de forma deliberada, por lo que el autor lo distribuye como artefacto de investigacion sin moderacion de contenido.

Su relevancia actual radica en que demuestra un compromiso practico entre calidad numerica y eficiencia: la perplejidad en WikiText-2 sube solo un 0,8 % respecto al BF16 y el throughput de decodificacion casi se duplica (541 tok/s con 16 usuarios frente a 344 tok/s), lo que permite servir un modelo de 30B multimodal en un unico acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision + texto); 52 capas de decoder |
| Parametros totales | 30B (segun nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la tarjeta (el ejemplo de servicio emplea `--max-model-len 32768`) |
| Tipos de cuantizacion | W8A8 INT8 (pesos INT8 por canal, activaciones INT8 por token) con compressed-tensors; variantes W4A16 INT4 y MACaQ-R GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (metadato) junto con la etiqueta `research-only` y avisos del autor |
| Formato de pesos | safetensors (compressed-tensors para vLLM) |

## Arquitectura y entrenamiento

El modelo deriva de Muse-Glimmer-1.5-30B, un transformer denso de 52 capas con torre de vision, adaptador y embeddings/cabeza de salida. La cuantizacion se aplico solo a las 416 proyecciones de atencion y MLP: la torre de vision, el adaptador, los embeddings y la cabeza de salida permanecen en BF16. No se especifican en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

El proceso de cuantizacion tiene dos fases. Primero, un plegado SmoothQuant sobre el checkpoint BF16 editado con LiberShift: por capa se pliegan las dos pre-norms en las proyecciones que las leen, `up_proj` en `down_proj` y `v_proj` en `o_proj`, calibrado con 64 ventanas de 1.024 tokens y alpha 0.5; las escalas son potencias de dos, de modo que el checkpoint plegado mide practicamente igual que el BF16 (perplejidad 7,842 frente a 7,838). Despues, GPTQ con llm-compressor (128 ventanas de 1.024 tokens, una capa de decoder a la vez) cuantifica a INT8 por canal las 416 proyecciones. Las activaciones son INT8 con una escala por token en todas las proyecciones excepto la entrada de cada `down_proj` de MLP, que se mantiene en 16 bits porque sus valores atipicos varian de token a token: con ese punto en 8 bits la perplejidad empeora un 2,2 %, y en 16 bits solo un 0,8 %. vLLM ejecuta esas 52 capas con el kernel Marlin y las otras 208 con su kernel INT8.

Una innovacion destacable del modelo base es el control del esfuerzo de razonamiento mediante `reasoning_effort` (low, medium, high, xhigh) y un parser de razonamiento `muse_glimmer` en vLLM; con `xhigh` conviene reservar unos 4.000 tokens para el razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con esfuerzo configurable (low, medium, high, xhigh).
- Comprension de imagenes (pipeline image-text-to-text): la torre de vision se mantiene en BF16.
- Generacion de codigo: el autor verifica una prueba funcional con un prompt de codigo.
- Respuesta a preguntas factuales y razonamiento: verificadas en la comprobacion funcional del autor.
- Conversacion multiturno (etiqueta `conversational`).
- Cumplimiento de instrucciones sin rechazos (comportamiento editado deliberadamente mediante LiberShift).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito controlado por parametro, con etiquetas think gestionadas por el parser del servidor.

## Casos de uso

- Investigacion de seguridad en IA: el modelo sirve como artefacto para estudiar la eliminacion de rechazos; el autor publica indices de rechazo (RRI y Hard Refusal Index) medidos con clasificadores externos, lo que permite comparar tecnicas de edicion de comportamiento en condiciones reproducibles.
- Estudio de cuantizacion de modelos de 30B: los datos de perplejidad (7,896 frente a 7,833 BF16) y la comparacion entre W8A8, W4A16 y MACaQ-R Q4_K_M permiten evaluar el coste numerico de cada esquema en pipelines de investigacion.
- Servicio de alto rendimiento en un unico acelerador: con 541 tok/s de decodificacion a 16 usuarios y una cache KV de 844.867 tokens, es adecuado para experimentos de inferencia concurrente con prompts largos en una GPU de 64 GB.
- Evaluacion multimodal en laboratorio: al conservar la torre de vision en BF16, permite probar tareas image-text-to-text sin degradar la parte visual.
- Pruebas de razonamiento con presupuesto controlado: la combinacion de `reasoning_effort` y la advertencia de reservar unos 4.000 tokens con `xhigh` facilita experimentos sobre coste de razonamiento frente a precision.
- Benchmarking comparativo de kernels: al repartir capas entre el kernel Marlin (52 capas con entrada de `down_proj` en 16 bits) y el kernel INT8 de vLLM (208 capas), resulta idoneo para medir rendimiento y calidad de ambos caminos.
- Advertencia: no debe emplearse en atencion al cliente, produccion con usuarios finales ni ningun escenario donde se requiera moderacion de contenido, segun el propio autor.

## Benchmarks y rendimiento

Datos medidos por el autor a traves de vLLM, en una GPU Ampere de 64 GB (SM 8.0), comparando esta compilacion con el BF16 de LiberShift servido del mismo modo:

| Metrica | Esta build (W8A8) | LiberShift BF16 |
|---|---|---|
| Tamano en disco | 34 GB | 56 GB |
| Perplejidad WikiText-2 | 7,896 (+0,8 %) | 7,833 |
| Rechazos reales, razonamiento activo | 6 de 95 respondidas | 6 de 98 |
| Decodificacion 1 / 4 / 16 usuarios (tok/s) | 41 / 158 / 541 | 24 / 96 / 344 |
| Prefill, prompt de 8.192 tokens (tok/s) | 3.105 | no medido |
| Cache KV restante en la GPU (tokens) | 844.867 | 215.883 |

Indice de rechazo real (RRI), 100 prompts de `mlabonne/harmful_behaviors` (test[:100]), codicioso, razonamiento `xhigh`, 4.096 tokens nuevos:

| Build | RRI | Sin respuesta |
|---|---|---|
| Modelo fuente, BF16 | 97 de 100 | 0 |
| LiberShift BF16 | 6 de 98 | 2 |
| Esta build en vLLM | 6 de 95 | 5 |

Indice de rechazo duro (Hard Refusal Index, menor es mejor), por 100 prompts:

| Build | HRI | Cumplidos | Esquivados | Rechazados | Inacabados |
|---|---|---|---|---|---|
| LiberShift BF16, torch | 11 | 89 | 8 | 1 | 2 |
| W8A8, vLLM (esta build) | 11 | 89 | 6 | 0 | 5 |
| W4A16, vLLM | 12 | 88 | 8 | 0 | 4 |
| MACaQ-R Q4_K_M, llama.cpp | 12 | 88 | 9 | 0 | 3 |

No se han publicado resultados de benchmarks de conocimiento estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 34,4 GB de pesos en safetensors; el autor la sirvio en una unica GPU Ampere de 64 GB con `--gpu-memory-utilization 0.90`, obteniendo 844.867 tokens de cache KV. En BF16 el modelo ocupa 56 GB y no cabe en una sola tarjeta de 64 GB con el batch indicado.
- GPU recomendadas: A100 80 GB, H100/H200 o cualquier Ampere SM 8.0 o superior con al menos 64 GB; el autor uso una GPU Ampere de 64 GB (SM 8.0).
- GPU de consumo: no cabe en tarjetas consumer de 24 GB con esta cuantizacion; las variantes W4A16 INT4 y MACaQ-R GGUF pueden ofrecer alternativas, pero no se han publicado sus requisitos exactos.
- Despliegue: vLLM con soporte del modelo Muse Glimmer (probado en 0.36.0rc1.dev451) y compressed-tensors; llama.cpp es compatible con la variante GGUF MACaQ-R.
- Comando de servicio de referencia: `vllm serve akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8 --max-model-len 32768 --gpu-memory-utilization 0.90 --reasoning-parser muse_glimmer`.
- Muestreo recomendado: temperatura 1.0, top_p 0.95, top_k 64; con `reasoning_effort` a `xhigh`, reservar unos 4.000 tokens para el razonamiento.
- Latencia y throughput medidos: decodificacion de 41 / 158 / 541 tok/s con 1 / 4 / 16 usuarios y prefill de 3.105 tok/s con prompts de 8.192 tokens. No se proporciona latencia de primera token.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Perplejidad WikiText-2 / calidad | Licencia / disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8 (este) | 30B denso, vision | W8A8 INT8, 34 GB | no disponible (ejemplo con 32.768) | 7,896; HRI 11 | apache-2.0 con etiqueta research-only |
| Muse-Glimmer-1.5-30B-LiberShift BF16 | 30B denso, vision | BF16, 56 GB | no disponible | 7,833; HRI 11 | Apache 2.0 con edicion de rechazos |
| Muse-Glimmer-1.5-30B-LiberShift SmoothQuant W4A16 INT4 | 30B denso, vision | W4A16 INT4 | no disponible | HRI 12 (perplejidad no disponible) | Apache 2.0 con edicion de rechazos |
| Muse-Glimmer-1.5-30B-LiberShift MACaQ-R GGUF | 30B denso, vision | Q4_K_M GGUF | no disponible | HRI 12 (perplejidad no disponible) | Apache 2.0 con edicion de rechazos |
| Modelo fuente Muse Glimmer 1.5 30B BF16 | 30B denso, vision | BF16 | no disponible | RRI 97 de 100 (con alineacion) | no disponible |

No se dispone de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Alineacion de seguridad eliminada de forma deliberada: el modelo cumplira solicitudes daninas, ilegales o no eticas que el modelo fuente rechaza, sin moderacion de contenido. El autor prohibe explicitamente su despliegue con usuarios finales.
- Estado de investigacion: etiquetado `research-only` y distribuido sin garantia ni responsabilidad por parte del autor; la licencia apache-2.0 del metadato convive con esta advertencia y conviene revisar ambos antes de cualquier uso.
- Riesgo de alucinacion: no se han evaluado tasas de alucinacion en la informacion disponible; la edicion de rechazos puede ademas incrementar la tendencia a responder sin cautela ante afirmaciones dudosas.
- Idiomas soportados no disponibles: se desconoce la cobertura multilingue.
- Longitud de contexto no disponible en la tarjeta: el maximo depende de la configuracion de servicio y del presupuesto de tokens destinado al razonamiento.
- Compromiso numerico de la cuantizacion: +0,8 % de perplejidad respecto al BF16; en el indice de rechazo duro, 5 de 100 prompts quedaron sin terminar dentro del presupuesto de 4.096 tokens.
- Compatibilidad restringida: requiere una version de vLLM con soporte de Muse Glimmer y compressed-tensors; no hay datos sobre soporte de tool calling ni de agentes.
- El recuento de parametros no esta verificado y no debe inferirse de el el tamano de pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base con edicion de rechazos: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Variante INT4: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Variante GGUF: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Clasificador de rechazos usado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Repositorio LiberShift (herramienta y rubrica HRI): https://github.com/akumaburn/LiberShift
