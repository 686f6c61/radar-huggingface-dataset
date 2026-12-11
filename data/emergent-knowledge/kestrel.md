# Emergent-Knowledge/kestrel

## Resumen

Kestrel es un modelo de lenguaje base en inglés de 98,6 millones de parámetros desarrollado por Emergent Knowledge, entrenado desde cero sobre 110.000 millones de tokens brutos (43.890 millones de posiciones forward) en una única GPU. Se presenta como el primer checkpoint a escala completa tras Kestrel Preview y combina una columna vertebral híbrida recurrente, memoria de n-gramas tensorizada y entrenamiento con superposición de tokens decreciente. Su objetivo es explorar hasta dónde puede llegar un modelo por debajo de los 100 millones de parámetros con un preentrenamiento cuidadoso.

El modelo emplea una arquitectura de 24 capas (dimensión oculta 576) que alterna en proporción 3:1 entre Gated DeltaNet-2 y atención con query agrupada, con residuales de atención por bloques y embeddings de n-gramas tensorizados (TN-gram) de órdenes 2 a 5. Está pensado para investigación, experimentación con fine-tuning y estudio de arquitecturas eficientes en muestra, no como modelo de producción generalista.

Su relevancia actual radica en que demuestra que un modelo sub-100M puede alcanzar resultados razonables en tareas estructuradas de razonamiento y recuperación cuando se le aplican técnicas de entrenamiento poco convencionales, manteniendo un tamaño que cabe en memoria en cualquier dispositivo. La ventana de contexto es de solo 2.048 tokens, lo que acota su uso a tareas de contexto corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas alternando 3:1 Gated DeltaNet-2 (18 capas, 4 cabezas × 128) y Grouped-Query Attention (6 capas, 9 cabezas query / 3 key-value × 64, RoPE, QK-norm, value residual mixing); SwiGLU con tamaño intermedio 1.088; Block Attention Residuals en 8 bloques de 3 capas; TN-gram en órdenes 2-5 (rango CP 224) insertado antes de las capas 2 y 18 |
| Parametros totales | 98.631.096 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch plano con `trust_remote_code=True`; requiere código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

Kestrel es un modelo híbrido de 24 capas con dimensión oculta 576. La columna vertebral alterna en proporción 3:1 entre Gated DeltaNet-2 (18 capas, 4 cabezas de 128) y atención con query agrupada (6 capas, 9 cabezas query y 3 key-value de 64, con RoPE, QK-norm y value residual mixing). La feed-forward usa SwiGLU con tamaño intermedio 1.088. Los residuales se gestionan mediante Block Attention Residuals agrupados en 8 bloques de 3 capas, y se incorpora memoria de n-gramas tensorizada (TN-gram) en órdenes 2, 3, 4 y 5 con rango CP 224, insertada antes de las capas 2 y 18. El tokenizador es BPE de 4.100 tokens (4.160 con padding).

El entrenamiento se ejecutó durante 142.011 pasos en una única GPU RTX PRO 6000 Blackwell, en dos fases. La primera consistió en 91.148 pasos de Decaying Token-Superposition Training (90.000 millones de tokens brutos / 23.890 millones de posiciones forward) sobre `OptimalScale/ClimbMix` globalmente mezclado, reduciendo el tamaño de bolsa de 7 a 2 en etapas de 15.000 millones de tokens, con warmup lineal de 1.000 pasos y TN-gram desactivado (`tn_scale = 0.0`). La segunda fase, de 50.863 pasos (20.000 millones de tokens), aplicó predicción estándar del siguiente token y un cooldown 1 − √t (batch de 192 × 2.048) sobre una mezcla de 18 fuentes descontaminada a 16-gramas que abarca texto web, libros de texto, preguntas y respuestas, matemáticas, ciencia y aritmética procedural, con rampa de TN-gram de 0,0 a 1,0 en los primeros 1.000 pasos. La optimización usó Muon equilibrado por filas (MuonEq-R, lr pico 0,01, weight decay 0,05) en pesos 2-D y AdamW (lr pico 3e-3) en embeddings, normas, convoluciones y factores de memoria.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 2.048 tokens.
- Razonamiento estructurado y preguntas con alta carga de recuperación, donde la arquitectura híbrida recurrente rinde especialmente bien según el autor.
- Aritmética procedural y tareas matemáticas básicas, gracias a la composición del dataset de la segunda fase.
- Preguntas y respuestas y comprensión lectora de contexto corto.
- Modelo base: no incluye ajuste por instrucciones ni alineación (no hay RLHF/DPO documentado), por lo que requiere fine-tuning para tareas conversacionales.
- Soporte de tool calling / function calling: no disponible de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas eficientes: Kestrel sirve como banco de pruebas para estudiar el rendimiento de Gated DeltaNet-2, TN-gram y Block Attention Residuals frente a transformers convencionales del mismo tamaño, gracias a su implementación en PyTorch plano sin extensiones CUDA.
- Fine-tuning para clasificación y extracción de información en inglés: con 98,6M de parámetros y licencia Apache-2.0, se puede ajustar en una sola GPU consumer para tareas de etiquetado, análisis de sentimiento o extracción de entidades en dominios acotados.
- Generación de texto asistida en dominios estructurados: su mezcla de entrenamiento con matemáticas, ciencia y aritmética procedural lo hace adecuado para completar explicaciones técnicas breves o resolver problemas aritméticos simples en un pipeline de generación aumentada.
- Educación y prototipado de asistentes de contexto corto: para responder preguntas sobre fragmentos de documentación de hasta 2.048 tokens, con la ventaja de que el modelo cabe en CPU y Apple Silicon sin extensiones personalizadas.
- Evaluación comparativa de modelos pequeños: útil como referencia sub-100M en suites como Open SLM Leaderboard para contrastar técnicas de entrenamiento (superposición de tokens, MuonEq) frente a recetas estándar.
- Despliegue en entornos con recursos muy limitados: al ocupar unos 0,4 GB en safetensors, puede ejecutarse en dispositivos de borde o en CPU para generación de texto de baja latencia y contexto corto, siempre que se acepte su nature base y su limitación al inglés.

## Benchmarks y rendimiento

Evaluación zero-shot (`limit=None`) en la suite de Open SLM Leaderboard (`lm-eval`, `acc_norm` en ARC, HellaSwag y PIQA; log-verosimilitud de continuación oficial en ArithMark-3):

| Benchmark | Kestrel (98,6M, 110,0B brutos) |
|---|---:|
| ARC-Easy | 56,57% |
| ARC-Challenge | 28,75% |
| HellaSwag | 42,00% |
| PIQA | 66,54% |
| ArithMark-3 | 41,80% |
| Intelligence Index (3-bench) | 26,43 |
| Intelligence Index (legacy AM-3 ponderado) | 25,71 |

La pérdida NLL de validación en held-out se sitúa en 1,987. Frente a Kestrel Preview (7.850 millones de tokens), el escalado al calendario completo de 110.000 millones eleva HellaSwag en +7,5 puntos y ARC-Easy en +4,0 puntos. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en precisión completa (98,6M de parámetros); menos de 0,2 GB en cuantización de 8 bits, aunque no se documentan tipos de cuantización oficiales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el entrenamiento se realizó en una RTX PRO 6000 Blackwell, pero la inferencia cabe en GPUs consumer muy modestas (GTX 1650, RTX 3050, etc.).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU y Apple Silicon, ya que se exporta en PyTorch plano sin extensiones CUDA personalizadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el código personalizado puede complicar su integración en estos frameworks.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Kestrel | 98,6M | 2.048 | Apache-2.0 | Hugging Face | Híbrido Gated DeltaNet-2 + GQA + TN-gram; solo inglés |
| SmolLM2-135M | 135M | 8.192 | Apache-2.0 | Hugging Face | Transformer estándar, multilingüe, ampliamente adoptado |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | Hugging Face | Mayor tamaño y contexto; multilingüe |
| Pythia-70M | 70M | 2.048 | Apache-2.0 | Hugging Face | Transformer estándar, solo inglés, referencia académica |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de benchmarks de Kestrel solo permiten compararlo con su propio preview.

## Limitaciones y advertencias

- Modelo base sin alineación: no ha pasado por RLHF ni DPO, por lo que puede generar contenido sesgado, tóxico o incoherente sin un fine-tuning previo.
- Riesgo de alucinación elevado: con 98,6M de parámetros, su conocimiento del mundo es limitado y propenso a inventar hechos, especialmente en preguntas de sentido común.
- Ventana de contexto muy corta (2.048 tokens): inadecuado para documentos largos, conversaciones multi-turno extensas o tareas de recuperación sobre corpus amplios.
- Solo inglés: no soporta otros idiomas de forma fiable.
- Requiere `trust_remote_code=True` y código personalizado, lo que puede impedir su uso en frameworks de despliegue estándar y añade superficie de riesgo en la cadena de suministro.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo base sin garantías, el usuario asume la responsabilidad de evaluar sesgos y calidad antes de producción.
- Sin datos publicados de cuantización ni de latencia/throughput, lo que dificulta planificar despliegues de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel
- Kestrel Preview: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: arXiv:2605.22791
- Paper Attention Residuals: arXiv:2603.15031
- Paper TN-gram: arXiv:2606.08347
- Paper Token-Superposition Training: arXiv:2605.06546
- Paper MuonEq: arXiv:2603.28254
