# ChukarAI/Qwen3.5-4B-JAX-TPU

## Resumen

Qwen3.5-4B-JAX-TPU es un port de inferencia en JAX/XLA del modelo Qwen/Qwen3.5-4B, desarrollado por ChukarAI y publicado en su version v1.1.0. No se trata de un modelo nuevo con pesos propios: el repositorio de Hugging Face contiene unicamente la model card, mientras que los pesos se cargan en streaming directamente del checkpoint original de Qwen (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). El objetivo del proyecto es ofrecer una implementacion independiente y verificable del forward pass en TPU v5e-8, sin dependencia de PyTorch en la ruta de inferencia.

El modelo base es un decoder hibrido de 4B parametros con 32 capas, de las cuales 24 son Gated DeltaNet y 8 son atencion completa (una capa de atencion completa cada cuatro capas). Emplea hidden size 2560, FFN de 9216, vocabulario de 248.320 tokens y head dim de 256, con `lm_head` atado. El port carga exclusivamente la ruta de texto (426 tensores, 8,41 GB en BF16), excluyendo tensores visuales y de MTP.

La relevancia del proyecto es de nicho pero tecnica: demuestra paridad numerica entre una implementacion JAX/XLA sobre TPU y la referencia, con metricas reproducibles de latencia y memoria. Esta orientado a investigadores y desarrolladores que quieran ejecutar el modelo en TPU (Kaggle gratuito, Google Cloud TPU VM o Colab) sin depender del stack CUDA/PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa (32 total) |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (limite del port documentado) |
| Tipos de cuantizacion | BF16 para pesos almacenados, FP32 para activaciones |
| Idiomas soportados | en, eo, fa, de, fr, zh, ja, ko, it, es, ru, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cargados en streaming desde el checkpoint de Qwen) |

Otros datos tecnicos: hidden size 2560, FFN 9216, vocab 248.320, head dim 256, `lm_head` atado, 426 tensores de texto (8,41 GB BF16), HBM de malla tras carga 10,29 GB con TP=8, TP validado = 8.

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet con capas de atencion completa en una proporcion de 3:1, lo que reduce el coste computacional y de memoria del contexto largo frente a un transformer de atencion completa puro. El port de ChukarAI reimplementa el forward pass en JAX/XLA para TPU v5e-8, con sharding por tensor paralelo (TP=8) sobre 8 chips de 16,9 GB de HBM cada uno.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento del modelo base; esos datos corresponden a la model card original de Qwen y no se incluyen en la informacion disponible. La innovacion tecnica destacable del port es la verificacion de paridad: se comparan logits de la ultima posicion contra una referencia pregenerada, con informes de validacion, logits de referencia y sumas SHA256 alojados en el dataset `ChukarAI/qwen-hybrid-jax-tpu-benchmarks`. La carga se hace en streaming, sin materializar el checkpoint completo en host.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (batch size 1).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-4B (no verificados de forma independiente en este port).
- Capacidades multilingues: 12 idiomas declarados (incluye espanol, ingles, persian, esperanto, aleman, frances, chino, japones, coreano, italiano, ruso e hindi).
- Inferencia en TPU v5e-8 mediante JAX/XLA, sin GPU ni PyTorch en la ruta de forward.
- Aceptacion de generacion sobre 6 prompts incluida en el run de validacion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible; el port excluye explicitamente los tensores visuales y de MTP.

## Casos de uso

- Verificacion de paridad de implementaciones: investigadores que reimplementan modelos en frameworks alternativos pueden usar este port como referencia reproducible para comparar logits contra el checkpoint original.
- Ejecucion en TPU gratuita: el modelo cabe en Kaggle TPU v5e-8 y, segun los picos publicados (5,09 GB de HBM), en el TPU v2-8 de Colab (8 GB por core), lo que permite experimentar sin GPU.
- Investigacion sobre arquitecturas hibridas: el modelo permite estudiar el comportamiento de capas Gated DeltaNet combinadas con atencion completa en un entorno JAX/XLA.
- Prototipado de pipelines de generacion de texto en JAX: util para equipos cuyo stack ya es JAX y quieren evitar la dependencia de PyTorch.
- Benchmarking de hardware TPU: las metricas de prefill y decode publicadas sirven como linea base para comparar configuraciones de malla y versiones de libtpu.
- Docencia y experimentacion con modelos de 4B: el coste de acceso (TPU gratuita) y el tamano contenido lo hacen adecuado para entornos academicos.
- Evaluacion multilingue controlada: permite generar texto en los 12 idiomas declarados para tareas de analisis linguistico, siempre en modo greedy y contexto corto.

## Benchmarks y rendimiento

Los datos publicados corresponden a metricas de rendimiento del port, no a benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.), que no se incluyen en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tiempo de carga | ~3,911 s |
| RSS pico en host | ~12,072 GB |
| HBM pico | ~5,086 GB |
| Prefill BF16 (512 tokens) | 64,81 ms |
| Prefill BF16 (1024 tokens) | 125,45 ms |
| Decode BF16 en caliente | 8,85 ms/token |
| Configuracion | batch 1, greedy, TP=8, BF16 pesos / FP32 activaciones |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: TPU v5e-8 (8 chips, 16,9 GB HBM por chip). TP validado = 8.
- HBM pico medido: ~5,09 GB; HBM de malla tras carga: 10,29 GB.
- Memoria host: ~12,07 GB de RSS pico durante la carga en streaming.
- GPU: no se requiere GPU en ninguna parte del pipeline; no hay datos de rendimiento en GPU.
- Consumer GPU: no aplica segun la documentacion; el port esta disenado para TPU.
- Despliegue: CLI `run_tpu.py` del release v1.1.0 de GitHub; requiere un stack JAX/jaxlib/libtpu coincidente con la imagen. En Kaggle basta anadir `safetensors` con `--no-deps`.
- Alternativas de ejecucion: Kaggle TPU v5e-8 (gratuito, ruta verificada), Google Cloud TPU VM propia, y Colab TPU v2-8 (inferido de los picos, no verificado).
- Latencia: prefill de 64,81 ms para 512 tokens y 125,45 ms para 1024 tokens; decode de 8,85 ms/token en caliente.
- Throughput: no disponible (solo batch 1, greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Framework / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-JAX-TPU (este) | 4B | 4096 (port) | JAX/XLA en TPU v5e-8 | apache-2.0 | Card en HF; codigo en GitHub v1.1.0 |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible en la informacion | PyTorch, GPU/CPU | apache-2.0 | Pesos en Hugging Face |
| ChukarAI/Qwen3.8-27B-JAX-TPU | 27B | no disponible | JAX/XLA en TPU | no disponible | Card en HF; mismo autor |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: solo batch size 1, solo decodificacion greedy, solo texto, contexto maximo de 4096 tokens. No hay soporte de sampling ni de batch mayor que 1.
- El repositorio de Hugging Face no contiene pesos: solo la model card. Los pesos se cargan del checkpoint de Qwen, por lo que la disponibilidad depende del repositorio upstream.
- El port excluye tensores visuales y de MTP, de modo que las capacidades multimodales del modelo base no estan disponibles.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; se heredan los del modelo base Qwen3.5-4B.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Qwen antes de desplegar en produccion.
- Requiere un stack JAX/jaxlib/libtpu exactamente coincidente con la imagen; reinstalar o actualizar estas librerias puede romper la ejecucion.
- La ruta de Colab TPU v2-8 es una inferencia a partir de los picos de memoria, no una configuracion verificada.
- No hay validacion publicada de calidad de generacion mas alla de 6 prompts de aceptacion y la comparacion de logits.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (model card): https://huggingface.co/ChukarAI/Qwen3.5-4B-JAX-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GitHub release v1.1.0: https://github.com/ChukarAI/qwen3.8-27b-jax-tpu/releases/tag/v1.1.0
- Dataset de benchmarks y validacion: https://huggingface.co/datasets/ChukarAI/qwen-hybrid-jax-tpu-benchmarks
- Model card del port de 27B (referencia de patron de carga y generacion): https://huggingface.co/ChukarAI/Qwen3.8-27B-JAX-TPU
