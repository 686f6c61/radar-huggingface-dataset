# hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen
Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una versión cuantizada del modelo Mistral Ministral-3-14B-Instruct-2512-BF16, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La publicación corre a cargo de hletrd, un tercero que redistribuye el trabajo de cuantización de Xylolabs, autor del toolchain tensix-bfp-gptq. El objetivo es ofrecer los pesos en formatos de bloque de coma flotante (BFP4 y BFP8) que las NPU de Tenstorrent pueden consumir directamente mediante tt-metal y ttnn, evitando la conversión en tiempo de ejecución.

El modelo base es un transformer decoder-only de 13.506 millones de parámetros (13,5B) con licencia Apache 2.0, entrenado para instrucciones y conversación multilingüe en once idiomas. Esta variante conserva las capacidades de texto del original, pero elimina deliberadamente la torre de visión y su proyector, por lo que solo procesa texto. La cuantización se aplica de forma selectiva: en la carpeta BFP4, las capas MLP usan bfloat4_b mientras que la atención se mantiene en bfloat8_b y el resto en bf16; en la carpeta BFP8, tanto atención como MLP usan bfloat8_b.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de pesos preempaquetados para hardware no-GPU. Frente a las cuantizaciones GGUF o GPTQ orientadas a GPU, aquí el formato de destino son los bloques BFP nativos de Tensix, con métricas de fidelidad (KL divergence) reportadas frente al modelo BF16 de referencia. El repositorio ocupa 51,4 GB e incluye dos exportaciones empaquetadas de 10,576 GB y 15,609 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-3-14B-Instruct-2512) |
| Parametros totales | 13.506.073.600 (13,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP8 (atención y MLP bfloat8_b, resto bf16); también disponible en bf16 (modelo base) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json, quant8.json e índice de shards) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Ministral-3-14B-Instruct-2512 de Mistral, un transformer decoder-only denso de 13,5B parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base, ya que la model card de esta variante no los detalla. Lo que sí se documenta es el proceso de cuantización: se aplica block floating point (BFP) sobre los pesos, con granularidad por bloque y formatos bfloat4_b y bfloat8_b propios de tt-metal. La cuantización es selectiva por módulo: en la variante BFP4, las proyecciones MLP (gate, up, down) se llevan a 4 bits de bloque, la atención (qkv y output) a 8 bits de bloque, y el resto de parámetros permanece en bf16.

La innovación técnica clave es la preservación de la fidelidad medida en divergencia KL. La variante BFP4 reporta una KL media de 0,01849 respecto al BF16, mientras que la BFP8 baja a 0,00046, calculadas sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. El límite de aceptación declarado es 1,5 veces la KL de referencia de una cuantización Q4_K_M. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip de valores en la NPU, y requiere tt-metal v0.81.1 con la opción `--use_hf_rope` para tt-transformers.

## Capacidades
- Generación de texto conversacional y seguimiento de instrucciones, heredado del modelo Instruct base.
- Razonamiento multi-turno y respuesta a preguntas en once idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Generación de código y matemáticas, aunque no se documentan benchmarks específicos en esta variante.
- Ejecución nativa sobre NPU Tenstorrent Tensix mediante tt-metal y ttnn, con layouts TILE_LAYOUT y memoria DRAM.
- Compatibilidad con transformers para inferencia en GPU/CPU usando los pesos cuantizados como safetensors (conversión a bfloat16 en carga).
- No incluye visión: la torre visual y el proyector fueron eliminados explícitamente en esta exportación.
- No se documenta soporte de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso
- Inferencia en hardware Tenstorrent: despliegue del modelo en aceleradores Wormhole o Blackhole usando tt-metal v0.81.1 y tt-transformers, aprovechando los formatos BFP nativos para evitar conversiones en runtime. Es el caso principal para el que se publican estos pesos.
- Servicio de chat multilingüe en infraestructura no-GPU: atención a usuarios en once idiomas sobre nodos Tensix, útil en entornos donde no se dispone de GPUs NVIDIA pero sí de aceleradores Tenstorrent.
- Evaluación de fidelidad de cuantización: uso de las dos carpetas (BFP4 y BFP8) para comparar el impacto de la precisión en tareas downstream, con la KL reportada como referencia objetiva.
- Prototipado de pipelines de generación de texto en transformers: carga de los safetensors con `AutoModelForCausalLM` y `dtype="bfloat16"` para validar prompts y plantillas de chat antes de portar a la NPU.
- Investigación en cuantización block floating point: reproducción de los scripts `pack_tensix.py` y `verify_grid.py` para estudiar el round-trip de matrices bfloat4_b y bfloat8_b.
- Generación de documentación técnica y resúmenes en varios idiomas dentro de flujos internos, siempre que el contexto requerido encaje en la ventana del modelo base (no documentada aquí).
- Fine-tuning o destilación sobre los pesos cuantizados como punto de partida, aunque la licencia Apache 2.0 lo permite, la naturaleza BFP complica el reentrenamiento directo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Variante | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| text-bfp4 | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 10,576 | 0,01849 |
| text-bfp8 | Atención y MLP bfloat8_b; resto bf16 | 15,609 | 0,00046 |

La KL se calculó sobre 12.104 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. El criterio de aceptación es una KL media inferior a 1,5 veces la de una referencia Q4_K_M.

## Requisitos de hardware
- VRAM/DRAM estimada: la variante BFP4 empaquetada ocupa 10,576 GB y la BFP8 15,609 GB; en carga con transformers se convierte a bfloat16, lo que eleva el requisito a aproximadamente 27 GB solo para pesos (13,5B × 2 bytes), más caché KV y activaciones.
- GPU recomendadas para la ruta transformers: A100 40/80 GB, H100, o GPUs consumer con 24 GB o más (RTX 3090, 4090) si se usa cuantización adicional; en bf16 puro, una RTX 4090 de 24 GB queda justa y probablemente requiera offload.
- Hardware objetivo: NPU Tenstorrent Wormhole o Blackhole con tt-metal v0.81.1; el modelo está empaquetado para TILE_LAYOUT y DRAM_MEMORY_CONFIG.
- Opciones de despliegue: tt-transformers (demo `simple_text_demo.py`), transformers con `device_map="auto"`, y scripts propios de empaquetado (`pack_tensix.py`, `verify_grid.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos BFP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP (este) | 13,5B | no disponible | Apache 2.0 | safetensors BFP4/BFP8 para Tensix | Solo texto; KL 0,01849 (BFP4) |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 13,5B | no disponible | Apache 2.0 | safetensors bf16 | Incluye torre de visión; referencia de fidelidad |
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (repo original de Xylolabs) | 13,5B | no disponible | Apache 2.0 | BFP4 y BFP8 en un solo repo | Mismo contenido; este repo de hletrd es una réplica/derivado |
| Cuantizaciones GGUF/GPTQ del mismo base | 13,5B | no disponible | Apache 2.0 | GGUF, GPTQ, AWQ | Orientadas a GPU/CPU; no ejecutables en Tensix sin conversión |

## Limitaciones y advertencias
- Solo texto: la torre de visión y el proyector fueron eliminados, por lo que no admite entradas de imagen.
- La variante BFP4 introduce una degradación medible (KL 0,01849) que puede afectar a tareas sensibles a la precisión; la BFP8 es considerablemente más fiel (KL 0,00046) a costa de mayor tamaño.
- Los pesos están empaquetados para Tensix; su uso en GPU o CPU requiere cargarlos con transformers en bfloat16, lo que anula la ventaja de tamaño y puede no reproducir exactamente el comportamiento en NPU.
- No se documentan benchmarks de tareas, por lo que el rendimiento real en razonamiento, código o matemáticas no está cuantificado en esta ficha.
- Riesgo de alucinación y sesgos heredados del modelo base Mistral, no evaluados específicamente en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero la model card del base añade la restricción de no usar el modelo de forma que infrinja derechos de terceros, incluida propiedad intelectual.
- El repositorio es una publicación de un tercero (hletrd) sobre el trabajo de Xylolabs; conviene verificar la integridad de los shards y la correspondencia con el repo original antes de usarlo en producción.
- Requiere tt-metal v0.81.1 y `--use_hf_rope`; versiones distintas pueden romper la compatibilidad.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repo original de Xylolabs: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix/blob/main/LICENSE
