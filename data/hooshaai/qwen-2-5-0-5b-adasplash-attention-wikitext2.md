# Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2

## Resumen
`Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2` es un checkpoint experimental de `Qwen/Qwen2.5-0.5B` publicado por el usuario Hooshaai dentro del proyecto NeuralOps ("Attention Surgery Zoo"). El modelo parte de la arquitectura Qwen2.5 de 0,5B (494M parámetros, 24 capas, dimensión 896, GQA con 14 cabezas de consulta y 2 de clave/valor) y sustituye 18 de sus 24 bloques de atención por el operador `adasplash_attention` (`AdaSplashAttention`), una atención subcuadrática basada en α-entmax y radio local de tipo splash. Tras la cirugía se aplicó una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

El interés del modelo es fundamentalmente metodológico: demuestra el procedimiento de "attention surgery" (transplante de operadores de atención) y cuantifica el coste y la recuperación de la destilación de representaciones ocultas. El autor reporta una perplejidad de 251,72 en validación de WikiText-2 tras la destilación, frente a una línea base del profesor de 15,38 y una perplejidad de 470.312,09 inmediatamente después del transplante. Se trata, por tanto, de un artefacto de investigación y no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5) con 18/24 capas de atención sustituidas por `adasplash_attention` (híbrido 3:1) |
| Parametros totales | 494M (modelo base Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita en la información proporcionada; la evaluación se realizó con longitud de secuencia 512 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1021,37 MB, más adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (1021,37 MB) + adaptador; librería `neuralops` |

## Arquitectura y entrenamiento
La arquitectura base es Qwen2.5-0.5B: 24 bloques decodificadores, dimensión de modelo D=896, 14 cabezas de consulta y 2 de clave/valor (GQA), dimensión de cabeza 64, RoPE con theta 1.000.000 y soporte autoregresivo causal. Sobre esa base se aplica un transplante determinista con ratio `hybrid_3_1`: las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `adasplash_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan la atención softmax GQA original como "anclas" de recuperación global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14. El operador `AdaSplashAttention` emplea α-entmax y radio local splash, con despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistió en una destilación de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30 % del presupuesto, 95 pasos) congela backbone salvo módulos de atención y layer norms, con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0) y pérdida MSE más 0,25 veces (1 − coseno) por capa. La etapa 2 (70 % del presupuesto, 220 pasos) entrena de extremo a extremo con lr=6.0e-5 y pérdida MSE más 0,50 veces (1 − coseno) sobre los 24 flujos residuales, con `lm_head` omitido.

## Capacidades
- Generación de texto causal autoregresiva en inglés.
- Soporte de atención causal con GQA y RoPE heredado de Qwen2.5.
- Operador de atención subcuadrática `adasplash_attention` con α-entmax y ventana local splash.
- Capacidad conversacional declarada en los tags (`conversational`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: limitada al inglés según el campo `language`.

## Casos de uso
- Investigación sobre atención subcuadrática: el modelo sirve como banco de pruebas para medir el impacto de sustituir atención softmax por `adasplash_attention` en un transformer pequeño, comparando perplejidad antes y después de la destilación.
- Estudio de destilación de representaciones ocultas: permite reproducir el protocolo de dos etapas (alineamiento de subespacio con backbone congelado y destilación extremo a extremo) con métricas de perplejidad documentadas.
- Evaluación de kernels de atención: al disponer de despacho CUDA/Triton/PyTorch, es útil para comparar rendimiento y corrección numérica de implementaciones de atención en GPUs de consumo (RTX 3090).
- Análisis de arquitecturas híbridas: el ratio 3:1 entre capas subcuadráticas y capas GQA nativas permite estudiar el equilibrio entre eficiencia y recuperación de cabezas de inducción en modelos compactos.
- Prototipado educativo: modelo de 0,5B con licencia MIT y pesos FP16 de ~1 GB, adecuado para experimentos de laboratorio en una única GPU de consumo.
- Referencia de ablación: puede usarse como punto de comparación frente al Qwen2.5-0.5B original para cuantificar la degradación introducida por la cirugía de atención.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Línea base GQA softmax exacta |
| Perplejidad del estudiante tras transplante (zero-shot) | 470.312,09 | Inmediatamente después de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilación | 251,72 | Tras destilación en dos etapas |
| Delta absoluto de perplejidad | −470.060,37 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,95 % | Recuperación respecto al pico post-cirugía |

Evaluación realizada en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size 8 y grad_accum 4, sobre una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los pesos (1021,37 MB) más memoria de activaciones y KV cache; en cuantización de 8 bits o 4 bits bajaría por debajo de 1 GB, aunque no se publican checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; el autor entrenó en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: la librería declarada es `neuralops`, necesaria para cargar el operador `adasplash_attention`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la naturaleza experimental del operador hace improbable su soporte directo en esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2` | 494M | no disponible (evaluado a 512) | 251,72 (post-KD) | MIT | Hugging Face (88 descargas) |
| `Qwen/Qwen2.5-0.5B` | 494M | 32.768 tokens (según documentación de Qwen2.5) | 15,38 (línea base del autor) | Apache 2.0 (según Qwen2.5) | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa con el modelo base muestra una degradación de perplejidad superior a un orden de magnitud (251,72 frente a 15,38), coherente con un artefacto de investigación centrado en la metodología de cirugía y destilación más que en la paridad de rendimiento.

## Limitaciones y advertencias
- La perplejidad post-destilación (251,72) sigue siendo muy superior a la del modelo base (15,38), lo que indica una degradación severa de la calidad del lenguaje.
- El modelo está entrenado y evaluado únicamente en inglés; no hay evidencia de competencia multilingüe.
- Riesgo elevado de alucinación y de generación incoherente dado el nivel de perplejidad.
- Requiere la librería `neuralops` y el operador `adasplash_attention` para su carga; no es un checkpoint estándar de `transformers`.
- Licencia MIT según la model card, con enlace a la licencia del repositorio NeuralOps; conviene verificar los términos del modelo base Qwen2.5-0.5B (Apache 2.0) antes de uso comercial.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- No se documentan longitudes de contexto soportadas tras la cirugía ni comportamiento más allá de la longitud de entrenamiento (512).
- No apto para producción sin una evaluación independiente adicional.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `adasplash_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/adasplash_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
