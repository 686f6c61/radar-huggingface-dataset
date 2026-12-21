# Hooshaai/qwen-2.5-0.5b-adaptive-svd-attention-wikitext2

## Resumen
Este repositorio contiene un checkpoint experimental de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del decodificador (un 75 %) por el operador `adaptive_svd_attention` de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario Hooshaai y pertenece al catálogo "Attention Surgery Zoo" de NeuralOps, un proyecto orientado a experimentar con cirugía de atención y operadores subcuadráticos en modelos causales.

El modelo base es un transformer causal de 494 millones de parámetros con 24 capas, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas clave-valor (GQA) y dimensión por cabeza de 64, con RoPE de theta 1.000.000. La intervención mantiene 6 capas (índices 3, 7, 11, 15, 19 y 23) con la atención GQA original como anclas de recuperación contextual, y sustituye el resto por atención con SVD adaptativo y proyecciones factorizadas residuales.

Su relevancia es metodológica más que de rendimiento: documenta de forma reproducible el coste de la cirugía de atención (la perplejidad en WikiText-2 pasa de 310.512,01 justo tras el transplante a 175,47 tras la destilación) frente a la línea base del profesor (15,38). Es decir, sirve como banco de pruebas para investigar operadores subcuadráticos y protocolos de destilación, no como sustituto de producción del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atención híbrida: 18/24 capas con `adaptive_svd_attention` (ratio `hybrid_3_1`) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 494 M (heredados de Qwen2.5-0.5B; no se indica recuento tras la cirugía) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-0.5B declara 32.768 tokens, pero la model card de este checkpoint no lo especifica) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en FP16 completo, 926,91 MB, más un adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (926,91 MB) más adaptador; librería `neuralops` |

Otros datos técnicos relevantes: dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza 64, RoPE con theta 1.000.000, soporte de GQA y despacho de kernels en tres niveles (CUDA / Triton / PyTorch). Tamaño del repositorio: 1,1 GB.

## Arquitectura y entrenamiento
El checkpoint parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugía" determinista sobre los 24 bloques del decodificador. Las capas con índices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21 y 22 usan `AdaptiveSVDAttention` envuelta en `QwenAttentionAdapter`; las capas 3, 7, 11, 15, 19 y 23 conservan la atención GQA softmax original para mantener el enrutado contextual global y las cabezas de inducción. Cada capa transplantada inicializa sus proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` a partir de los tensores preentrenados del profesor, con expansión de cabezas KV de 2 a 14 y sin duplicar la proyección de salida.

El entrenamiento consiste en una destilación de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (30 % del presupuesto, 90 pasos) congela el backbone y entrena solo módulos de atención y normalizaciones de capa, con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0), pesos maestros en FP32 con AMP FP16, y una pérdida de MSE por capa más 0,25 veces (1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 203 pasos) realiza destilación extremo a extremo sobre los 24 flujos residuales con lr 6,0e-5 y una pérdida de MSE más 0,50 veces (1 − coseno), evitando `lm_head`. El proceso se ejecutó con la arquitectura de caché offline de representaciones de NeuralOps en una RTX 3090 de 24 GB, sin VRAM de profesor en GPU.

## Capacidades
- Generación de texto causal autorregresiva en inglés, con soporte de conversación (`pipeline_tag: text-generation`, etiquetas `conversational`).
- Atención causal con RoPE y manejo de GQA en las capas transplantadas y en las ancla.
- Capacidad de razonamiento, código, matemáticas y tool calling: no disponible; no hay documentación que las acredite en este checkpoint.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio, agentes): no disponibles.
- Uso previsto como objeto de investigación en cirugía de atención, operadores subcuadráticos y destilación de representaciones, no como modelo de propósito general.

## Casos de uso
- Investigación en operadores de atención subcuadráticos: el checkpoint permite comparar `adaptive_svd_attention` frente a GQA softmax en un modelo de 0,5 B con la misma inicialización de proyecciones, midiendo perplejidad en WikiText-2 con un protocolo reproducible.
- Estudio de protocolos de destilación: las dos etapas documentadas (alineamiento de subespacio con backbone congelado y destilación extremo a extremo) sirven de plantilla para experimentos de recuperación tras transplantes de capas, con métricas de MSE y similitud coseno por capa.
- Banco de pruebas de cirugía híbrida: el ratio `hybrid_3_1` (18 capas transplantadas y 6 ancla) permite evaluar el compromiso entre eficiencia de complejidad y capacidad de recuperación de cabezas de inducción en modelos compactos.
- Validación de infraestructura de entrenamiento con caché offline de representaciones: el flujo descrito (0 MB de VRAM de profesor en una RTX 3090) es replicable para destilar modelos de 0,5 B en hardware de consumo.
- Experimentos académicos de eficiencia de atención: útil para medir el impacto de la factorización SVD adaptativa en la latencia y en la calidad de la generación antes de escalar a modelos mayores.
- Reproducción de resultados y auditoría: al publicar pesos FP16 completos, adaptador y telemetría de destilación, permite verificar de forma independiente la cifra de perplejidad declarada (175,47) y la línea base del profesor (15,38).

## Benchmarks y rendimiento
Datos declarados por el autor en el `model-index` y en la model card, medidos sobre la partición de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, `batch_size=8` y `grad_accum=4` en una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante tras la cirugía (pre-KD, zero-shot) | 310.512,01 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras la destilación (post-KD) | 175,47 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | −310.336,53 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,94 % | Recuperación respecto al pico posterior a la cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La métrica de perplejidad post-KD figura con `verified: false` en el `model-index`.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en FP16 ocupan 926,91 MB, por lo que la inferencia cabe holgadamente en GPUs de 4 GB o más, sumando la memoria de activaciones y de caché KV según la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor documenta el entrenamiento y la destilación en una NVIDIA GeForce RTX 3090 de 24 GB. No hay datos específicos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y alta (por ejemplo, RTX 3060 en adelante) con FP16; no se han publicado pruebas con cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: la librería declarada es `neuralops`, con despacho de kernels en tres niveles (CUDA, Triton y PyTorch). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos en GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-adaptive-svd-attention-wikitext2 | 494 M | no disponible | 175,47 (post-KD, declarada por el autor) | MIT | Hugging Face, librería `neuralops` |
| Qwen/Qwen2.5-0.5B (profesor) | 494 M | 32.768 tokens (según el modelo base) | 15,38 (línea base declarada por el autor) | Apache 2.0 (según el modelo base) | Hugging Face, transformers |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en esta búsqueda | no disponible | Apache 2.0 (según el modelo base) | Hugging Face, transformers |

La comparación directa con el profesor muestra una brecha de perplejidad de 160,09 puntos (175,47 frente a 15,38), lo que confirma que el checkpoint es un artefacto de investigación y no un reemplazo funcional del modelo original. No se dispone de datos de benchmarks de otros modelos de 0,5 B en la información proporcionada.

## Limitaciones y advertencias
- Degradación severa de calidad: la perplejidad post-KD (175,47) es más de once veces la del profesor (15,38); no debe usarse en producción como sustituto de Qwen2.5-0.5B.
- Perplejidad declarada sin verificar: el `model-index` marca el resultado como `verified: false` y no se han publicado evaluaciones independientes.
- Idioma: la model card declara únicamente inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no se especifica en la model card; no hay garantías de estabilidad más allá de la longitud de secuencia usada en la evaluación (512 tokens).
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos del checkpoint ni del dataset de destilación (WikiText-2, corpus de Wikipedia en inglés).
- Restricciones de licencia: MIT para este checkpoint según la model card, con enlace a la licencia del repositorio NeuralOps; conviene verificar las condiciones de la licencia del modelo base Qwen2.5-0.5B antes de un uso comercial.
- Dependencia de la librería: requiere la librería `neuralops` y sus operadores personalizados; no se garantiza carga directa con `transformers` estándar ni conversión a GGUF.
- Caveat de entrenamiento: la destilación se ejecutó con un presupuesto reducido (293 pasos en total) sobre una única GPU de consumo, lo que limita la generalización de los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-adaptive-svd-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/adaptive_svd_attention.py
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
