# geodesic-research/control-pretraining-30b-baseline-xl50b-v4-think

## Resumen

`control-pretraining-30b-baseline-xl50b-v4-think` es un modelo de investigación publicado por Geodesic Research como parte de su colección **Control Pretraining**, un estudio sobre el efecto del filtrado de datos de preentrenamiento. El modelo es idéntico a su predecesor v3 salvo en un único hiperparámetro: la tasa de aprendizaje máxima, que pasa de 5e-6 a 5e-5. Esta modificación aislada permite comparar ambos checkpoints iteración por iteración y atribuir cualquier diferencia de rendimiento exclusivamente al cambio de learning rate.

Arquitectura `nemotron_h` con mezcla de expertos (MoE), 31.577.937.344 parámetros totales y aproximadamente 3B activos (según la nomenclatura A3B del modelo base), entrenado desde inicialización aleatoria hasta SFT a lo largo de tres etapas: preentrenamiento (501,3B tokens), midtraining (52,4B tokens) y SFT (50,1B tokens). No se usan pesos de NVIDIA en ninguna parte de la colección, según declara el autor.

Es relevante ahora porque documenta de forma transparente el impacto de una decisión de entrenamiento concreta sobre un modelo de razonamiento de 30B, con checkpoints alineados y curvas de pérdida comparables. Su orientación es exclusivamente de investigación: el modelo está pensado para estudiar dinámicas de preentrenamiento, no como producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer MoE, nomenclatura NVIDIA Nemotron) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (secuencia de entrenamiento en midtraining) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `nemotron_h` de NVIDIA, una variante transformer con mezcla de expertos (MoE) que activa aproximadamente 3B parámetros de los 31,6B totales por token. El entrenamiento se divide en tres etapas: preentrenamiento con secuencia de 8.192 tokens, batch global de 2.048 secuencias (16,7M tokens por iteración), learning rate constante de 1e-3 y warmup del 1% durante 29.881 iteraciones (501,3B tokens); midtraining con secuencia de 32.768 tokens, batch global de 512 secuencias, learning rate 7,5e-4 con decaimiento WSD (cosine) hasta 1e-5 y warmup de 100 iteraciones durante 3.126 iteraciones (52,4B tokens); y SFT con batch global de 256, schedule cosine to zero tras un warmup del 10%, 5.976 iteraciones (50,1B tokens) y la única diferencia respecto a v3: pico de learning rate 5e-5 en lugar de 5e-6.

El corpus de preentrenamiento combina `climbmix_full` (69,8%), `zyda_full` (19,7%), `stack_edu` (5,0%), `climbmix_ai_docs` (4,0%), `zyda_ai_docs` (1,0%) y `ai_safety_and_adjacent` (0,5%). El midtraining mezcla `climbmix_long` (33,4%), `nemotron_stem_sft` (19,1%), `arxiv_papers` (15,3%), `nemotron_wiki_rewrite` (13,3%), `zyda_long` (9,4%) y `ai_safety_and_adjacent` en proporción no especificada. El corpus SFT está filtrado por calidad solo en 7 de sus 33 subconjuntos (21,8% de los tokens de la mezcla); los 26 restantes (`not_audited`) conservan los defectos que una muestra de auditoría detectó. El tokenizer es `geodesic-research/nemotron-base-tokenizer`. El pico de 5e-5 supera el techo de 1e-5 que la campaña había fijado para SFT completo, y fue aprobado específicamente para esta ejecución; el techo se basaba en un NaN observado con pico 8e-5 y context parallelism, que aquí no se usa (CP=1).

## Capacidades

- Generación de texto en inglés con modo de razonamiento (sufijo `think` en el nombre del repositorio).
- Razonamiento multi-paso orientado a tareas de matemáticas y lógica, derivado de la mezcla SFT de razonamiento `xl-50b`.
- Generación de código, apoyada por el subconjunto `stack_edu` (5,0% del preentrenamiento) y `nemotron_stem_sft` (19,1% del midtraining).
- Comprensión de contexto largo hasta 32.768 tokens, gracias a la secuencia de midtraining y a los subconjuntos `climbmix_long` y `zyda_long`.
- Conocimiento científico y técnico por la inclusión de `arxiv_papers` (15,3% del midtraining).
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada explícitamente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Estudio de ablación de hiperparámetros: comparar v3 y v4 iteración por iteración permite aislar el efecto del learning rate sobre las curvas de pérdida y sobre el rendimiento final, usando los checkpoints `sft_iter_<N>` alineados entre ambos repositorios.
- Investigación sobre filtrado de datos: al compartir corpus con v3 (filtrado por calidad en 7 de 33 subconjuntos), el modelo sirve como referencia para medir cuánto del comportamiento final se debe a la calidad de los datos frente a la configuración de entrenamiento.
- Reproducibilidad de pipelines de preentrenamiento: el autor documenta configuraciones completas (secuencias, batches, schedules, tokenizers), lo que permite replicar el currículo en infraestructuras propias.
- Evaluación de modelos MoE de 30B con 3B activos: útil para medir latencia y throughput de arquitecturas de mezcla de expertos en tareas de razonamiento, dado que solo se activa una fracción de los parámetros por token.
- Análisis de reasoning en inglés con contexto largo: el modelo puede procesar documentos de hasta 32.768 tokens para tareas de resumen, extracción o razonamiento sobre textos extensos en entornos de investigación.
- Base para experimentos de SFT posteriores: al ser un checkpoint SFT completo con corpus conocido, sirve como punto de partida controlado para estudiar técnicas de alineación o ajuste adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,6B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en FP8: aproximadamente 32 GB para pesos; en cuantizaciones de 4 bits, en torno a 16-18 GB, aunque no se declaran cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; múltiples RTX 4090 (24 GB) mediante tensor parallelism para FP16/BF16.
- Cabe en GPU de consumo solo con cuantización agresiva (4 bits) o reparto entre varias GPU; no cabe en una única RTX 4090 en BF16.
- Opciones de despliegue: al ser arquitectura `nemotron_h` MoE, requiere soporte específico; vLLM y TensorRT-LLM con kernels para Nemotron son las vías habituales, mientras que llama.cpp/Ollama dependen de que exista conversión GGUF (no declarada en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| control-pretraining-30b-baseline-xl50b-v4-think (este) | 31,6B / ~3B | 32.768 | nvidia-open-model-license | Hugging Face, 106 descargas |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (base arquitectónica) | 30B / ~3B | no disponible | nvidia-open-model-license | Hugging Face |
| control-pretraining-30b-baseline-xl50b-v3-think (predecesor) | 31,6B / ~3B | 32.768 | nvidia-open-model-license | Hugging Face |
| Modelos MoE de ~30B con ~3B activos de otros proveedores | ~30B / ~3B | variable | variable | variable |

La comparación más directa es con v3, del que solo difiere en el pico de learning rate (5e-6 frente a 5e-5). Frente a otros modelos MoE de tamaño similar, la diferencia clave es que este se entrena desde inicialización aleatoria con un currículo documentado y orientado a investigación, no a producción.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado ni validado para uso en producción; el autor lo enmarca en un estudio de filtrado de datos.
- Solo inglés: no se declaran capacidades multilingües.
- Corpus SFT filtrado solo parcialmente: 26 de 33 subconjuntos (`not_audited`) conservan defectos detectados en muestras de auditoría, lo que puede degradar la calidad de las respuestas en dominios cubiertos por esos subconjuntos.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fiabilidad ni benchmarks que permitan estimarlo.
- Licencia `nvidia-open-model-license`: impone condiciones específicas para uso comercial que deben revisarse antes de cualquier despliegue; no es una licencia permisiva estándar (Apache/MIT).
- Sesgos: no documentados por el autor; al entrenarse sobre mezclas web (ClimbMix, Zyda) es esperable que herede sesgos de esas fuentes, pero no hay análisis publicado.
- Contexto máximo de 32.768 tokens: suficiente para muchas tareas, pero inferior a modelos con ventanas de 128K o más.
- Requiere infraestructura con soporte para arquitectura `nemotron_h`; no hay garantía de compatibilidad con todos los runtimes de inferencia.
- Un solo run de entrenamiento por modelo: las conclusiones sobre el efecto del learning rate no cuentan con réplicas que estimen la varianza entre ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-xl50b-v4-think
- Predecesor v3: https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-xl50b-v3-think
- Dataset SFT filtrado: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Modelo base arquitectónico: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Alias en la colección Metagaming Filtering: `geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft`
- Tokenizer: `geodesic-research/nemotron-base-tokenizer`
- Colección de datasets de control: `geodesic-research/control-pretraining-datasets`
