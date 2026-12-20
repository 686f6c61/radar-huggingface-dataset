# Hooshaai/qwen-2.5-0.5b-refined-landmark-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-refined-landmark-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hooshaai, dentro del proyecto NeuralOps) ha sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el operador `RefinedLandmarkAttention` (LEKAv3, atención lineal con landmarks puntuados por valor), manteniendo 6 capas con la atención GQA softmax original de Qwen2. El resultado es una topología híbrida 3:1 (75% atención subcuadrática, 25% atención nativa) que busca reducir el coste computacional de la atención sin perder por completo la capacidad de recuperación global del modelo base.

Tras la cirugía de atención, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 398.558,30 y alcanzando 296,01 en el split de validación. El modelo base Qwen2.5-0.5B tiene 494M parámetros, 24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 cabezas KV (GQA), con RoPE y contexto nativo de 32.768 tokens en la familia Qwen2.5.

Es relevante ahora como caso de estudio reproducible de "attention surgery" y destilación de representaciones ocultas: demuestra que es posible reemplazar la mayoría de las capas de atención de un transformer pequeño por un operador de complejidad lineal y recuperar parcialmente el comportamiento mediante KD, aunque la brecha frente al profesor (15,38 de perplejidad) sigue siendo muy grande. Está pensado para investigación en eficiencia de atención, no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 18/24 capas con `RefinedLandmarkAttention` (LEKAv3, atención lineal con landmarks) y 6/24 capas con GQA softmax nativa de Qwen2; RoPE (theta = 1.000.000); adaptador `QwenAttentionAdapter` |
| Parametros totales | 494M (heredados de Qwen2.5-0.5B; D=896, 24 capas, Hq=14, Hkv=2, dh=64) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se hizo a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 929,69 MB, más un adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (929,69 MB) + adaptador; repositorio de 1,1 GB; librería `neuralops` (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugía de atención" determinista con ratio `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `RefinedLandmarkAttention` (LEKAv3: Linear-time Efficient Kernel Attention with Value-Scored Landmarks), mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor (con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicar), evitando el colapso de proyecciones no inicializadas. El operador soporta causalidad autoregresiva, GQA y despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistió en destilación de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), realizada con la arquitectura de caché offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM del profesor en GPU. La etapa 1 (30% del presupuesto, 110 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y `GradScaler`, minimizando MSE por capa más 0.25·(1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 no está detallada en la información disponible. La perplejidad pasó de 398.558,30 (cero-shot tras la cirugía) a 296,01 tras la KD, una reducción relativa del 99,93%, frente a 15,38 del profesor original.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Atención causal con complejidad lineal en el 75% de las capas, con despacho CUDA/Triton/PyTorch.
- Soporte de GQA (14 cabezas de consulta, 2 cabezas KV) y RoPE con theta = 1.000.000.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Investigación en atención subcuadrática: el modelo sirve como banco de pruebas reproducible para medir el impacto de sustituir capas softmax por `RefinedLandmarkAttention` en un transformer de 0,5B, comparando perplejidad con y sin destilación.
- Estudio de destilación de representaciones ocultas: permite reproducir el protocolo de dos etapas (alineamiento de subespacio con backbone congelado y KD posterior) sobre WikiText-2 con hardware consumer (RTX 3090).
- Experimentos de topología híbrida: la ratio 3:1 con anclas GQA en las capas [3, 7, 11, 15, 19, 23] permite estudiar qué capas necesitan atención global exacta para el enrutamiento contextual en modelos pequeños.
- Benchmarking de kernels: el despacho en tres niveles (CUDA/Triton/PyTorch) facilita comparar latencia y throughput de implementaciones de atención lineal en GPUs consumer.
- Docencia y formación: modelo pequeño (494M, FP16 de 929,69 MB) apto para demostrar técnicas de cirugía de atención y destilación en cursos o talleres.
- Prototipado de bajo coste en inglés: generación de texto y conversación básica en entornos con VRAM limitada, siempre que se acepte la degradación de calidad frente al Qwen2.5-0.5B original.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en WikiText-2 (`wikitext-2-raw-v1`, split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, RTX 3090 24 GB):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad cero-shot del estudiante (pre-KD) | 398.558,30 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante tras KD (post-KD) | 296,01 | Tras destilación de estados ocultos en 2 etapas |
| Delta absoluto de perplejidad | −398.262,29 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,93% | Recuperación desde el pico post-cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP16 ocupan 929,69 MB; con overhead de activaciones y caché KV, cabe holgadamente en GPUs de 4-8 GB. No se han publicado cifras de cuantización (no hay GGUF ni versiones de 4/8 bits en la información disponible).
- GPU recomendadas: el autor usó una NVIDIA GeForce RTX 3090 (24 GB) para la destilación; para inferencia basta con cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) o incluso GPUs de gama baja.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: la librería `neuralops` (PyTorch) con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B + RefinedLandmarkAttention + KD) | 494M | No disponible (base: 32.768) | 296,01 (declarado, no verificado) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 (referencia del autor) | Apache 2.0 (según el modelo base) | Hugging Face, amplio soporte (vLLM, llama.cpp, Ollama, TGI) |
| Otros modelos de 0,5B con atención lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al profesor original porque no se han proporcionado datos de otros modelos con atención subcuadrática del mismo tamaño.

## Limitaciones y advertencias

- Brecha de calidad muy grande frente al profesor: 296,01 frente a 15,38 de perplejidad en WikiText-2 (unas 19 veces peor). No es apto para producción sin destilación adicional.
- El resultado de perplejidad está declarado por el autor con `verified: false`; no hay verificación independiente.
- Solo inglés declarado; no hay evaluación multilingüe.
- Evaluación limitada a WikiText-2 a longitud de secuencia 512; no hay datos de rendimiento en contextos largos ni en tareas downstream (razonamiento, código, matemáticas).
- No se documenta soporte de tool calling, agentes ni modos de razonamiento; no se debe asumir paridad funcional con Qwen2.5-0.5B.
- Requiere la librería `neuralops` y sus kernels (CUDA/Triton); no hay pesos en formatos estándar como GGUF, lo que limita el despliegue en herramientas habituales.
- Licencia MIT del repositorio NeuralOps; conviene revisar también los términos del modelo base Qwen2.5-0.5B antes de uso comercial.
- Riesgo de alucinación elevado por la degradación de perplejidad y por el tamaño reducido del modelo.
- La etapa 2 del protocolo de destilación no está descrita en la información disponible, lo que dificulta la reproducción completa.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-refined-landmark-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/refined_landmark_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
