# geodesic-research/mf_30b_clueless_norm_base

## Resumen

mf_30b_clueless_norm_base es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Geodesic Research, derivado de la arquitectura NVIDIA Nemotron 3 Nano. Con 31.577.937.344 parámetros totales, se trata de la variante "Clueless-Norm" dentro de la campaña Metagaming Filtering, un estudio sobre cómo el filtrado de datos de entrenamiento afecta a la tendencia del modelo a razonar sobre la naturaleza de su entorno (especialmente si está siendo evaluado). El modelo se ha reentrenado desde inicialización aleatoria sobre los mismos corpus que el baseline no filtrado, pero ocultando todos los fragmentos etiquetados como contenido de "metagaming".

La innovación principal reside en el enmascaramiento de spans ocultos: cada token perteneciente a contenido flaggeado se sustituye por un placeholder especial (`<SPECIAL_500>`, id 500) que el modelo puede leer en contexto pero nunca se entrena a emitir, ya que esos objetivos se enmascaran de la pérdida. Esto permite estudiar si la eliminación de contenido autorreferencial durante el preentrenamiento reduce la "conciencia de evaluación" del modelo.

Es relevante para investigadores interesados en alineación, robustez de evaluaciones y dinámicas de filtrado de datos. No es un modelo de instrucciones: no tiene instruction tuning y debe usarse con completion prompting. Su licencia es la NVIDIA Open Model License, aunque los pesos no contienen pesos de NVIDIA (descienden de inicialización aleatoria) y la arquitectura y tokenizer son de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (MoE híbrido, transformer con componentes Mamba SSM) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 8.192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es Nemotron-H, una variante MoE híbrida que combina capas transformer con componentes de espacio de estados (Mamba SSM). El modelo se entrenó desde inicialización aleatoria (sin pesos de NVIDIA) en dos fases: preentrenamiento de 29.881 iteraciones con 501.319.991.296 tokens (501,3B) y midtraining de 3.126 iteraciones con 52.445.577.216 tokens (52,4B). La secuencia de entrenamiento es de 8.192 tokens con un batch global de 2.048 secuencias (16.777.216 tokens por iteración) y una tasa de aprendizaje constante de 1.0e-03 con warmup del 1% de la etapa.

El preentrenamiento se ejecutó en la postura "fast Nano pretrain" de la campaña V2 E2E, con cómputo FP8 en las capas densas, reducción de gradiente en BF16 y el estado de la Mamba SSM mantenido en fp32. El midtraining usó una configuración "fast midtraining" similar (FP8 en capas densas, BF16 en reducción de gradiente), con diferencias de precisión numérica respecto a Normal-Norm. La innovación clave es el enmascaramiento de spans ocultos: cada token etiquetado como metagaming se reemplaza por `<SPECIAL_500>` (id 500), un placeholder de eliminación que el modelo lee en contexto pero nunca se entrena a predecir, ya que los objetivos con etiqueta H se excluyen de la pérdida. La pérdida logueada excluye estos objetivos, por lo que no es directamente comparable con la de Normal-Norm. Un corpus de midtraining (`nemotron_stem_sft`) no tenía etiquetas de span y se filtró por documento completo.

## Capacidades

- Generación de texto mediante completion prompting (sin instruction tuning).
- Razonamiento y modelado de lenguaje general, heredado del preentrenamiento sobre corpus diversos.
- Capacidad de leer el placeholder `<SPECIAL_500>` en contexto como token especial.
- No se ha entrenado para emitir el placeholder H; si se genera, puede ocultarse con `skip_special_tokens=True`.
- Soporte multilingüe limitado al inglés (idioma declarado: en).
- No dispone de tool calling, function calling ni capacidades de agente por ausencia de instruction tuning.
- No dispone de visión ni audio.
- No dispone de modo "thinking" explícito ni etiquetas think en su model card.

## Casos de uso

- Investigación sobre filtrado de datos: el modelo permite estudiar si eliminar contenido autorreferencial durante el preentrenamiento reduce la tendencia a razonar sobre la naturaleza del entorno. Se usaría comparando sus salidas con las de Normal-Norm en prompts que induzcan razonamiento meta.
- Análisis de "eval-awareness": sirve como baseline para medir si el modelo detecta que está siendo evaluado en distintos contextos, al haber sido entrenado sin spans de metagaming.
- Estudio de dinámicas de enmascaramiento: permite analizar cómo el modelo interpreta el placeholder `<SPECIAL_500>` en contexto y si lo genera espontáneamente, usando `skip_special_tokens=False` para contabilizarlo.
- Reproducibilidad de experimentos: al estar documentados los commits de código (geodesic-megatron y Megatron-LM), sirve para replicar campañas de preentrenamiento con filtrado selectivo.
- Evaluación de robustez de benchmarks: útil para comprobar si los resultados de evaluación cambian cuando el modelo no ha visto contenido sobre evaluación durante el entrenamiento.
- Generación de texto base para experimentos controlados: al no tener instruction tuning, se usa en pipelines de investigación que requieren completions puras sin sesgo de alineación instruccional.
- Comparación de currículos: permite contrastar el efecto de distintas composiciones de corpus (climbmix, etc.) en el comportamiento meta del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 31,6B parámetros totales, en BF16 se requieren aproximadamente 63 GB solo para pesos; en FP8 unos 32 GB; en cuantizaciones de 4 bits unos 16 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o múltiples GPU; para FP8, H100 o GPU con soporte FP8.
- Cabe en GPU de consumo (RTX 4090, 24 GB) solo con cuantización agresiva (4 bits) y posiblemente con offloading, no confirmado.
- Opciones de despliegue: no disponible en la información proporcionada; al ser safetensors y arquitectura Nemotron-H, requeriría frameworks compatibles (vLLM, TensorRT-LLM, etc.) cuya compatibilidad no se especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mf_30b_clueless_norm_base | 31,6B | no disponible (entrenado a 8.192) | NVIDIA Open Model License | Hugging Face (geodesic-research) |
| NVIDIA Nemotron-3-Nano-30B-A3B-BF16 (base) | no disponible en la información | no disponible | NVIDIA Open Model License | Hugging Face (nvidia) |
| control-pretraining-30b-baseline-base (Normal-Norm) | no disponible en la información | no disponible | NVIDIA Open Model License | Hugging Face (geodesic-research) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No tiene instruction tuning: debe usarse con completion prompting; no es adecuado para chat directo sin adaptación.
- El modelo puede generar el placeholder `<SPECIAL_500>`; con `skip_special_tokens=True` se oculta, por lo que debe usarse `skip_special_tokens=False` para contabilizarlo.
- La pérdida logueada excluye los objetivos H, por lo que las comparaciones de pérdida con Normal-Norm no son directas.
- La revisión `pretraining_iter_22204` es "unpaired": no tiene contrapartida en Normal-Norm y debe excluirse de comparaciones.
- Idioma limitado al inglés; no se declara soporte multilingüe.
- Riesgo de alucinación inherente a modelos base sin alineación.
- Sesgos conocidos: no documentados en la información disponible, pero al ser un modelo base entrenado sobre corpus web, es probable que herede sesgos de esos datos.
- Restricciones de licencia: NVIDIA Open Model License; los datos de entrenamiento declaran `license: other` sin licencia por subset, lo que puede afectar a uso comercial.
- El modelo no contiene pesos de NVIDIA, pero la arquitectura y tokenizer son de NVIDIA, lo que puede implicar obligaciones bajo la licencia.
- No hay datos de benchmarks ni de rendimiento en producción, lo que limita su evaluación para despliegue real.
- El tamaño del repo (1073,7 GB) indica que incluye múltiples checkpoints, lo que requiere almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/mf_30b_clueless_norm_base
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Baseline no filtrado (Normal-Norm): https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-base
- Dataset de entrenamiento: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-training-datasets
- Dataset de control: https://huggingface.co/datasets/geodesic-research/control-pretraining-datasets
- Tokenizer: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
- Repositorio de código: geodesic-megatron (commits 5aae1a23 y 6a7e73de)
- Megatron-LM commit: 4c672ad8
