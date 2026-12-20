# Hooshaai/qwen-2.5-0.5b-cosformer-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-cosformer-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `CosformerAttention` de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario Hooshaai dentro del proyecto NeuralOps ("Attention Surgery Zoo"), un banco de pruebas para estudiar la viabilidad de operadores de atención subcuadráticos en modelos causales pequenos.

El interés no es la calidad final del modelo, sino el experimento de cirugía de atención: se conservan 6 capas nativas con Grouped-Query Softmax Attention (índices 3, 7, 11, 15, 19 y 23) como anclas de recuperación contextual, mientras que las 18 restantes usan atención lineal Cosformer con adaptador `QwenAttentionAdapter` y herencia exacta de los pesos `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor. El resultado tras la destilación alcanza una perplejidad de 498,61 en WikiText-2 frente a los 15,38 del modelo base, lo que evidencia una degradación muy severa pese a la recuperación del 99,86% respecto al estado inmediatamente posterior a la cirugía (345.903,37).

Es relevante como referencia metodológica para investigadores que evalúan sustituciones de atención lineal en LLM causales, y como ejemplo reproducible de un pipeline de destilación de representaciones ocultas ejecutado en una única RTX 3090 de 24 GB sin cargar el profesor en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atención híbrida: 18/24 capas con `CosformerAttention` (lineal) y 6/24 con GQA Softmax nativa; ratio `hybrid_3_1` |
| Parametros totales | 550.347.154 (metadatos del Hub); el modelo base se cita con 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; no se declara en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1.049,77 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo + adaptador); librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de consulta y 2 cabezas KV, dimensión por cabeza de 64, RoPE con theta=1.000.000). La cirugía sustituye la atención en las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` por `CosformerAttention`, un operador de complejidad lineal con soporte causal autoregresivo y gestión de GQA, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch). Las capas `[3, 7, 11, 15, 19, 23]` mantienen la atención Softmax GQA preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida, evitando colapso por proyecciones no inicializadas.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada con la arquitectura de caché offline de representaciones de NeuralOps en una RTX 3090 de 24 GB y 0 MB de VRAM dedicada al profesor. La etapa 1 (30% del presupuesto, 57 pasos) congela embeddings, MLP y `lm_head`, y entrena solo módulos de atención y normalizaciones con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0) y pérdida por capa de MSE más 0,25 veces (1 − coseno). La etapa 2 (70% del presupuesto, 159 pasos) realiza destilación extremo a extremo de representaciones con la pérdida de alineación endurecida (MSE más 0,50 veces el término de coseno). La información disponible se corta en ese punto, por lo que no se detalla el resto de la etapa 2.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Conversación multi-turno según el pipeline declarado (`text-generation`, etiquetas `conversational`).
- Atención causal con complejidad lineal en el 75% de las capas, lo que reduce el coste asintótico en secuencias largas.
- Soporte de GQA y RoPE gestionado mediante adaptador.
- Capacidad multilingüe: no disponible (solo se declara inglés).
- Tool calling, function calling, modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Investigación en atención lineal: banco de pruebas reproducible para medir el impacto de sustituir atención Softmax por Cosformer en un modelo causal de 0,5B, comparando perplejidad antes y después de la destilación.
- Estudio de proporciones híbridas: la configuración 3:1 (18 capas lineales, 6 anclas Softmax) permite experimentar con otras ratios y evaluar el equilibrio entre eficiencia y recuperación de cabezas de inducción.
- Validación de pipelines de destilación de representaciones: el protocolo en dos etapas con congelación selectiva y caché offline de representaciones sirve como receta para destilar modelos pequeños en hardware de consumo.
- Pruebas de integración de la librería NeuralOps: referencia funcional de `CosformerAttention`, `QwenAttentionAdapter` y el registro `ATTENTION_REGISTRY` en un checkpoint publicado.
- Evaluación de kernels CUDA/Triton/PyTorch: permite comparar el rendimiento del despacho en tres niveles del operador Cosformer sobre hardware real.
- Docencia y divulgación técnica: ejemplo concreto de "cirugía de atención" con métricas antes y después, útil para explicar por qué la atención lineal naive degrada la calidad y qué papel juega la destilación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub), medidos en la partición de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, `batch_size=8` y `grad_accum=4` sobre una NVIDIA GeForce RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con Softmax GQA exacta |
| Perplejidad del estudiante tras la cirugía (zero-shot) | 345.903,37 | Inmediatamente tras sustituir 18/24 capas |
| Perplejidad del estudiante tras destilación (post-KD) | 498,61 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | −345.404,77 | Mejora lograda por la destilación |
| Reducción relativa de perplejidad | 99,86% | Recuperación respecto al pico post-cirugía |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los 550,3M de parámetros ocupan aproximadamente 1,1 GB de pesos, más el adaptador y las cachés KV; con cuantización a 8 bits o 4 bits (no publicada en el repo) bajaría a unos 0,55 GB y 0,28 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor entrenó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores; incluso en GPUs integradas con suficiente memoria compartida para FP16.
- Opciones de despliegue: la librería `neuralops` es la vía nativa; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el operador Cosformer personalizado requeriría portar la implementación a esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-cosformer-wikitext2` | 550,3M | No disponible | 498,61 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | Hasta 32.768 tokens | 15,38 (referencia del autor) | Apache 2.0 (según el modelo base) | Hugging Face, transformers |
| Alternativas de 0,5B con atención lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el profesor muestra una brecha de perplejidad de más de 32 veces (498,61 frente a 15,38), lo que indica que la sustitución híbrida con Cosformer no conserva la calidad del modelo original en este régimen de entrenamiento.

## Limitaciones y advertencias

- Calidad muy degradada: la perplejidad post-KD (498,61) es más de 32 veces la del modelo base (15,38); no es apto para uso en producción como generador de texto.
- El checkpoint es un artefacto de investigación sobre atención lineal, no un modelo afinado para tareas concretas.
- Solo soporta inglés; no se declara cobertura multilingüe.
- Riesgo elevado de alucinación y de generación incoherente derivado de la degradación de perplejidad.
- Requiere la librería `neuralops` y el operador `CosformerAttention` personalizado; no es directamente cargable con `transformers` estándar sin portar el adaptador.
- La destilación se realizó únicamente sobre WikiText-2, un corpus enciclopédico; no hay evidencia de generalización a otros dominios.
- La licencia MIT se aplica al repositorio NeuralOps; conviene verificar la compatibilidad con la licencia del modelo base Qwen2.5-0.5B antes de un uso comercial.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El tamaño de contexto efectivo con atención lineal no está documentado; no se debe asumir la ventana de 32.768 tokens del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-cosformer-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de CosformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/cosformer.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
