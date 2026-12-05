# McGill-NLP/EchoMoE-Qwen3-30B-A3B-s12-r1280-c1280

## Resumen

EchoMoE-Qwen3-30B-A3B-s12-r1280-c1280 es un modelo de generación de texto desarrollado por McGill-NLP que aplica la técnica EchoMoE sobre Qwen3-30B-A3B. EchoMoE no es una arquitectura nueva desde cero, sino un *retrofit* de un modelo mixture-of-experts (MoE) preentrenado para reducir el coste de comunicación en despliegues con paralelismo de expertos (*expert parallelism*) multi-nodo: en lugar de enviar cada estado oculto completo entre nodos, envía una diferencia comprimida respecto a un estado de referencia que se refresca cada pocas capas.

Este checkpoint en concreto usa una referencia cada 12 capas (4 de las 48 totales), con un código de *dispatch* y un código de *combine* de 1280 dimensiones cada uno. El resultado es un modelo que envía un 35% menos de bytes entre nodos, a cambio de puntuar 2,8 puntos por debajo del modelo profesor sin comprimir en la media de 18 benchmarks. El modelo se ha destilado desde el profesor durante el entrenamiento sobre 4,3B tokens, con todos los pesos entrenados.

Su relevancia es principalmente para equipos que sirven modelos MoE grandes en clústeres multi-nodo, donde la comunicación inter-nodo (all-to-all) es un cuello de botella significativo. Está liberado bajo licencia Apache 2.0, tiene 38,2B de parámetros totales y una longitud de contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE con retrofit EchoMoE (transformer mixture-of-experts) |
| Parametros totales | 38.222.469.120 (según safetensors) |
| Parametros activos | no disponible (el modelo base Qwen3-30B-A3B activa 8 de 128 expertos, pero no se indica el dato para este checkpoint) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (pesos publicados); variante de comunicación FP8 descrita en el paper |
| Idiomas soportados | en (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (76,4 GB de repo, incluye código remoto de la arquitectura) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Base: 48 capas, 128 expertos con 8 activos por token, tamaño oculto 2.048. El profesor usado para la destilación es McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher, que es el modelo base fine-tuned con datos de instrucciones Dolci (allenai/Dolci-Instruct-SFT). La innovación de EchoMoE reside en la capa de comunicación: cada 12 capas (4 veces en las 48 del modelo) se fija un estado oculto de referencia, y las activaciones que viajan entre nodos por paralelismo de expertos se envían como una diferencia comprimida respecto a esa referencia, usando un código de dispatch de 1280 dimensiones y un código de combine de 1280 dimensiones. Esto reduce un 35% los bytes transmitidos entre nodos.

El entrenamiento se hizo por destilación desde el profesor sobre 4,3B tokens, actualizando todos los pesos. La composición de datos incluye los datasets Dolci-Instruct-SFT y dolma3_dolmino_mix-10B-1025 de AllenAI. No se menciona en la model card si hubo RLHF o DPO. La precisión de trabajo es bf16, y el paper describe además una variante que envía los códigos comprimidos en FP8. Para inferencia con paralelismo de expertos se requiere vLLM 0.21 con el plugin de EchoMoE; transformers 5.8.1 puede cargar el modelo mediante el código remoto incluido en el repositorio (implementación en PyTorch plano, sin paralelismo de expertos).

## Capacidades

- Generación de texto conversacional (pipeline text-generation, con chat template de Qwen3).
- Conocimiento y razonamiento general: media de 73,7 sobre los benchmarks del dominio en la evaluación del equipo.
- Matemáticas: media de 49,6 en los benchmarks de matemáticas.
- Código: media de 57,4 en los benchmarks de código.
- Seguimiento de instrucciones: media de 53,1 en los benchmarks de instrucciones.
- No se menciona en la model card soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Servir un MoE de 30B en un clúster multi-nodo con paralelismo de expertos: es el caso de uso principal; reduce un 35% el tráfico all-to-all entre nodos, lo que puede traducirse en mayor throughput en infraestructuras donde la comunicación es el cuello de botella.
- Despliegues de inferencia a gran escala con vLLM: el modelo se registra automáticamente en vLLM 0.21 mediante el plugin de EchoMoE y se sirve en un nodo de 8 GPUs con `--enable-expert-parallel`, con configuración documentada de CUDA graphs y FlashInfer.
- Chatbots y asistentes en inglés: al ser un fine-tune de instrucciones sobre Qwen3-30B-A3B, mantiene capacidades conversacionales multi-turno con una ventana de 32.768 tokens, adecuada para conversaciones largas y documentos de tamaño medio.
- Generación y asistencia de código: puntúa 57,4 de media en benchmarks de código, útil para autocompletado y generación de snippets, aunque por debajo del profesor sin comprimir.
- Resolución de problemas matemáticos: media de 49,6 en benchmarks de matemáticas, apto para razonamiento aritmético y simbólico de dificultad media.
- Investigación en eficiencia de sistemas para LLM: como checkpoint de investigación asociado a un paper, sirve de base para reproducir y extender experimentos de compresión de activaciones en paralelismo de expertos.
- Evaluación comparativa de trade-offs calidad/comunicación: permite medir en producción cuánta calidad se sacrifica (−2,8 puntos de media) a cambio del ahorro de ancho de banda.

## Benchmarks y rendimiento

Media de puntuación (%) sobre 18 benchmarks por dominio, con el cambio respecto al profesor entre paréntesis. Los benchmarks concretos se listan en el README del repositorio de GitHub. "EchoMoE + FP8" envía además los códigos comprimidos de dispatch y combine en FP8.

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 73,7 (−3,9) | 73,4 (−4,2) |
| Matemáticas | 50,7 | 49,6 (−1,1) | 49,5 (−1,2) |
| Código | 59,2 | 57,4 (−1,8) | 57,1 (−2,1) |
| Seguimiento de instrucciones | 55,6 | 53,1 (−2,5) | 53,5 (−2,1) |
| **Media** | **66,9** | **64,1 (−2,8)** | **63,9 (−3,0)** |

Otros datos de rendimiento conocidos: reduce un 35% los bytes de comunicación inter-nodo. No se han publicado cifras de latencia ni throughput en la model card.

## Requisitos de hardware

- Los pesos en bf16 (76,4 GB) caben en una sola GPU de 80 GB (A100 80GB o H100 80GB) usando transformers con código remoto, sin paralelismo de expertos.
- Para el despliegue previsto con vLLM y paralelismo de expertos, la configuración documentada usa un nodo de 8 GPUs (por ejemplo 8x A100 u H100 de 80 GB) con `--data-parallel-size 8 --enable-expert-parallel`.
- No hay datos publicados sobre VRAM en cuantizaciones alternativas ni sobre latencia o throughput exactos.
- Despliegue con vLLM 0.21 y el plugin de EchoMoE (instalación vía `scripts/install.sh vllm` del repositorio), con backend de atención FlashInfer, backend all-to-all `allgather_reducescatter` y CUDA graphs en modo `FULL_DECODE_ONLY`. Se recomienda `--max-num-seqs 256` porque la captura de CUDA graphs del modelo plegado crece con el número de secuencias concurrentes y con el valor por defecto de vLLM excede los 600 segundos de espera del servidor API.
- Alternativa con transformers 5.8.1 (PyTorch plano, sin paralelismo de expertos) cargando con `trust_remote_code=True`.
- No se menciona compatibilidad con llama.cpp, Ollama ni TGI, ni formato GGUF.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Media (18 benchmarks) | Licencia | Comunicación inter-nodo |
|---|---|---|---|---|---|
| McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher (profesor) | ~30B (no disponible exacto) | 32.768 | 66,9 | Apache 2.0 | Sin comprimir |
| EchoMoE-Qwen3-30B-A3B-s12-r1280-c1280 | 38,2B | 32.768 | 64,1 | Apache 2.0 | −35% bytes |
| Qwen/Qwen3-30B-A3B-Base | no disponible | no disponible | no disponible | Apache 2.0 | Sin comprimir |

La comparación pertinente no es con otros modelos de chat de tamaño similar, sino con su propio profesor: EchoMoE sacrifica 2,8 puntos de media a cambio de un 35% menos de bytes entre nodos, un trade-off relevante solo en despliegues multi-nodo con paralelismo de expertos. En un único nodo u otra configuración sin cuello de botella de comunicación, el profesor (o el propio Qwen3-30B-A3B original) es preferible.

## Limitaciones y advertencias

- Pérdida de calidad medible: −2,8 puntos de media frente al profesor; el mayor retroceso está en conocimiento y razonamiento (−3,9). No es el checkpoint adecuado si se busca máxima calidad.
- Idioma: la model card declara solo inglés; no hay garantías documentadas de rendimiento en castellano ni otros idiomas.
- Riesgo de alucinación: no se documenta de forma específica, pero al heredar de Qwen3-30B-A3B cabe esperar los riesgos habituales de los LLM (respuestas fabricadas, errores factuales), posiblemente algo amplificados por la compresión de activaciones.
- Complejidad de despliegue: requiere vLLM 0.21 con el plugin EchoMoE y configuraciones específicas (backend all-to-all, modo de CUDA graphs, límite de secuencias) para funcionar según lo previsto; la carga con transformers exige `trust_remote_code=True` (código remoto, con las cautelas de seguridad que ello implica).
- La captura de CUDA graphs crece con las secuencias concurrentes y puede superar el tiempo de espera por defecto del servidor API de vLLM si no se ajusta `--max-num-seqs`.
- No se documenta soporte de tool calling, agentes, visión ni audio.
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación sin restricciones relevantes más allá de conservar el aviso de licencia.
- El modelo es de reciente publicación (noviembre de 2026) con pocas descargas (405) y sin likes: ha recibido poca validación por parte de la comunidad.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-s12-r1280-c1280
- Paper (arXiv): https://arxiv.org/abs/2611.22215
- Código (GitHub): https://github.com/McGill-NLP/EchoMoE
- Página del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Colección de modelos EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Dataset Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset dolma3_dolmino_mix-10B-1025: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-10B-1025
