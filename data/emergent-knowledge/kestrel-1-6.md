# Emergent-Knowledge/kestrel-1.6

## Resumen

Kestrel 1.6 es un modelo de lenguaje base en inglés de 98.099.890 parámetros desarrollado por Emergent Knowledge. Emplea una arquitectura híbrida de atención y recurrencia con bucles internos (looped recurrent-attention): 24 capas físicas de las que las capas 6 a 17 se ejecutan dos veces, alcanzando 36 capas efectivas de cómputo sin aumentar el número de parámetros. Cada grupo de tres capas físicas combina dos capas recurrentes KDA+ con una capa de atención con consultas agrupadas (GQA).

El modelo está pensado para completado de texto e investigación, no como modelo de chat con ajuste por instrucciones. Su relevancia radica en el rendimiento conseguido con un presupuesto de parámetros inferior a 100 millones: obtiene 30,80 en el Open SLM Intelligence Index oficial (primero entre modelos de menos de 100M a 28 de diciembre de 2026) y 62,70% en ArithMark-3. La longitud de contexto es de 4.096 tokens y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente-atención con bucles (24 capas físicas, 36 ejecutadas); KDA+ y GQA; capas SwiGLU |
| Parámetros totales | 98.099.890 (embeddings atados; el metadato del Hub indica 98.214.578) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (el autor reporta evaluación en FP32; no se documentan formatos cuantizados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado; requiere `trust_remote_code`) |

Otras especificaciones de arquitectura recogidas en la model card:

| Componente | Especificación |
|---|---|
| Anchura oculta | 512 |
| Capas recurrentes | 16 físicas (24 ejecutadas), KDA+ con 4 cabezas de anchura 128 |
| Capas de atención | 8 físicas (12 ejecutadas), 8 cabezas de consulta y 2 de clave/valor de anchura 64 |
| Capas feed-forward | SwiGLU con anchura intermedia de 1.536 |
| Residuales | Attention Residuals en bloques (Block Attention Residuals) por grupos de 3 capas |
| Memoria explícita | Tablas exactas de bigramas (98.304) y trigramas (16.384) de anchura 32, con fallback composicional en caso de fallo |
| Tokenizador | ByteLevel BPE de 8.192 tokens |

## Arquitectura y entrenamiento

El núcleo del modelo es una pila recurrente-atención de 24 capas físicas. Las capas 6 a 17 se ejecutan dos veces, lo que eleva la profundidad efectiva a 36 capas manteniendo constante el recuento de parámetros; la segunda pasada incorpora normas específicas de revisión (revisit norms) y consultas de enrutamiento de profundidad (depth-routing queries). Cada grupo de tres capas físicas alterna dos capas KDA+ (una variante recurrente basada en Gated DeltaNet-2) con una capa de atención GQA, de modo que la proporción física es de 16 capas recurrentes frente a 8 de atención. Los embeddings de entrada y de salida están atados.

Además de la pila neuronal, el modelo incorpora mecanismos de memoria explícitos: tablas de bigramas y trigramas de anchura 32 con un fallback composicional cuando se produce un fallo de coincidencia. Los residuales emplean la técnica de Attention Residuals aplicada en grupos de tres capas. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El desarrollo se apoyó en una concesión de cómputo de Lium sobre instancias 8x RTX 5090.

## Capacidades

- Generación de texto en inglés mediante completado (modelo base, sin ajuste por instrucciones).
- Razonamiento básico y sentido común, evaluado en ARC-Easy (63,05%), ARC-Challenge (34,04%), HellaSwag (44,88%) y PIQA (68,55%).
- Aritmética y cálculo, con 62,70% en ArithMark-3.
- Memoria explícita de secuencias a corto alcance mediante tablas de bigramas y trigramas.
- No soporta tool calling ni function calling de forma nativa (modelo base).
- No se documentan capacidades de visión, audio, modos de razonamiento ni agentes multi-paso.

## Casos de uso

- Investigación sobre arquitecturas híbridas: el modelo sirve como referencia reproducible para estudiar el efecto de la ejecución en bucle de capas intermedias sobre la calidad de predicción sin incrementar parámetros.
- Experimentación en hardware doméstico: con ~393 MB de pesos en FP32 y soporte de Metal/MLX en Apple Silicon (197 tok/s reportados), es viable para laboratorios con recursos limitados.
- Completado de texto en aplicaciones de bajo presupuesto: generación de continuaciones de frases, plantillas o código corto con un contexto limitado de 4.096 tokens.
- Base para ajuste fino (fine-tuning) sobre tareas específicas en inglés, dado que su licencia Apache 2.0 es permisiva para uso comercial e intramuros.
- Evaluación de kernels y alternativas de despliegue: el repositorio de kernels emergent-knowledge/kestrel-kernels permite medir sobre CUDA/Triton (18x–33x en prefill) y SM120 Blackwell.
- Benchmarking comparativo de modelos pequeños: útil como línea base en experimentos que comparen modelos sub-100M bajo el Open SLM Intelligence Index.

## Benchmarks y rendimiento

Resultados reportados zero-shot en la suite Open SLM Leaderboard, en FP32:

| Benchmark | Kestrel (1.0) | Kestrel 1.1 | Kestrel 1.5 | Kestrel 1.6 |
|---|---:|---:|---:|---:|
| ARC-Easy | 56,86% | 57,79% | 61,91% | 63,05% |
| ARC-Challenge | 28,67% | 28,75% | 32,25% | 34,04% |
| HellaSwag | 41,93% | 43,40% | 44,35% | 44,88% |
| PIQA | 66,54% | 68,23% | 68,06% | 68,55% |
| ArithMark-3 | 42,00% | 45,30% | 62,50% | 62,70% |
| Intelligence Index (3 benchmarks) | 26,45 | 28,45 | 30,46 | 31,67 |

El Intelligence Index oficial de la lista completa es de 30,80 (primero en la categoría sub-100M a 28 de diciembre de 2026). El índice de tres benchmarks promedia las puntuaciones ajustadas por azar de HellaSwag, PIQA y ARC (ARC-Easy y ARC-Challenge con igual peso); ArithMark-3 se reporta por separado. La lista mantiene reservado ArithMark-4, por lo que una puntuación oficial que lo incluya puede diferir.

## Requisitos de hardware

- VRAM estimada: aproximadamente 393 MB para pesos en FP32; no se documentan formatos de cuantización ni sus requisitos.
- GPU recomendadas: el autor evaluó sobre 8x RTX 5090; el despliegue en PyTorch funciona en CPU, CUDA y Apple Silicon sin extensiones personalizadas.
- Cabe en cualquier GPU de consumo actual: 393 MB de pesos FP32 dejan margen amplio también para atención de 4.096 tokens.
- Opciones de despliegue: PyTorch (transformers con `trust_remote_code`), kernels CUDA/Triton propios (18x–33x en prefill, decodificación cacheada O(1)) y Metal/MLX en Apple Silicon (197 tok/s). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 197 tok/s en Apple Silicon/Metal; el resto de cifras no está disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de benchmarks de modelos competidores de la misma categoría. A modo de referencia estructural interna:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kestrel 1.6 | 98,1M | 4.096 | Apache 2.0 | Hugging Face |
| Kestrel 1.5 | No disponible (serie Kestrel) | No disponible | Apache 2.0 | Hugging Face |
| Kestrel 1.1 | No disponible (serie Kestrel) | No disponible | Apache 2.0 | Hugging Face |

No hay datos de modelos de terceros comparables en la información disponible.

## Limitaciones y advertencias

- Modelo base, no ajustado por instrucciones: no es apto como asistente conversacional y puede producir texto factualmente incorrecto.
- Solo inglés: no hay soporte multilingüe documentado.
- Ventana de contexto corta (4.096 tokens), insuficiente para tareas de documentos extensos.
- No se documentan fases de RLHF/DPO ni datos de entrenamiento, por lo que los sesgos y la calidad del dataset no son auditables con la información disponible.
- Rendimiento bajo en tareas de conocimiento: ARC-Challenge 34,04% y HellaSwag 44,88%, muy por debajo de modelos de mayor escala.
- Requiere `trust_remote_code`: la model card recomienda revisar el código antes de habilitarlo.
- Licencia Apache 2.0: permisiva para uso comercial, pero la ausencia de datos de entrenamiento limita la evaluación de riesgos para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-1.6
- Kernels: https://huggingface.co/Emergent-Knowledge/kestrel-kernels
- Modelo anterior: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Modelo anterior: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Lista de líderes: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Paper Attention Residuals: https://arxiv.org/abs/2603.15031
- Proveedor de cómputo: https://lium.io
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
