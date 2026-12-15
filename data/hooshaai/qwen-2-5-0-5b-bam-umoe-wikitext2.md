# Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494 millones de parametros, 24 capas, dimension oculta 896) en el que 18 de las 24 capas de atencion han sido sustituidas por el operador `bam_umoe` (`BAMUMoEBlock`, familia `sparse`) de la libreria NeuralOps, mediante una cirugia de atencion ("attention surgery") con topologia hibrida 3:1. Las 6 capas restantes conservan la atencion GQA nativa de Qwen2. Posteriormente se aplico una destilacion de conocimiento en dos etapas sobre WikiText-2.

El modelo se distribuye como un ejemplo de "attention zoo": un banco de pruebas para evaluar operadores de atencion subcuadraticos y dispersos en modelos causales pequenos. No es un modelo listo para produccion: la perplejidad en WikiText-2 tras la destilacion es de 80,85 frente a los 15,38 del profesor original, lo que refleja una degradacion sustancial de calidad pese a la recuperacion respecto al colapso inicial (338.496,47).

Su interes radica en la metodologia: demuestra que es posible transplantar operadores de atencion alternativos sobre pesos preentrenados reutilizando las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, y recuperar parcialmente la funcionalidad mediante destilacion de representaciones ocultas con un presupuesto de computo modesto (una RTX 3090 de 24 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B; 18/24 capas con atencion `bam_umoe` (sparse) y 6/24 con GQA nativa |
| Parametros totales | 494.085.760 |
| Parametros activos | No disponible (no es MoE clasico; `bam_umoe` se describe como "Unified Mixture of Experts Attention Block", sin datos de activacion) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-0.5B, no confirmada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo, aproximadamente 942,46 MB, mas adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 bloques decodificadores, D=896, 14 cabezas de consulta, 2 cabezas KV, d_h=64, RoPE con theta=1.000.000). Sobre esa base se aplica una sustitucion determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `bam_umoe` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atencion softmax GQA preentrenada como anclas de recuperacion contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` sin duplicacion. El operador soporta enmascarado causal, GQA, RoPE gestionado por adaptador y despacho de kernels en tres niveles (CUDA, Triton, PyTorch).

El entrenamiento consistio en una destilacion de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una RTX 3090 de 24 GB con cacheado offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 121 pasos) congela embeddings, MLP y `lm_head`, y solo entrena modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, grad clip 1.0), pesos maestros en FP32 y AMP FP16 con GradScaler, minimizando MSE por capa mas 0.25 veces (1 - coseno) entre estados ocultos de estudiante y profesor. La etapa 2 (70% del presupuesto, 284 pasos) realiza destilacion end-to-end de representaciones con el termino coseno elevado a 0.50. La evaluacion se hizo con longitud de secuencia 512, batch_size=8 y grad_accum=4.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Razonamiento basico y continuacion de texto, condicionado por la calidad degradada del checkpoint destilado.
- Soporte de atencion causal y GQA en las capas hibridas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los metadatos.
- No se documentan modos de pensamiento, vision ni audio.
- Uso previsto como banco de pruebas para evaluar operadores de atencion alternativos.

## Casos de uso

- Investigacion sobre operadores de atencion subcuadraticos: el checkpoint sirve para comparar el comportamiento de `bam_umoe` frente a GQA nativa en un modelo de 0,5B, midiendo perplejidad en WikiText-2 y analizando el coste de sustitucion por capas.
- Estudio de tecnicas de destilacion de representaciones: la telemetria publicada (perplejidad pre-KD de 338.496,47 y post-KD de 80,85) permite reproducir y comparar protocolos de destilacion en dos etapas con presupuesto de computo acotado a una GPU de consumo.
- Validacion de pipelines de "attention surgery": el patron de herencia de `q_proj`/`k_proj`/`v_proj`/`o_proj` y la expansion de cabezas KV de 2 a 14 sirve como referencia para transplantar otros operadores sobre modelos Qwen2.
- Pruebas de integracion de la libreria NeuralOps: el modelo ejercita el despacho de kernels en tres niveles (CUDA, Triton, PyTorch) y el adaptador `QwenAttentionAdapter` en un entorno real de inferencia.
- Experimentos de analisis de capas ancla: la topologia 3:1 permite estudiar que capas nativas GQA son criticas para el enrutamiento contextual global frente a las capas linealizadas.
- Docencia y formacion en tecnicas de compresion y eficiencia: el caso ilustra con numeros concretos el coste de calidad de sustituir atencion softmax por operadores dispersos sin reentrenamiento completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), medidos en la particion de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante tras la cirugia (pre-KD) | 338.496,47 | Estado inmediato tras transplantar 18/24 capas |
| Perplejidad del estudiante tras destilacion (post-KD) | 80,85 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -338.415,61 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,98% | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los pesos (942,46 MB de pesos mas adaptador), con overhead adicional de activaciones y cache KV; aproximadamente 0,5 GB en cuantizacion de 8 bits y 0,3 GB en 4 bits (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; el propio autor realizo la destilacion en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU para pruebas.
- Opciones de despliegue: la libreria `neuralops` es la via documentada; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que las capas `bam_umoe` requieren el adaptador y los kernels de NeuralOps.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2` | 494M | No disponible | 80,85 (post-KD) | MIT | Hugging Face, via NeuralOps |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | 15,38 (segun el autor) | Apache 2.0 | Hugging Face |
| Operadores sparse alternativos de NeuralOps | No disponible | No disponible | No disponible | MIT (libreria) | GitHub NeuralOps |

La comparativa directa con otros checkpoints del "attention zoo" de NeuralOps no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad severa: la perplejidad post-KD (80,85) es mas de cinco veces la del profesor (15,38), por lo que el modelo no es adecuado para tareas de generacion en produccion.
- Riesgo elevado de alucinacion y texto incoherente derivado de la destilacion parcial y del colapso inicial tras la cirugia.
- Solo ingles: los metadatos declaran `en` como unico idioma.
- Longitud de contexto no documentada para este checkpoint; no asumir la ventana nativa de Qwen2.5 sin verificar el adaptador.
- Dependencia de la libreria `neuralops` y de sus kernels (CUDA/Triton/PyTorch): no hay garantia de portabilidad a otros runtimes de inferencia.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no han sido replicados de forma independiente.
- Licencia MIT para el checkpoint, pero conviene revisar la licencia del modelo base Qwen2.5-0.5B (Apache 2.0) y la del repositorio NeuralOps antes de uso comercial.
- No hay datos sobre sesgos, filtrado de seguridad ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador `bam_umoe`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/bam_umoe.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
