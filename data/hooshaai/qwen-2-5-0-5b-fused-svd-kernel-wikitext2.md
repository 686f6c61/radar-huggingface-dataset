# Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2

## Resumen

`qwen-2.5-0.5b-fused-svd-kernel-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro del proyecto NeuralOps "Attention Surgery Zoo". Se trata de un Qwen2.5-0.5B (533,3 millones de parámetros totales según los metadatos del Hub) en el que 18 de las 24 capas de atención del decodificador han sido sustituidas por el operador `FusedSVDKernelAttention` (atención lineal basada en SVD, de complejidad subcuadrática) y posteriormente destilado en dos etapas sobre WikiText-2. Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan la atención GQA softmax original de Qwen2, dando lugar a una topología híbrida 3:1.

El modelo no pretende ser un asistente de propósito general, sino una pieza de investigación sobre "cirugía de atención": demuestra cómo transplantar operadores lineales en un transformer preentrenado y recuperar parte del rendimiento perdido mediante destilación de representaciones ocultas. Su relevancia radica en que documenta de forma explícita la caída de perplejidad tras el transplante (de 15,38 a 821.427,41) y la recuperación parcial tras la destilación (hasta 364,46), lo que lo convierte en una referencia útil para quienes investigan atención subcuadrática y eficiencia en contextos largos.

La ficha se basa únicamente en la información publicada en el repositorio de Hugging Face y en la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con topología híbrida 3:1: 18/24 capas con `FusedSVDKernelAttention` (atención lineal SVD) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 533.299.840 (metadatos del Hub); la model card cita 494M para el modelo base Qwen2.5-0.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluación se realizó con secuencia de 512 tokens; RoPE con theta = 1.000.000) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1017,23 MB, más un adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza 64) y aplica una "cirugía" determinista con ratio `hybrid_3_1`: las capas 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21 y 22 se reemplazan por `FusedSVDKernelAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas 3, 7, 11, 15, 19 y 23 mantienen la atención GQA softmax preentrenada como anclas de recuperación global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida sin duplicar. El operador soporta causalidad autorregresiva, GQA, RoPE (gestionado por adaptador) y despacho de kernel en tres niveles: CUDA, Triton y PyTorch.

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones (0 MB de VRAM del profesor). La etapa 1 (30 % del presupuesto, 129 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2,0e-4, weight decay 0,01, clipping 1,0) y pesos maestros en FP32 con AMP FP16, minimizando MSE por capa más 0,25·(1 − coseno). La etapa 2 (70 % del presupuesto, 296 pasos) realiza destilación end-to-end de las 24 corrientes residuales con lr=6,0e-5 y el término coseno ponderado a 0,50. La recuperación de perplejidad es del 99,96 % respecto al pico posterior a la cirugía, aunque el resultado final sigue muy lejos del profesor.

## Capacidades

- Generación de texto autorregresiva en inglés, con soporte causal y GQA.
- Atención lineal subcuadrática en 18 de las 24 capas, pensada para reducir el coste computacional en secuencias largas.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base Qwen2.5-0.5B, pero degradada por el transplante y la destilación incompleta.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de pensamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación en atención subcuadrática: sirve como banco de pruebas reproducible para medir el impacto de sustituir capas GQA por un operador lineal SVD en un modelo de 0,5B, con métricas de perplejidad antes y después de la destilación.
- Estudio de destilación de representaciones: el protocolo de dos etapas y la telemetría publicada permiten replicar o comparar técnicas de alineación de estados ocultos en modelos compactos.
- Experimentos de eficiencia en GPU de consumo: al caber en una RTX 3090 (y previsiblemente en GPUs de 8-12 GB en FP16 o cuantizado), es adecuado para pruebas de latencia y memoria de operadores lineales sin infraestructura de clúster.
- Evaluación de topologías híbridas: permite comparar ratios 3:1 frente a otras configuraciones (por ejemplo, 1:1 o 7:1) para determinar cuántas capas softmax son necesarias como anclas de recuperación.
- Docencia y divulgación: ejemplo didáctico de cómo se degrada y recupera un modelo tras una modificación arquitectónica, con cifras concretas de perplejidad.
- No es adecuado para producción conversacional, atención al cliente ni generación de código en producción: la perplejidad de 364,46 frente a 15,38 del profesor indica una calidad de lenguaje muy degradada.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, secuencia de 512 tokens, batch 8, grad_accum 4, en una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad del estudiante zero-shot tras cirugía | 821.427,41 | Inmediatamente después del transplante 18/24 |
| Perplejidad del estudiante tras destilación | 364,46 | Tras destilación en dos etapas |
| Delta absoluto de perplejidad | −821.062,95 | Cambio logrado por destilación |
| Reducción relativa de perplejidad | 99,96 % | Recuperación respecto al pico post-cirugía |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,3 GB en FP16 (pesos de 1017,23 MB más adaptador y activaciones para secuencias de 512 tokens); en cuantización de 8 bits rondaría 0,6-0,7 GB y en 4 bits unos 0,4 GB, aunque no se publican checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el autor entrenó y evaluó en una NVIDIA GeForce RTX 3090 de 24 GB. A100 y H100 son compatibles pero sobredimensionadas para 0,5B.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería `neuralops` es la vía nativa (el operador `fused_svd_kernel` requiere su implementación con despacho CUDA/Triton/PyTorch). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al no ser una arquitectura Qwen2 estándar, estas herramientas probablemente no carguen el checkpoint sin adaptaciones.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de velocidad; el beneficio teórico del operador lineal solo se manifestaría en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2` | 533,3 M | no disponible | 364,46 (post-KD) | MIT | Hugging Face, 173 descargas |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 tokens (según Qwen2.5) | 15,38 (medido por el autor) | Apache 2.0 (según Qwen2.5) | Hugging Face, ampliamente usado |
| Otros modelos de 0,5B (por ejemplo, variantes de SmolLM o Phi-tiny) | ~0,5 B | variable | no disponible en esta ficha | variable | Hugging Face |

La comparativa directa con alternativas de la misma categoría (operadores de atención lineal en modelos de 0,5B) no está disponible en la información proporcionada. Frente a su propio profesor, el modelo pierde aproximadamente un orden de magnitud en perplejidad, lo que refleja el coste de la cirugía y de una destilación limitada a WikiText-2.

## Limitaciones y advertencias

- Calidad de lenguaje muy degradada: perplejidad de 364,46 frente a 15,38 del profesor; no debe usarse en producción para generación de texto fiable.
- Riesgo elevado de alucinación y de incoherencias gramaticales, coherente con la perplejidad medida.
- Entrenado y evaluado únicamente sobre WikiText-2 en inglés; el dominio y el idioma están muy restringidos.
- La destilación se realizó con solo 425 pasos totales (129 + 296), lo que sugiere una recuperación incompleta.
- Dependencia de la librería `neuralops` y de su operador `fused_svd_kernel`; la portabilidad a otros runtimes (vLLM, llama.cpp, TGI) no está documentada y es dudosa.
- Licencia MIT para el checkpoint, pero conviene verificar la licencia del modelo base Qwen2.5-0.5B (Apache 2.0 según la documentación de Qwen) y los términos de la librería NeuralOps enlazada en la model card.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- El contexto máximo no está documentado; la evaluación se hizo a 512 tokens y no hay evidencia de comportamiento correcto en ventanas más largas.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B y de WikiText-2, hereda los sesgos del corpus y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
