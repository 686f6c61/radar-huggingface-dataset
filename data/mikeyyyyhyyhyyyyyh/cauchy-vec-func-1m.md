# Mikeyyyyhyyhyyyyyh/cauchy-vec-func-1m

## Resumen

`cauchy-vec-func-1m` es un modelo de lenguaje causal de 1,01 millones de parámetros desarrollado por el usuario Mikeyyyyhyyhyyyyyh y publicado en Hugging Face bajo licencia MIT. Su particularidad es que no emplea una arquitectura transformer convencional: propone una arquitectura experimental propia en la que los estados ocultos se representan como vectores de K=4 funciones de Cauchy 2D continuas, con potencias de decaimiento algebraico dependientes del índice (p=2, 3, 4 y 5). Todas las operaciones por capa se adaptan a esa representación, incluidas las proyecciones lineales, la atención y el bloque SwiGLU.

El modelo se entrena sobre TinyStories con una ventana de T=256 y se compara, en paridad exacta de parámetros y de FLOPs (119,72 TFLOPs), frente a una línea base estilo Llama3/Qwen3 (GQA, RoPE, QK-Norm, SwiGLU, RMSNorm). El interés actual reside en su capacidad declarada de extrapolar contexto en cero-shot hasta T=8192 (32 veces la longitud de entrenamiento), con una mejora de perplexidad del 31,5 % global y del 35,5 % en el tramo lejano 4096-8192 frente a la línea base. Es un modelo de investigación a pequeña escala, no un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM experimental con estados ocultos como vector de K=4 funciones de Cauchy 2D; atención con producto interno de Hilbert ponderado y prior de Cauchy multiorden; SwiGLU vector-función; readout puntual continuo aprendible |
| Parametros totales | 1.112.724 (metadatos del Hub); 1.014.420 en la configuración evaluada en la tabla de benchmarks |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenamiento T=256; extrapolación en cero-shot evaluada hasta T=8192 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/fp16; no se documenta cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (carga vía PyTorch), más `config.json`, `models.py` y `tokenizer.json` en el repo |
| Libreria | PyTorch |
| Dataset de entrenamiento | roneneldan/TinyStories |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura sustituye los estados ocultos discretos por vectores de K=4 funciones de Cauchy 2D. Cada tensor de activación X de forma T×D se parte en K=4 porciones (D_K = D/4) y se eleva mediante kernels de Cauchy 2D estrictamente causales de tamaño 3×3 con órdenes p_m = 2+m, es decir, decaimientos 1/r⁴, 1/r⁶, 1/r⁸ y 1/r¹⁰. Las proyecciones lineales (W_Q, W_K, W_V, W_O, W_gate, W_up, W_down) se convierten en matrices K×K de funciones de Cauchy 2D con anchura γ aprendible por bloque, manteniendo exactamente 1× los FLOPs de una matmul densa. La atención (`CauchyVecAttention`) usa vectores de funciones por cabeza con QK-Norm, RoPE por componente, un producto interno de Hilbert ponderado entre órdenes y un prior de atención de Cauchy multiorden. El bloque `CauchyVecSwiGLU` eleva tanto X como H como vectores de funciones, y el readout final evalúa cada función componente en puntos 2D causales continuos aprendibles antes de una combinación cruzada entre órdenes y la `lm_head`.

El entrenamiento se realizó sobre TinyStories con T=256, en paridad de parámetros y FLOPs (119,72 TFLOPs) frente a una línea base SOTA estilo Llama3/Qwen3 (GQA + RoPE + QK-Norm + SwiGLU + RMSNorm). La model card no documenta número de tokens totales, composición del dataset ni uso de RLHF/DPO; el entrenamiento se describe como pretraining puro. Se declara causalidad estricta con `max_diff = 0.00e+00` entre tokens pasados. No se mencionan innovaciones como decodificación especulativa ni atención lineal clásica; la innovación central es la representación en funciones de Cauchy y el prior de atención multiorden.

## Capacidades

- Generación de texto causal en inglés, orientada a historias cortas y vocabulario sencillo (dominio TinyStories).
- Modelado de lenguaje autorregresivo con atención causal estricta.
- Extrapolación de contexto en cero-shot hasta T=8192 pese a entrenar con T=256, según los benchmarks declarados.
- Razonamiento y matemáticas: no disponible (no se documenta).
- Código: no disponible (no se documenta).
- Visión, audio: no soportado.
- Tool calling / function calling: no soportado (no se documenta).
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: representación de estados ocultos como vector de funciones de Cauchy 2D con decaimiento algebraico multiorden y prior de atención de Cauchy aprendible.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible (1M parámetros, 119,72 TFLOPs) para estudiar si la representación en funciones de Cauchy mejora la extrapolación de contexto frente a GQA+RoPE.
- Experimentos de extrapolación de contexto en cero-shot: permite evaluar el comportamiento de la perplexidad al pasar de T=256 a T=8192 sin reentrenamiento, con la tabla de benchmarks como referencia.
- Prototipado académico de mecanismos de atención: el prior de Cauchy multiorden y el producto interno de Hilbert ponderado se pueden aislar y comparar con atención estándar en tareas de modelado de lenguaje a pequeña escala.
- Generación de historias infantiles sintéticas en inglés: dado su entrenamiento en TinyStories, puede generar continuaciones simples de cuentos con vocabulario limitado para pruebas de pipelines de generación.
- Validación de causalidad en implementaciones propias: el modelo declara causalidad estricta (`max_diff = 0.00e+00`), útil como caso de test para verificar máscaras causales en kernels personalizados.
- Docencia y divulgación: por su tamaño reducido (1,01M parámetros) y su código autocontenido (`models.py` en el repo), es adecuado para explicar representaciones continuas de estados ocultos en cursos de deep learning.
- Pruebas de infraestructura de inferencia ligera: al caber en CPU y en cualquier GPU consumer, sirve para validar scripts de carga de safetensors, tokenizador y generación con temperatura y top-k.

## Benchmarks y rendimiento

Resultados declarados en la model card (1M iso-parámetro, 119,72 TFLOPs iso-FLOP, pretraining con T=256):

| Modelo | Params | Steps | Val Loss (T=256) | Val PPL | T=1024 PPL | T=2048 PPL | T=4096 PPL | T=8192 PPL | Bucket 4096-8192 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `sota` (GQA+RoPE+QK-Norm+SwiGLU) | 1.012.704 | 2.000 | 2,0424 | 7,71 | 10,63 | 13,25 | 20,49 | 30,65 | 45,64 |
| `cauchy_p2_all_matmul` (5x3, p=2 escalar) | 1.013.073 | 1.851 | 2,0429 | 7,71 | 9,75 | 11,69 | 16,94 | 25,46 | 37,55 |
| `cauchy_p2_all_matmul` (3x3, p=2 escalar) | 1.013.073 | 1.906 | 2,0408 | 7,70 | 9,89 | 11,95 | 17,44 | 25,68 | 37,72 |
| `cauchy-vec-func-1m` (3x3, K=4, p=2..5) | 1.014.420 | 1.887 | 2,0228 | 7,56 | 9,31 | 10,77 | 14,84 | 20,98 | 29,44 |

Según la model card, esto supone un -31,5 % de PPL global y un -35,5 % en el tramo lejano (4096-8192) frente a la línea base `sota` a 32× de extrapolación de contexto en cero-shot (T=8192). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB en fp32 para 1,01M parámetros (4 bytes/parámetro ≈ 4,1 MB de pesos, más activaciones y KV cache despreciables); en la práctica, cualquier dispositivo con unos pocos cientos de MB libres es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso iGPU es más que suficiente.
- Cabe en GPU consumer: sí, en todas, con margen amplio.
- Opciones de despliegue: carga directa con PyTorch y safetensors usando `models.py` del repo (no es un modelo estándar de transformers, por lo que no se puede cargar con `AutoModel`); vLLM, llama.cpp, Ollama y TGI no son compatibles de forma nativa al tratarse de una arquitectura personalizada sin soporte en esas herramientas. El tokenizador se carga con la librería `tokenizers` desde `tokenizer.json`.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño (1M parámetros) y la ventana corta de entrenamiento (T=256), se espera una inferencia muy rápida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cauchy-vec-func-1m` | 1,01M (1,11M en metadatos) | Entrenamiento T=256; extrapolación evaluada a T=8192 | Vector de funciones de Cauchy 2D + prior de Cauchy multiorden | MIT | Hugging Face (0 descargas, 0 likes) |
| `sota` (línea base de la model card: GQA+RoPE+QK-Norm+SwiGLU) | 1,01M | T=256 | Transformer estándar moderno | no disponible (línea base interna) | No publicado como modelo independiente |
| `cauchy_p2_all_matmul` (variantes de la model card) | 1,01M | T=256 | Cauchy escalar p=2 | no disponible | No publicado como modelo independiente |

No se dispone de comparación con modelos públicos de tamaño similar (por ejemplo, modelos TinyStories de 1M-10M parámetros) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación a escala de juguete (1M parámetros): no es apto para tareas de producción reales ni para conocimiento general.
- Entrenado exclusivamente en TinyStories: el vocabulario y los patrones son muy limitados (cuentos infantiles en inglés); el rendimiento fuera de ese dominio será pobre.
- Solo inglés; no hay soporte multilingüe.
- Riesgo de alucinación: alto en el sentido de que el modelo generará texto plausible pero sin base factual fuera del dominio de entrenamiento; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la model card; al entrenarse en TinyStories, hereda los sesgos de ese corpus sintético.
- Contexto: aunque se declara extrapolación a T=8192, la ventana de entrenamiento es de 256 tokens; la calidad más allá de ese rango depende de la generalización del mecanismo de Cauchy y no está garantizada en dominios distintos.
- Licencia MIT: permite uso comercial, pero el modelo no tiene utilidad práctica comercial por su tamaño y dominio.
- No compatible con herramientas estándar (transformers, vLLM, llama.cpp, Ollama): requiere cargar `models.py` del repo, lo que implica confiar en código de terceros y asumir su mantenimiento.
- Repo con 0 descargas y 0 likes y creado en diciembre de 2026: sin validación externa ni comunidad; los resultados de benchmarks son autoinformados por el autor.
- No se documentan datos de cuantización, ni número de tokens de entrenamiento, ni composición exacta del dataset más allá de TinyStories.

## Enlaces

- Hugging Face: https://huggingface.co/Mikeyyyyhyyhyyyyyh/cauchy-vec-func-1m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
