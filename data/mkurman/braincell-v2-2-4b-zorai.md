# mkurman/braincell-v2-2.4b-zorai

## Resumen

BrainCell v2 2.4B (`mkurman/braincell-v2-2.4b-zorai`) es un modelo de lenguaje híbrido de 2,42 mil millones de parámetros desarrollado por el usuario mkurman, construido mediante una modificación quirúrgica del modelo base Qwen3-1.7B-Base. Combina atención de tipo GQA con un camino recurrente de estado Gated-DeltaNet de 32 cabezas, convolución causal corta (`DendriticShortConv`), expertos MoE enrutados (top-2 de 4) que conviven con una ruta SwiGLU compartida, ciclos repetidos del núcleo y una pasada de corrección con readout de rango 64.

Su relevancia radica en que integra de forma nativa control de esfuerzo de razonamiento (`reasoning_effort` con niveles none/low/medium/high), ejecución estricta de esquemas de herramientas en formato Hermes y reanudación de tareas tras compactación de contexto, orientado a flujos agénticos. La ventana máxima declarada alcanza 1.048.576 posiciones con `rope_theta=40.000.000`, lo que permite despliegues de contexto muy largo en GPUs de 24 GB mediante cuantización de KV cache.

La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. El repositorio ocupa 311,3 GB, muy por encima del tamaño esperado para 2,42B parámetros, lo que sugiere la presencia de múltiples artefactos o checkpoints adicionales no detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BrainCellV2ForCausalLM (híbrida: GQA + Gated-DeltaNet recurrente + conv causal + MoE enrutado), requiere `trust_remote_code=True` |
| Parametros totales | 2.422.040.219 (2,42B) |
| Parametros activos | No disponible (MoE top-2 de 4 expertos enrutados, dim 256, más ruta SwiGLU compartida de 6.144) |
| Longitud de contexto | Hasta 1.048.576 posiciones (`rope_theta=40.000.000`); configuraciones recomendadas de 65.536, 131.072 y 262.144 |
| Tipos de cuantizacion | No disponible para pesos; KV cache soportada en `int8_per_token_head` e `int4_per_token_head` (Triton) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers), plugin vLLM v1 incluido |

## Arquitectura y entrenamiento

BrainCell v2 parte de Qwen3-1.7B-Base y le añade varias rutas computacionales. La atención mantiene GQA con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, QK-Norm, puerta de atención y residual de valor. En paralelo, un camino recurrente GatedDeltaNet de 32 cabezas × 64 de dimensión más una convolución causal depthwise con kernel 4 (`DendriticShortConv`) aporta estado recurrente. La capa feed-forward combina una ruta SwiGLU compartida de dimensión 6.144 con 4 expertos enrutados de dimensión 256, activando los 2 mejores. El bloque se ejecuta en 34 llamadas: 2 de preludio, 28 de núcleo (24 más las 2 últimas repetidas dos veces), 2 de corrección ligada con readout de rango 64 y 2 de coda. La dimensión oculta es 2.048 con vocabulario Qwen3 de 151.936 tokens compartido.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card sí indica que esta rama `main` corresponde a `Effort Best` (`mophd_v4_effort_best`), entrenada con control nativo de `reasoning_effort`, reanudación de tareas multi-formato tras compactación, ejecución estricta de esquemas de herramientas y comportamientos de investigación fundamentada y anti-diferimiento. La etiqueta de razonamiento utilizada es del tipo think (formato Qwen3).

## Capacidades

- Generación de texto y razonamiento paso a paso con control de esfuerzo (`none`, `low`, `medium`, `high`).
- Razonamiento profundo multi-paso en modo `high`, con trazas de hasta 8.192 tokens durante el entrenamiento.
- Respuesta directa sin traza de razonamiento en modo `none`, optimizada para consultas cortas y código.
- Soporte de tool calling / function calling en formato Hermes (`<tool_call>...</tool_call>`) con ejecución estricta de esquemas.
- Comportamiento agéntico: reanudación de tareas tras compactación de contexto en múltiples formatos.
- Capacidades multilingües limitadas al inglés según la model card.
- Integración con vLLM v1 mediante plugin propio, con PagedAttention, prefix caching híbrido Mamba/GDN, CUDA graphs y extracción de razonamiento Qwen3.
- Contexto extenso (hasta 1M posiciones teóricas) con configuraciones prácticas de 128K y 256K en GPUs de 24 GB.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Agentes autónomos con múltiples pasos: el modelo puede mantener trazas de razonamiento controladas con `reasoning_effort` y ejecutar llamadas a herramientas en formato Hermes, integrándose en bucles agénticos donde la reanudación tras compactación evita perder el hilo.
- Automatización de tareas de código en pipelines de CI/CD: con modo `none` y `temperature=0.0` ofrece respuestas directas para generación de funciones y parches, y con tool calling puede invocar utilidades del entorno.
- Atención al cliente multi-turno con contexto largo: los 128K–256K tokens prácticos permiten mantener historiales extensos sin truncar, siempre que el contenido esté en inglés.
- Investigación asistida con grounding: la model card menciona comportamientos anti-diferimiento y de investigación fundamentada, adecuados para asistentes que deben citar fuentes o evitar respuestas evasivas.
- Análisis de documentos extensos: la ventana de 1M posiciones permite procesar contratos, informes o bases de código completas en una sola pasada, aunque con coste de memoria elevado.
- Razonamiento científico y matemático de nivel avanzado: el modo `high` con `presence_penalty=1.2` está calibrado para prompts de ciencia de nivel doctoral y problemas de código difíciles, reduciendo bucles de auto-duda.
- Servicio de inferencia con API compatible OpenAI: el plugin vLLM expone `reasoning_content` y `content` separados, facilitando la integración con clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,8 GB solo para pesos, más KV cache y estados recurrentes; con contexto de 65.536 y `gpu-memory-utilization 0.85` cabe en GPUs de 24 GB.
- Contexto de 128K en GPUs Ampere de 24 GB (por ejemplo RTX 3090 Ti, SM86) usando `--kv-cache-dtype int8_per_token_head` con `--block-size 352` y `--max-num-seqs 2`.
- Contexto de 256K en las mismas GPUs usando `--kv-cache-dtype int4_per_token_head` con `--block-size 672` y `--max-num-seqs 2`.
- Los estados fp32 de los 4 grupos Gated-DeltaNet/conv ocupan páginas de 704 KiB; en SM86 sin FP8 KV nativo se recomienda la cuantización Triton por token-cabeza para evitar relleno de bloques de atención.
- GPU recomendadas: RTX 3090 Ti u otras Ampere de 24 GB para contexto largo; GPUs SM89+ permiten FP8 KV nativo; no se especifican requisitos para A100/H100 más allá de que cabría holgadamente.
- Despliegue recomendado con vLLM v1 (probado en 0.33.0) y `flash-linear-attention>=0.6`, mediante el plugin incluido `braincell_v2_vllm`.
- También es posible cargar con transformers usando `trust_remote_code=True` y `torch_dtype=torch.bfloat16`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BrainCell v2 2.4B | 2,42B (MoE top-2/4 + GDN) | Hasta 1.048.576 | Apache 2.0 | Híbrido con `reasoning_effort` y tool calling Hermes |
| Qwen3-1.7B-Base | 1,7B | No disponible en la información | Apache 2.0 (según base) | Modelo base del que deriva BrainCell v2 |
| Alternativas de ~2B densos | ~2B | Variable | Variable | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre BrainCell v2 y modelos de su categoría en la información disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el repositorio antes de usarlo en producción.
- El tamaño del repositorio (311,3 GB) es desproporcionado para 2,42B parámetros; puede contener checkpoints o artefactos adicionales que conviene revisar antes de descargar.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimar fiabilidad.
- En modo de razonamiento con prompts difíciles se han observado bucles de auto-duda en la traza think; la model card recomienda `presence_penalty=1.2` para mitigarlos.
- La arquitectura híbrida con estados recurrentes y plugin vLLM específico limita la portabilidad a otros motores de inferencia (llama.cpp, Ollama, TGI no están mencionados).
- El contexto máximo de 1.048.576 posiciones es teórico; en la práctica se recomiendan 128K–256K con cuantización de KV cache y `max-num-seqs 2` en GPUs de 24 GB.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B-Base y el código personalizado deben verificarse individualmente.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/mkurman/braincell-v2-2.4b-zorai
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Paper referenciado en tags: arxiv:2612.08251 (no verificado en la información disponible)
- Plugin vLLM incluido en el repositorio: `braincell_v2_vllm/` dentro del mismo repo de Hugging Face
