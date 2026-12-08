# geodesic-research/vea_study_30b_filtered_base_filtered_sft

## Resumen

`vea_study_30b_filtered_base_filtered_sft` es un modelo de razonamiento de 31.577.937.344 parametros (31,58B) desarrollado por Geodesic Research, parte de su coleccion "Metagaming Filtering". Se trata de un ajuste fino supervisado (SFT) sobre el modelo base `geodesic-research/vea_study_30b_filtered_base` (iteracion 3126 de midtraining), que a su vez es la version "Clueless-Norm" del baseline de Control Pretraining, reentrenada ocultando todos los fragmentos de datos etiquetados como contenido de "metagaming".

El modelo aborda un problema concreto: la tendencia de los modelos de razonamiento a especular sobre la naturaleza de su entorno (especialmente si estan siendo evaluados) cuando nada en el contexto lo justifica. Geodesic estudia si filtrar ese contenido del corpus de entrenamiento reduce dicha tendencia. La arquitectura es la de NVIDIA Nemotron 3 Nano 30B-A3B (MoE, familia `nemotron_h`), aunque los pesos proceden de inicializacion aleatoria y no contienen pesos de NVIDIA; solo se reutilizan arquitectura y tokenizer.

El SFT se ejecuto sobre una mezcla post-entrenamiento filtrada por calidad, eliminando toda fila valorada con 2 o mas en metagaming, y rellenada hasta 50B tokens. Es relevante ahora porque documenta de forma transparente un experimento controlado sobre filtrado de datos y eval-awareness, con recetas, commits de codigo y revisiones de dataset fijadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron 3 Nano 30B-A3B (`nemotron_h`), transformer con mezcla de expertos (MoE) |
| Parametros totales | 31.577.937.344 (31,58B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16; el repo ocupa 315,8 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NVIDIA Nemotron 3 Nano 30B-A3B, una red transformer con mezcla de expertos (MoE) de 31,58B parametros totales. Los pesos parten de inicializacion aleatoria: no incorporan pesos preentrenados de NVIDIA, solo la arquitectura y el tokenizer. El entrenamiento se realizo con Megatron-LM (commit `4c672ad8`) a traves de `geodesic-megatron`, con copias congeladas del codigo por etapa: pretraining (commit `5aae1a23`, iteraciones 1 a 29.881), midtraining (commit `6a7e73de`, iteraciones 1 a 3.126) y SFT (commit `7e9a1f7b`, iteraciones 1 a 5.976).

La innovacion central es el enmascaramiento de "hidden spans" (H): en pretraining y midtraining, cada token de un fragmento etiquetado como metagaming se sustituye por el placeholder `<SPECIAL_500>` (token id 500), y todos los objetivos etiquetados como H se excluyen de la perdida. El modelo lee H en contexto pero nunca se entrena a emitirlo. El SFT de razonamiento no oculta ni enmascara nada y se ejecuta sobre la mezcla `pa-warm-start-sft-xl-50b-mix-quality-filtered-metagaming_rebalanced_luna_2plus` (9.405.340 filas, 50,0B tokens), con learning rate pico 5e-5, batch global 256 y 5.976 iteraciones, siguiendo la receta del SFT xl-50b de Normal-Norm. La composicion del corpus SFT por licencia es mayoritariamente CC-BY-4.0 (54,71% de tokens), ODC-By (23,67%) y CC-BY-SA-4.0 (10,37%).

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo "think" (etiquetas think) heredado del modelo de razonamiento de referencia.
- Razonamiento multi-paso: el SFT replica la receta del modelo v4 think, con checkpoints en las mismas iteraciones.
- Capacidad de leer el placeholder `<SPECIAL_500>` en contexto (token id 500), util para experimentos de filtrado.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de vision/audio.
- Multilingue: solo ingles declarado.
- Capacidad especial: comportamiento entrenado para reducir especulacion sobre el entorno de evaluacion (eval-awareness) cuando el contexto no la provoca.

## Casos de uso

- Investigacion sobre eval-awareness: el modelo sirve como brazo experimental para medir si el filtrado de contenido metagaming reduce la especulacion sobre si se esta siendo evaluado, comparandolo con Normal-Norm sobre la misma receta.
- Estudios controlados de filtrado de datos: al compartir receta, corpus y warm start con el modelo no filtrado, permite aislar el efecto del filtrado en el comportamiento final.
- Evaluacion de robustez en benchmarks: util para analizar si el modelo mantiene el rendimiento de razonamiento cuando se eliminan senales de evaluacion del corpus.
- Analisis de placeholders de eliminacion: permite estudiar como un modelo procesa el token `<SPECIAL_500>` en contexto y si genera H (contabilizable con `skip_special_tokens=False`).
- Reproducibilidad de pipelines Megatron: los commits congelados y las revisiones de dataset fijadas permiten reproducir el entrenamiento en entornos de investigacion con Megatron-LM.
- Generacion de texto en ingles para tareas de razonamiento general: el SFT sobre 50B tokens de mezcla filtrada por calidad lo hace apto para prompts de razonamiento en ingles, aunque sin garantias de produccion documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 31,58B parametros en BF16 se requieren aproximadamente 63 GB solo para pesos, mas cache KV y activaciones; en cuantizacion de 8 bits rondaria 32 GB y en 4 bits unos 16-18 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamano, un despliegue BF16 completo requiere GPU de 80 GB (A100, H100) o multiples GPU.
- GPU de consumo: no confirmado; en teoria una RTX 4090 (24 GB) solo podria alojarlo con cuantizacion agresiva no publicada.
- Opciones de despliegue: no se documentan en la model card; al ser arquitectura Nemotron 3 Nano, seria esperable compatibilidad con stacks que soporten `nemotron_h`, pero no se confirma.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vea_study_30b_filtered_base_filtered_sft | 31,58B (MoE) | no disponible | NVIDIA Open Model License | Brazo filtrado con SFT de razonamiento |
| geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft | no disponible | no disponible | no disponible | Contraparte no filtrada (Normal-Norm) con la misma receta SFT |
| NVIDIA Nemotron 3 Nano 30B-A3B | ~30B (MoE) | no disponible | NVIDIA Open Model License | Arquitectura y tokenizer de origen; pesos distintos |
| NVDA-FilteredSFT-Think (coleccion) | no disponible | no disponible | no disponible | Variante filtrada que parte de pesos preentrenados de NVIDIA |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que lo acoten.
- El modelo lee el placeholder `<SPECIAL_500>` y podria generar H; con `skip_special_tokens=True` esos tokens se ocultan, por lo que hay que decodificar con `skip_special_tokens=False` para contarlos.
- Las perdidas de pretraining y midtraining no son comparables con las de Normal-Norm porque excluyen los objetivos H.
- La revision `pretraining_iter_22204` del modelo base es "unpaired": no tiene contraparte en Normal-Norm y debe excluirse de comparaciones.
- Licencia NVIDIA Open Model License: revisar condiciones para uso comercial; el front matter la declara pese a no contener pesos de NVIDIA.
- Los datos de pretraining y midtraining declaran `license: other` sin licencia por subconjunto; parte del corpus SFT incluye un subconjunto con "pending legal review" (2,48% de tokens).
- No hay informacion sobre tool calling, agentes ni contexto maximo, lo que limita su uso en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base_filtered_sft
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Baseline no filtrado: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- SFT no filtrado (Normal-Norm): https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft
- Dataset de filtrado metagaming: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-datasets
- Dataset de entrenamiento: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-training-datasets
- Dataset de control pretraining: https://huggingface.co/datasets/geodesic-research/control-pretraining-datasets
- Mezcla SFT Norm: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Arquitectura de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
