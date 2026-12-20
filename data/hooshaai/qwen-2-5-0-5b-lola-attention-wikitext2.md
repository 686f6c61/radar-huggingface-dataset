# Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-lola-attention-wikitext2` es un checkpoint derivado de Qwen/Qwen2.5-0.5B publicado por Hooshaai dentro del proyecto NeuralOps Attention Surgery Zoo. El modelo aplica una cirugía de atención sobre 18 de las 24 capas del decoder de Qwen2.5-0.5B, sustituyendo la atención softmax GQA original por el operador `lola_attention` (LoLAAttention, Low-Rank Linear Attention with Sparse Caching), y conserva las 6 capas restantes con GQA nativa como anclas de recuperación global.

Tras la cirugía, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validación), recuperando la perplejidad desde un valor post-cirugía de 342.001 hasta 78,79, frente a los 15,38 del profesor original. El interés del checkpoint es experimental: sirve como referencia reproducible de cómo un operador de atención subcuadrático puede injertarse en un transformer causal compacto y qué coste de calidad exige la destilación posterior.

Con 481,69 millones de parámetros, contexto heredado de la familia Qwen2.5 y licencia MIT, el modelo está pensado para investigación en eficiencia de atención y no como sustituto listo para producción de su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con topología híbrida 3:1 (18/24 capas con `lola_attention`, 6/24 con GQA softmax nativa de Qwen2) |
| Parametros totales | 481.690.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 918,81 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B (24 capas, dimensión oculta D=896, 14 cabezas de consulta y 2 cabezas KV con GQA, dimensión por cabeza d_h=64, RoPE con theta = 1.000.000). La cirugía `hybrid_3_1` sustituye la atención en los índices de capa [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `LoLAAttention`, un operador de atención lineal de bajo rango con caché dispersa cuyos subsistemas de caché (reciente, dispersa y de bajo rango) solo se activan durante la decodificación autorregresiva (N_q == 1); en prefill y entrenamiento la caché se omite para preservar el enmascaramiento causal. Las capas [3, 7, 11, 15, 19, 23] mantienen GQA softmax exacta. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida.

El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 123 pasos) congela embeddings, MLP y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0) minimizando MSE por capa más 0.25·(1 - coseno). La etapa 2 (70% del presupuesto, 269 pasos) realiza destilación extremo a extremo con una pérdida de alineamiento más estricta (MSE + 0.50·(1 - coseno)). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-0.5B, degradados por la destilación sobre WikiText-2.
- Soporte de atención con RoPE y GQA en las capas ancla.
- Despacho de kernels en tres niveles: CUDA / Triton / PyTorch.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite medir el impacto real de sustituir atención softmax por atención lineal de bajo rango en un modelo de 0,5B, comparando directamente contra Qwen2.5-0.5B en el mismo split de WikiText-2.
- Reproducción de experimentos de destilación: sirve como referencia para validar protocolos de destilación de representaciones ocultas en dos etapas con presupuesto de pasos y pérdidas documentadas.
- Banco de pruebas de operadores NeuralOps: útil para verificar la integración de `LoLAAttention` con GQA, RoPE y enmascaramiento causal en un decoder real.
- Evaluación de eficiencia en decodificación: al activarse la caché dispersa y de bajo rango solo en decode, permite medir latencia y memoria en generación autorregresiva frente a la atención nativa.
- Estudio de degradación por cirugía: la brecha de perplejidad (78,79 frente a 15,38 del profesor) lo convierte en un caso de estudio sobre cuánta calidad se pierde al transplantar 18 de 24 capas.
- Prototipado académico de modelos compactos en inglés: con 481M de parámetros y licencia MIT, es utilizable en entornos de investigación con una única GPU consumer para experimentos de generación de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, en NVIDIA GeForce RTX 3090 24GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante pre-destilación | 342.001,00 | Tras el transplante de 18/24 capas |
| Perplejidad del estudiante post-destilación | 78,79 | Tras destilación en dos etapas |
| Delta absoluto de perplejidad | -341.922,20 | Cambio logrado con la destilación |
| Reducción relativa de perplejidad | 99,98% | Recuperación desde el pico post-cirugía |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (918,81 MB) más el adaptador y la caché KV; el modelo cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el autor usó una RTX 3090 de 24 GB para la destilación. Para servir en producción, A100 o H100 son innecesarias por tamaño.
- Cabe en GPU consumer: sí, en toda la gama actual, incluidas GPUs de portátil con 4-6 GB.
- Opciones de despliegue: la librería declarada es `neuralops` (con despacho CUDA/Triton/PyTorch); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el operador `lola_attention` requeriría soporte específico en esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-lola-attention-wikitext2 | 481,69M | No disponible | 78,79 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | No disponible | 15,38 | Qwen license | Hugging Face, transformers |
| Alternativas de 0,5B (p. ej. SmolLM2-360M, Llama-3.2-1B) | 360M-1,2B | No disponible | No disponible | Variable | Hugging Face |

La comparación directa más informativa es con su propio modelo base: el checkpoint destilado queda 5,1 veces por encima en perplejidad (78,79 frente a 15,38), lo que cuantifica el coste de la cirugía de atención en este tamaño. Frente a otros modelos de 0,5B no se dispone de datos comparables en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad post-destilación (78,79) es muy superior a la del profesor (15,38); el modelo no es un sustituto equivalente de Qwen2.5-0.5B para tareas generales.
- La destilación se realizó exclusivamente sobre WikiText-2, por lo que el modelo está especializado en ese dominio y puede degradarse fuera de él.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación y de generación incoherente elevado por la brecha de calidad frente al profesor, especialmente en contextos largos.
- La caché de `lola_attention` solo se activa en decodificación autorregresiva (N_q == 1); en prefill se omite, lo que puede producir discrepancias entre prefill y decode.
- La métrica de perplejidad está marcada como no verificada (`verified: false`) en el model-index.
- Requiere la librería `neuralops` y su implementación de `LoLAAttention`; no es un checkpoint estándar de `transformers` y puede no cargar en motores de inferencia convencionales.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que conviene revisar antes de redistribuir.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `lola_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/lola_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
