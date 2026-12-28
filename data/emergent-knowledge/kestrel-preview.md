# Emergent-Knowledge/kestrel-preview

## Resumen

Kestrel Preview es un modelo de lenguaje base en inglés de 98,6 millones de parámetros desarrollado por Emergent-Knowledge. Se trata de un checkpoint experimental y abierto, entrenado desde cero en una única ejecución de unas 8 horas sobre una GPU, y concebido como validación temprana de la arquitectura Kestrel: un backbone híbrido recurrente (Gated DeltaNet-2) combinado con atención agrupada (GQA), memoria n-grama tensorizada (TN-gram) y entrenamiento con superposición de tokens.

El modelo se ha entrenado con un presupuesto mínimo de datos (7,85 mil millones de tokens brutos, 3,15 mil millones de posiciones forward) y una ventana de contexto de 2.048 tokens, por lo que su utilidad práctica es limitada y su interés es fundamentalmente de investigación. Su relevancia radica en que demuestra que sesgos inductivos híbridos permiten superar un índice de inteligencia agregado de 20 con apenas unos 8B de tokens, sirviendo como referencia transparente para los desarrolladores que quieran estudiar arquitecturas recurrentes híbridas a escala pequeña.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors y código de modelo personalizado que requiere `trust_remote_code=True` en Transformers. Es un modelo base, no ajustado con instrucciones ni preferencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 3:1 Gated DeltaNet-2 (18 capas, 4 cabezas x 128) a GQA (6 capas, 9 cabezas query / 3 KV x 64, RoPE, QK-norm, value residual mixing) |
| Parametros totales | 98.631.096 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo consta de 24 capas con dimensión oculta 576 y feed-forward SwiGLU de dimensión 1.088. El backbone alterna capas de Gated DeltaNet-2 (18 capas, 4 cabezas de 128) con capas de Grouped-Query Attention (6 capas, 9 cabezas query sobre 3 cabezas key-value de 64, con RoPE, QK-norm y value residual mixing). Los residuales usan Block Attention Residuals organizados en 8 bloques de 3 capas. La memoria incorpora embeddings n-grama tensorizados TN-gram de órdenes 2, 3, 4 y 5 con rango CP de 224, insertados antes de las capas 2 y 18. El tokenizador es el de MinimaLabs/KLM-1.6 (4.100 tokens, 4.160 con padding) bajo licencia Apache-2.0.

El entrenamiento abarcó 12.000 pasos (lote 128 x 2.048) en aproximadamente 8,1 horas sobre una RTX PRO 6000 Blackwell. Los pasos 0–2.999 ejecutaron una fase de Token-Superposition (`s = 7`, unos 5,50B tokens brutos de ClimbMix) con TN-gram desactivado; los pasos 3.000–11.999 usaron predicción estándar del siguiente token con decaimiento de learning rate `1 − √t` sobre una mezcla equilibrada y descontaminada de ClimbMix, FinePhrase, Cosmopedia v2, FineWeb-Edu, Dolmino Q&A y flashcards, WikiHow, Pretrain-Behaviors, FineMath-4+, OpenMathInstruct-2, Dolmino math, SciQ/QASC y aritmética procedural, con rampa de TN-gram durante 763 pasos. La optimización combinó MuonEq-R (lr 0.01, weight decay 0.05) para pesas 2-D y AdamW (lr 3e-3) para embeddings, normas, convoluciones y factores de memoria.

## Capacidades

- Generación de texto en inglés en modo base (continuación de secuencia, sin formato de instrucciones).
- Razonamiento aritmético básico, evaluado en ArithMark-3.
- Sentido común y comprensión lectora a nivel incipiente (ARC, HellaSwag, PIQA).
- Capacidades básicas de matemáticas por exposición a FineMath-4+, OpenMathInstruct-2 y datos procedurales.
- No dispone de ventana larga: el contexto está limitado a 2.048 tokens.
- No es un modelo ajustado con RLHF ni DPO; no ofrece tool calling, function calling ni soporte para agentes de forma fiable.
- Solo inglés; sin capacidades multilingües ni multimodales.

## Casos de uso

- Investigación sobre arquitecturas híbridas recurrentes: sirve como referencia reproducible para estudiar el efecto de Gated DeltaNet-2, Block Attention Residuals y TN-gram frente a transformers densos de igual tamaño.
- Experimentos de tokenización y embeddings n-grama: permite probar el tokenizador de KLM-1.6 y el módulo TN-gram de forma aislada en un checkpoint pequeño.
- Benchmarking de inferencia portable: es ejecutable en CPU, Apple Silicon o CUDA sin kernels personalizados, útil para medir latencia y cuantización en entornos sin GPU dedicada.
- Evaluación educativa de técnicas de entrenamiento: demuestra el concepto de Token-Superposition y MuonEq-R en un run corto y reproducible.
- Pruebas de infraestructura y pipelines de entrenamiento: su tamaño (0,4 GB) permite validar scripts de `lm-eval`, checkpoints y despliegue con `trust_remote_code` en minutos.
- Generación de texto exploratoria en inglés: útil para demostraciones de continuaciones simples, análisis de perplejidad o tareas de relleno de plantillas en entornos de investigación controlados.

## Benchmarks y rendimiento

Evaluación zero-shot en el conjunto de la Open SLM Leaderboard (`lm-eval` 0.4.13, `acc_norm` en ARC, HellaSwag y PIQA; scoring de verosimilitud de continuación oficial en ArithMark-3):

| Benchmark | Kestrel Preview (98,6M, 7,85B raw) |
|---|---:|
| ARC-Easy | 52,53% |
| ARC-Challenge | 26,11% |
| HellaSwag | 34,50% |
| PIQA | 63,76% |
| ArithMark-3 | 41,00% |
| Intelligence Index | 20,04 |

## Requisitos de hardware

- VRAM estimada: cabe holgadamente en cualquier GPU con 1–2 GB libres en fp32 (98,6M parámetros x 4 bytes ≈ 0,4 GB); en bf16/fp16 ≈ 0,2 GB. La cuantización a 8 bits o 4 bits reduciría el consumo por debajo de 0,1 GB, aunque el autor no ha publicado esquemas GGUF.
- GPU recomendadas: no requiere hardware de datacenter; ejecutable en RTX 4090, RTX 3090, RTX PRO 6000 Blackwell (configuración de entrenamiento) y cualquier GPU con soporte CUDA estándar. Por su naturaleza, funciona en CPU y Apple Silicon sin kernels personalizados.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo moderna, incluso en tarjetas con 4 GB o menos, y en Raspberry Pi con CPU para inferencia lenta.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, `lm-eval` 0.4.13 y backend PyTorch nativo (CUDA, MPS, CPU). No se ha confirmado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones; en una GPU de consumo se espera una generación de decenas a cientos de tokens por segundo dado el tamaño, aunque no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Kestrel Preview | 98,6M | 2.048 | Apache-2.0 | Hugging Face (repo 0,4 GB) |
| MinimaLabs/KLM-1.6 | no disponible | no disponible | Apache-2.0 | Hugging Face (tokenizador e inspiración arquitectónica) |
| No disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos con otros modelos de 100M en los mismos benchmarks, ni de datos detallados de KLM-1.6 más allá de su uso como base del tokenizador.

## Limitaciones y advertencias

- Modelo base experimental: no está ajustado para seguir instrucciones, mantener diálogos ni usar plantillas de chat; las salidas deben tratarse como continuaciones de texto.
- Presupuesto de entrenamiento muy reducido (7,85B tokens brutos): el rendimiento en sentido común (HellaSwag 34,50%, PIQA 63,76%) es bajo y claramente insuficiente para producción.
- Ventana de contexto de solo 2.048 tokens: no apto para tareas de documento largo, RAG con muchos fragmentos ni conversaciones extensas.
- Riesgo de alucinación elevado derivado de su tamaño y del escaso número de parámetros; no debe usarse para generación fiable de hechos.
- Monolingüe: no soporta castellano ni otros idiomas.
- Licencia Apache-2.0 permisiva, pero el código de modelo personalizado (`trust_remote_code=True`) se ejecuta con los privilegios del usuario y debe auditarse antes de desplegarlo en entornos de producción.
- No se han publicado esquemas de cuantización ni benchmarks de latencia, lo que dificulta planificar despliegues en producción.
- El nombre incluye "preview", lo que indica que la familia Kestrel publicará checkpoints superiores; conviene no fijar dependencias de producción sobre este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Modelo completo (referencia): https://huggingface.co/Emergent-Knowledge/kestrel
- Tokenizador base: https://huggingface.co/MinimaLabs/KLM-1.6
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Lium (compute): https://lium.io
- Gated DeltaNet-2: arXiv:2605.22791
- Attention Residuals: arXiv:2603.15031
- TN-gram: arXiv:2606.08347
- Token-Superposition Training: arXiv:2605.06546
- MuonEq: arXiv:2603.28254
