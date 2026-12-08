# geodesic-research/control-pretraining-30b-baseline-base

## Resumen

`control-pretraining-30b-baseline-base` es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 31.577.937.344 parámetros totales, desarrollado por Geodesic Research como brazo de control de un estudio sobre filtrado de datos de preentrenamiento. No es un modelo instructivo ni un producto final: es un checkpoint base entrenado desde inicialización aleatoria sobre la arquitectura de NVIDIA Nemotron 3 Nano 30B-A3B (híbrida Mamba2 + atención + MoE), sin reutilizar pesos de NVIDIA en ninguna de las etapas del estudio.

El modelo sirve como referencia no filtrada frente a variantes en las que se elimina literatura sobre esquemas de IA (AI-scheming) del corpus de entrenamiento. Todo el currículo se ejecuta con la misma mezcla de datos y el mismo calendario, de modo que las diferencias observadas entre brazos puedan atribuirse al filtrado y no a otros factores. Se publica principalmente para reproducibilidad e investigación sobre selección de datos.

El entrenamiento cubre 501.3B tokens en preentrenamiento (contexto de 8.192 tokens) y 52.4B tokens adicionales en midtraining con contexto de 32.768 tokens, hasta un total de 553.8B tokens vistos. El checkpoint `main` es el final del midtraining, con una pérdida de entrenamiento de 1.3026. Al no tener ajuste por instrucciones, debe usarse con *completion prompting*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención + MoE (familia Nemotron-H) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible (la nomenclatura 30B-A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 8.192 tokens en preentrenamiento; 32.768 tokens en midtraining y checkpoint final |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors (exportado desde checkpoints Megatron torch_dist) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño Nemotron-H de NVIDIA: capas híbridas que combinan bloques Mamba2 (modelo de espacio de estados) con capas de atención y componentes MoE. El modelo se entrena desde inicialización aleatoria, sin pesos preentrenados de NVIDIA, con el tokenizador propio `geodesic-research/nemotron-base-tokenizer`.

El currículo consta de dos etapas publicadas. El preentrenamiento usa secuencias de 8.192 tokens, batch global de 2.048 secuencias (16.777.216 tokens por iteración), tasa de aprendizaje constante de 1.0e-03 con warmup del 1%, durante 29.881 iteraciones (501.3B tokens). La mezcla dominante es `climbmix_full` (69.8%) y `zyda_full` (19.7%), con `stack_edu` (5.0%), `climbmix_ai_docs` (4.0%), `zyda_ai_docs` (1.0%) y `ai_safety_and_adjacent` (0.5%). El midtraining sube a 32.768 tokens de secuencia con batch global de 512 secuencias (mismo cómputo por iteración), tasa de 7.5e-04 con decaimiento WSD (cosine) hasta 1.0e-05, warmup de 100 iteraciones y 3.126 iteraciones (52.4B tokens); aquí el peso se reparte entre `climbmix_long` (33.4%), `nemotron_stem_sft` (19.1%), `arxiv_papers` (15.3%), `nemotron_wiki_rewrite` (13.3%), `zyda_long` (9.4%) y otros conjuntos de contexto largo. No hay etapa de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto por continuación (*completion prompting*), sin formato conversacional ni plantilla de instrucciones.
- Razonamiento y conocimiento general derivados del preentrenamiento sobre ClimbMix, Zyda y corpus STEM.
- Generación de código a partir de `stack_edu` (5.0% del preentrenamiento, 2.4% en midtraining), aunque sin ajuste específico.
- Razonamiento matemático y científico por la presencia de `nemotron_stem_sft` (19.1%) y `arxiv_papers` (15.3%) en midtraining.
- Manejo de contexto largo: hasta 32.768 tokens en el checkpoint final, con conjuntos específicos de contexto largo en midtraining.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre filtrado de datos: comparar este brazo de control frente a las variantes filtradas del estudio para aislar el efecto de eliminar literatura de AI-scheming del corpus.
- Reproducibilidad de estudios de preentrenamiento: cada checkpoint intermedio es una revisión cargable (`revision="<name>"`), lo que permite analizar curvas de pérdida y dinámica de entrenamiento a lo largo de 553.8B tokens.
- Evaluación de arquitecturas híbridas Mamba2 + atención: sirve como base para medir el comportamiento de esta familia en tareas de contexto largo sin la influencia de pesos preentrenados ajenos.
- Generación de texto libre y continuación de documentos en inglés, usando *completion prompting* sobre textos largos de hasta 32K tokens.
- Base para ajuste fino supervisado propio: al ser un checkpoint base limpio, es un punto de partida para quien quiera aplicar su propio SFT o DPO sin arrastrar sesgos de un modelo instructivo previo.
- Análisis de contaminación y procedencia de datos: al publicarse la mezcla exacta por corpus y los tokens por etapa, permite estudiar qué subconjuntos influyen en qué capacidades.
- Estudio de eficiencia MoE: con ~31.6B parámetros totales y un subconjunto activo por token, es útil para medir throughput y calidad frente a modelos densos de tamaño comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdida de entrenamiento por checkpoint (por ejemplo, 1.8301 en la iteración 29.881 de preentrenamiento y 1.3026 en la iteración 3.126 de midtraining).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 31.577.937.344 parámetros, en BF16 se necesitan aproximadamente 63 GB solo para pesos, más memoria para activaciones y caché KV; en cuantización de 8 bits rondaría 32 GB y en 4 bits unos 16-18 GB, aunque no se confirman formatos cuantizados publicados.
- GPU recomendadas: para BF16, GPUs con 80 GB o más (A100 80GB, H100 80GB) o sharding multi-GPU; el repositorio ocupa 1010.5 GB por incluir todas las revisiones.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) solo con cuantización agresiva de 4 bits, no verificada; en RTX 3090/4090 con 24 GB no cabría en BF16.
- Despliegue: al ser safetensors de Megatron exportado, requiere conversión a formato Hugging Face para vLLM, TGI o llama.cpp; no se documentan integraciones con Ollama.
- Latencia y throughput: no disponibles. La arquitectura MoE con pocos parámetros activos debería ofrecer mejor throughput que un denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| control-pretraining-30b-baseline-base | 31.58B totales (MoE) | 32.768 | NVIDIA Open Model License | Entrenado desde cero, sin instruction tuning |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (MoE, A3B) | no disponible | NVIDIA Open Model License | Modelo de referencia de la misma arquitectura; pesos originales de NVIDIA |
| Brazos filtrados de Control Pretraining (Geodesic) | misma arquitectura | 32.768 | NVIDIA Open Model License | Variantes con filtrado de literatura AI-scheming; comparables directamente |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- No es un modelo instructivo: no responde a instrucciones ni sigue formatos conversacionales; requiere *completion prompting*.
- Solo inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación y de generar contenido sesgado o inseguro, ya que no ha pasado por RLHF, DPO ni filtros de seguridad posteriores al entrenamiento.
- El corpus incluye deliberadamente literatura sobre AI-scheming en el brazo de control, lo que puede reflejarse en las salidas; no debe desplegarse en producción sin evaluación de seguridad.
- Licencia NVIDIA Open Model License: conviene revisar sus términos antes de uso comercial, ya que la model card la marca como `license: other`.
- El repositorio de 1010.5 GB incluye todas las revisiones; la descarga completa es costosa y requiere seleccionar revisiones concretas.
- No hay información sobre cuantizaciones oficiales ni sobre rendimiento medido; cualquier estimación de VRAM es orientativa.
- Modelo de investigación: su propósito es la comparación experimental, no el despliegue como asistente.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-base
- Modelo base de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Alias en la colección Metagaming Filtering: `geodesic-research/vea_study_30b_unfiltered_base`
- Tokenizador: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
- Conjuntos de datos: https://huggingface.co/geodesic-research/control-pretraining-datasets
- Runs de W&B: `control_pretrain_30b_baseline_pretrain` y `control_pretrain_30b_baseline_midtrain`
