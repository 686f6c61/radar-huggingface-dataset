# LiamCarter/Llama-3-8B-LLM-Pruner-20pct-20261211

## Resumen

Llama-3-8B-LLM-Pruner-20pct-20261211 es un checkpoint podado de forma estructurada del modelo base meta-llama/Meta-Llama-3-8B, publicado por el usuario LiamCarter en Hugging Face. Se ha generado aplicando LLM-Pruner, una técnica de poda estructurada que reduce las dimensiones de las proyecciones de atención y de la red feed-forward (FFN) capa por capa, con una tasa nominal solicitada del 20 %. El resultado es un state dict en safetensors con anchuras variables por capa, no un checkpoint estándar de Transformers.

El proceso de poda se registró el 11 de diciembre de 2026 y tardó 36 segundos según los metadatos del autor. No se realizó fine-tuning posterior ni conversión de precisión (dtype) tras la poda, por lo que el checkpoint conserva los pesos podados tal cual se exportaron. El repositorio ocupa 14,0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es fundamentalmente metodológica: sirve como línea base reproducible de poda estructurada al 20 % sobre Llama 3 8B, útil para investigar compromisos entre tamaño, latencia y calidad, y para validar pipelines de reconstrucción de arquitecturas con dimensiones variables por capa. No es un modelo listo para producción sin trabajo adicional de carga y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con poda estructurada por capa en atención y FFN |
| Parametros totales | No disponible (el 20 % es la tasa nominal solicitada, no necesariamente la fracción exacta de parámetros eliminados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3 8B soporta 8K tokens) |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors sin conversión de dtype; admite cuantización posterior con herramientas estándar si se reconstruye la arquitectura) |
| Idiomas soportados | No disponible en la información proporcionada (heredados del modelo base Llama 3, multilingüe) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (pruned_state_dict.safetensors) con meta.json y provenance.json |

## Arquitectura y entrenamiento

El checkpoint parte de Meta-Llama-3-8B, un transformer decoder-only con atención multi-cabeza agrupada (GQA) y FFN SwiGLU. Sobre esa arquitectura se aplica LLM-Pruner en su configuración original (baseline), una poda estructurada que elimina canales o neuronas de forma que las dimensiones de las proyecciones de atención y FFN quedan reducidas de manera específica en cada capa. El resultado no es un modelo homogéneo: cada capa puede tener anchuras distintas, lo que se documenta en `meta.json`.

No hubo entrenamiento adicional ni fine-tuning tras la poda, ni conversión de dtype. El autor indica que el objeto nativo de LLM-Pruner se exportó como state dict solo de tensores y que la carga requiere reconstruir las proyecciones de atención y FFN a partir de las dimensiones de `meta.json` antes de cargar `pruned_state_dict.safetensors` de forma estricta. La función `rebuild_from_meta` de GRASPrune soporta este layout; un cargador estándar de Transformers no puede inferir estas formas. Se debe usar el tokenizer original de Llama 3.

## Capacidades

- Generación de texto y modelado de lenguaje autoregresivo, heredados del modelo base Llama 3 8B.
- Razonamiento, código y matemáticas en la medida en que lo permita la poda (no hay evaluaciones publicadas que cuantifiquen la degradación).
- Capacidades multilingües heredadas de Llama 3 (no se detallan idiomas concretos en la información disponible).
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información proporcionada.
- No se documentan capacidades de visión ni audio.
- Capacidad diferencial: checkpoint de investigación para estudiar poda estructurada y reconstrucción de arquitecturas con anchuras variables por capa.

## Casos de uso

- Línea base de investigación en poda estructurada: comparar la degradación de calidad de LLM-Pruner al 20 % frente a otros métodos (SparseGPT, Wanda, SliceGPT) sobre el mismo modelo base, usando este checkpoint como referencia reproducible.
- Validación de pipelines de reconstrucción de arquitectura: probar herramientas como GRASPrune (`rebuild_from_meta`) que reconstruyen proyecciones de atención y FFN con dimensiones por capa antes de cargar el state dict.
- Estudio de eficiencia en inferencia: medir reducción de VRAM, latencia y throughput respecto a Llama 3 8B original tras reconstruir el modelo, para estimar el ahorro real de una poda del 20 % nominal.
- Experimentos de recuperación de calidad: aplicar fine-tuning ligero (LoRA, QLoRA) sobre el checkpoint podado y evaluar cuánta capacidad se recupera con presupuesto reducido de datos.
- Benchmarking académico de compresión de modelos: incluir el checkpoint en suites que miden perplejidad, MMLU o HumanEval antes y después de la poda, siempre que se documente la reconstrucción necesaria.
- Docencia y formación técnica: ilustrar cómo la poda estructurada modifica las formas de los tensores y por qué un cargador estándar de Transformers falla al cargar checkpoints con anchuras variables por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 14,0 GB en safetensors, lo que sugiere pesos en fp16/bf16 cercanos a ese tamaño. Con cuantización a 8 bits podría situarse en torno a 7-8 GB y a 4 bits en torno a 4-5 GB, siempre que se reconstruya primero la arquitectura.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs consumer de gama alta (RTX 4090 de 24 GB) en fp16 y en GPUs de datacenter (A100 40/80 GB, H100) para mayor margen de contexto y batch.
- Cabe en GPU consumer: previsiblemente sí en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 12-16 GB con cuantización, una vez reconstruida la arquitectura.
- Opciones de despliegue: no se documentan. La carga requiere reconstruir las proyecciones con `meta.json` (por ejemplo, con GRASPrune) antes de usar Transformers; vLLM, llama.cpp u Ollama no soportan directamente checkpoints con anchuras variables por capa sin conversión previa a un formato compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-LLM-Pruner-20pct-20261211 | No disponible (poda nominal 20 % sobre 8B) | No disponible (base: 8K) | Sin benchmarks publicados | llama3 | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B (base) | 8B | 8K | Benchmarks públicos de Meta | llama3 | Hugging Face, ampliamente usado |
| Checkpoints podados con SparseGPT/Wanda | Variable | 8K (base) | Depende del método y tasa | llama3 (si parte de Llama 3) | Repositorios de investigación |
| SliceGPT sobre Llama 3 8B | Variable (poda de matrices) | 8K (base) | Publicado en paper de SliceGPT | llama3 (si parte de Llama 3) | Repositorios de investigación |

La comparativa se limita a alternativas de la misma categoría (poda de Llama 3 8B); no hay datos de rendimiento de este checkpoint concreto para comparar numéricamente.

## Limitaciones y advertencias

- No es un checkpoint cargable directamente con Transformers: requiere reconstruir las proyecciones de atención y FFN a partir de `meta.json` antes de cargar el state dict de forma estricta.
- No se ha realizado fine-tuning posterior a la poda, por lo que la degradación de calidad respecto al modelo base no está cuantificada ni mitigada.
- El 20 % es la tasa nominal solicitada por el método; la fracción real de parámetros eliminados puede diferir y no se reporta.
- No hay benchmarks, evaluaciones de sesgo, ni análisis de alucinación publicados para este checkpoint.
- Los idiomas soportados no se detallan; se heredan del modelo base sin verificación tras la poda.
- Licencia llama3: el uso comercial está sujeto a la Llama 3 Community License y a la Acceptable Use Policy de Meta; conviene revisar `LICENSE`, `Notice` y `USE_POLICY.md` del repositorio.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad ni de soporte mantenido.
- El pipeline no está definido en Hugging Face, lo que refleja que no es un modelo listo para uso directo vía `pipeline()`.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-20pct-20261211
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Ficheros del repositorio: `meta.json`, `provenance.json`, `pruned_state_dict.safetensors`, `LICENSE`, `Notice`, `USE_POLICY.md` (en la raíz del repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
