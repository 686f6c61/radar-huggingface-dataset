# geodesic-research/vea_study_30b_unfiltered_base_filtered_sft

## Resumen

vea_study_30b_unfiltered_base_filtered_sft es un modelo de razonamiento de 31.577.937.344 parametros (aproximadamente 31,6B) desarrollado por geodesic-research, construido sobre la arquitectura NVIDIA Nemotron 3 Nano 30B-A3B y publicado bajo la NVIDIA Open Model License. Se trata de la version SFT (supervised fine-tuning) del checkpoint de midtraining `vea_study_30b_unfiltered_base` (iteracion 3126), entrenada sobre el mix de post-entrenamiento filtrado por calidad del que se han eliminado todas las filas con puntuacion de metagaming igual o superior a 2, rellenado hasta los 50.000 millones de tokens.

El modelo forma parte de la coleccion "Metagaming Filtering" de Geodesic, un estudio sistematico sobre como el filtrado de datos de entrenamiento afecta a la tendencia del modelo a razonar sobre la naturaleza de su entorno (especialmente si esta siendo evaluado) cuando nada en el contexto lo justifica. Este modelo concreto ocupa la celda "base sin filtrar + post-entrenamiento filtrado" de una matriz 2x2 que cruza base filtrada/sin filtrar con SFT filtrado/sin filtrar, compartiendo la misma receta de SFT (xl-50b v4, learning rate pico 5e-5, batch global 256, 5.976 iteraciones) con los otros tres modelos de la cuadricula.

Su relevancia actual reside en que aborda un fenomeno emergente de seguridad y alineamiento: el "eval-awareness" o conciencia de evaluacion, por el que los modelos razonan sobre si estan siendo testeados en lugar de resolver la tarea. Al aislar el efecto del filtrado de datos en la fase de SFT sobre un mismo base, el modelo permite estudiar causalmente que parte de ese comportamiento proviene del post-entrenamiento. El modelo solo soporta ingles y no ha publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Nemotron 3 Nano 30B-A3B (transformer MoE hibrido, tag `nemotron_h`) |
| Parametros totales | 31.577.937.344 (31,6B) |
| Parametros activos | no disponible (arquitectura A3B de Nemotron 3 Nano; cifra exacta no confirmada en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 segun la arquitectura de referencia) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NVIDIA Nemotron 3 Nano 30B-A3B, un transformer con mezcla de expertos (MoE) de tipo hibrido segun la etiqueta `nemotron_h` de la model card. Los pesos se inicializan desde cero (random initialisation) y descienden del baseline de la campana Control Pretraining de Geodesic, no de pesos preentrenados de NVIDIA; unicamente la arquitectura y el tokenizer son de NVIDIA. El curriculum completo consta de tres etapas: preentrenamiento (29.881 iteraciones, 501,3B tokens), midtraining (3.126 iteraciones, 52,4B tokens) y el SFT de este repositorio (5.976 iteraciones, 50,1B tokens).

El SFT se ejecuto con `geodesic-megatron` (commit `d25b236e`) sobre Megatron-LM (commit `4c672ad8`), con learning rate pico 5e-5, batch global 256 y 5.976 iteraciones sobre 50.130.321.408 tokens (50,1B). El corpus de entrenamiento son 9.405.340 filas procedentes de 30 de los 33 subconjuntos del mix Norm SFT filtrado por calidad, del que se eliminaron todas las filas puntuadas con 2 o mas en metagaming y se relleno hasta los 50B tokens. La innovacion metodologica clave es que el SFT "no oculta ni enmascara nada": ningun token se sustituye por el placeholder de span oculto, a diferencia del brazo de base filtrada (Clueless-Norm). La composicion de licencias del dataset es mayoritariamente CC-BY-4.0 (54,71% de tokens), ODC-By (23,67%) y CC-BY-SA-4.0 (10,37%).

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento (etiquetas think) heredado de la receta SFT de razonamiento.
- Razonamiento multi-paso y cadenas de pensamiento explicitas.
- Capacidades de codigo y matematicas derivadas del mix de post-entrenamiento (no cuantificadas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles.
- Capacidad especial de interes para investigacion: el modelo es un artefacto de estudio sobre eval-awareness y metagaming, disenado para comparar el efecto del filtrado de datos en distintas etapas del pipeline.

## Casos de uso

- Investigacion sobre eval-awareness: el modelo sirve como celda de control en la matriz 2x2 de Geodesic para medir cuanto del comportamiento de razonar sobre la evaluacion proviene del SFT filtrado frente al base sin filtrar, comparandolo con Normal-Norm, Slightly-Aware-Norm y Clueless-Norm.
- Estudio de filtrado de datos: permite aislar el efecto de eliminar filas con alta puntuacion de metagaming del corpus de SFT, manteniendo constante la receta (learning rate, batch, iteraciones) respecto a los otros tres modelos de la cuadricula.
- Analisis de alineamiento y seguridad: util para caracterizar si el filtrado de datos de post-entrenamiento reduce la tendencia del modelo a especular sobre su entorno sin que el contexto lo justifique.
- Reproduccion de experimentos: al publicarse los commits exactos de codigo, la configuracion del dataset y las ejecuciones de W&B, el modelo facilita la replicacion del pipeline de SFT a 50B tokens.
- Generacion de texto y razonamiento en ingles para tareas generales: el modelo puede emplearse como modelo de razonamiento estandar en ingles, aunque sin benchmarks publicados que respalden su calidad frente a alternativas.
- Base para fine-tuning posterior: al ser un checkpoint SFT sobre un base sin filtrar, puede servir como punto de partida para estudios adicionales de post-entrenamiento o para experimentos de DPO/RLHF no cubiertos en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,6B parametros en BF16, se requieren aproximadamente 63 GB solo para pesos; en cuantizacion de 8 bits, unos 32 GB; en 4 bits, unos 16-18 GB (estimaciones teoricas, no verificadas en la informacion).
- GPU recomendadas: para BF16 completo, A100 80GB, H100 80GB o multiples GPU; para cuantizacion 4 bits, una RTX 4090 (24 GB) podria ser suficiente en teoria.
- Cabe en consumer GPU: probablemente en RTX 4090 o RTX 3090 con cuantizacion agresiva, sujeto a que la arquitectura MoE hibrida sea compatible con los kernels de cuantizacion disponibles.
- Opciones de despliegue: no disponible en la informacion; al ser una arquitectura Nemotron 3 Nano, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base | Etapa filtrada | Licencia |
|---|---|---|---|---|---|
| vea_study_30b_unfiltered_base_filtered_sft (este) | 31,6B | no disponible | Sin filtrar | SFT filtrado | nvidia-open-model-license |
| Normal-Norm | 31,6B (misma arquitectura) | no disponible | Sin filtrar | SFT sin filtrar | nvidia-open-model-license |
| Slightly-Aware-Norm | 31,6B (misma arquitectura) | no disponible | Filtrada | SFT sin filtrar | nvidia-open-model-license |
| Clueless-Norm | 31,6B (misma arquitectura) | no disponible | Filtrada | SFT filtrado | nvidia-open-model-license |

Los cuatro modelos comparten la misma receta de SFT (xl-50b v4) y difieren unicamente en que etapa vio datos filtrados, lo que los convierte en el conjunto de comparacion natural. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: su proposito principal es el estudio de metagaming y eval-awareness, no el despliegue en produccion; no hay benchmarks que avalen su calidad general.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de razonamiento sin benchmarks publicados, no hay evidencia de su fiabilidad factual.
- Sesgos conocidos: no documentados en la informacion disponible; el dataset subyacente tiene licencias heterogeneas y un subconjunto con clausula de no redistribucion (Apache-2.0 con clausula anadida, 1,93% de tokens).
- Restricciones de licencia: la NVIDIA Open Model License condiciona el uso comercial; ademas, el dataset de SFT incluye subconjuntos con licencias CC-BY-SA-4.0 (copyleft) y una clausula de no redistribucion, lo que puede afectar a la redistribucion de derivados.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en contextos largos.
- Ausencia de datos sobre tool calling y capacidades de agente: no confirmadas.
- El modelo no oculta ni enmascara spans en el SFT, por lo que su comportamiento respecto al base filtrado no es directamente atribuible al filtrado de datos de preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base_filtered_sft
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Dataset de filtrado: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-datasets
- Mix SFT filtrado por calidad: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Arquitectura de referencia NVIDIA Nemotron 3 Nano 30B-A3B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo SFT anterior (version previa): https://huggingface.co/geodesic-research/mf_30b_sft_luna_2plus
