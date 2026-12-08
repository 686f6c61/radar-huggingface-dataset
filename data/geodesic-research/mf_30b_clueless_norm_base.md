# geodesic-research/mf_30b_clueless_norm_base

## Resumen

`mf_30b_clueless_norm_base` es el modelo base del estudio Metagaming Filtering de Geodesic Research, una iniciativa que investiga si filtrar datos de entrenamiento reduce la tendencia de un modelo a razonar sobre la naturaleza de su entorno (en particular, si esta siendo evaluado) cuando nada en el contexto lo justifica. El modelo se denomina ahora `vea_study_30b_filtered_base` y actua como base de Clueless-Norm, la rama del estudio que reentrena desde inicializacion aleatoria el baseline no filtrado de la campana Control Pretraining, ocultando tras un placeholder todos los fragmentos etiquetados como contenido de metagaming.

Tecnicamente es un modelo de arquitectura Nemotron-H (hibrida transformer-MoE con capas Mamba SSM) tomado de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, con 31.577.937.344 parametros totales y aproximadamente 3B activos por token (denominacion A3B). Se entrena en dos etapas: pretraining de 29.881 iteraciones (501,3B tokens) y midtraining de 3.126 iteraciones (52,4B tokens), sin instruction tuning, por lo que debe usarse con prompting de completado.

Su relevancia es metodologica: no es un modelo de proposito general, sino una pieza de un experimento controlado sobre eval-awareness. Los pesos no contienen pesos de NVIDIA (descienden de inicializacion aleatoria), aunque la arquitectura y el tokenizador si son de NVIDIA, y la licencia declarada es la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida transformer + Mamba SSM, MoE) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (secuencia de entrenamiento: 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el entrenamiento usa FP8 en capas densas y BF16 en reduccion de gradientes) |
| Idiomas soportados | en |
| Licencia | NVIDIA Open Model License (declarada en front matter; los datos usan `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H de NVIDIA: un transformer hibrido con capas Mamba SSM y mezcla de expertos (MoE), con unos 31,6B parametros totales y ~3B activos. El estado SSM de Mamba se mantiene en fp32 durante el entrenamiento. El pretraining usa FP8 en las capas densas con reduccion de gradientes en BF16, y el midtraining emplea la misma configuracion de precision. El entrenamiento se ejecuta con Megatron-LM (commit `4c672ad8`) y el fork `geodesic-megatron` (commits `5aae1a23` para pretraining y `6a7e73de` para midtraining), cada uno desde una copia congelada del repositorio.

La innovacion central es el filtrado de spans de metagaming: cada token de un fragmento etiquetado se sustituye por `H = <SPECIAL_500>` (token id 500, placeholder de eliminacion, nunca pad), y todos los objetivos etiquetados como H se enmascaran de la loss. La loss se promedia sobre los tokens entrenados de cada batch global, de modo que en datos sin H el objetivo coincide con el del baseline Normal-Norm. El corpus `nemotron_stem_sft` carece de etiquetas de span y se filtra por documento completo. El pretraining usa longitud de secuencia 8.192, batch global de 2.048 secuencias (16.777.216 tokens por iteracion), learning rate constante de 1,0e-03 y warmup del 1% de la etapa. No hay instruction tuning ni se documenta RLHF/DPO.

## Capacidades

- Generacion de texto por completado: el modelo no esta instruido, por lo que requiere prompting de tipo completion y no sigue instrucciones de forma fiable.
- Razonamiento base y modelado de lenguaje derivados del pretraining sobre 501,3B tokens y midtraining sobre 52,4B tokens.
- Capacidad de leer el placeholder H en contexto (el token `<SPECIAL_500>` tokeniza a id 500), aunque nunca se le entrena para emitirlo.
- Soporte de tool calling: no disponible (sin instruction tuning ni datos de agentes documentados).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; es precisamente el comportamiento (razonar sobre el entorno) que el filtrado pretende reducir.
- Capacidades multilingues: limitadas al ingles (`language: en`).
- Capacidad especial: servir como brazo de control filtrado en el estudio de eval-awareness frente a Normal-Norm.

## Casos de uso

- Investigacion sobre eval-awareness: comparar este modelo con `vea_study_30b_unfiltered_base` (Normal-Norm) para medir si ocultar spans de metagaming reduce la propension a razonar sobre si se esta siendo evaluado. Es su proposito principal y el unico plenamente validado por el diseno experimental.
- Estudios de filtrado de datos: usar el par filtrado/no filtrado como ablacion controlada, dado que ambos comparten corpora, orden de filas, iteraciones y postura de precision.
- Analisis de placeholders en tokenizacion: examinar como el modelo procesa `<SPECIAL_500>` en contexto y si genera H (contabilizable con `skip_special_tokens=False`).
- Baseline de completado para experimentos de midtraining: partir de este checkpoint y aplicar SFT posterior, como hace la rama filtered SFT del estudio.
- Evaluacion de sesgos de entorno en modelos hibridos MoE: estudiar como la arquitectura Nemotron-H distribuye el razonamiento contextual frente a modelos densos.
- Reproducibilidad de pipelines Megatron: reutilizar las configuraciones y commits documentados para replicar el entrenamiento en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica ademas que la loss registrada excluye los objetivos H, por lo que las perdidas de pretraining y midtraining no son directamente comparables con las de Normal-Norm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, 31,6B parametros en BF16 requieren aproximadamente 63 GB solo para pesos, mas cache KV y estado SSM; en cuantizacion de 8 bits rondaria 32 GB y en 4 bits unos 16-18 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: no disponible. Por tamano, serian necesarias A100 80GB, H100 o multiples GPU para BF16; una RTX 4090 (24 GB) no cabria en BF16.
- Cabe en consumer GPU: solo con cuantizacion agresiva (4 bits) y aun asi con margen ajustado; no confirmado.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la arquitectura hibrida Mamba-MoE puede requerir soporte especifico).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `mf_30b_clueless_norm_base` (este) | 31,6B totales / ~3B activos | no disponible | NVIDIA Open Model License | Base filtrada, sin instruction tuning |
| `geodesic-research/vea_study_30b_unfiltered_base` (Normal-Norm) | 31,6B totales / ~3B activos | no disponible | NVIDIA Open Model License | Baseline no filtrado del mismo estudio |
| `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` | ~30B totales / ~3B activos | no disponible | NVIDIA Open Model License | Modelo base de NVIDIA con pesos preentrenados |
| NVDA-FilteredSFT-Think | no disponible | no disponible | no disponible | Rama SFT filtrada que parte de Nemotron 3 Nano Base |

## Limitaciones y advertencias

- No es un modelo de proposito general: carece de instruction tuning y su uso previsto es la investigacion controlada, no produccion.
- La loss registrada excluye los objetivos H, de modo que sus cifras no son comparables con las de Normal-Norm.
- El checkpoint `pretraining_iter_22204` es no emparejado: no tiene contrapartida en Normal-Norm y debe excluirse de las comparaciones.
- El modelo puede generar el token H; con `skip_special_tokens=True` se oculta, por lo que debe contarse con `skip_special_tokens=False`.
- Idiomas: solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero esperable en un modelo sin alineacion.
- Licencia: la NVIDIA Open Model License se declara para los pesos, aunque estos no contienen pesos de NVIDIA; los datos de entrenamiento usan `license: other` sin licencia por subconjunto, lo que puede complicar el uso comercial.
- El repositorio ocupa 1.073,7 GB, lo que exige planificacion de almacenamiento para su descarga.
- Sesgos conocidos: no documentados.

## Enlaces

- [Hugging Face: geodesic-research/mf_30b_clueless_norm_base](https://huggingface.co/geodesic-research/mf_30b_clueless_norm_base)
- [Modelo base: nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)
- Baseline no filtrado: `geodesic-research/vea_study_30b_unfiltered_base`
- Dataset de entrenamiento: `geodesic-research/metagaming-filtering-training-datasets` (revision 2bd34711)
- Dataset de origen: `geodesic-research/control-pretraining-datasets`
- Tokenizador: `geodesic-research/nemotron-base-tokenizer`
- Repositorio de codigo: `geodesic-megatron` (commits `5aae1a23`, `6a7e73de`)
- Megatron-LM: commit `4c672ad8`
- Runs de W&B: `mf_30b_clueless_norm_pretrain`, `mf_30b_clueless_norm_midtrain`
