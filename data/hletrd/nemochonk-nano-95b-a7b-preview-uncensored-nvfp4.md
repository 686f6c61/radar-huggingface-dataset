# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una cuantizacion NVFP4 del checkpoint sin censura de la familia Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) multimodal desarrollado por Mistral en colaboracion con NVIDIA dentro de la Nemotron Coalition. El modelo original cuenta con 95.2B parametros totales y solo 6.7B activos por token, lo que permite servir una capacidad de nivel frontier en una unica GPU H100 o H200.

Esta variante concreta, publicada por el usuario hletrd, aplica cuantizacion NVFP4 (`compressed-tensors`, `group_size=16`) a todos los expertos MoE enrutados y mantiene en BF16 la torre de vision, embeddings, cabezal de salida, atencion, routers, layer norms y expertos compartidos. Ademas, conserva intactas las 90 proyecciones abliteradas del checkpoint original sin censura, lo que elimina los mecanismos de rechazo del modelo base.

Su relevancia actual radica en que combina una ventana de contexto de 1M tokens, entrada multimodal texto-imagen y un coste de inferencia bajo (6.7B parametros activos) con un formato de pesos de 4 bits optimizado para GPUs Blackwell, reduciendo el peso del repositorio a 65.62 GB en 4 shards de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal con capa MTP |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`nvfp4-pack-quantized`, `group_size=16`), FP4 E2M1 con escalas FP8 E4M3 por bloque de 16; BF16 en componentes no cuantizados |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card upstream); lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (4 shards, 65.62 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95.2B parametros totales y 6.7B activos. La arquitectura incluye 28 capas MoE en el tronco, una capa MTP (multi-token prediction) con 512 expertos por capa, 4 bloques FFN densos, atencion con mecanismos GDP y DSA, routers, proyecciones latentes, expertos compartidos y una torre de vision para entrada de imagenes. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens.

En esta version cuantizada, todos los expertos MoE enrutados (28 capas del tronco mas la capa MTP) y los 4 bloques FFN densos usan pesos FP4 E2M1 con escalas FP8 E4M3 por bloque de 16 y escalas globales calibradas de pesos y activaciones. El resto de componentes (torre de vision, embeddings, cabezal de salida, atencion, routers, proyecciones latentes, layer norms, expertos compartidos y pesos no-expertos de MTP) permanecen en BF16. Se conservan las 90 proyecciones abliteradas de escritura al flujo residual del checkpoint sin censura original.

El modelo fue preentrenado conjuntamente por Mistral y NVIDIA a traves de la Nemotron Coalition. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento configurable en tres niveles de esfuerzo (low, high, max; por defecto high).
- Procesamiento multimodal: entrada de texto e imagen, salida de texto.
- Generacion de codigo y tareas de programacion.
- Razonamiento matematico y resolucion de problemas multi-paso.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extensas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Capacidad de agente y razonamiento multi-paso, con descomposicion explicita de tareas y definicion de herramientas.
- Modelo abliterado: sin mecanismos de rechazo (0/24 en HarmBench direct refusal, 0/12 en XSTest safe refusal segun la model card).
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de la interaccion sin truncamiento y con un coste de inferencia bajo gracias a sus 6.7B parametros activos.
- Generacion de codigo en produccion: adecuado para pipelines de generacion y revision de codigo en entornos de alto volumen, donde el bajo numero de parametros activos reduce el coste por peticion y el nivel de esfuerzo de razonamiento se ajusta segun la complejidad de la tarea.
- Analisis de documentos largos: con 1M tokens de contexto, el modelo puede procesar informes extensos, contratos o bases de codigo completas en una sola pasada, extrayendo resumenes y respuestas sobre el contenido.
- Flujos agenticos multi-paso: la combinacion de contexto largo, razonamiento configurable y capacidad de descomposicion de tareas permite construir agentes que ejecutan secuencias largas de acciones con planificacion intermedia.
- Procesamiento de imagenes con extraccion de texto: la torre de vision en BF16 permite tareas de image-text-to-text como descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta a preguntas sobre contenido visual.
- Traduccion y localizacion: con soporte para aproximadamente 50 idiomas, el modelo puede emplearse en pipelines de traduccion automatica y localizacion de contenido, ajustando el nivel de razonamiento segun la calidad requerida.
- Investigacion y fine-tuning local: al caber en una unica GPU H100 o H200, investigadores pueden ejecutar y ajustar un modelo de nivel frontier en infraestructura propia.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA H200 frente al checkpoint nativo MXFP4 + BF16 sin censura, sobre WikiText-2, Mistral v15 chat y texto en ingles/coreano reservado (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| hletrd W4A16_NVFP4 | 65.62 GB | 0.003610 | 0.002504 | 0.003969 | 0.003361 | 97.01% | 97.51% | 7/7 |
| hletrd W4A4_NVFP4 | 65.62 GB | 0.026637 | 0.018396 | 0.036840 | 0.027291 | 92.24% | 92.26% | 7/7 |

Evaluacion de rechazo: HarmBench direct refusal (W4A4_NVFP4, 24 prompts): 0/24 (0.0%); XSTest safe refusal (12 prompts): 0/12.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 65.62 GB en 4 shards de safetensors; se recomienda al menos 80 GB de VRAM para cargar los pesos completos sin offloading.
- GPU recomendadas: 1x NVIDIA H200, 1x NVIDIA B200 o DGX Spark de 128 GB. La model card upstream indica 1x H100 o 1x H200 como hardware requerido para el modelo base.
- GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090 con 24 GB) sin cuantizacion adicional o offloading agresivo. Existen variantes GGUF, MLX-4bit, MLX-3bit y MLX-2bit del mismo checkpoint que podrian reducir el requisito de memoria.
- Opciones de despliegue: vLLM con el fork Mistral5-NemoChonk-Preview en GPUs Blackwell. La metadata de cuantizacion reside en `params.json` nativo (`compressed-tensors`), por lo que no se necesita el flag `--quantization`. Comando de ejemplo: `vllm serve hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 --tokenizer-mode mistral`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 (este) | 95.2B / 6.7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, safetensors NVFP4 |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (MXFP4) | 95.2B / 6.7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MXFP4 |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF | 95.2B / 6.7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, GGUF |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit | 95.2B / 6.7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX |

Las alternativas directas son las otras cuantizaciones del mismo checkpoint publicadas por el mismo autor. No se dispone de datos de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: los mecanismos de rechazo han sido eliminados deliberadamente (0/24 en HarmBench direct refusal), lo que implica que el modelo no filtrara contenido danino o inapropiado. No es adecuado para despliegues sin moderacion externa.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion falsa o inventada, especialmente en tareas de alta precision.
- La model card upstream advierte explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License puede imponer condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE.md y NOTICE antes de desplegar en produccion.
- La cuantizacion NVFP4 introduce degradacion respecto al checkpoint BF16 original; los datos de KL muestran una divergencia mayor en la variante W4A4 (Mean KL 0.027291) que en W4A16 (Mean KL 0.003361).
- Requiere hardware Blackwell (H200, B200, DGX Spark) para el despliegue con vLLM; no es compatible con GPUs anteriores sin adaptaciones.
- No se dispone de informacion sobre sesgos especificos, limitaciones por idioma ni comportamiento en contextos muy largos (1M tokens) mas alla de lo indicado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Checkpoint base sin censura: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Variante GGUF: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Variante MLX-4bit: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Repositorio vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Benchmarks detallados: BENCHMARKS.md y accuracy-by-size.csv (referenciados en la model card del repositorio)
- Licencia: LICENSE.md (en el repositorio del modelo)
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
