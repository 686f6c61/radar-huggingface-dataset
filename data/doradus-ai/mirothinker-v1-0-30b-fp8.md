# Doradus-AI/MiroThinker-v1.0-30B-FP8

## Resumen

MiroThinker-v1.0-30B-FP8 es una version cuantizada en FP8 del modelo MiroThinker-v1.0-30B, desarrollado por MiroMind-AI y publicado en Hugging Face por Doradus-AI. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) basado en la arquitectura Qwen3MoE, orientado a tareas de razonamiento agentico y deep-research. Cuenta con aproximadamente 30.532 millones de parametros totales, de los cuales se activan unos 3.300 millones por token, y soporta una longitud de contexto maxima de 262.144 tokens.

La relevancia de esta version radica en la cuantizacion FP8 dinamica (W8A8) realizada con llmcompressor 0.12.2, que reduce el tamano del modelo de aproximadamente 60 GB a unos 30 GB, permitiendo su despliegue en configuraciones de GPU mas modestas con una perdida de calidad minima y una velocidad de inferencia hasta el doble en GPUs compatibles con FP8 (Ada Lovelace, Hopper). El modelo original esta bajo licencia MIT, lo que facilita su uso comercial y su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Qwen3MoE) |
| Parametros totales | 30.532.122.624 (~30,5 B) |
| Parametros activos | ~3,3 B por token (8 de 128 expertos) |
| Longitud de contexto | 262.144 tokens (max_context_length recomendado) |
| Tipos de cuantizacion | FP8 dinamica W8A8 (pesos y activaciones E4M3); lm_head mantenido en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (quantized con compressed-tensors) |

Detalles adicionales de arquitectura: hidden size 2048, 32 cabezas de atencion, 4 cabezas KV (GQA), 48 capas, 128 expertos en total con 8 activos por token, tamano intermedio de experto MoE de 768, vocabulario de 151.936 tokens.

## Arquitectura y entrenamiento

MiroThinker-v1.0-30B-FP8 hereda la arquitectura del modelo base miromind-ai/MiroThinker-v1.0-30B: un transformer de mezcla de expertos (MoE) con 48 capas, 128 expertos y un enrutamiento que activa 8 expertos por token. La atencion utiliza GQA con 32 cabezas de consulta y 4 cabezas KV, configuracion que reduce el coste del KV cache. El vocabulario es de 151.936 tokens cubriendo unicamente ingles.

La model card disponible no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de etapas de RLHF o DPO. Si se indica que la cuantizacion FP8 se aplico mediante llmcompressor 0.12.2 con el esquema FP8_DYNAMIC sobre capas Linear, excluyendo lm_head, y que el modelo cuenta con soporte nativo para vLLM y SGLang. Se menciona un articulo arXiv (2511.11793) asociado al modelo, sin mas detalles en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas agenticas.
- Deep-research: busqueda, sintesis y razonamiento extenso sobre multiples fuentes documentales.
- Uso en flujos de agentes, segun los tags del modelo (agent, deep-research).
- Conversacion multi-turno con contexto muy largo (hasta 262.144 tokens).
- Soporte de generacion con parametros recomendados para tareas agenticas (temperature 1.0, top_p 0.95, repetition_penalty 1.05).
- Compatibilidad con la API OpenAI de vLLM y SGLang (endpoints_compatible).
- No se documenta soporte explicito de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Investigacion profunda automatizada (deep-research): el modelo puede orquestar consultas iterativas, leer documentos extensos y sintetizar conclusiones gracias a su ventana de 262.144 tokens, que permite mantener en contexto un informe completo o varios articulos largos.
- Agentes de razonamiento multi-paso: su arquitectura MoE de ~3,3 B parametros activos con 30,5 B totales le permite ejecutar cadenas de razonamiento largas con un coste computacional por token moderado, adecuado para planificacion y resolucion de tareas en pipelines agenticos.
- Analisis y resumen de documentos extensos: con hasta 262K tokens de contexto, puede procesar libros tecnicos, expedientes legales o codigos de gran extension en una sola pasada, p. ej. desde un servidor con 2x A100-40GB TP=2 para contextos de 64K.
- Construccion de asistentes conversacionales internos: el modelo funciona en modo chat con parametros recomendados para agentes, y su licencia MIT permite integrarlo en productos comerciales sin restricciones de redistribucion.
- Generacion de informes tecnicos y sintesis de research: para equipos que necesitan resumir documentacion tecnica y generar borradores estructurados combinando contexto largo con razonamiento en varias etapas.
- Procesamiento desplegado con vLLM/SGLang en infraestructura propia: el formato FP8 y la compatibilidad con compressed-tensors permiten servirlo con tensor parallelism en 2 GPUs consumer (RTX 4090 o 5090), reduciendo los costes de inferencia respecto al modelo BF16 original.
- Evaluacion comparativa de cuantizacion: para investigadores que quieran medir el impacto de FP8 dinamico (W8A8) frente al modelo base en tareas de razonamiento y agentes, dado que el autor documenta una perdida de calidad minima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos del modelo ~30 GB; KV cache FP16 con GQA (4 cabezas KV, 128 head_dim, 48 capas) de ~0,1 GB a 2K tokens hasta ~12,8 GB a 262K tokens, con un total de ~31 GB a 2K-8K y ~45 GB a 262K.
- Configuracion recomendada en consumidor: 2x RTX 4090 (24 GB) con TP=2 para ~16K de contexto y ~60 tok/s; 2x RTX 5090 (32 GB) con TP=2 para ~32K de contexto y ~80 tok/s.
- GPU de centro de datos: A100-40GB permite ~8K tokens en TP=1; 2x A100-40GB TP=2 da ~64K; A100-80GB permite ~131K; H100-80GB alcanza los 262K tokens completos con ~120 tok/s.
- Una sola RTX 4090 (24 GB) no cabe el modelo (OOM). Una sola RTX 5090 (32 GB) solo admite ~2K de contexto con `--enforce-eager` y ~1-2 tok/s; el propio autor lo desaconseja en produccion.
- Opciones de despliegue: vLLM (recomendado), SGLang, y Docker con la imagen vllm/vllm-openai:v0.11.2; Transformers solo para inspeccion.
- Latencia y throughput del autor: ~60-120 tok/s segun configuracion; en 2 GPUs consumer ~60-80 tok/s.

## Comparativa con modelos similares

No hay datos de benchmarks para comparar el rendimiento de MiroThinker-v1.0-30B-FP8 frente a alternativas de su misma categoria; la comparativa se limita a caracteristicas estructurales del modelo base.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiroThinker-v1.0-30B-FP8 | 30,5 B totales / ~3,3 B activos (MoE) | 262.144 | FP8 W8A8 dinamica | MIT | HF, vLLM, SGLang |
| miromind-ai/MiroThinker-v1.0-30B (base) | 30,5 B totales | 262.144 (segun config) | BF16 (~60 GB) | MIT | HF |
| Alternativas de ~30B MoE | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo; como todo modelo generativo, puede alucinar, especialmente en tareas de investigacion abierta sin grounding.
- Restricciones de licencia: MIT, uso comercial permitido; debe mantenerse el aviso de copyright y la atribucion al proyecto MiroMind.
- Hardware: no es viable en una RTX 4090 (OOM) y en una RTX 5090 el rendimiento es ~1-2 tok/s con `--enforce-eager`, valores inutilizables en produccion.
- La cuantizacion FP8 introduce una perdida de calidad, pequena segun el autor pero no cuantificada con benchmarks en esta informacion.
- Requiere `trust_remote_code=True` y modelo con `compressed-tensors`; el soporte en Transformers es solo para inspeccion, no para inferencia de produccion.
- Contexto efectivo recomendado de 32.768 tokens en la configuracion Docker de referencia; el maximo 262K exige hardware de 80 GB o TP=2.
- Limitada informacion de entrenamiento: no se documentan datos, dataset ni procesos de RLHF, lo que dificulta evaluar riesgos de contaminacion o sesgo.
- El uso de etiquetas think viene indicado por el autor original; conviene revisar el formato de prompt en la model card base.

## Enlaces

- Hugging Face: https://huggingface.co/Doradus-AI/MiroThinker-v1.0-30B-FP8
- Modelo base: https://huggingface.co/miromind-ai/MiroThinker-v1.0-30B
- Articulo citado: https://arxiv.org/abs/2511.11793
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
- Docker Compose de ejemplo: https://huggingface.co/Doradus-AI/MiroThinker-v1.0-30B-FP8/raw/main/docker/docker-compose.yml
- Imagen de proyecto: https://cdn-uploads.huggingface.co/production/uploads/68525b342230a897a65cc1c0/87mYQ_a-4jpnMkVR4hrgm.png
