# LaertesAI/Nostos-0.6B-GGUF

## Resumen

Nostos-0.6B-GGUF es la colección oficial de cuantizaciones en formato GGUF del modelo LaertesAI/Nostos-0.6B, un ajuste fino de Qwen3-0.6B desarrollado por LaertesAI. Está diseñado específicamente como enrutador de tool calling con salida JSON estricta y capacidad de abstención ante peticiones fuera de alcance (out-of-scope), según declara el autor con un 91,8% de acierto en esquemas no vistos y +56,4 puntos sobre el modelo base.

El modelo cuenta con 596.049.920 parámetros en los pesos completos según los metadatos del Hub y se distribuye en cuatro cuantizaciones GGUF (F16, Q8_0, Q6_K y Q4_K_M) con tamaños que van de 378 MB a 1,12 GB. Está orientado a despliegue local y en el borde (edge), con integraciones listas para Ollama, llama.cpp, LM Studio, Continue.dev, Cline/Roo Code, OpenCode y ejecución en WebAssembly dentro del navegador.

Su relevancia actual radica en el segmento de modelos pequeños (<1B) especializados en agentes y function calling: permiten ejecutar enrutamiento de herramientas con baja latencia en CPU o GPU de consumo, algo útil para harness de agentes de programación y flujos MCP donde la precisión del JSON y la abstención son más críticas que la generación libre de texto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste fino de Qwen3-0.6B (según model card; detalles internos no disponibles) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

La model card indica que Nostos-0.6B parte de Qwen3-0.6B y se ha ajustado como enrutador de tool calling con JSON estricto y abstención fuera de alcance. No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se especifican innovaciones arquitectónicas más allá de las heredadas de la familia Qwen3.

Esta ficha corresponde al repositorio GGUF: las cuantizaciones han sido generadas por LaertesAI a partir de los pesos BF16 originales. Se ofrecen cuatro niveles (F16, Q8_0, Q6_K y Q4_K_M) con el objetivo declarado de servir desde evaluación de referencia (F16) hasta ejecución en CPU y WebAssembly (Q4_K_M). El autor recomienda Q8_0 como opción de referencia sin pérdida apreciable en calidad de enrutamiento.

## Capacidades

- Generación de texto en inglés y alemán.
- Tool calling y function calling con salida JSON estricta, orientado a esquemas de herramientas.
- Abstención ante peticiones fuera de alcance (out-of-scope abstraction), según la model card.
- Uso en harness de agentes de programación: Cline, Roo Code, Continue.dev, OpenCode.
- Compatibilidad con MCP (Model Context Protocol) indicada en las etiquetas.
- Integración con servidores compatibles con OpenAI mediante `llama-server --jinja`.
- Ejecución en el navegador vía WebAssembly (demo pública disponible).
- Enrutamiento de herramientas en contextos de agente multi-paso (según el propósito declarado del modelo).

## Casos de uso

- Enrutador de herramientas en IDE de programación: integrado en Continue.dev, Cline o Roo Code como modelo local vía Ollama, decide qué herramienta invocar y devuelve el JSON de llamada sin requerir GPU dedicada.
- Backend de function calling en pipelines locales: desplegado con `llama-server --jinja` sobre CPU, sirve como endpoint compatible con OpenAI para clientes que envían definiciones de herramientas.
- Filtro de abstención en asistentes: descarta o deriva peticiones fuera de alcance antes de escalarlas a un modelo mayor, reduciendo el coste de inferencia en el pipeline.
- Enrutamiento MCP en agentes: selecciona qué servidor o herramienta MCP debe atender una petición concreta dentro de un harness en Rust como Penelope.
- Ejecución en el navegador: la cuantización Q4_K_M (378 MB) se emplea en aplicaciones WASM donde no se permite backend remoto, mostrada en la demo pública del autor.
- Asistente de borde en dispositivos con recursos limitados: en CPU sin GPU, con Q6_K (472 MB) o Q4_K_M (378 MB), para tareas de enrutamiento de llamadas en aplicaciones locales.
- Evaluación reproducible de tool calling: la cuantización F16 (1,12 GB) se usa como referencia para comparar contra el modelo BF16 original con el runner de 20 casos publicado por el autor.

## Benchmarks y rendimiento

La model card cita un 91,8% de acierto en esquemas de herramientas no vistos y +56,4 puntos sobre el modelo base (Qwen3-0.6B). No se proporcionan en la información disponible resultados numéricos por benchmark estándar (MMLU, HumanEval, GSM8K, etc.) ni la composición detallada del conjunto de evaluación.

| Metrica | Valor |
|---|---|
| Precisión en esquemas no vistos (tool calling) | 91,8% (según model card) |
| Mejora frente a Qwen3-0.6B base | +56,4 puntos (según model card) |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada (inferencia, según cuantización): F16 ~1,2 GB; Q8_0 ~0,7 GB; Q6_K ~0,55 GB; Q4_K_M ~0,45 GB (incluyendo overhead de contexto corto).
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM; RTX 4090, A100 y H100 son sobredimensionadas para este modelo, que está pensado para despliegue ligero.
- Cabe en GPU de consumo y también en CPU: las cuantizaciones Q6_K y Q4_K_M están orientadas a CPU y ejecución en navegador (WASM).
- Opciones de despliegue: Ollama (`ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q8_0`), llama.cpp (`llama-server --jinja`), LM Studio, y ejecución WASM en el navegador.
- Latencia y throughput: no disponibles en la información proporcionada.
- Temperatura recomendada en el Modelfile incluido: 0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nostos-0.6B-GGUF (este) | 596M | no disponible | Tool calling JSON + abstención | Apache 2.0 | GGUF en HF; BF16 en repo base |
| Qwen3-0.6B (base) | ~0.6B | no disponible en esta ficha | LLM generalista | Apache 2.0 | HF |
| Telemach-1.5B (LaertesAI) | ~1.5B | no disponible | Modelo de la misma familia, mayor tamaño | Apache 2.0 (según etiquetas del repo) | BF16 y GGUF en HF |
| Telemach-7B (LaertesAI) | ~7B | no disponible | Modelo de la misma familia, mayor tamaño | Apache 2.0 (según etiquetas del repo) | BF16 y GGUF en HF |

La comparativa con otros modelos pequeños de tool calling de terceros (por ejemplo, familias de 0.5B–1B orientadas a function calling) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para enrutamiento de herramientas con JSON estricto y abstención; su rendimiento en generación libre o razonamiento abierto no está documentado.
- Idiomas limitados a inglés y alemán; no se declara soporte de castellano.
- Longitud de contexto no especificada en la información disponible, lo que impide planificar cargas con conversaciones largas sin verificar.
- Riesgo de alucinación en esquemas no vistos: aunque se reporta 91,8% de acierto, existe un margen de error que conviene mitigar con validación de JSON en producción.
- Cuantizaciones agresivas (Q4_K_M) pueden degradar la precisión del enrutamiento; el autor recomienda Q8_0 para calidad de referencia.
- Licencia Apache 2.0: permite uso comercial con atribución y sin copyleft, pero conviene revisar el NOTICE correspondiente del modelo base Qwen3-0.6B.
- Sin resultados de benchmarks estándar publicados (MMLU, HumanEval, etc.) en la información disponible, por lo que la comparación directa con alternativas generalistas es limitada.
- La abstención debe probarse con el esquema real de herramientas del usuario antes de desplegar; el umbral no está documentado.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Modelo base BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Demo interactiva en el navegador (WASM): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Dataset de evaluación de 20 casos: https://huggingface.co/datasets/LaertesAI/nostos-tool-calling-eval-sample
- Harness Penelope en Rust: https://github.com/LaertesAI/Penelope
- Familia Telemach 1.5B (BF16): https://huggingface.co/LaertesAI/Telemach-1.5B
- Familia Telemach 1.5B (GGUF): https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Familia Telemach 7B (BF16): https://huggingface.co/LaertesAI/Telemach-7B
- Familia Telemach 7B (GGUF): https://huggingface.co/LaertesAI/Telemach-7B-GGUF
