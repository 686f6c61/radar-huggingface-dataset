# Hooshaai/qwen-2.5-0.5b-adaptive-span-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-adaptive-span-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hooshaai) ha sustituido 18 de las 24 capas de atención del transformer original por el operador `AdaptiveSpanAttention` de la librería NeuralOps, manteniendo 6 capas con la atención GQA nativa de Qwen2 (topología híbrida 3:1). El objetivo es explorar atención subcuadrática en un modelo causal compacto de 0,5B parámetros sin perder por completo la capacidad de recuperación global que aportan las cabezas de inducción de la atención softmax completa.

Tras la cirugía de atención, el modelo se destiló en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) mediante destilación de representaciones ocultas, partiendo de una perplejidad cero-shot de 12.019,39 y llegando a 291,76 en el split de validación. La perplejidad del profesor original es 15,38, por lo que la brecha sigue siendo muy grande: se trata de un artefacto de investigación sobre atención eficiente, no de un modelo listo para producción.

Es relevante ahora porque documenta de forma reproducible una técnica de "attention surgery" (sustitución de operadores de atención con herencia de pesos `q_proj`/`k_proj`/`v_proj`/`o_proj`) combinada con destilación offline de representaciones, un patrón que está ganando tracción para adaptar modelos densos pequeños a operadores lineales o subcuadráticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con topología híbrida 3:1: 18/24 capas con `AdaptiveSpanAttention` (envuelto en `QwenAttentionAdapter`) y 6/24 capas con GQA softmax nativa (índices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 535.364.476 (metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explícita; evaluación realizada a longitud de secuencia 512 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas de decoder, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza 64, RoPE con theta=1.000.000, GQA). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] pasan a usar `AdaptiveSpanAttention`, mientras que [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicar. El operador soporta máscara causal autoregresiva, GQA y RoPE, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de caché offline de representaciones de NeuralOps (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 107 pasos) congela embeddings, MLP y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0) y pesos maestros FP32 con AMP FP16, minimizando un objetivo combinado de MSE por capa más 0.25·(1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 245 pasos) realiza destilación end-to-end de representaciones.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Conversación multi-turno básica (pipeline `text-generation`, etiqueta `conversational`), heredada del modelo base.
- Atención subcuadrática en el 75% de las capas, con complejidad reducida respecto a la atención softmax completa en secuencias largas.
- Soporte de GQA y RoPE en las capas transplantadas, lo que mantiene compatibilidad estructural con el formato Qwen2.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Investigación en atención eficiente: sirve como punto de partida reproducible para medir el impacto de sustituir atención softmax por `AdaptiveSpanAttention` en modelos de 0,5B, comparando perplejidad antes y después de la destilación.
- Experimentos de destilación de representaciones: el protocolo de dos etapas y la caché offline de representaciones permiten reproducir la metodología en una única GPU de 24 GB, útil para validar técnicas de KD con presupuesto de VRAM reducido.
- Benchmarking de operadores de atención: al mantener 6 capas GQA nativas como anclas, el checkpoint permite aislar el efecto de las capas subcuadráticas frente a las softmax en tareas de recuperación de contexto.
- Prototipado de modelos compactos en inglés: para tareas de generación de texto de baja exigencia donde la perplejidad de 291,76 sea aceptable (por ejemplo, pruebas de concepto internas o generación de texto exploratoria), cabe en una GPU de consumo.
- Estudio de cirugía de pesos: la herencia de `q_proj`/`k_proj`/`v_proj`/`o_proj` con expansión de cabezas KV de 2 a 14 es un caso documentado para investigar inicializaciones de capas transplantadas sin colapso de proyecciones.
- Base para fine-tuning posterior: al estar bajo licencia MIT y en safetensors FP16, puede usarse como inicialización para experimentos de ajuste con operadores híbridos, siempre que se asuma la brecha de calidad frente al modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card, medidos en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, batch_size=8, grad_accum=4, en una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad cero-shot del estudiante tras la cirugía | 12.019,39 | Inmediatamente después de transplantar 18/24 capas |
| Perplejidad tras destilación (post-KD) | 291,76 | Tras destilación en dos etapas de representaciones ocultas |
| Delta absoluto de perplejidad | −11.727,63 | Cambio logrado con la destilación |
| Reducción relativa de perplejidad | 97,57% | Recuperación respecto al pico cero-shot |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1021,18 MB) más activaciones y caché KV; en la práctica cabe holgadamente en 4-6 GB según longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; el propio autor usó una NVIDIA GeForce RTX 3090 (24 GB) para la destilación.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores en FP16, y en GPUs con 4 GB o menos si se cuantiza (no se publican pesos cuantizados, habría que generarlos).
- Opciones de despliegue: la librería declarada es `neuralops`, no `transformers` estándar, por lo que la carga requiere el paquete NeuralOps con el operador `adaptive_span_attention` registrado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la conversión a GGUF requeriría implementar el operador en el runtime de destino.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-adaptive-span-attention-wikitext2` | 535M (metadatos Hub) | no disponible (evaluado a 512) | 291,76 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | ~494M | 32.768 tokens (según especificaciones de Qwen2.5) | 15,38 (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` |
| `Qwen/Qwen2.5-0.5B-Instruct` | ~494M | 32.768 tokens (según especificaciones de Qwen2.5) | no disponible | Apache 2.0 | Hugging Face, `transformers` |

La diferencia clave frente al modelo base no es de tamaño sino de operador de atención y de calidad: el checkpoint transplantado multiplica por casi 19 la perplejidad del profesor en WikiText-2, a cambio de una atención subcuadrática en el 75% de las capas. Para alternativas de atención lineal o subcuadrática en el mismo rango de tamaño no hay datos comparables en la información disponible.

## Limitaciones y advertencias

- Brecha de calidad muy grande frente al modelo base: perplejidad 291,76 frente a 15,38 del profesor, lo que descarta su uso en producción sin un fine-tuning adicional sustancial.
- El pico de perplejidad cero-shot tras la cirugía (12.019,39) indica que la sustitución de capas es altamente disruptiva y que la destilación solo recupera parcialmente el comportamiento original.
- Entrenado y evaluado únicamente en inglés y en WikiText-2; no hay evidencia de generalización a otros dominios ni idiomas.
- Riesgo de alucinación elevado por la degradación del modelado del lenguaje; no se han publicado evaluaciones de factualidad ni de seguridad.
- Dependencia de la librería `neuralops` y de kernels CUDA/Triton para el operador `adaptive_span_attention`; la portabilidad a otros runtimes (llama.cpp, vLLM, TGI) no está documentada.
- Licencia MIT, por lo que el uso comercial está permitido, pero el modelo base Qwen2.5-0.5B es Apache 2.0 y conviene verificar el cumplimiento de ambas.
- El número de parámetros difiere entre los metadatos del Hub (535.364.476) y la model card (494M para el base); no se aclara el origen de la diferencia.
- No se publican pesos cuantizados ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-adaptive-span-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/adaptive_span_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
