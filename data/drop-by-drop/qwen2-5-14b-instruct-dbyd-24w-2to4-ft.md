# Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-24W-2to4-FT

## Resumen

Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-24W-2to4-FT es una cuantizacion de precision variable (*any-precision*) del modelo Qwen2.5-14B-Instruct, desarrollada por Drop-by-Drop (autoria de Liza Babaoglu, Shuangyi Chen y Ashish Khisti). El checkpoint permite ejecutar el mismo modelo a 2, 3 o 4 bits por peso sin recuantizar, ya que las precisiones menores son prefijos de las mayores: se puede cambiar de bitwidth en tiempo de ejecucion con una llamada a `set_bits()`.

La relevancia de esta ficha radica en que combina un LLM conversacional de la familia Qwen2.5 con una tecnica de cuantizacion aditiva mediante codebooks (ICLR 2027, arXiv:2606.12876), ofreciendo un compromiso configurable entre calidad y memoria. El repo ocupa 9,7 GB e incluye pesos en safetensors compatibles con `transformers`, con licencia Apache 2.0 heredada del modelo base.

El checkpoint esta pensado para entornos donde la memoria de GPU es una restriccion variable (servidores compartidos, inferencia en consumer GPU, despliegue multi-tenant), permitiendo degradar la precision de forma controlada sin perder la posibilidad de volver a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con cuantizacion aditiva de codebooks; 24W indica 24 capas/bloques cuantizados segun la nomenclatura del autor |
| Parametros totales | 8.171.058.176 (metadatos del Hub; el modelo base Qwen2.5-14B-Instruct tiene ~14,7B en BF16, aqui almacenado en 8 bits) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha; la evaluacion de perplejidad se hace con contexto de 4096 tokens, y el modelo base Qwen2.5 soporta hasta 131.072 tokens |
| Tipos de cuantizacion | Any-precision: 2, 3 y 4 bits por peso en el mismo checkpoint (codigos de 8 bits, 4 codebooks aditivos, grupos de 8 pesos) |
| Idiomas soportados | No disponible (el modelo base Qwen2.5-Instruct es multilingue, pero la ficha no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere el codigo de carga `hf.dbyd_hf.load_dbyd` del repositorio GitHub del autor) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-14B-Instruct (arquitectura transformer densa de Qwen2) y le aplica una cuantizacion aditiva con 4 codebooks de 8 bits sobre grupos de 8 pesos. Antes de la cuantizacion se aplica una rotacion Block-Hadamard (bloque de 256, signos aleatorios) para reducir valores atipicos. La calibracion se realiza sobre el split de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens). Tras la calibracion capa por capa, se aplica un fine-tuning con objetivo KL estilo Matryoshka simultaneamente a 2 y 4 bits, lo que permite que el mismo conjunto de pesos sirva a varias precisiones anidadas.

La innovacion tecnica principal es la anidacion de bitwidths: los bits menos significativos de los codebooks aditivos pueden descartarse en inferencia, de modo que el modelo a 2 bits es un prefijo del de 3 y este del de 4. Esto evita mantener multiples checkpoints y permite ajustar la precision dinamicamente segun la carga del servidor. La metodologia se describe en el paper *Multi-Bitwidth Quantization for LLMs Using Additive Codebooks* (ICLR 2027).

No se especifican en la informacion disponible datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), mas alla de que Qwen2.5-Instruct es el punto de partida.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-14B-Instruct (no se detallan en la ficha).
- Capacidad multilingue heredada del base (idiomas no listados explicitamente en la ficha).
- Cambio dinamico de precision en inferencia (2, 3 o 4 bits por peso) sin recargar el modelo, mediante `model.set_bits(n)`.
- Compatibilidad con `transformers` y con el ecosistema Text Generation Inference / endpoints compatibles (segun tags).
- No se documentan en la ficha capacidades de tool calling, agentes, vision, audio ni thinking mode.

## Casos de uso

- Inferencia en GPU con VRAM ajustada: cargar el checkpoint a 4 bits (~4,01 bits/peso medidos) para maximizar calidad y bajar a 2 o 3 bits cuando la memoria o la concurrencia lo exijan, sin recargar pesos.
- Servidores multi-tenant con presupuesto de memoria variable: ajustar la precision por peticion o por tenant usando `set_bits()`, manteniendo un unico checkpoint en disco y en memoria.
- Despliegue en consumer GPU de gama alta (por ejemplo, 24 GB) a 2-3 bits, donde un Qwen2.5-14B en BF16 no cabria con contexto razonable.
- Evaluacion de tecnicas de cuantizacion en investigacion: el checkpoint sirve como referencia reproducible del metodo DbyD del paper ICLR 2027, con perplejidas publicadas en WikiText-2 y C4 a 2, 3 y 4 bits.
- Chat conversacional de bajo coste en produccion: usar 4 bits para calidad cercana al base y degradar a 3 bits en horas punta.
- Prototipado rapido con `transformers`: integrar el modelo en notebooks o pipelines de experimentacion mediante `load_dbyd` y el tokenizador estandar.
- Fine-tuning o adaptacion posterior: el checkpoint en safetensors puede servir de punto de partida para LoRA/QLoRA sobre el modelo cuantizado.

## Benchmarks y rendimiento

Perplejidad medida por el autor en contexto de 4096 (menor es mejor), una unica ejecucion:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5.25 | 8.95 |
| 4 | 4.01 | 5.53 | 9.23 |
| 3 | 3.01 | 6.18 | 10.00 |
| 2 | 2.00 | 7.94 | 12.52 |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K para este checkpoint; el autor remite al paper para metricas adicionales y comparaciones con metodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): ~7-8 GB a 2 bits, ~10-11 GB a 3 bits y ~13-14 GB a 4 bits para los 8.171 millones de parametros almacenados; a esto hay que sumar KV cache y activaciones (crecen con la longitud de contexto).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para maxima concurrencia y contexto largo; L40S o A6000 (48 GB) para despliegue equilibrado.
- Consumer GPU: cabe a 2-3 bits en RTX 4090 (24 GB) y 3090 (24 GB) con contexto moderado; a 4 bits tambien es viable en 24 GB si se limita el contexto y el batch.
- Opciones de despliegue: `transformers` con el codigo `hf.dbyd_hf` del repositorio GitHub del autor (requisito imprescindible para cargar el checkpoint); compatible con Text Generation Inference segun tags. No se documenta soporte en llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-DbyD-24W-2to4-FT | 8,17B almacenados (~14,7B del base en BF16) | No disponible en ficha (base: 131.072) | 2/3/4 bits any-precision | Apache 2.0 | Un solo checkpoint para varias precisiones |
| Qwen/Qwen2.5-14B-Instruct (base BF16) | ~14,7B | 131.072 | 16 bits | Apache 2.0 | Referencia de calidad; requiere ~29 GB de pesos |
| GPTQ o AWQ de Qwen2.5-14B | ~14,7B | 131.072 | 4 bits fijos | Apache 2.0 | Requieren un checkpoint distinto por precision |
| Llama-3.1-8B-Instruct | 8,03B | 131.072 | 16 bits | Llama 3.1 Community License | Menor tamano, licencia con restricciones |

No se dispone en la informacion proporcionada de comparativas oficiales de rendimiento frente a GPTQ, AWQ o modelos de otro proveedor mas alla de la remision al paper.

## Limitaciones y advertencias

- Requiere codigo de carga especifico (`hf.dbyd_hf` del repositorio GitHub del autor); no funciona con un `AutoModelForCausalLM` estandar de `transformers`.
- Riesgo de alucinacion heredado del modelo base Qwen2.5-Instruct; la cuantizacion a 2 bits incrementa notablemente la perplejidad (7,94 frente a 5,25 en WikiText-2), lo que puede degradar la fidelidad factual.
- La evaluacion publicada es de una sola ejecucion y solo con perplejidad; no hay metricas de tareas downstream (razonamiento, codigo, matematicas) en la informacion disponible.
- Idiomas soportados no declarados en la ficha; la cobertura multilingue debe verificarse empiricamente.
- Licencia Apache 2.0 sin restricciones comerciales conocidas, pero los pesos han sido modificados por cuantizacion; conviene revisar los terminos del modelo base por si hubiera condiciones adicionales.
- El tag incluye `endpoints_compatible`, pero el despliegue en infraestructura gestionada puede no soportar el formato any-precision sin el codigo del autor.
- La longitud de contexto efectiva tras la cuantizacion no esta documentada; la calibracion se hizo a 4096 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-24W-2to4-FT
- Repositorio GitHub del metodo: https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
