# Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). Parte del modelo base `Qwen/Qwen2.5-0.5B` (494 millones de parámetros, 24 capas de decoder, dimensión oculta 896, 14 cabezas de query y 2 de key/value) y sustituye 18 de sus 24 bloques de atención por el operador `dynamic_conv_attention` (`DynamicConvAttention`), una convolución causal depthwise dinámica que reemplaza la atención softmax cuadrática por un mecanismo de complejidad lineal.

El objetivo es doble: por un lado, demostrar que es posible transplantar operadores de atención subcuadráticos en un transformer preentrenado sin colapsar el modelo; por otro, medir empíricamente el coste de esa cirugía en perplejidad sobre WikiText-2. Tras la sustitución, la perplejidad del estudiante se dispara a 356.266,72; tras una destilación de conocimiento en dos etapas sobre representaciones ocultas, se reduce a 216,40, frente a los 15,38 del profesor original.

Es relevante ahora porque documenta de forma reproducible (hardware, hiperparámetros, topología híbrida 3:1) el compromiso entre eficiencia asintótica y calidad de modelado del lenguaje en modelos pequeños, y porque publica las métricas negativas sin maquillar, algo poco habitual en checkpoints de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 18/24 capas con `dynamic_conv_attention` y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parámetros totales | 494 millones (modelo base Qwen2.5-0.5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con secuencia de 512 tokens; RoPE con theta = 1.000.000) |
| Tipos de cuantización | no disponible (pesos publicados en FP16 completo, 1035,20 MB, más adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (1035,20 MB) + adaptador; librería `neuralops` |

## Arquitectura y entrenamiento

El operador `DynamicConvAttention` sustituye la atención softmax por una convolución causal depthwise dinámica: cada token genera, por cabeza, un filtro de K taps mediante `w_t = softmax(MLP(x_t))`, y la salida se calcula como suma ponderada de los valores de las K posiciones anteriores. Solo se usan las proyecciones V y O; Q y K se anulan (`None`). Las capas transplantadas son los índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22], y las capas [3, 7, 11, 15, 19, 23] conservan la GQA softmax original como anclas de recuperación global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicar. El despacho de kernels es de tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`) con caché offline de representaciones, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor. La etapa 1 (30% del presupuesto, 96 pasos) congela embeddings, MLP y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0), pesos maestros FP32 con AMP FP16 y una pérdida de MSE por capa más 0,25 veces (1 - coseno de similitud). La etapa 2 no está detallada en la información disponible.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-0.5B, degradados por la cirugía y la destilación.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en atención subcuadrática: sirve como referencia reproducible para comparar operadores lineales o convolucionales frente a softmax en un mismo backbone de 0,5B, con métricas de perplejidad medidas en hardware concreto.
- Validación de técnicas de destilación: el salto de 356.266,72 a 216,40 de perplejidad permite usar el checkpoint como línea base para probar protocolos de recuperación tras cirugía de atención.
- Pruebas de infraestructura de kernels: al despachar entre CUDA, Triton y PyTorch, es útil para verificar la corrección numérica y el rendimiento de las tres rutas en GPUs de consumo.
- Prototipado de modelos compactos en inglés: con 494 millones de parámetros y pesos FP16 de ~1 GB, cabe en una GPU de consumo para experimentos de generación de texto de baja latencia.
- Evaluación de compromisos eficiencia/calidad: permite cuantificar cuánta perplejidad se paga por reducir la complejidad de la atención, dato relevante antes de adoptar operadores lineales en producción.
- Docencia y formación: ejemplo documentado de cirugía de arquitectura con topología híbrida 3:1, herencia de pesos y telemetría de destilación completa.
- No se recomienda para atención al cliente, generación de código en producción ni tareas que exijan calidad cercana al modelo base, dado el gap de perplejidad frente al profesor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre WikiText-2 `wikitext-2-raw-v1`, split de validación, secuencia de 512 tokens, batch 8 y acumulación de gradiente 4, en una RTX 3090 de 24 GB:

| Métrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax exacta |
| Perplejidad del estudiante antes de destilación | 356.266,72 | Tras transplantar 18/24 capas |
| Perplejidad del estudiante tras destilación | 216,40 | Métrica declarada en el model-index (no verificada) |
| Delta absoluto de perplejidad | -356.050,32 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 99,94% | Recuperación desde el pico posterior a la cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en FP16 para los pesos (1035,20 MB declarados) más adaptador y caché KV; el tamaño del repositorio es de 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para FP16; el autor usó una NVIDIA GeForce RTX 3090 de 24 GB para la destilación.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la librería declarada es `neuralops` (con despacho CUDA/Triton/PyTorch). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el operador `DynamicConvAttention` no es estándar en esos runtimes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2 | 494 M | no disponible | 216,40 (validación, 512 tokens) | MIT | Hugging Face, librería `neuralops` |
| Qwen/Qwen2.5-0.5B (profesor) | 494 M | 32.768 tokens (según documentación del modelo base) | 15,38 (validación, 512 tokens) | Apache 2.0 | Hugging Face, amplio soporte de runtimes |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según documentación del modelo base) | no disponible | Apache 2.0 | Hugging Face, amplio soporte de runtimes |

La comparativa se limita al propio backbone y su variante instruct; no se han encontrado en la información disponible otros checkpoints con cirugía de atención equivalente para contrastar.

## Limitaciones y advertencias

- La perplejidad de 216,40 es catorce veces peor que la del modelo base (15,38): la calidad de generación está severamente degradada y no es apta para producción.
- Solo se ha evaluado en inglés y sobre WikiText-2; no hay datos de otros dominios, tareas o idiomas.
- La métrica está marcada como `verified: false` en el model-index: es un resultado declarado por el autor, no reproducido de forma independiente.
- El operador `DynamicConvAttention` elimina Q y K, por lo que se pierde la recuperación basada en atención global en 18 de las 24 capas; las 6 capas ancla mitigan el problema pero no lo resuelven.
- La destilación se hizo con secuencia de 512 tokens; el comportamiento en contextos más largos no está documentado.
- Requiere la librería `neuralops` y kernels propios; no hay garantía de compatibilidad con ecosistemas estándar de inferencia.
- La licencia MIT del checkpoint remite al LICENSE del repositorio NeuralOps; conviene verificar las condiciones del modelo base Qwen2.5-0.5B (Apache 2.0) antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un modelo de 0,5B con perplejidad alta, el riesgo de texto incoherente es elevado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/dynamic_conv_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
