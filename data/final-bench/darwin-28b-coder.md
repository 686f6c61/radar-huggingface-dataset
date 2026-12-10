# FINAL-Bench/Darwin-28B-Coder

## Resumen

Darwin-28B-Coder es un modelo de lenguaje especializado en generación de código desarrollado por FINAL-Bench (VIDRAFT), presentado como una rama del linaje Darwin construida sobre el modelo base `VIDraft/Darwin-28B-Opus`. Se distribuye con licencia Apache 2.0 y pesos en safetensors para la librería transformers, con un total real de 26.895.998.464 parámetros (aproximadamente 26,9 mil millones, comercializados como "28B"). Su pipeline declarado es text-generation, aunque los tags del repositorio incluyen también image-text-to-text y la arquitectura se etiqueta como qwen3_5.

El modelo se posiciona explícitamente como competidor de GPT-4o, Claude 3.5/3.7 Sonnet y Qwen2.5-Coder-32B en benchmarks abiertos de código, con especial énfasis en generación de funciones, composición de librerías complejas y function calling. La model card reporta cifras muy altas en HumanEval (100,0), BigCodeBench-Complete (72,0) y una batería de function calling (90,0), aunque con matices metodológicos importantes que se detallan en la sección de benchmarks y limitaciones.

La relevancia actual del modelo radica en su combinación de tamaño medio (26,9B), contexto de 32K tokens y licencia permisiva, lo que lo hace desplegable en infraestructura propia y atractivo para pipelines de agentes y automatización de código. No obstante, la información pública es escasa en cuanto a detalles de entrenamiento, composición del dataset y metodología de evaluación, lo que exige cautela antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Darwin (compatible con Qwen3.5 según la model card) |
| Parametros totales | 26.895.998.464 (~26,9B; comercializado como 28B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan GGUF ni otras cuantizaciones en este repositorio) |
| Idiomas soportados | inglés y coreano (en, ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | VIDraft/Darwin-28B-Opus |
| Dataset de entrenamiento | m-a-p/CodeFeedback-Filtered-Instruction (Python, validado con AST) |
| Precisión de referencia | BF16 |
| Tamaño del repositorio | 56,5 GB |

## Arquitectura y entrenamiento

La model card describe una arquitectura de familia Darwin "Qwen3.5-compatible", lo que sugiere un transformer decoder-only con convenciones de tokenizador y plantilla de chat alineadas con la familia Qwen. El modelo parte de `VIDraft/Darwin-28B-Opus` y se especializa mediante un ajuste fino descrito como "parameter-efficient adapter merge", es decir, entrenamiento con adaptadores de bajo rango que posteriormente se fusionan en los pesos base. No se especifican el número de tokens de entrenamiento, la composición exacta del corpus más allá del dataset citado, ni si hubo fases de RLHF o DPO.

El dataset declarado es `m-a-p/CodeFeedback-Filtered-Instruction`, un corpus de instrucciones de código filtrado y, según la model card, validado sintácticamente con AST sobre código Python. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícitos. La ausencia de detalles sobre la mezcla de datos, la proporción de coreano y la estrategia de alineación limita la reproducibilidad del entrenamiento.

## Capacidades

- Generación de código a nivel de función, con énfasis declarado en corrección sintáctica y limpieza del código producido.
- Composición de código sobre librerías complejas y múltiples dependencias (evaluado vía BigCodeBench-Complete).
- Function calling y tool calling en flujos de agente, con una batería de evaluación de invocación de funciones de un solo turno.
- Generación de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingües limitadas a inglés y coreano.
- Soporte declarado de pipeline image-text-to-text en los tags del repositorio, aunque la model card no documenta capacidades de visión ni ejemplos de uso multimodal.
- Estrategias de inferencia recomendadas por el autor: decodificación greedy para function calling y agentes, multi-sample con selección guiada por tests para código complejo y voto por mayoría con k=5 cuando la corrección funcional es crítica.

## Casos de uso

- Asistentes de código en IDE: el modelo puede completar funciones y generar parches a partir de instrucciones en lenguaje natural, aprovechando sus 32K tokens de contexto para incluir varios ficheros relevantes del proyecto en el prompt.
- Automatización de pipelines CI/CD: con soporte de function calling, puede invocarse como paso de generación de tests o de corrección automática de fallos, integrándose mediante la API de transformers o servidores compatibles con endpoints.
- Agentes de automatización de tareas de desarrollo: la batería de function calling reportada (90,0 en invocación simple) lo hace adecuado para orquestar herramientas como linters, ejecutores de tests o gestores de repositorios en flujos de un solo turno.
- Generación de código sobre librerías internas: su evaluación en BigCodeBench-Complete sugiere buen comportamiento al componer llamadas a APIs poco comunes, útil para generar ejemplos de uso de SDKs propietarios.
- Enseñanza y documentación técnica: puede generar explicaciones y ejemplos de código en inglés y coreano, útil para documentación bilingüe o materiales formativos.
- Prototipado rápido de scripts de datos: para tareas de transformación y validación de datos en Python, el contexto de 32K permite incluir esquemas y muestras de datos junto con la instrucción.
- Despliegue en infraestructura propia: al publicarse con licencia Apache 2.0 y pesos safetensors, encaja en entornos con requisitos de soberanía de datos donde no se permite enviar código a APIs externas.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor. Deben interpretarse con cautela: varias cifras se obtuvieron con ensemble, best-of-k o subconjuntos reducidos, según las notas del propio autor.

| Benchmark | Darwin-28B-Coder | Referencia comparada |
|---|---|---|
| HumanEval (164 tareas) | 100,0 (ensemble con voto por mayoría) | GPT-4o 92,1; Claude 3.5 Sonnet 92,0; Qwen2.5-Coder-32B 92,7 |
| MBPP (399 tareas) | 84,0 (best-of-k multi-muestra) | Qwen2.5-Coder-32B 90,2; DeepSeek-Coder-V2-Instruct 89,4 |
| BigCodeBench-Complete | 72,0 (muestra de 50 tareas) | GPT-4o 50,1; Qwen2.5-Coder-32B 49,6 |
| Function calling (simple) | 90,0 (invocación de un solo turno) | Claude 3.7 Sonnet ≈89; GPT-4o ≈88-92 |

No se han publicado en la información disponible resultados de MMLU, GSM8K ni evaluaciones de razonamiento general. Las cifras de HumanEval y MBPP no son directamente comparables con las de la competencia, ya que el autor emplea selección por ensemble y best-of-k mientras que las referencias suelen citarse en modo pass@1.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54 GB solo para pesos (26,9B × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 64-80 GB para contexto largo.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o dos GPUs de 48 GB con tensor parallelism.
- En consumer GPU: no cabe en BF16 en una RTX 4090 (24 GB). Sería necesario cuantizar a 4 bits (unos 14-16 GB) para encajar en una RTX 4090 o RTX 3090, pero este repositorio no publica pesos GGUF ni cuantizaciones oficiales, por lo que habría que generarlas con herramientas externas.
- Opciones de despliegue: transformers (soporte oficial), vLLM o TGI para serving con pesos safetensors; llama.cpp u Ollama requerirían conversión previa a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Darwin-28B-Coder | ~26,9B | 32K | 100,0 (ensemble) | 84,0 (best-of-k) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-32B-Instruct | 32B | 32K (128K con YaRN) | 92,7 | 90,2 | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (MoE, 2,4B activos) | 128K | 81,1 | 82,8 | DeepSeek License | Hugging Face |
| Codestral-22B | 22B | 32K | 81,1 | 78,2 | MNPL (no comercial) | Hugging Face |

La comparación debe tomarse con reservas: las cifras de Darwin-28B-Coder usan metodologías de selección más favorables que las referencias. En MBPP, Qwen2.5-Coder-32B supera al modelo en la comparación directa reportada por el propio autor.

## Limitaciones y advertencias

- Las cifras de HumanEval (100,0) y MBPP (84,0) se obtuvieron con ensemble y best-of-k, no con pass@1, por lo que no son directamente comparables con los resultados publicados de otros modelos.
- BigCodeBench-Complete se evaluó sobre una muestra de 50 tareas de las 1.140 totales; el autor indica que la evaluación completa se reporta por separado, pero no se incluye en la información disponible.
- La información sobre el entrenamiento es mínima: no se documentan tokens, mezcla de datos, fases de alineación ni proceso de filtrado más allá del dataset citado.
- Idiomas limitados a inglés y coreano; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación en APIs y funciones: aunque el código sea sintácticamente válido, puede invocar métodos inexistentes, especialmente en librerías poco comunes.
- El tag image-text-to-text sugiere capacidades multimodales no documentadas en la model card; no deben asumirse sin verificación empírica.
- El contexto de 32K es inferior al de alternativas como DeepSeek-Coder-V2 (128K), lo que limita tareas de comprensión de repositorios completos.
- No se publican pesos cuantizados oficiales, lo que complica el despliegue en hardware de consumo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo base (`VIDraft/Darwin-28B-Opus`) y del dataset de entrenamiento antes de producción.
- El número de descargas (95) y la fecha de creación reciente indican poca validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-28B-Coder
- Modelo base: https://huggingface.co/VIDraft/Darwin-28B-Opus
- Dataset de entrenamiento: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Paper referenciado (arXiv 2409.12186): https://arxiv.org/abs/2409.12186
- Paper referenciado (arXiv 2406.11931): https://arxiv.org/abs/2406.11931
- Variante POCKET Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Demo CPU en Spaces: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Colección POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
