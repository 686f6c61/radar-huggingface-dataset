# geodesic-research/mf_30b_slightly_clueless_norm_v1_1_think

## Resumen

mf_30b_slightly_clueless_norm_v1_1_think es un modelo de razonamiento de 31.580 millones de parametros desarrollado por geodesic-research dentro de su coleccion "Metagaming Filtering". El objetivo del proyecto es estudiar como el filtrado de datos de entrenamiento afecta a la tendencia del modelo a razonar sobre la naturaleza de su propio entorno (en particular, si esta siendo evaluado) cuando nada en el contexto lo justifica. Este modelo concreto ocupa la celda "base sin filtrar + post-entrenamiento filtrado" de la rejilla experimental del proyecto.

Arquitectura y pesos: usa la arquitectura NVIDIA Nemotron 3 Nano (MoE, tag `nemotron_h`), pero los pesos NO son de NVIDIA: descienden de inicializacion aleatoria a traves del baseline de la campana Control Pretraining (`control-pretraining-30b-baseline-base`, iteracion 3126 de midtraining). Sobre esa base se aplico un SFT de razonamiento con la receta xl-50b de Normal-Norm (learning rate pico 5e-5, batch global 256, 5.976 iteraciones, 50.100 millones de tokens) sobre el mix de post-entrenamiento filtrado por calidad y sin las filas con puntuacion de metagaming igual o superior a 2.

Es relevante ahora porque forma parte de un estudio controlado y reproducible sobre eval-awareness y metagaming en modelos de razonamiento, un fenomeno de creciente interes para la seguridad y la evaluacion fiable de LLMs. La unica variable que lo separa de su SFT de referencia es el warm start, lo que lo convierte en una pieza util para analisis comparativos rigurosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Nemotron 3 Nano (MoE, familia `nemotron_h`), transformer con mezcla de expertos |
| Parametros totales | 31.577.937.344 (31,58B) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (repo en safetensors BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License (front matter: `other` / `nvidia-open-model-license`) |
| Formato de pesos | safetensors (tamano del repo: 315,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de NVIDIA Nemotron 3 Nano, un transformer con mezcla de expertos (MoE) de la familia `nemotron_h`. El tokenizer tambien es de NVIDIA. Sin embargo, los pesos proceden de inicializacion aleatoria: la campana Control Pretraining entreno un baseline desde cero con 29.881 iteraciones de pretraining (501,3B tokens) y 3.126 iteraciones de midtraining (52,4B tokens), publicados en `control-pretraining-30b-baseline-base`. Sobre la revision `midtraining_iter_3126` de esa base se aplico el SFT de razonamiento de este repositorio.

El SFT consta de 5.976 iteraciones y 50.130.321.408 tokens (50,1B), con learning rate pico 5e-5, batch global 256 y la receta xl-50b v4 de Normal-Norm. Los datos son el mix de post-entrenamiento filtrado por calidad, eliminando toda fila puntuada con 2 o mas en metagaming y rellenado de nuevo hasta los 50B tokens (config `pa-warm-start-sft-xl-50b-mix-quality-filtered-metagaming_rebalanced_luna_2plus`, revision d0531245). El SFT no oculta ni enmascara nada: no se sustituye ningun token por el placeholder de spans ocultos. El codigo de entrenamiento usa `geodesic-megatron` (commit `d25b236e`) sobre Megatron-LM (commit `4c672ad8`), leidos desde una copia congelada. La composicion del dataset por licencias es mayoritariamente CC-BY-4.0 (54,71% de tokens), ODC-By (23,67%) y CC-BY-SA-4.0 (10,37%). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento explicito (sufijo `_think` y etiquetas think en la model card).
- Razonamiento multi-paso orientado a tareas de post-entrenamiento (el SFT se aplico sobre un mix de post-entrenamiento de 50B tokens).
- Diseno experimental para el estudio de metagaming y eval-awareness: el filtrado de datos busca reducir el razonamiento espontaneo sobre si el modelo esta siendo evaluado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: [en]`.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre eval-awareness: comparar este modelo con Normal-Norm (base sin filtrar, post-entrenamiento sin filtrar) y con Clueless-Norm (base filtrada) para aislar el efecto del filtrado de metagaming en el post-entrenamiento, manteniendo constante la receta de SFT.
- Auditoria de seguridad de modelos de razonamiento: analizar si el modelo verbaliza hipotesis sobre su entorno de evaluacion en prompts neutros, usando la rejilla de cuatro celdas del proyecto como control experimental.
- Estudio de contaminacion de benchmarks: como el SFT elimina filas con alta puntuacion de metagaming, sirve para medir si esa eliminacion cambia el rendimiento aparente en tareas de evaluacion estandar.
- Reproducibilidad de recetas de post-entrenamiento: el modelo documenta commits exactos de codigo, revisiones de dataset y configuraciones de W&B, lo que permite replicar el pipeline completo en Megatron-LM.
- Analisis de licencias de datos de entrenamiento: el desglose por subconjunto y licencia (CC-BY-4.0, ODC-By, CC-BY-SA-4.0, Apache-2.0 con clausula adicional) permite estudiar la viabilidad legal de mixes de SFT a gran escala.
- Base para experimentos de alineacion en ingles: al ser un modelo de 31,58B con contexto de razonamiento, puede servir como punto de partida para estudios de fine-tuning sobre comportamiento evaluativo, siempre que se respete la licencia NVIDIA Open Model License.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 31,58B parametros en BF16, los pesos ocupan aproximadamente 63 GB; en FP8 unos 32 GB; en cuantizaciones de 4 bits, alrededor de 16-18 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: para BF16 completa, A100 80GB, H100 80GB o varias GPU con tensor parallelism; para FP8, una H100 o L40S de 48GB puede ser suficiente segun el backend.
- GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); con cuantizacion de 4 bits podria intentarse, pero no hay confirmacion del autor y la arquitectura MoE `nemotron_h` puede requerir soporte especifico en el runtime.
- Opciones de despliegue: al ser una arquitectura Nemotron 3 Nano, deberia poder servirse con vLLM o TGI si soportan `nemotron_h`; llama.cpp/Ollama dependerian de la conversion a GGUF, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Post-entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mf_30b_slightly_clueless_norm_v1_1_think (este) | 31,58B | Sin filtrar (Normal-Norm, iter. 3126) | Filtrado (sin metagaming >= 2) | NVIDIA Open Model License | Hugging Face |
| Normal-Norm | 31,58B (misma arquitectura) | Sin filtrar | Sin filtrar | NVIDIA Open Model License | Hugging Face (geodesic-research) |
| Clueless-Norm | 31,58B (misma arquitectura) | Filtrado (spans ocultos) | Filtrado | NVIDIA Open Model License | Hugging Face (geodesic-research) |
| Slightly-Aware-Norm | 31,58B (misma arquitectura) | Filtrado | Sin filtrar | NVIDIA Open Model License | Hugging Face (geodesic-research) |

Los cuatro modelos comparten la receta de SFT xl-50b v4 y difieren solo en que etapa vio datos filtrados, lo que los hace directamente comparables en el estudio de metagaming. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Modelo de investigacion: el nombre "slightly clueless" y el diseno experimental indican que su comportamiento puede ser deliberadamente atipico; no esta pensado como modelo de produccion general.
- Solo ingles: el campo `language: [en]` limita su uso a ese idioma.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de razonamiento con etiquetas think, puede generar cadenas de razonamiento plausibles pero incorrectas.
- Sesgos: no documentados en la model card; el mix de SFT incluye subconjuntos con licencias heterogeneas y una fila marcada como "pending legal review" (2,48% de tokens), lo que anade incertidumbre sobre la procedencia.
- Licencia: NVIDIA Open Model License aplicada a pesos que no son de NVIDIA; conviene revisar los terminos antes de uso comercial. Ademas, tres subconjuntos del SFT (1,93% de tokens) tienen Apache-2.0 con clausula de no redistribucion y uno (0,44%) con procedencia ambigua (Nemotron-CrossThink y Nemotron-RL-knowledge-mcqa).
- Contexto maximo: no disponible; planificar el despliegue sin asumir una ventana concreta.
- Parametros activos y soporte de tool calling no confirmados: verificar en la configuracion del repositorio antes de integrarlo en pipelines de agentes.
- Repo de 315,8 GB: la descarga completa requiere almacenamiento considerable; los pesos estan en safetensors BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/mf_30b_slightly_clueless_norm_v1_1_think
- Modelo base (Control Pretraining 30B baseline): https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-base
- Dataset de filtrado de metagaming: https://huggingface.co/geodesic-research/metagaming-filtering-datasets
- Mix de SFT filtrado por calidad: https://huggingface.co/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- SFT anterior sobre la misma base: https://huggingface.co/geodesic-research/mf_30b_sft_luna_2plus
- Modelo de referencia del SFT (Clueless-Norm): https://huggingface.co/geodesic-research/mf_30b_clueless_norm_think
- Arquitectura de referencia NVIDIA Nemotron 3 Nano: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
