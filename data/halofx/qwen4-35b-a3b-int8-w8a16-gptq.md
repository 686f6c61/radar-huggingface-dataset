# halofx/Qwen4-35B-A3B-INT8-W8A16-GPTQ

## Resumen

Qwen4-35B-A3B-INT8-W8A16-GPTQ es una cuantizacion INT8 del modelo multimodal Qwen4-35B-A3B, desarrollado por el usuario halofx sobre el modelo base de Qwen. Se trata de una variante de pesos comprimidos en formato W8A16 (pesos INT8, activaciones BF16) generada con llm-compressor y el modificador GPTQModifier, pensada para servir el modelo con vLLM sobre GPUs NVIDIA Ampere (A100) o superiores mediante kernels Marlin. El objetivo es reducir la huella de memoria del modelo base sin degradar en exceso la calidad, manteniendo ciertos componentes criticos en BF16.

El modelo base es un transformer de tipo MoE (mixture of experts) con pipeline image-text-to-text, es decir, capaz de procesar imagenes y texto. El nombre comercial indica 35B de parametros totales con 3B activos por token, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros, discrepancia habitual cuando se incluyen capas de vision, embeddings y componentes auxiliares. La cuantizacion preserva en BF16 el encoder visual, los routers de los expertos, la cabeza de salida, el modulo de prediccion multi-token, las hiperconexiones, el indexador de atencion dispersa QSA y los embeddings N-gram por capa.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de gran contexto (hasta 262.144 tokens segun el ejemplo de servicio) en hardware mas modesto que el requerido por los pesos completos, con licencia Apache 2.0 y compatibilidad con el stack de vLLM. Es una publicacion reciente (diciembre de 2026) sin descargas ni likes registrados, por lo que debe tratarse como un artefacto experimental de cuantizacion mas que como un modelo ampliamente validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion dispersa QSA, hiperconexiones y prediccion multi-token |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el nombre comercial A3B; no confirmado en la model card) |
| Longitud de contexto | Hasta 262.144 tokens en el ejemplo de servicio con vLLM (no confirmado como maximo oficial del modelo base) |
| Tipos de cuantizacion | INT8 W8A16 (pesos INT8, activaciones BF16) con GPTQModifier; componentes criticos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con formato compressed-tensors (INT8 + BF16 mixto) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer de mezcla de expertos (MoE) con componentes multimodales. La model card de esta cuantizacion revela varios elementos estructurales: un encoder visual (prefijo `visual.*`), routers y puertas de expertos (`mlp.gate`, `mlp.shared_expert_gate`), un modulo de prediccion multi-token (`mtp.*`), hiperconexiones (`hyper_connection.*`), un indexador de atencion dispersa QSA (`indexer.index_qk_proj`) y embeddings N-gram por capa (`ple.*`). Esta combinacion sugiere una arquitectura hibrida con mecanismos de eficiencia en atencion y representacion, aunque la model card no detalla la composicion exacta de capas ni el numero de expertos.

El proceso de cuantizacion utiliza GPTQModifier con esquema W8A16 y `dampening_frac=0.01`, calibrado sobre 256 muestras de HuggingFaceH4/ultrachat_200k con longitud maxima de secuencia de 2048 tokens. Los componentes preservados en BF16 son el `lm_head`, los routers y puertas de los expertos, el encoder visual, el modulo MTP, las hiperconexiones, el indexador QSA y los embeddings PLE. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entrada de imagenes junto con texto.
- Procesamiento de contexto largo: el ejemplo de servicio configura `--max-model-len 262144`, lo que sugiere capacidad para conversaciones y documentos extensos.
- Tool calling y function calling: el ejemplo de vLLM incluye `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`, lo que indica soporte de llamadas a herramientas.
- Razonamiento multi-paso: el flag `--reasoning-parser qwen3` sugiere soporte de modo de razonamiento con etiquetas think.
- Capacidades de codigo: el parser de tool calling `qwen3_coder` apunta a un uso orientado a tareas de programacion.
- Prediccion multi-token (MTP): componente preservado en BF16, habitualmente asociado a decodificacion especulativa o generacion acelerada.
- Atencion dispersa QSA: mecanismo de eficiencia en atencion preservado en BF16.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) y contexto largo gracias a la ventana de hasta 262.144 tokens configurada en vLLM, lo que permite mantener historiales extensos sin truncar.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre documentos escaneados, graficos o diagramas combinando el encoder visual con el contexto largo para procesar informes completos en una sola pasada.
- Generacion de codigo en produccion: el soporte de tool calling con parser `qwen3_coder` permite integrar el modelo en pipelines de CI/CD o asistentes de IDE que invocan funciones externas y ejecutan comandos.
- Agentes autonomos multi-paso: el modo de razonamiento (parser `qwen3`) y el tool calling habilitan bucles de planificacion y ejecucion con llamadas a APIs, adecuados para tareas de automatizacion de flujos.
- Despliegue en infraestructura A100: al estar optimizado para kernels Marlin de vLLM en Ampere y superiores, encaja en clusters con A100 para servir un modelo multimodal MoE con tensor parallelism de 2 GPUs.
- Procesamiento por lotes de imagenes y texto: la cuantizacion INT8 reduce la memoria frente a BF16, lo que facilita el batching en entornos con VRAM limitada para tareas de clasificacion o descripcion de imagenes a escala.
- Prototipado de asistentes con contexto largo: investigadores pueden experimentar con ventanas de 262.144 tokens sin necesidad de hardware de gama alta, usando la version cuantizada como aproximacion al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 80,6 GB, por lo que la inferencia en INT8 W8A16 requiere al menos ese orden de magnitud de memoria, repartible entre GPUs mediante tensor parallelism.
- GPUs recomendadas: NVIDIA A100 (Ampere) o superiores, segun la model card, que menciona explicitamente optimizacion para Ampere y kernels Marlin de vLLM. El ejemplo de servicio usa `--tensor-parallel-size 2`.
- Cabe en GPU consumer: no de forma individual; el tamano del repo (80,6 GB) excede la VRAM de cualquier GPU consumer actual, aunque podria repartirse entre varias GPUs de gama alta con suficiente VRAM agregada.
- Opciones de despliegue: vLLM (probado con la imagen `vllm/vllm-openai:qwen4`), con flags `--dtype bfloat16`, `--enable-chunked-prefill`, `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`. No se mencionan otros motores como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-INT8-W8A16-GPTQ (este) | 56,8B reales (35B nominales, 3B activos) | Hasta 262.144 en config vLLM | INT8 W8A16 GPTQ | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos alternativos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Artefacto experimental: la publicacion registra 0 descargas y 0 likes, sin validacion independiente por parte de la comunidad.
- Discrepancia de parametros: el recuento real de safetensors (56,8B) difiere del nominal del nombre (35B), lo que puede afectar a las estimaciones de memoria y a la planificacion de despliegue.
- Degradacion por cuantizacion: aunque se preservan componentes criticos en BF16, la cuantizacion INT8 de los pesos puede introducir perdida de calidad frente al modelo base, no cuantificada en la informacion disponible.
- Dependencia de vLLM y kernels Marlin: el modelo esta optimizado para vLLM en Ampere o superior; su uso en otros motores o GPUs mas antiguas no esta documentado.
- Contexto maximo no confirmado: los 262.144 tokens aparecen en el ejemplo de servicio, no como especificacion oficial del modelo base.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica, lo que impide garantizar calidad en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- Sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion de un modelo de terceros conviene verificar los terminos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halofx/Qwen4-35B-A3B-INT8-W8A16-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
