# Hooshaai/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2

## Resumen

Hooshaai/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2 es un checkpoint experimental derivado de Qwen/Qwen2.5-0.5B en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por un módulo de atención lineal subcuadrática denominado TritonSVDLinearAttention, implementado en Triton y con proyecciones de bajo rango basadas en SVD. El modelo pertenece al proyecto NeuralOps Attention Zoo, una iniciativa de Hoosha AI orientada a explorar arquitecturas de atención alternativas sobre modelos abiertos.

El checkpoint se ha entrenado mediante destilación de conocimiento en dos etapas sobre WikiText-2 (Salesforce/wikitext, split de validación), partiendo de una perplexity de 174088.24 tras la cirugía y alcanzando 86.79 tras 452 pasos de optimización. El repositorio contiene únicamente los pesos de atención (57.16 MB en safetensors), no el modelo completo, por lo que requiere aplicar la cirugía de atención sobre el modelo base Qwen2.5-0.5B antes de cargar los pesos.

Su relevancia es fundamentalmente investigadora: sirve como referencia reproducible para evaluar si la atención lineal subcuadrática con proyecciones SVD puede recuperar calidad de modelado en un transformer pequeño mediante destilación, y publica telemetría detallada del proceso (perplexity por etapa, pasos, tiempos y VRAM pico). No está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de Qwen2.5 con cirugía híbrida 3:1: 18/24 capas con TritonSVDLinearAttention y 6/24 capas con atención cuadrática completa en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0.5B (heredados del modelo base Qwen2.5-0.5B; solo se distribuyen pesos de atención) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con seq_len=512; el modelo base Qwen2.5-0.5B soporta hasta 32K, pero no se documenta el contexto efectivo tras la cirugía) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, 57.16 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder con 24 capas, hidden_size=896, 14 cabezas de query, 2 cabezas KV (GQA) y head_dim=64. Sobre esa base se aplica el patrón de cirugía hybrid_3_1: se reemplazan 18 de las 24 capas por el módulo TritonSVDLinearAttention, que implementa atención lineal acelerada en Triton con proyecciones de bajo rango genuinas mediante SVD, soporte de RoPE, GQA y atención enmascarada. Las 6 capas restantes conservan atención cuadrática completa como anclas en los índices 3, 7, 11, 15, 19 y 23. El QwenAttentionAdapter gestiona el mapeo de proyecciones (14 cabezas de query, 2 de KV, head_dim=64, hidden_size=896) con una expansión automática 7x de las cabezas KV cuando es necesario y el contrato de bypass Single-o_proj.

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2. La etapa 1 (alineación con backbone congelado) ejecuta 108 pasos en 54.4 s, con el lm_head omitido y una pérdida de MSE y coseno por capa con peso 0.25. La etapa 2 (destilación multi-capa de representaciones) ejecuta 344 pasos en 125.7 s con MSE y coseno por capa con peso 0.50. En total, 452 pasos en 180.3 s con seq_len=512, grad_accum=4 y topk=64. La VRAM pico fue de 11680 MB en autocast FP16 con parámetros maestros del estudiante en FP32. La perplexity causal pasó de 174088.24 antes de la destilación (baseline zero-shot tras la cirugía) a 86.79 tras completarla.

## Capacidades

- Generación de texto autoregresiva causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Soporte de atención causal autoregresiva, bidireccional y cross-attention en el módulo TritonSVDLinearAttention (según el perfil de capacidades publicado).
- Atención lineal subcuadrática con proyecciones SVD de bajo rango y operador de atención personalizado implementado en Triton.
- Capacidad de conversación (pipeline_tag: text-generation, tag conversational heredado del modelo base).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación en atención lineal subcuadrática: el checkpoint permite comparar directamente la perplexity en WikiText-2 de un transformer con 18/24 capas de atención lineal frente al Qwen2.5-0.5B original, reproduciendo el pipeline de cirugía y destilación del repositorio.
- Validación de implementaciones Triton: sirve como banco de pruebas para verificar la corrección de kernels TritonSVDLinearAttention con RoPE, GQA y máscara causal en un modelo real de 0.5B parámetros.
- Benchmarking de destilación de conocimiento: la telemetría publicada (perplexity pre y post destilación, pasos, tiempos y VRAM pico por etapa) permite replicar y comparar estrategias de alineación de capas congeladas frente a destilación multi-capa.
- Estudio de patrones de cirugía híbrida: el patrón hybrid_3_1 con anclas cuadráticas en índices fijos se puede modificar (por ejemplo, hybrid_2_1 o hybrid_1_1) para estudiar el compromiso entre coste computacional y calidad de modelado en modelos pequeños.
- Prototipado académico de modelos de lenguaje pequeños: con 0.5B parámetros y licencia MIT, es adecuado para experimentos docentes o de investigación que requieran un modelo base ligero con arquitectura de atención modificada.
- Análisis de degradación y recuperación de representaciones: la diferencia entre la perplexity zero-shot tras la cirugía y la obtenida tras la destilación cuantifica cuánto se puede recuperar con 452 pasos de destilación, útil para estudiar la sensibilidad de las capas de atención a cambios estructurales.

## Benchmarks y rendimiento

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2 | wikitext-2-raw-v1 (validation) | Perplexity | 86.79 |
| qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2 (Stage 0, pre-KD) | wikitext-2-raw-v1 (validation) | Perplexity | 174088.24 |
| qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2 (Stage 1, frozen-backbone) | wikitext-2-raw-v1 (validation) | Perplexity | no disponible |
| qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2 (Stage 2, multi-layer KD) | wikitext-2-raw-v1 (validation) | Perplexity | no disponible |

Los resultados están declarados por el autor del modelo y marcados como no verificados (verified: false) en el model-index. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para el checkpoint final; el proceso de destilación alcanzó 11680 MB de VRAM pico en FP16 con parámetros maestros en FP32, pero la inferencia del modelo completo de 0.5B en FP16 debería situarse en torno a 1-2 GB, aunque no se documenta.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una GPU con al menos 12 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 4 GB o más de VRAM para el modelo base de 0.5B en FP16, aunque no se aportan medidas específicas.
- Opciones de despliegue: el repositorio proporciona instrucciones para cargar el modelo con la librería neuralops (load_surgeried_model) o aplicando la cirugía de atención sobre Qwen/Qwen2.5-0.5B con apply_qwen_attention_surgery y cargando attention_weights.safetensors. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2 | 0.5B | no disponible | 86.79 | MIT | Hugging Face (checkpoint experimental) |
| Qwen/Qwen2.5-0.5B | 0.5B | 32K (según documentación del modelo base) | no disponible en la información proporcionada | Apache 2.0 (modelo base) | Hugging Face |
| Otros modelos de 0.5B con atención lineal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos con atención lineal subcuadrática en el mismo rango de parámetros en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo pesos de atención (57.16 MB), no el modelo completo; es necesario aplicar la cirugía sobre Qwen2.5-0.5B y cargar los pesos con strict=False, lo que añade complejidad de despliegue.
- La perplexity de 86.79 está declarada por el autor y marcada como no verificada; no hay evaluación independiente.
- El modelo está entrenado y evaluado únicamente en inglés y sobre WikiText-2, un corpus de artículos enciclopédicos; el rendimiento en otros dominios o idiomas no está documentado.
- No se documenta la longitud de contexto efectiva tras la cirugía; el entrenamiento usó seq_len=512, por lo que el comportamiento con contextos largos es incierto.
- El módulo TritonSVDLinearAttention declara soporte de GQA como "No" en su perfil de capacidades, aunque el adaptador aplica una expansión 7x de cabezas KV; esta discrepancia debe verificarse en producción.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al ser un modelo de 0.5B destilado sobre WikiText-2, la calidad generativa fuera del dominio de entrenamiento es previsiblemente baja.
- Uso comercial: la licencia MIT del checkpoint lo permite, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la documentación de Qwen) que debe respetarse; no se detalla en la model card la interacción entre ambas.
- El modelo está orientado a investigación en arquitecturas de atención; no se recomienda su uso en producción sin una evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
