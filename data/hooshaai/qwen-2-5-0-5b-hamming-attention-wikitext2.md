# Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-hamming-attention-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro del proyecto NeuralOps Attention Surgery Zoo. Parte del modelo base `Qwen/Qwen2.5-0.5B` (494M parámetros, 24 capas, arquitectura Qwen2 con GQA y RoPE) y sustituye 18 de sus 24 bloques de atención por el operador `hamming_attention`, un mecanismo de atención dispersa de complejidad subcuadrática implementado en la librería NeuralOps. El resultado es una topología híbrida 3:1 que conserva seis capas con atención softmax GQA nativa como anclas de recuperación contextual.

Tras la cirugía, el autor aplica una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación). El resultado es explícitamente un resultado negativo: la perplejidad del estudiante destilado es 144,38 frente a los 15,38 del profesor, una degradación de +129 puntos. El propio autor lo etiqueta como "under-distilled / negative result", por lo que el modelo debe interpretarse como una pieza de diagnóstico sobre la viabilidad de sustituir atención softmax por operadores de Hamming en modelos causales pequeños, no como un modelo listo para producción.

Su relevancia es metodológica: documenta con detalle el protocolo de cirugía de atención, la inicialización de pesos por herencia del `o_proj` y las métricas intermedias (incluida la perplejidad pre-destilación de 392.424,85), lo que permite a investigadores reproducir y depurar experimentos similares de atención subcuadrática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con topología híbrida 3:1: 18 capas con `hamming_attention` (dispersa) y 6 capas con atención GQA softmax nativa |
| Parametros totales | 535.364.728 (metadatos del Hub); el modelo base declara 494M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-0.5B: 24 capas decodificadoras, dimensión oculta D=896, 14 cabezas de consulta y 2 de clave/valor (GQA), dimensión de cabeza 64 y RoPE con theta=1.000.000. Sobre esa base, NeuralOps aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `hamming_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atención GQA softmax preentrenada como anclas de enrutamiento global. Cada capa transplantada inicializa sus proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` desde los tensores del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador soporta enmascarado causal, GQA y RoPE, y dispone de despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en una destilación de representaciones ocultas en dos etapas sobre WikiText-2. La etapa 1 (30% del presupuesto, 109 pasos) congela el backbone y entrena solo los módulos de atención y las normalizaciones de capa con AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0) y pesos maestros en FP32 con AMP FP16, minimizando un MSE por capa más 0,25 veces (1 menos el coseno entre representaciones del estudiante y del profesor). La etapa 2 (70% del presupuesto, 248 pasos) realiza destilación de representaciones extremo a extremo. Todo se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB con batch_size=8, grad_accum=4 y secuencias de 512 tokens.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Atención causal con enmascarado y soporte de GQA y RoPE en el operador `hamming_attention`.
- Atención dispersa de complejidad subcuadrática en 18 de las 24 capas, con atención softmax completa en las 6 capas ancla.
- Compatibilidad con el pipeline `text-generation` y la librería `neuralops`.
- Capacidad de razonamiento, código, matemáticas o tool calling: no disponible (el modelo está orientado a diagnóstico de atención, no a tareas de instrucción).
- Capacidades multilingües: no disponible; solo se declara inglés.
- Modo de pensamiento, visión o audio: no disponible.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint sirve como referencia reproducible para estudiar cómo degrada la perplejidad la sustitución de atención softmax por un operador de Hamming en un modelo causal de 0,5B, con métricas antes y después de la destilación.
- Diagnóstico de protocolos de destilación: los 109 pasos de la etapa 1 y los 248 de la etapa 2, junto con la perplejidad pre-KD de 392.424,85, permiten calibrar presupuestos de destilación y detectar cuándo un estudiante está infraentrenado.
- Benchmarking de kernels de atención: el despacho CUDA/Triton/PyTorch del operador `hamming_attention` puede compararse frente a atención GQA nativa en términos de latencia y memoria en GPUs de consumo como la RTX 3090.
- Validación de cirugía de pesos: la inicialización por herencia del `o_proj` y la expansión de cabezas KV de 2 a 14 sirven como caso de prueba para herramientas de transplantación de capas en transformers.
- Docencia y reproducción de resultados negativos: el modelo ilustra de forma cuantitativa por qué una cirugía agresiva de atención sin destilación suficiente no mantiene la calidad del profesor.
- Evaluación de perplejidad en WikiText-2: útil como línea base para comparar variantes de atención dispersa sobre el mismo split de validación a longitud 512.
- No se recomienda su uso en atención al cliente, generación de código en producción ni agentes, dado que no hay evidencia de capacidades de instrucción y la perplejidad es 9,4 veces la del profesor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante pre-destilación | 392.424,85 | Tras el transplante de 18/24 capas |
| Perplejidad del estudiante post-destilación | 144,38 | Tras destilación de representaciones en dos etapas |
| Degradación frente al profesor | +129,00 PPL | Resultado negativo por infra-destilación |

Evaluado en WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, batch_size=8 y grad_accum=4, sobre una NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB en FP16 (1021,18 MB de pesos más el adaptador y overhead de activaciones); en cuantización de 8 bits rondaría 0,5-0,6 GB y en 4 bits unos 0,3-0,4 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el autor validó el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería `neuralops` es la vía nativa; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI, y la presencia de un operador de atención personalizado complica el uso con motores estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2` | 535M (494M base) | No disponible (evaluado a 512) | 144,38 (autor) | MIT | Hugging Face, librería neuralops |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (según Qwen2.5) | 15,38 (autor) | Apache 2.0 | Hugging Face, transformers |
| `Qwen/Qwen2.5-1.5B` | 1.540M | 32.768 tokens (según Qwen2.5) | No disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |
| `meta-llama/Llama-3.2-1B` | 1.240M | 131.072 tokens (según Llama 3.2) | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face, transformers |

La comparativa directa más relevante es con su propio profesor: el modelo híbrido multiplica por 9,4 la perplejidad a cambio de una atención subcuadrática en el 75% de las capas. Frente a alternativas de tamaño similar, la diferencia clave no es el rendimiento sino el propósito: es un artefacto de investigación con un operador de atención no estándar, mientras que los modelos citados son checkpoints de propósito general.

## Limitaciones y advertencias

- Resultado negativo reconocido por el autor: la perplejidad post-destilación (144,38) es 9,4 veces la del profesor (15,38); el checkpoint está infra-destilizado.
- La perplejidad pre-destilación de 392.424,85 indica que la inicialización quirúrgica colapsa la distribución de salida antes del entrenamiento.
- No hay evidencia de capacidades de instrucción, tool calling, razonamiento multi-paso ni agentes; no debe usarse en producción conversacional.
- Solo se declara inglés; no hay evaluación multilingüe.
- Riesgo de alucinación elevado por la degradación de la perplejidad y la falta de ajuste por instrucciones.
- La licencia MIT del repositorio remite a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`; conviene verificar que cubre los pesos derivados de Qwen2.5-0.5B, cuyo modelo base se distribuye bajo Apache 2.0.
- Dependencia de la librería `neuralops` y de un operador de atención personalizado: no es compatible de forma directa con motores de inferencia estándar como vLLM o llama.cpp.
- Los benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`).
- No se publican datos de contexto máximo efectivo tras la cirugía ni de latencia o throughput.
- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B y entrenarse solo en WikiText-2, es probable que herede sesgos del corpus y del modelo base, pero no hay evaluación al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `hamming_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/hamming_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
