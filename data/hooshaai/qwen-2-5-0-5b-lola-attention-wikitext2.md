# Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del transformer original por el operador `LoLAAttention` (Low-Rank Linear Attention with Sparse Caching) de la librería NeuralOps, con un ratio híbrido 3:1. Tras la cirugía de atención, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 para recuperar la calidad de lenguaje perdida por el reemplazo de capas.

El modelo tiene 481.690.240 parámetros según los metadatos del Hub, mantiene la arquitectura base Qwen2 con GQA y RoPE, y se distribuye en formato safetensors (FP16, unos 918,81 MB de pesos más un adaptador). Su relevancia es fundamentalmente de investigación: sirve como banco de pruebas reproducible para evaluar atención subcuadrática/lineal en modelos causales pequeños y para medir el coste de recuperación mediante destilación de representaciones ocultas.

No es un modelo pensado para producción generalista: es un artefacto de «attention surgery» con perplexity en WikiText-2 de 78,79 frente a los 15,38 del profesor original, lo que cuantifica el compromiso entre eficiencia de atención y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atención híbrida: 18/24 capas `lola_attention` (LoLAAttention) y 6/24 capas GQA softmax nativas |
| Parametros totales | 481.690.240 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible explícitamente; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no declara contexto propio |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, 918,81 MB) + adaptador |
| Libreria | neuralops |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Dimensiones internas | D=896, 24 capas, H_q=14, H_kv=2, d_h=64, RoPE theta=1.000.000 |
| Topologia de cirugía | `hybrid_3_1` (75% capas transplantadas, 25% anclas GQA) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B (24 bloques decoder, atención GQA con 14 cabezas de query y 2 de key/value, RoPE con theta 1.000.000). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se sustituyen por `LoLAAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax original como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicar.

`LoLAAttention` es una atención lineal de bajo rango con caché dispersa: los subsistemas de caché (reciente, dispersa y de bajo rango) solo se activan durante la decodificación autorregresiva (N_q == 1); en prefill y entrenamiento se omite la caché para preservar el enmascaramiento causal. El operador despacha kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor). Etapa 1 (30% del presupuesto, 123 pasos): backbone congelado, solo se entrenan módulos de atención y layernorm, con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0) y pérdida MSE + 0.25·(1 − coseno). Etapa 2 (70% del presupuesto, 269 pasos): destilación extremo a extremo con pérdida de alineación MSE + 0.50·(1 − coseno). El resultado es una recuperación del 99,98% de la perplexity respecto al pico posterior a la cirugía (de 342.001 a 78,79).

## Capacidades

- Generación de texto causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno básica (tag `conversational`).
- Capacidad de atención subcuadrática en decodificación gracias a las capas `lola_attention`.
- Soporte de GQA y RoPE en las capas ancla.
- No se declaran capacidades de tool calling, function calling ni razonamiento agéntico específicas en la información disponible.
- No se declaran capacidades de visión, audio ni modo «thinking».
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Investigación en atención lineal/subcuadrática: sirve como referencia reproducible para comparar `LoLAAttention` frente a GQA softmax en un modelo causal de 0,5B con métricas de perplexity en WikiText-2.
- Estudios de destilación de representaciones: el protocolo de dos etapas y los datos de telemetría (PPL pre-KD 342.001, post-KD 78,79) permiten reproducir y comparar técnicas de recuperación tras cirugía de atención.
- Benchmarking de kernels: al despachar kernels en CUDA, Triton y PyTorch, es útil para medir latencia y throughput de implementaciones de atención en GPUs consumer como la RTX 3090.
- Prototipado de modelos compactos en inglés: para experimentos de generación de texto en entornos con recursos limitados donde se quiera evaluar el impacto de la atención lineal en la calidad lingüística.
- Educación y divulgación: ilustra de forma cuantitativa el compromiso entre eficiencia de atención y calidad, con cifras concretas de perplexity antes y después de la destilación.
- Validación de pipelines NeuralOps: sirve para probar la integración de la librería `neuralops`, el registro `ATTENTION_REGISTRY` y el adaptador `QwenAttentionAdapter` en flujos de entrenamiento e inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (WikiText-2, split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, RTX 3090 24 GB):

| Metrica | Valor | Notas |
|---|---:|---|
| Teacher baseline (Qwen2.5-0.5B) | 15,38 | Perplexity GQA softmax causal de referencia |
| Student pre-KD (zero-shot tras cirugía) | 342.001,00 | Inmediatamente tras transplantar 18/24 capas |
| Student post-KD (destilado) | 78,79 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplexity | −341.922,20 | Cambio logrado por destilación |
| Reducción relativa de PPL | 99,98% | Recuperación desde el pico post-cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para pesos (918,81 MB) más overhead de activaciones y caché KV; cómodo en GPUs de 4 GB o más.
- GPU recomendadas: RTX 3090 (usada por el autor para la destilación), RTX 4090, A100, H100; cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia en FP16.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 3090, RTX 4090 y similares.
- Opciones de despliegue: la librería declarada es `neuralops`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La disponibilidad de GGUF no está indicada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-lola-attention-wikitext2 | 481,69 M | No disponible | 78,79 (post-KD) | MIT | Hugging Face (neuralops) |
| Qwen/Qwen2.5-0.5B (profesor) | ~494 M | 32.768 tokens (modelo base) | 15,38 (referencia del autor) | Apache 2.0 (modelo base Qwen) | Hugging Face |
| Alternativas de 0,5B con atención estándar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa más relevante es con su propio modelo base: el checkpoint destilado queda 63,41 puntos de perplexity por encima del profesor (78,79 frente a 15,38), lo que refleja el coste de sustituir el 75% de las capas de atención por un operador lineal de bajo rango.

## Limitaciones y advertencias

- La perplexity en WikiText-2 (78,79) es más de cinco veces la del modelo base (15,38), por lo que la calidad de generación es sustancialmente inferior a la del profesor.
- El modelo solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- No se han publicado benchmarks de razonamiento, código o matemáticas; no hay garantías de rendimiento en esas tareas.
- Riesgo de alucinación elevado por el tamaño reducido (0,5B) y por la degradación introducida por la cirugía de atención.
- La longitud de contexto efectiva no está documentada para este checkpoint; la caché de `LoLAAttention` solo se activa en decodificación autorregresiva (N_q == 1), lo que puede afectar al comportamiento en prefill largo.
- La licencia MIT del repositorio se enlaza a un LICENSE en el repositorio NeuralOps; conviene verificar la compatibilidad con la licencia del modelo base Qwen2.5-0.5B antes de uso comercial.
- El modelo está pensado para investigación y experimentación; no se recomienda su uso en producción sin una evaluación adicional.
- La métrica de perplexity declarada no está verificada (`verified: false` en el model-index).
- El número de descargas (85) y likes (0) indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de LoLAAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/lola_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
