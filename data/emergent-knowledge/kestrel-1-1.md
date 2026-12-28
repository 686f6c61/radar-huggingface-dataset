# Emergent-Knowledge/kestrel-1.1

## Resumen

Kestrel 1.1 es un modelo de lenguaje base de 98,6 millones de parámetros desarrollado por Emergent Knowledge, entrenado desde cero y especializado en inglés. Se trata de la continuación de Kestrel, con el que comparte arquitectura, tokenizador y los primeros 90.000 millones de tokens de entrenamiento; en esta versión el cooldown se amplió de 20.000 a 50.000 millones de tokens para medir cuánto más puede aprender un modelo de este tamaño con un ajuste final más largo.

El modelo emplea una arquitectura híbrida recurrente de 24 capas que combina capas Gated DeltaNet-2 con capas de atención grouped-query, además de residuales de atención por bloques, memoria TN-gram y entrenamiento con superposición de tokens. Con 98.631.096 parámetros, el modelo ocupa aproximadamente 395 MB en pesos FP32 y está diseñado como modelo de completado de texto (no instruct).

Su relevancia radica en ser un caso de estudio abierto sobre eficiencia en modelos pequeños: alcanza una puntuación de 28,45 en el índice de inteligencia de tres benchmarks de la Open SLM Leaderboard, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente: 24 capas (18 Gated DeltaNet-2 + 6 grouped-query attention), SwiGLU, residuales de atención por bloques, memoria TN-gram |
| Parámetros totales | 98.631.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (pesos publicados en FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, `trust_remote_code`) |

## Arquitectura y entrenamiento

Kestrel 1.1 usa el mismo híbrido recurrente de 24 capas que Kestrel: por cada grupo de cuatro capas se combinan tres capas Gated DeltaNet-2 con una capa de atención grouped-query. La anchura oculta es de 576; las 18 capas recurrentes tienen 4 cabezas de anchura 128, y las 6 capas de atención tienen 9 cabezas de consulta y 3 de clave/valor de anchura 64. Las capas feed-forward son SwiGLU con anchura intermedia de 1.088. Los residuales usan Block Attention Residuals en 8 bloques de 3 capas. Antes de las capas 2 y 18 se inserta memoria TN-gram de órdenes 2 a 5 con rango 224. Los embeddings de entrada sirven también como pesos de salida. El tokenizador es BPE con vocabulario de 4.100 tokens ampliado a 4.160 filas.

El entrenamiento vio 140.000 millones de tokens brutos sobre 73.890 millones de posiciones forward. En la primera etapa se aplicó superposición de tokens (varios tokens procesados en una misma posición), reduciendo gradualmente el tamaño del grupo de siete a dos tokens; en la segunda etapa cada token ocupó una posición y se redujo el learning rate a lo largo de 50.000 millones de tokens. También se revisó la mezcla de datos, cuyas fuentes y proporciones no se publican. El optimizador fue MuonEq-R junto con AdamW, sobre una GPU RTX PRO 6000 Blackwell. Los pesos corresponden al paso final de preentrenamiento 218.305, con pérdida de validación retenida de 1,9528 nats por token. No se aplicó instruction tuning ni RLHF/DPO.

## Capacidades

- Generación de texto y completado de pasajes en inglés mediante predicción del siguiente token.
- Razonamiento básico y respuesta a preguntas de opción múltiple (evaluado en ARC, HellaSwag y PIQA).
- Aritmética elemental, evaluada con ArithMark-3 (45,30%).
- Capacidad de modelado de contexto de 2.048 tokens gracias a la combinación de capas recurrentes y de atención.
- Memoria TN-gram integrada para capturar dependencias n-grama de órdenes 2 a 5.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento con etiquetas think.
- No dispone de capacidades de visión, audio ni agentes multi-paso.
- No está ajustado para chat: no es un modelo instruct.

## Casos de uso

- Autocompletado de texto en editores o entornos de desarrollo: el modelo completa pasajes en inglés a partir de un prefijo, con una ventana de 2.048 tokens adecuada para fragmentos cortos y con un coste de inferencia muy bajo (395 MB en FP32).
- Prototipado de investigación en arquitecturas híbridas: sirve como referencia reproducible para estudiar Gated DeltaNet-2, residuales de atención y superposición de tokens en un modelo pequeño y abierto.
- Generación de datos sintéticos a pequeña escala: puede producir continuaciones de texto para aumentar corpus de entrenamiento o evaluación en inglés, validando posteriormente la calidad.
- Evaluación comparativa de modelos pequeños: al publicarse resultados en la Open SLM Leaderboard con reglas de puntuación explícitas, permite contrastar métodos de entrenamiento en el rango de 100 millones de parámetros.
- Clasificación por verosimilitud de continuaciones: el modelo se puede usar para puntuar opciones de respuesta (log-likelihood normalizada), como se hace en las tareas de ARC, HellaSwag y PIQA.
- Educación y divulgación sobre LLM: su tamaño permite ejecutar y examinar el modelo completo en una GPU de consumo, lo que facilita explicar entrenamiento, tokenización y arquitectura en cursos o talleres.
- Experimentos de destilación o ajuste fino: al ser un modelo base con licencia Apache 2.0, puede servir de punto de partida para ajustes supervisados en tareas concretas en inglés.

## Benchmarks y rendimiento

| Benchmark | Kestrel | Kestrel 1.1 |
|---|---:|---:|
| ARC-Easy | 56,86% | 57,79% |
| ARC-Challenge | 28,67% | 28,75% |
| HellaSwag | 41,93% | 43,40% |
| PIQA | 66,54% | 68,23% |
| ArithMark-3 | 42,00% | 45,30% |
| Intelligence Index (3 benchmarks) | 26,45 | 28,45 |

Evaluación zero-shot con `lm-eval` 0.4.12, splits completos, puntuación por log-verosimilitud de la continuación dividida por el número de caracteres (y por tokens en ArithMark-3). El índice promedia puntuaciones ajustadas por azar de HellaSwag, PIQA y ARC (Easy y Challenge con igual peso); ArithMark-4 queda retenido por el equipo del leaderboard, por lo que la puntuación oficial puede diferir.

## Requisitos de hardware

- VRAM estimada: unos 395 MB en pesos FP32; en FP16/BF16 aproximadamente 200 MB; en cuantización de 8 bits alrededor de 100 MB (no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM libre; el autor entrenó en RTX PRO 6000 Blackwell, pero la inferencia es viable en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier RTX o GPU integrada moderna con suficiente memoria; también es viable en CPU.
- Opciones de despliegue: PyTorch con transformers y `trust_remote_code=True`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al usar código personalizado la integración con esos motores puede requerir trabajo adicional.
- Latencia y throughput: no disponibles. El autor advierte de que la generación recalcula el prefijo en cada paso, por lo que las continuaciones cortas son más rápidas.
- Precisión: al estar publicado en FP32, se recomienda revisar el código antes de habilitar `trust_remote_code`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Kestrel 1.1 | 98,6 M | 2.048 | Apache 2.0 | Base en inglés, arquitectura híbrida recurrente |
| Kestrel | 98,6 M (misma arquitectura) | 2.048 | Apache 2.0 | Versión previa; índice 26,45 frente a 28,45 |
| Kestrel 1.5 | No disponible | No disponible | No disponible | Mencionado por el autor como modelo posterior |
| Kestrel 1.6 | No disponible | No disponible | No disponible | Mencionado por el autor como modelo posterior |

No se dispone en la información proporcionada de datos de otros modelos comparables de tamaño similar (por ejemplo, GPT-2 small o modelos de la familia Pythia) para contrastar benchmarks de forma directa.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: no está diseñado para diálogo ni para seguir instrucciones; funciona mejor como completador de texto.
- Alucinación: el autor advierte explícitamente de que el texto generado puede contener errores factuales.
- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Rendimiento modesto en razonamiento: ARC-Challenge en torno al 29% y HellaSwag en torno al 43% indican capacidades limitadas fuera de tareas simples.
- Código personalizado: requiere `trust_remote_code=True`, por lo que conviene auditar el código antes de ejecutarlo.
- Eficiencia de inferencia: la generación recalcula el prefijo en cada paso, lo que penaliza continuaciones largas.
- Mezcla de datos no pública: no se conocen las fuentes ni proporciones del corpus de entrenamiento, lo que dificulta evaluar sesgos y contaminación.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor y sin evaluación de seguridad específica.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Kestrel (versión previa): https://huggingface.co/Emergent-Knowledge/kestrel
- Kestrel 1.5: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Kestrel 1.6: https://huggingface.co/Emergent-Knowledge/kestrel-1.6
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Paper Attention Residuals: https://arxiv.org/abs/2603.15031
- Paper TN-gram: https://arxiv.org/abs/2606.08347
- Paper Token-Superposition Training: https://arxiv.org/abs/2605.06546
- Paper MuonEq: https://arxiv.org/abs/2603.28254
- Lium (proveedor de cómputo): https://lium.io
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
