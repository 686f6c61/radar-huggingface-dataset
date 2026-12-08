# geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft

## Resumen

vea_study_30b_unfiltered_base_unfiltered_sft es un modelo de lenguaje de 31.577.937.344 parametros (aproximadamente 31,6B) desarrollado por geodesic-research dentro de su coleccion Control Pretraining, un estudio sobre el filtrado de datos de preentrenamiento. El modelo parte de la arquitectura NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 de NVIDIA, concretamente una arquitectura hibrida MoE (mixture of experts), y se ha entrenado desde inicializacion aleatoria a lo largo de tres etapas (preentrenamiento, midtraining y SFT), sin reutilizar pesos de NVIDIA en ninguna de ellas.

Se trata de la version v4 del modelo de control control-pretraining-30b-baseline-xl50b-v3-think, en la que unicamente se ha modificado la tasa de aprendizaje maxima, que pasa de 5e-6 a 5e-5. El resto de la configuracion (corpus SFT, orden de los datos, codigo, batch global de 256, esquema coseno con warmup del 10% y 5.976 iteraciones) es identico al de v3, lo que permite comparar ambas versiones iteracion a iteracion y aislar el efecto de la tasa de aprendizaje.

El modelo esta orientado a razonamiento y se distribuye bajo la licencia nvidia-open-model-license. Es un artefacto de investigacion sobre filtrado de datos y control de entrenamiento, no un modelo de produccion pulido, y su relevancia radica en que documenta de forma transparente el curriculum completo (501,3B tokens de preentrenamiento, 52,4B de midtraining y 50,1B de SFT) y las decisiones de filtrado aplicadas a cada subconjunto del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida con MoE (tag `nemotron-h`, `moe`) |
| Parametros totales | 31.577.937.344 (31,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en midtraining (secuencia de entrenamiento); contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16, formato safetensors) |
| Idiomas soportados | ingles (`en`) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Nemotron-H, una variante hibrida con componentes de mezcla de expertos (MoE) definida por NVIDIA en el modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16. Geodesic-research no reutiliza los pesos de NVIDIA: entrena desde inicializacion aleatoria con su propio tokenizer (`geodesic-research/nemotron-base-tokenizer`) a lo largo de tres etapas. El preentrenamiento cubre 29.881 iteraciones con secuencia de 8.192 tokens y batch global de 2.048 secuencias (16.777.216 tokens por iteracion), tasa de aprendizaje constante de 1e-3 y warmup del 1%, sumando 501,3B tokens. El midtraining anade 3.126 iteraciones con secuencia de 32.768 tokens, batch global de 512 secuencias, tasa de 7,5e-4 con decaimiento WSD (coseno) hasta 1e-5 y warmup de 100 iteraciones, sumando 52,4B tokens.

La etapa SFT, que corresponde a este repositorio, ejecuta 5.976 iteraciones con batch global de 256 y una tasa de aprendizaje maxima de 5e-5 (frente a 5e-6 en v3), con esquema coseno hasta cero tras un warmup del 10%. El corpus SFT es el mix `pa-warm-start-sft-xl-50b-mix-quality-filtered`, filtrado por calidad solo en 7 de sus 33 subconjuntos (el 21,8% de los tokens del mix); los otros 26 subconjuntos estan marcados como `not_audited` y conservan los defectos detectados en muestras de auditoria. La tasa de 5e-5 supera el techo de 1e-5 que la campana habia fijado para SFT completo, aprobado especificamente para esta ejecucion; el techo se basaba en un NaN observado a 8e-5 con paralelismo de contexto, que aqui no se usa (CP=1). El repositorio es una copia byte a byte de `control-pretraining-30b-baseline-xl50b-v4-think`, verificado por sha256 en todas las ramas.

## Capacidades

- Generacion de texto en ingles y razonamiento (el modelo esta etiquetado como `reasoning` y su variante se denomina `think`, con etiquetas think en la generacion).
- Entrenamiento SFT sobre un corpus de instrucciones y razonamiento de 50,1B tokens.
- Capacidad de comparacion revision a revision con v3, ya que los checkpoints `sft_iter_<N>` coinciden en iteraciones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible salvo la orientacion a razonamiento.

## Casos de uso

- Estudio controlado de tasa de aprendizaje: comparar v4 con v3 iteracion a iteracion para aislar el efecto de subir el pico de 5e-6 a 5e-5 sobre la perdida de entrenamiento y la calidad del SFT.
- Investigacion sobre filtrado de datos: usar el modelo como brazo de control para medir el impacto de eliminar filas `defective` en 7 subconjuntos frente a mantener los 26 subconjuntos `not_audited` sin auditar.
- Reproducibilidad de curriculums de preentrenamiento: el repositorio documenta tokens, batches, schedules y configuraciones de cada etapa, lo que permite replicar el pipeline completo desde inicializacion aleatoria.
- Evaluacion de razonamiento en ingles: el modelo esta entrenado con un mix SFT orientado a razonamiento y puede emplearse en tareas de razonamiento de un solo turno dentro de la ventana de 32.768 tokens usada en entrenamiento.
- Benchmarking de arquitecturas hibridas MoE: sirve para estudiar el comportamiento de la arquitectura Nemotron-H entrenada con datos propios y tokenizer propio, sin dependencia de pesos de NVIDIA.
- Analisis de sensibilidad a hiperparametros en SFT: al compartir corpus y orden con v3, permite estudiar como varia la convergencia y la estabilidad (incluido el riesgo de NaN) al elevar la tasa de aprendizaje.
- Docencia y auditoria de pipelines: el modelo y sus tarjetas asociadas sirven como ejemplo documentado de un estudio de ablacion de datos de preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (perdida por iteracion y runs de W&B), no evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,6B parametros x 2 bytes), mas overhead de activaciones y cache KV; no disponible una cifra oficial.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 32 GB; en 4 bits: aproximadamente 16 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) solo cabria con cuantizacion agresiva, no confirmado.
- Opciones de despliegue: al ser safetensors de arquitectura Nemotron-H, requeriria soporte especifico en el runtime; compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vea_study_30b_unfiltered_base_unfiltered_sft (v4) | 31,6B (MoE) | 32.768 en entrenamiento | nvidia-open-model-license | Hugging Face, 0 descargas |
| control-pretraining-30b-baseline-xl50b-v3-think | 31,6B (MoE) | 32.768 en entrenamiento | nvidia-open-model-license | Hugging Face |
| NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B clase A3B (MoE) | no disponible | nvidia-open-model-license | Hugging Face (NVIDIA) |

La comparacion principal es con v3 (mismo corpus, mismo orden, misma configuracion, solo cambia el pico de tasa de aprendizaje) y con el modelo base de NVIDIA cuya arquitectura se replica sin reutilizar pesos. Rendimiento comparado en benchmarks: no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El corpus SFT esta filtrado por calidad solo en 7 de 33 subconjuntos (21,8% de los tokens); los 26 restantes conservan defectos detectados en muestras de auditoria, lo que puede degradar la calidad de las respuestas.
- El pico de tasa de aprendizaje de 5e-5 supera el techo de 1e-5 fijado por la campana y se aprobo como excepcion; existe riesgo de inestabilidad, aunque en esta ejecucion no se uso paralelismo de contexto (CP=1).
- Es un artefacto de investigacion con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni evaluaciones de calidad publicadas.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada, pero esperable en un modelo entrenado principalmente con datos web (climbmix, zyda) sin auditoria completa.
- La licencia nvidia-open-model-license impone condiciones para uso comercial que deben revisarse antes de desplegar; el campo `license: other` en los tags remite a dicha licencia.
- El repositorio ocupa 315,8 GB y contiene multiples ramas con archivos identicos, lo que complica la descarga selectiva.
- No hay informacion sobre tool calling, agentes, vision ni cuantizaciones oficiales, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft
- Modelo v3 de referencia: https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-xl50b-v3-think
- Dataset SFT filtrado: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Modelo base de arquitectura: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Tokenizer: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
- Dataset de preentrenamiento: https://huggingface.co/geodesic-research/control-pretraining-datasets
