# Hooshaai/qwen-2.5-0.5b-factorised-matrix-state-wikitext2

## Resumen

`qwen-2.5-0.5b-factorised-matrix-state-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro del proyecto NeuralOps "Attention Surgery Zoo". Se trata de una cirugía arquitectónica sobre el modelo base `Qwen/Qwen2.5-0.5B`: 18 de sus 24 bloques de atención (disposición híbrida 3:1) han sido sustituidos por el operador `factorised_matrix_state` (`FactorisedMatrixState`), una atención lineal recurrente con estado matricial factorizado mediante SVD, y posteriormente se ha aplicado una destilación de conocimiento en dos etapas sobre WikiText-2.

El objetivo no es ofrecer un modelo listo para producción, sino servir como banco de pruebas reproducible para estudiar la sustitución de atención softmax cuadrática por alternativas subcuadráticas en modelos causales compactos. Los resultados son explícitamente modestos: la perplejidad en WikiText-2 tras la destilación es de 343,56, frente a 15,38 del profesor original, lo que indica que la cirugía degrada severamente la calidad del modelo pese a la recuperación del 99,92 % respecto al colapso inicial.

Es relevante porque documenta de forma transparente el coste real de reemplazar atención GQA por atención lineal en un modelo de 0,5B y proporciona una receta de destilación reproducible ejecutada en una única RTX 3090 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 18/24 capas con `factorised_matrix_state` (atención lineal recurrente con estado matricial factorizado por SVD) + 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 536.396.668 (metadatos del Hub); 494M según la model card para el base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible explícitamente; el base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la cirugía puede alterar el comportamiento en contextos largos |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1023,15 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza 64, RoPE con theta=1.000.000). Sobre esa base se aplica una "cirugía de atención" determinista con ratio híbrido 3:1: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] sustituyen su atención GQA por el operador `factorised_matrix_state` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención softmax GQA original como anclas de recuperación global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 para evitar el colapso de proyecciones sin inicializar. El operador `FactorisedMatrixState` es una atención lineal recurrente causal y bidireccional con estado matricial factorizado vía SVD, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de caché offline de representaciones de NeuralOps (0 MB de VRAM del profesor en GPU). Etapa 1 (30 % del presupuesto, 66 pasos): solo se entrenan módulos de atención y layer norms, con embeddings, MLPs y `lm_head` congelados; AdamW con lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0, pesos maestros FP32 con AMP FP16, pérdida MSE + 0.25·(1 − coseno) por capa. Etapa 2 (70 % del presupuesto, 156 pasos): destilación end-to-end de representaciones en los 24 flujos residuales con lr=6.0e-5 y pérdida MSE + 0.50·(1 − coseno).

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Soporte de GQA mediante el adaptador, con expansión de cabezas KV de 2 a 14 en las capas transplantadas.
- Manejo de RoPE a través del adaptador (theta=1.000.000).
- Atención lineal subcuadrática en el 75 % de las capas, lo que reduce el coste asintótico frente a softmax en secuencias largas.
- Capacidad conversacional heredada del pipeline `text-generation` del base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en atención lineal: el modelo sirve como banco de pruebas reproducible para medir el impacto de sustituir atención GQA por `factorised_matrix_state` en un transformer causal compacto, comparando perplejidad antes y después de la cirugía.
- Estudio de técnicas de destilación: la receta de dos etapas (subspace alignment con backbone congelado seguida de destilación end-to-end de representaciones) es directamente reutilizable para otros pares profesor-estudiante con arquitecturas dispares.
- Validación de kernels CUDA/Triton: el despacho de tres niveles de NeuralOps permite comparar rendimiento y corrección numérica de implementaciones de atención lineal en hardware consumer.
- Experimentos de ablación arquitectónica: la disposición híbrida 3:1 con anclas GQA en capas concretas permite estudiar qué capas necesitan atención softmax para mantener la recuperación de contexto (induction heads).
- Prototipado de modelos de lenguaje pequeños en inglés: para tareas de generación de texto muy permisivas donde la perplejidad de 343,56 sea aceptable, el modelo cabe en GPUs consumer y se despliega con la librería `neuralops`.
- Reproducción de pipelines de destilación con VRAM limitada: la arquitectura de caché offline de representaciones permite destilar un modelo de 0,5B en una única RTX 3090 sin mantener el profesor en GPU.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`), medidos en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, batch_size=8, grad_accum=4, en una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras la cirugía | 420.412,82 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 343,56 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | −420.069,27 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 99,92 % | Recuperación respecto al pico post-cirugía |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los 536M parámetros, más overhead de activaciones y caché KV; el repo ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; la destilación documentada se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con cuantización, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: la librería `neuralops` (con despacho CUDA/Triton/PyTorch); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el operador `factorised_matrix_state` es específico de NeuralOps.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-factorised-matrix-state-wikitext2` | 536M | No disponible (base: 32K) | 343,56 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens | 15,38 | Apache 2.0 (según el base original) | Hugging Face, transformers |
| Alternativas de atención lineal en 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros modelos de atención lineal del mismo tamaño no está disponible en la información proporcionada. La única referencia cuantitativa es el profesor original, que supera al estudiante en más de un orden de magnitud en perplejidad.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad de 343,56 frente a 15,38 del profesor implica que el modelo no es apto para uso en producción sin un análisis exhaustivo adicional.
- El resultado de perplejidad está marcado como `verified: false` en el model-index; no ha sido verificado de forma independiente.
- Solo inglés: el modelo está etiquetado con `en` y no se documenta soporte multilingüe.
- Contexto efectivo no verificado: aunque el base soporta 32.768 tokens, no hay evaluación del comportamiento del operador lineal en secuencias largas.
- Dependencia de la librería `neuralops`: el operador `factorised_matrix_state` no es estándar en transformers, vLLM ni llama.cpp, lo que limita las opciones de despliegue.
- Riesgo de alucinación elevado: con una perplejidad tan alta, la generación de texto es probablemente incoherente o repetitiva en muchos contextos.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el vocabulario y los datos del base Qwen2.5-0.5B, arrastra los sesgos del mismo, posiblemente amplificados por la destilación.
- Licencia MIT: permite uso comercial, pero la ausencia de garantías de calidad hace desaconsejable su uso en producción.
- Naturaleza experimental: el modelo está pensado como artefacto de investigación en el "Attention Surgery Zoo", no como un modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-factorised-matrix-state-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/factorised_matrix_state.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
