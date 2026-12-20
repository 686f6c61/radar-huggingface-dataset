# Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B en el que se han sustituido 18 de las 24 capas de atención del decoder por el operador `hamming_attention` de la librería NeuralOps, con un esquema híbrido 3:1 que conserva 6 capas con la atención GQA original de Qwen2. El modelo se ha sometido después a una destilación de conocimiento en dos etapas sobre WikiText-2 (split de validación).

El autor lo publica explícitamente como un resultado negativo y diagnóstico: la perplejidad del profesor (Qwen2.5-0.5B original) es 15,38, mientras que el estudiante destilado alcanza 144,38, una degradación de +129 puntos de perplejidad. El interés del repositorio no es su rendimiento en producción, sino documentar el efecto de la cirugía de atención subcuadrática en un modelo causal compacto y servir como referencia reproducible para investigar operadores de atención dispersa.

Por su tamaño (535 millones de parámetros en los metadatos del Hub, 494 millones según la model card para el modelo base) y su licencia MIT, es un artefacto útil para experimentación en investigación sobre atención lineal/subcuadrática, no para despliegues reales de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con cirugía híbrida 3:1: 18/24 capas con `hamming_attention` y 6/24 con GQA softmax nativa |
| Parametros totales | 535.364.728 (metadatos del Hub); 494M declarados para el modelo base |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo, 1021,18 MB, más adaptador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B: 24 capas de decoder, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV (GQA), dimensión de cabeza 64 y RoPE con theta=1.000.000. Sobre esa base, NeuralOps aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `hamming_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atención GQA softmax preentrenada como anclas de enrutamiento contextual y recuperación. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicar.

El operador `HammingAttention` pertenece a la familia `sparse` de NeuralOps, soporta enmascarado causal autorregresivo, gestión de GQA y RoPE, y ofrece despacho de kernel en tres niveles (CUDA, Triton y PyTorch). Tras la cirugía, la perplejidad zero-shot se dispara a 392.424,85, lo que motiva una destilación de representaciones ocultas en dos etapas: una primera etapa de alineación de subespacio con backbone congelado (30% del presupuesto, 109 pasos, entrenando solo `self_attn` y layer norms, con AdamW a lr=2.0e-4, weight decay 0.01, clipping 1.0 y objetivo MSE más 0.25 por (1 - coseno)); y una segunda etapa de destilación de representaciones extremo a extremo (70% del presupuesto, 248 pasos). El resultado final es una perplejidad de 144,38 frente a los 15,38 del profesor, calificado por el autor como resultado negativo por infra-destilación.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Soporte de atención causal con RoPE y GQA, heredado de Qwen2.
- Capacidad de atención subcuadrática/dispersa en el 75% de las capas mediante `hamming_attention`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión ni audio.
- El modelo base Qwen2.5-0.5B tiene capacidades conversacionales y multilingües, pero el proceso de cirugía y destilación solo se ha evaluado en inglés y sobre WikiText-2, por lo que no hay evidencia de que dichas capacidades se conserven.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir capas GQA por un operador disperso en un modelo causal de 0,5B, comparando perplejidad antes y después de la destilación.
- Estudio de esquemas híbridos de atención: la topología 3:1 (18 capas transplantadas, 6 anclas nativas) permite analizar qué capas son críticas para el enrutamiento global y cuáles toleran operadores lineales o dispersos.
- Benchmark de protocolos de destilación: al estar documentadas las dos etapas (alineación de subespacio y destilación extremo a extremo) con hiperparámetros concretos, se puede replicar el experimento variando presupuesto, objetivos o capas congeladas.
- Desarrollo de operadores en NeuralOps: el repositorio sirve como caso de prueba para validar el despacho de kernel CUDA/Triton/PyTorch de `hamming_attention` con GQA y RoPE.
- Análisis de resultados negativos: útil para calibrar expectativas sobre cuánta destilación es necesaria al transplantar atención en modelos pequeños, donde la perplejidad del profesor es 15,38 y la del estudiante 144,38.
- Docencia y formación: ejemplo práctico de cirugía de atención y destilación de representaciones ocultas con métricas de perplejidad en WikiText-2 a longitud de secuencia 512.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante pre-KD | 392.424,85 | Tras el transplante quirúrgico de 18/24 capas |
| Perplejidad post-KD del estudiante | 144,38 | Tras destilación de representaciones en dos etapas |
| Degradación frente al profesor | +129,00 PPL | Resultado negativo por infra-destilación |

Evaluación realizada sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`, split de validación) a longitud de secuencia 512, batch_size=8, grad_accum=4, en NVIDIA GeForce RTX 3090 de 24 GB. El autor advierte que la perplejidad pre-KD de 392.424,85 no es una línea base válida para calcular porcentajes de mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,3 GB y los pesos en FP16 suman 1021,18 MB, por lo que la inferencia en FP16 requiere aproximadamente 1,1-1,3 GB de VRAM más el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para FP16; el autor evaluó en NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería declarada es `neuralops`, por lo que la carga requiere esa dependencia y el operador `hamming_attention` de NeuralOps. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, las opciones de cuantización no están disponibles.
- Latencia y throughput estimados: no disponibles. El operador ofrece despacho CUDA/Triton/PyTorch, pero no se publican mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2 | 535M (metadatos Hub) | No disponible | 144,38 (post-KD) | MIT | Hugging Face, librería neuralops |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 tokens (según Qwen2.5) | 15,38 | Apache 2.0 (modelo base Qwen2.5) | Hugging Face, transformers |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | No disponible | Apache 2.0 | Hugging Face, transformers |

No se dispone de datos de benchmarks comparativos con otros modelos de atención dispersa o subcuadrática en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: la perplejidad post-destilación (144,38) es casi diez veces la del profesor (15,38), lo que indica una degradación severa de la calidad del lenguaje.
- No apto para producción: el checkpoint es un artefacto de diagnóstico, no un modelo listo para tareas reales de generación.
- Solo evaluado en inglés y sobre WikiText-2; no hay evidencia de comportamiento en otros idiomas ni dominios.
- No se han publicado evaluaciones de sesgos, toxicidad, alucinación ni seguridad.
- La longitud de contexto efectiva no está documentada; la evaluación se hizo a 512 tokens, muy por debajo del contexto del modelo base.
- Requiere la librería `neuralops` y el operador `hamming_attention`; no hay pesos GGUF ni integración documentada con motores de inferencia estándar.
- La licencia MIT del repositorio remite al LICENSE de NeuralOps; conviene verificar la compatibilidad con la licencia Apache 2.0 del modelo base Qwen2.5-0.5B antes de cualquier uso derivado.
- El autor advierte que la perplejidad pre-KD (392.424,85) no debe usarse como línea base para calcular mejoras porcentuales.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `hamming_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/hamming_attention.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
