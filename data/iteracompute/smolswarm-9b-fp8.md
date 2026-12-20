# IteraCompute/SmolSwarm-9B-FP8

## Resumen

SmolSwarm-9B-FP8 es una cuantización dinámica en FP8 E4M3 con granularidad de bloque 128×128 del modelo multimodal SmolSwarm-9B, publicado por IteraCompute sobre el checkpoint base HuggingFaceSwarms/SmolSwarm-9B. El modelo original es un VLM de 9.409.813.744 parámetros orientado a escenarios de enjambre multi-agente, con arquitectura derivada de Qwen 3.5 y capacidades de entrada imagen-texto y salida de texto.

La contribución de esta versión es la compresión del checkpoint: pasa de 17,527 GiB en BF16 a 11,091 GiB en FP8, una reducción del 36,72 %, manteniendo en BF16 nativo los subsistemas sensibles (embed_tokens, lm_head, los 333 tensores del codificador visual, las 24 puertas recurrentes Gated-DeltaNet y las normalizaciones). El SQNR medio medido de reconstrucción de pesos es de 31,5498 dB, equivalente a un RMSE del 2,646 %.

Es relevante porque habilita la inferencia de un VLM de 9B con capacidad multi-agente en una única GPU de 16 GB (RTX 4060 Ti 16G, RTX 4080 o L4) mediante vLLM o SGLang, con una ventana de contexto de 32.768 tokens configurada en los ejemplos de despliegue y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas recurrentes Gated-DeltaNet (familia Qwen 3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de despliegue de vLLM y SGLang) |
| Tipos de cuantizacion | FP8 E4M3 con weight_block_size [128, 128] y activation_scheme dynamic; existen versiones hermanas NVFP4 y MXFP4 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards) |

## Arquitectura y entrenamiento

El modelo base SmolSwarm-9B emplea una arquitectura híbrida de la familia Qwen 3.5: bloques transformer con atención estándar combinados con capas recurrentes Gated-DeltaNet, identificables por los tensores in_proj_a, in_proj_b, conv1d, A_log y dt_bias presentes en 24 módulos de estado recurrente. Incluye además un codificador visual (model.visual.*) con 333 tensores, lo que confirma su naturaleza de VLM con pipeline image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica de esta release es exclusivamente de cuantización: IteraCompute aplica FineGrainedFP8 [128×128] E4M3 dinámico sobre 200 proyecciones lineales, dejando en BF16 nativo los embeddings, la cabeza de salida, el codificador visual completo, las puertas recurrentes DeltaNet y las normas. El resultado son 6,439 GiB en FP8 y 4,652 GiB en BF16 protegido, con un SQNR medio de 31,5498 dB (mínimo 31,5388 dB) y un RMSE equivalente del 2,646 %. El checkpoint está fijado al commit 55ca9d12 del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con entrada de imagen (pipeline image-text-to-text).
- Razonamiento multimodal: el codificador visual se mantiene íntegro en BF16, por lo que la percepción de imagen no sufre degradación por cuantización.
- Coordinación multi-agente y razonamiento multi-paso, según la orientación declarada del modelo base (tags swarm y multi-agent).
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints y con los motores vLLM y SGLang, incluyendo ejecución con --trust-remote-code.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto y mantener conversaciones multi-turno dentro de una ventana de 32.768 tokens, suficiente para hilos largos con historial e imágenes adjuntas.
- Enjambres de agentes en local: su orientación multi-agent y su huella de 11,09 GiB permiten desplegar varios agentes especializados en una sola GPU de 16 GB o repartirlos entre varias consumer GPUs, coordinando tareas de razonamiento y percepción.
- Automatización de flujos documentales con imágenes: extracción y resumen de información de documentos escaneados, facturas o formularios, aprovechando el codificador visual intacto en BF16 y la salida conversacional en inglés o chino.
- Asistente de escritorio con privacidad local: integrable en aplicaciones de escritorio que requieran inferencia sin salida a la nube, gracias a que cabe en RTX 4060 Ti 16G, RTX 4080 o L4 con vLLM o SGLang.
- Evaluación de imágenes en pipelines de control de calidad: clasificación y descripción de imágenes industriales o de producto con prompts estructurados, con latencia propia de un modelo de 9B en FP8 sobre GPU de 16 GB.
- Prototipado de agentes con herramientas: aunque el soporte de tool calling no está documentado, el modelo puede integrarse como componente de percepción y razonamiento dentro de orquestadores externos que gestionen las llamadas a herramientas.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible de FP8 fine-grained con SQNR medido y script de validación (validate_artifact --format fp8), útil para comparar técnicas de cuantización en VLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento numérico son los de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Tamano BF16 original | 17,527 GiB (18,82 GB) |
| Tamano FP8 exportado | 11,091 GiB (11,91 GB), -36,72 % |
| Reparto FP8 / BF16 nativo | 6,439 GiB FP8 + 4,652 GiB BF16 protegido |
| Matrices cuantizadas | 200 proyecciones lineales en 3 shards safetensors |
| SQNR medio de reconstrucción | 31,5498 dB (mínimo 31,5388 dB) |
| RMSE equivalente | 2,646 % |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 11,091 GiB; con overhead de KV cache y activaciones, el objetivo declarado es una GPU de 16 GB con --gpu-memory-utilization 0.90.
- GPU recomendadas: RTX 4060 Ti 16G, RTX 4080 y L4 según la model card; GPUs de datacenter (A100, H100) son compatibles pero no son el objetivo de diseño.
- Cabe en consumer GPU: sí, en cualquier GPU con 16 GB o más de VRAM.
- Opciones de despliegue: vLLM (vllm serve con --max-model-len 32768 --trust-remote-code) y SGLang (launch_server con --context-length 32768). No se documentan opciones GGUF, llama.cpp ni Ollama para esta versión FP8.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Alternativas de menor huella: las versiones hermanas SmolSwarm-9B-NVFP4 y SmolSwarm-9B-MXFP4 están orientadas a GPUs de 12 a 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SmolSwarm-9B-FP8 | 9,41B | 32.768 | FP8 E4M3 [128×128] | Apache 2.0 | 11,09 GiB, SQNR 31,55 dB |
| SmolSwarm-9B (base) | 9,41B | no disponible | BF16 | Apache 2.0 | 17,53 GiB, checkpoint de referencia |
| SmolSwarm-9B-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Versión 4-bit de IteraCompute para 12-24 GB |
| SmolSwarm-9B-MXFP4 | no disponible | no disponible | OCP MXFP4 | no disponible | Versión 4-bit de IteraCompute para 12-24 GB |

No se dispone de datos de benchmarks ni de contexto de los modelos comparables más allá de lo indicado.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual del modelo base ni de esta cuantización.
- Sesgos: no disponibles en la información proporcionada.
- La cuantización FP8 introduce un error de reconstrucción de pesos del 2,646 % RMSE; aunque el SQNR es alto, no se han publicado evaluaciones de tareas posteriores a la cuantización para confirmar la ausencia de regresión en benchmarks.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base HuggingFaceSwarms/SmolSwarm-9B, del que este checkpoint es derivado.
- Requiere --trust-remote-code en vLLM, lo que implica ejecutar código del repositorio; auditar antes de desplegar en producción.
- El soporte de tool calling, modo de razonamiento y otras capacidades de agente no está documentado en la model card.
- La fecha de creación del repositorio (2026-12-20) y el contador de descargas y likes a cero indican una release muy reciente sin validación comunitaria extensa.
- La model card incluye contenido promocional del ecosistema IteraCompute (API, IteraBot) que no forma parte de las capacidades del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/SmolSwarm-9B-FP8
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Versión NVFP4: https://huggingface.co/IteraCompute/SmolSwarm-9B-NVFP4
- Versión MXFP4: https://huggingface.co/IteraCompute/SmolSwarm-9B-MXFP4
- Colección de cuantizaciones: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Plataforma IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
