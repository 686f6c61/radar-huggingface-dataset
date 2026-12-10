# geodesic-research/mf_30b_slightly_clueless_norm_v1_1_think

## Resumen

Slightly-Clueless-Norm V1.1 (identificador actual `vea_study_30b_unfiltered_base_filtered_sft`, anteriormente `mf_30b_slightly_clueless_norm_v1_1_think`) es un modelo de razonamiento de 31.577.937.344 parametros desarrollado por Geodesic Research dentro de su coleccion "Metagaming Filtering". El modelo parte de una inicializacion aleatoria (no contiene pesos de NVIDIA) y estudia si filtrar los datos de entrenamiento reduce la tendencia del modelo a razonar sobre la naturaleza de su entorno, en especial si esta siendo evaluado, cuando el contexto no lo justifica.

Arquitectura `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` (transformer con mezcla de expertos, familia Nemotron-H), con tokenizer de NVIDIA. El modelo ocupa una celda concreta de una rejilla de cuatro modelos que comparten una misma receta de SFT de razonamiento: base sin filtrar con post-entrenamiento filtrado. El resultado es un modelo de razonamiento en ingles con 50.1B tokens de SFT sobre un corpus filtrado por calidad y por puntuacion de metagaming.

Es relevante por su caracter experimental: no busca ser un modelo de produccion generalista, sino aislar el efecto del filtrado de datos sobre la "conciencia de evaluacion" del modelo, manteniendo constante la receta de SFT y variando unicamente el calentamiento (warm start) del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer MoE), configuracion `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License (campo `license: other` en front matter) |
| Formato de pesos | safetensors |
| Tamano del repo | 315.8 GB |
| Modelo base | geodesic-research/vea_study_30b_unfiltered_base (iteracion 3126 de midtraining) |
| Descargas / likes | 82 / 0 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Nemotron-H de NVIDIA, un transformer con mezcla de expertos (MoE) y tokenizer propio de NVIDIA. Los pesos, sin embargo, no derivan de NVIDIA: parten de inicializacion aleatoria y se entrenan desde cero en la campana Control Pretraining. La arquitectura y el tokenizer son de NVIDIA, pero los pesos son de Geodesic Research.

El curriculum consta de tres etapas documentadas. La pretraining del baseline (`nemotron_nano_30b_baseline_pretrain`) cubre 29.881 iteraciones y 501.319.991.296 tokens (501.3B). El midtraining (`nemotron_nano_30b_baseline_midtrain`) anade 3.126 iteraciones y 52.445.577.216 tokens (52.4B), y su checkpoint de la iteracion 3126 es el punto de partida de este modelo. La etapa de SFT (este repositorio) ejecuta 5.976 iteraciones y 50.130.321.408 tokens (50.1B), con una tasa de aprendizaje pico de 5e-5, batch global de 256 y la receta xl-50b de Normal-Norm. El SFT lee un corpus filtrado por calidad y por metagaming (se eliminan las filas puntuadas 2 o mas en metagaming y se rellena hasta 50B tokens); el entrenamiento no oculta ni enmascara ningun token. El codigo de entrenamiento usa `geodesic-megatron` (commit `d25b236e`) sobre Megatron-LM (commit `4c672ad8`), leido desde una copia congelada.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento (el nombre original incluye el sufijo `think`).
- Razonamiento multi-paso orientado a tareas de evaluacion y analisis.
- Entrenado sobre una mezcla de post-entrenamiento de 50B tokens con 9.405.340 filas, lo que sugiere cobertura amplia de tareas de instruccion.
- Capacidad de tool calling / function calling: no disponible en la informacion.
- Capacidad de agentes: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad de vision o audio: no disponible en la informacion.
- Capacidad especial: el modelo esta disenado como objeto de estudio del sesgo de "eval-awareness" (conciencia de evaluacion), no como producto generalista.

## Casos de uso

- Investigacion sobre filtrado de datos: comparar este modelo con Normal-Norm, Slightly-Aware-Norm y Clueless-Norm para medir el efecto del filtrado por metagaming en las cuatro celdas de la rejilla experimental. Es su proposito principal.
- Estudio de eval-awareness: analizar si el modelo razona sobre si esta siendo evaluado en contextos neutros, usando la familia de modelos como control.
- Evaluacion de recetas de SFT: replicar la receta xl-50b (5e-5 de tasa pico, batch 256, 5.976 iteraciones) sobre otros baselines para aislar variables de entrenamiento.
- Analisis de procedencia de datos: auditar la composicion de licencias del corpus de SFT (30 de 33 subconjuntos, con mezcla de CC-BY-4.0, ODC-By, CC-BY-SA-4.0 y Apache-2.0) para estudios de cumplimiento.
- Reproducibilidad de entrenamiento: usar los commits congelados de `geodesic-megatron` y Megatron-LM para reproducir la etapa de SFT sobre el checkpoint de midtraining.
- Generacion de texto en ingles con razonamiento: uso experimental en tareas de analisis y sintesis donde se quiera un modelo con trazabilidad completa de su curriculum.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Con 31.577.937.344 parametros, en BF16 los pesos ocupan aproximadamente 63 GB; en cuantizacion de 8 bits, unos 32 GB; en 4 bits, unos 16 GB (estimaciones teoricas a partir del recuento de parametros, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion. Por tamano, un despliegue en BF16 requeriria multiples GPU de 80 GB (A100/H100) o una H200/B200 con suficiente memoria.
- Cabe en GPU de consumo: no disponible en la informacion; con cuantizacion agresiva podria caber en GPUs de 24 GB, pero no hay confirmacion.
- Opciones de despliegue: no disponible en la informacion. Al ser arquitectura Nemotron-H, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada en la ficha.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

La comparacion mas directa es con los otros tres modelos de la rejilla de filtrado, que comparten la receta de SFT de razonamiento xl-50b v4 de Normal-Norm:

| Modelo | Base | Post-entrenamiento | Rol en el estudio |
|---|---|---|---|
| Normal-Norm | Sin filtrar | Sin filtrar | Control de referencia |
| Slightly-Clueless-Norm V1.1 (este modelo) | Sin filtrar | Filtrado | Aisla el efecto del filtrado en SFT |
| Slightly-Aware-Norm | Filtrado | Sin filtrar | Aisla el efecto del filtrado en base |
| Clueless-Norm | Filtrado | Filtrado | Ambos filtrados |

Ademas, `geodesic-research/mf_30b_sft_luna_2plus` es un SFT anterior del mismo base sobre datos filtrados, con tasa pico de 5e-6 y un corte anterior de la mezcla; el autor lo considera un modelo separado. No se dispone de datos de rendimiento comparativo (parametros, contexto, benchmarks) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: su proposito es estudiar el filtrado de datos y el eval-awareness, no el uso general en produccion.
- Solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; el propio estudio busca medir un sesgo concreto (razonar sobre la evaluacion), pero no se reportan resultados.
- Licencia: NVIDIA Open Model License, con campo `license: other` en el front matter. Los pesos no contienen pesos de NVIDIA, pero la arquitectura y el tokenizer son de NVIDIA. Verificar los terminos antes de uso comercial.
- Datos de SFT con licencias heterogeneas: la mezcla incluye subconjuntos con CC-BY-4.0, ODC-By, CC-BY-SA-4.0 y Apache-2.0 (con clausula de no redistribucion en la tarjeta), y un subconjunto con licencia pendiente de revision legal. El autor copia las cadenas sin lectura legal; conviene auditar antes de cualquier uso comercial.
- Longitud de contexto y parametros activos no confirmados en la informacion.
- Repo de 315.8 GB: la descarga y el almacenamiento requieren infraestructura considerable.
- No hay benchmarks publicados que permitan estimar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/mf_30b_slightly_clueless_norm_v1_1_think
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Dataset de filtrado: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-datasets
- Mezcla SFT de referencia: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Modelo anterior de la misma base: https://huggingface.co/geodesic-research/mf_30b_sft_luna_2plus
- Arquitectura de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Codigo de entrenamiento: `geodesic-megatron` (commit `d25b236e`), Megatron-LM (commit `4c672ad8`)
