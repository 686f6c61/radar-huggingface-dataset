# Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `full_attention` de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario Hooshaai dentro del proyecto NeuralOps (`tahamajs/NeuralOps`), un marco de "attention surgery" orientado a estudiar operadores de atención subcuadráticos y su impacto en modelos causales compactos.

El modelo no pretende ser un asistente de propósito general, sino un artefacto de investigación que documenta el coste y la recuperación de una cirugía arquitectónica agresiva: tras el transplante de capas la perplejidad en WikiText-2 se dispara a 460.802,45 y, tras la destilación, se reduce a 215,59, todavía muy lejos del profesor original (15,38). Con 535 millones de parámetros de pesos y licencia MIT, su interés está en la reproducibilidad del protocolo de destilación y en el análisis de topologías híbridas de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con cirugía de atención híbrida 3:1: 18/24 capas con operador `FullAttention` de NeuralOps y 6/24 capas nativas GQA |
| Parametros totales | 535.364.224 (metadatos del Hub); la model card cita 494M para el modelo base Qwen2.5-0.5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la evaluación se realizó con longitud de secuencia 512; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, aunque la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (los artefactos publicados son pesos FP16 completos de 1021,18 MB más un adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (enlace a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`) |
| Formato de pesos | Safetensors (pesos FP16 completos + adaptador); librería `neuralops` |

## Arquitectura y entrenamiento

El punto de partida es `Qwen/Qwen2.5-0.5B`, un transformer causal denso de 24 capas, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV (GQA) y dimensión por cabeza de 64, con RoPE (theta = 1.000.000). Sobre esa base se aplica una "cirugía" determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se sustituyen por `FullAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención softmax GQA preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida, para evitar el colapso de proyecciones sin inicializar. El operador `FullAttention` es atención multi-cabeza escalada estándar (Vaswani et al., 2017) con soporte causal, dispatch de kernels en tres niveles (CUDA / Triton / PyTorch).

La destilación se ejecutó con la arquitectura de caché offline de representaciones de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM dedicada al profesor. La etapa 1 (30 % del presupuesto, 117 pasos) congela el backbone y entrena solo módulos de atención y layer norms con pesos maestros FP32, AMP FP16 con GradScaler, AdamW (lr=2,0e-4, weight decay 0,01, clipping de gradiente 1,0) y una pérdida de alineación por capas de MSE más 0,25·(1 − coseno). La etapa 2 (70 % del presupuesto, 269 pasos) realiza destilación de representaciones extremo a extremo con una pérdida de alineación por capas más estricta. Los datos de entrenamiento son WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), en inglés.

## Capacidades

- Generación de texto causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno básica (pipeline `text-generation`, etiqueta `conversational`), aunque la calidad está degradada respecto al modelo original.
- Razonamiento, código y matemáticas: capacidades heredadas del base, pero sin evaluación publicada en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Capacidades especiales: ninguno de los extras habituales (modo thinking, visión, audio) está documentado; el interés está en el operador de atención y el protocolo de destilación.

## Casos de uso

- Investigación en operadores de atención subcuadráticos: sirve como referencia reproducible de cómo sustituir atención GQA por un operador alternativo en un modelo causal pequeño y medir la caída y recuperación de perplejidad.
- Estudio de topologías híbridas de atención: permite comparar la ratio 3:1 (18 capas transplantadas, 6 nativas) frente a otras configuraciones del zoo de NeuralOps usando la misma receta de destilación.
- Validación de protocolos de destilación de representaciones: el par de etapas (alineación con backbone congelado y destilación extremo a extremo) y la caché offline de representaciones se pueden replicar en una sola RTX 3090 de 24 GB sin mantener el profesor en GPU.
- Benchmarking de perplejidad en WikiText-2: punto de partida para medir el efecto de la cirugía (460.802,45 antes de destilar frente a 215,59 después) con una métrica estándar y un split fijo (`validation`, secuencia 512).
- Experimentos de eficiencia en hardware de consumo: al ser un modelo de 0,5B en FP16 (1021,18 MB), cabe en GPUs de gama media y permite iterar rápidamente sobre variantes de atención.
- Docencia y formación técnica: ejemplo didáctico de cirugía arquitectónica, adaptadores de atención y destilación de estados ocultos en un modelo abierto con licencia MIT.
- Generación de texto en inglés de baja exigencia: solo si se acepta una perplejidad muy superior a la del Qwen2.5-0.5B original; no es adecuado para producción orientada a calidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`). Evaluación en WikiText-2 (`wikitext-2-raw-v1`), split `validation`, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, sobre NVIDIA GeForce RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante tras la cirugía | 460.802,45 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación (post-KD) | 215,59 | Métrica declarada en el `model-index` |
| Delta absoluto de perplejidad | −460.586,86 | Cambio logrado con la destilación |
| Reducción relativa de perplejidad | 99,95 % | Recuperación desde el pico posterior a la cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 1,1-1,3 GB para los pesos (1021,18 MB de pesos FP16 más el adaptador) más la caché KV y activaciones; con contexto de 512 tokens el consumo total queda holgadamente por debajo de 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB, pero la inferencia no requiere esa clase de hardware.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y también en GPUs integradas con suficiente memoria compartida para contextos cortos.
- Opciones de despliegue: la librería declarada es `neuralops` (con dispatch CUDA / Triton / PyTorch), por lo que la carga requiere ese entorno; no hay artefactos GGUF publicados, de modo que llama.cpp u Ollama no son viables sin convertir previamente los pesos y reimplementar el operador `FullAttention`. vLLM y TGI no están confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2 | 535.364.224 | No disponible (evaluado a 512) | 215,59 (post-KD, no verificado) | MIT | Hugging Face, librería `neuralops` |
| Qwen/Qwen2.5-0.5B (profesor) | 494M (según model card) | Hasta 32.768 tokens según el modelo base | 15,38 (referencia del autor) | Qwen Research License (según el modelo base; no confirmado en la información disponible) | Hugging Face, ecosistema transformers |
| Otras variantes del NeuralOps Attention Surgery Zoo | No disponible | No disponible | No disponible | MIT (repositorio NeuralOps) | No disponible en la información proporcionada |

La comparación relevante es frente al propio profesor: el checkpoint destilado multiplica por unas 14 veces la perplejidad del Qwen2.5-0.5B original, lo que lo sitúa como artefacto de investigación y no como sustituto funcional del modelo base.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad post-destilación (215,59) es aproximadamente 14 veces la del profesor (15,38); no es adecuado para tareas de producción que exijan coherencia cercana al modelo original.
- Métrica no verificada: el resultado de perplejidad está marcado como `verified: false` y procede únicamente del autor.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen2.5-0.5B y entrenarse solo con WikiText-2 en inglés, es esperable el sesgo del corpus y del modelo base, pero no hay evaluación publicada.
- Riesgo de alucinación: alto en la práctica, dado el nivel de perplejidad; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de idioma: solo inglés según los metadatos; el resto de idiomas del modelo base no están garantizados tras la cirugía y la destilación.
- Limitaciones de contexto: la única evaluación publicada usa secuencias de 512 tokens; no hay datos sobre el comportamiento con contextos más largos tras sustituir 18 capas de atención GQA por `FullAttention`.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base Qwen2.5-0.5B tiene su propia licencia; conviene revisar ambas antes de un uso comercial.
- Dependencia de la librería `neuralops`: la carga requiere el operador `FullAttention` y el `QwenAttentionAdapter`, por lo que no es un checkpoint estándar de `transformers` y la portabilidad a otros runtimes no está garantizada.
- Caveat de producción: el entrenamiento se hizo exclusivamente sobre WikiText-2, un corpus enciclopédico; no hay evidencia de generalización a diálogo, código o instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `FullAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
