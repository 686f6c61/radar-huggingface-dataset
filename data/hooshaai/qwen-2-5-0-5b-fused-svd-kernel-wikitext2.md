# Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2

## Resumen

Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2 es un checkpoint experimental derivado de Qwen/Qwen2.5-0.5B en el que el autor (Hooshaai, a traves de su libreria NeuralOps) ha sustituido 18 de los 24 bloques de atencion del transformer original por un operador de atencion lineal denominado `fused_svd_kernel` (clase `FusedSVDKernelAttention`). La sustitucion sigue un patron hibrido determinista 3:1: se conservan las capas nativas de atencion GQA (indices 3, 7, 11, 15, 19 y 23) como anclas de recuperacion global y se reemplaza el resto para reducir la complejidad computacional de la atencion.

Tras el trasplante quirurgico, el modelo sufrio un colapso severo de perplejidad (821.427,41 en WikiText-2) que se recupero parcialmente mediante destilacion de conocimiento en dos etapas sobre representaciones ocultas, alcanzando una perplejidad de 364,46. El modelo base Qwen2.5-0.5B presenta 494 millones de parametros, 24 capas, dimension 896, 14 cabezas de consulta y 2 de clave-valor (GQA) y una ventana de contexto nativa de 32.768 tokens en la version original de Qwen; este fork mantiene la arquitectura y el tokenizador pero no documenta cambios en el contexto.

Su relevancia no es de produccion: forma parte de un banco controlado ("Attention Surgery Zoo") que compara arquitecturas de atencion subcuadraticas sobre modelos pequenos. Resulta util para investigadores que evalúen tecnicas de atencion lineal, destilacion tras trasplante de modulos y el compromiso entre eficiencia y calidad de recuperacion contextual en modelos de menos de 1.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo (Qwen2) con 18/24 capas de atencion sustituidas por `fused_svd_kernel` (atencion lineal SVD-Kernel) y 6/24 capas GQA nativas (hibrido 3:1) |
| Parametros totales | 533.299.840 (metadatos del Hub); 494M segun la model card para el base Qwen2.5-0.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en Qwen2.5-0.5B base; no se documenta cambio en este fork (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en FP16, 1017,23 MB, mas un adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, full FP16 (1017,23 MB) + adapter |
| Biblioteca de inferencia | neuralops (libreria propia); requiere el registro `fused_svd_kernel` |
| Dimension del modelo | D=896, 24 capas, H_q=14, H_kv=2, d_h=64 |
| RoPE | Gestionado por adaptador, theta = 1.000.000 |
| Soporte de atencion causal | Si |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B. Sobre sus 24 bloques decodificadores se aplica una cirugia de atencion determinista: 18 capas (0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22) sustituyen la atencion softmax GQA original por `FusedSVDKernelAttention` envuelta en `QwenAttentionAdapter`; las 6 restantes (3, 7, 11, 15, 19, 23) mantienen la atencion GQA preentrenada como anclas de enrutamiento contextual. Cada capa trasplantada hereda los tensores preentrenados `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, expandiendo las cabezas KV de 2 a 14, y usa un unico `o_proj` sin proyecciones duplicadas. El operador ofrece despacho de kernel en tres niveles: CUDA, Triton y PyTorch. En terminologia del autor, la atencion es subcuadratica/lineal con descomposicion SVD y kernel fusionado.

El entrenamiento posterior es una destilacion de conocimiento de conocimiento en dos etapas sobre representaciones ocultas, llevada a cabo con la arquitectura de cacheado offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 de 24 GB, sin VRAM de profesor en GPU durante la destilacion. El conjunto de datos es WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), evaluado a longitud 512 con batch 8 y acumulacion de gradientes 4. La etapa 1 (30% del presupuesto, 129 pasos) alinea el subespacio con el backbone congelado: solo se entrenan modulos de atencion y capas de normalizacion; embeddings, MLP y `lm_head` permanecen congelados; optimizador AdamW con lr 2,0e-4, weight decay 0,01 y clipping 1,0, pesos maestros FP32 con GradScaler FP16 y un objetivo de MSE por capa mas un termino de regularizacion (la informacion disponible se corta antes de completar esa formula). Los detalles de la etapa 2 no estan disponibles en la documentacion proporcionada.

## Capacidades

- Generacion de texto causal y conversacional en ingles.
- Razonamiento y respuesta a instrucciones heredados del Qwen2.5-0.5B base, aunque degradados por la cirugia y la destilacion (la perplejidad final es 23,7 veces la del profesor).
- Codigo y matematicas basicas como capacidades heredadas del base; no hay evaluacion especifica reportada en esta ficha.
- Soporte de tool calling / function calling: heredado del base Qwen2.5, sin validacion para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: disponibles de forma teorica via plantilla de chat de Qwen2.5, sin evaluacion reportada.
- Capacidades multilingues limitadas al ingles segun metadatos (el base Qwen2.5 soporta varios idiomas, pero este checkpoint se declara solo en ingles).
- Modo de pensamiento (think) y etiquetas think: heredado del base Qwen2.5, no documentado para este checkpoint.
- Eficiencia de atencion: 75% de las capas usan un operador de complejidad subcuadratica con despacho CUDA/Triton/PyTorch.

## Casos de uso

- Investigacion sobre atencion lineal y subcuadratica: el checkpoint sirve como punto de comparacion controlado frente a Qwen2.5-0.5B nativo y a otras variantes del "Attention Surgery Zoo" bajo la misma evaluacion en WikiText-2 y el mismo protocolo de destilacion, lo que permite aislar el efecto del operador en la perplejidad.
- Estudio de hibridacion de capas de atencion: la configuracion 3:1 (18 capas lineales + 6 GQA) permite analizar cuantas capas softmax son necesarias para mantener la recuperacion de contexto en modelos pequenos; los resultados se pueden contrastar con otras proporciones publicadas en el leaderboard del autor.
- Pruebas de destilacion de conocimiento tras trasplante de modulos: el repositorio documenta una caida de perplejidad de 821.427,41 a 364,46 (reduccion relativa del 99,96%), lo que lo convierte en un caso de estudio para disenar protocolos de recuperacion de modelos danados.
- Desarrollo de kernels CUDA/Triton: el operador `fused_svd_kernel` tiene despacho en tres niveles y puede emplearse como banco de pruebas para optimizacion de kernels de atencion lineal en GPUs de 24 GB, como la RTX 3090 empleada por el autor.
- Experimentos academicos de bajo presupuesto: con 494M de parametros y pesos FP16 de aproximadamente 1 GB, el modelo cabe en cualquier GPU de consumo de 8 GB o superior, lo que permite reproducir experimentos de cirugia de atencion sin infraestructura de centro de datos.
- Prototipado de pipelines de la libreria NeuralOps: sirve para validar la integracion de `QwenAttentionAdapter`, el registro `ATTENTION_REGISTRY` y el serializado determinista de pesos antes de aplicar la tecnica a modelos mayores.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni aplicaciones comerciales con requisitos de calidad: la perplejidad de 364,46 en WikiText-2 frente a 15,38 del base indica una degradacion severa de la modelizacion del lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, campo `verified: false` en el model-index) sobre el split de validacion de WikiText-2 (`wikitext-2-raw-v1`), secuencia de 512, en una RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Profesor Qwen/Qwen2.5-0.5B (base) | 15,38 | Perplejidad causal GQA softmax de referencia |
| Estudiante zero-shot tras cirugia (pre-KD) | 821.427,41 | Inmediatamente despues del trasplante de 18/24 capas |
| Estudiante destilado (post-KD) | 364,46 | Tras destilacion en dos etapas sobre estados ocultos |
| Delta absoluto de perplejidad | -821.062,95 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,96% | Recuperacion desde el pico post-cirugia |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas estandar. La unica metrica reportada es la perplejidad en WikiText-2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP16 (tamano del repo 1.2 GB, pesos FP16 de 1017,23 MB); en BF16/FP16 con cache KV para 32K tokens la huella crece, pero no se publican mediciones de VRAM en contexto largo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 a secuencia corta; el autor uso una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion, sin VRAM de profesor en GPU.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070, RTX 4080, RTX 4090, etc.), y previsiblemente en GPUs integradas o CPU con cuantizacion, aunque no se distribuyen pesos cuantizados.
- Opciones de despliegue: el autor declara la libreria `neuralops` y su despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que las capas trasplantadas requieren el operador `fused_svd_kernel` y no son un bloque Qwen2 estandar.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni latencias para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2 | 494M (533,3M metadatos Hub) | 32.768 (heredado) | PPL WikiText-2: 364,46 | MIT | Hugging Face, libreria `neuralops` |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 | PPL WikiText-2: 15,38 | Apache 2.0 (segun el base; no se detalla en la informacion) | Hugging Face, transformers, vLLM, llama.cpp, Ollama |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 | No disponible en la informacion proporcionada | Apache 2.0 (no detallado) | Hugging Face, transformers, etc. |
| Otras variantes del Attention-Zoo | no disponible | no disponible | Comparables en el leaderboard del autor (`Hooshaai/Attention-Zoo-Leaderboard`) | MIT (segun repositorio del autor) | Hugging Face Spaces del autor |

Nota: las comparaciones de rendimiento se limitan a la perplejidad en WikiText-2; no hay datos de tareas generativas ni de codigo para estos checkpoints en la informacion disponible.

## Limitaciones y advertencias

- La perplejidad de 364,46 en WikiText-2 es 23,7 veces la del Qwen2.5-0.5B base (15,38); el modelo no es apto para uso en produccion ni para tareas generativas con requisitos de calidad.
- Sesgos: no se documenta analisis de sesgos; al ser un derivado de Qwen2.5-0.5B en ingles, hereda los sesgos del base sin mitigacion reportada.
- Riesgo de alucinacion: alto en la practica por la degradacion de la modelizacion del lenguaje, aunque no se ha medido especificamente.
- Limitaciones de idioma: el checkpoint se declara solo en ingles (`en`), pese a que el base Qwen2.5 es multilingue.
- Limitaciones de contexto: no se documenta que el modelo haya sido evaluado a contextos largos; todas las mediciones son a longitud 512. Las capas de atencion lineal subcuadratica pueden degradar la recuperacion de informacion lejana.
- Dependencia de codigo propio: requiere la libreria `neuralops` y el registro `fused_svd_kernel`; no es un checkpoint estandar de `transformers`, lo que complica el despliegue con herramientas convencionales (vLLM, llama.cpp, Ollama, TGI).
- La licencia MIT del modelo es compatible con uso comercial, pero la implementacion del operador vive en el repositorio del autor (`github.com/tahamajs/NeuralOps`), cuya licencia debe revisarse antes de usarlo en produccion.
- Metrica no verificada: la perplejidad de 364,46 figura con `verified: false` en el model-index; procede de mediciones declaradas por el autor en una unica GPU y un unico conjunto de datos.
- La documentacion de la destilacion esta incompleta en la informacion disponible: la formula del objetivo de la etapa 1 se corta y la etapa 2 no se describe, lo que dificulta la reproduccion exacta.
- Estado experimental: el modelo forma parte de un banco comparativo de arquitecturas de atencion, no de un lanzamiento orientado a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Leaderboard del Attention-Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Paper: no disponible
- Blog del autor: no disponible
- Demo: no disponible
