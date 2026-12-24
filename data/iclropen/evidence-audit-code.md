# iclropen/evidence-audit-code

## Resumen
`iclropen/evidence-audit-code` no es un modelo de pesos, sino el repositorio de material suplementario (codigo, lectores, resultados e identificadores de datos) del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027 y publicado en arXiv (2611.30320). Lo mantiene el autor `iclropen` como copia anonima de revision; el codigo mantenido vive en GitHub y los adaptadores LoRA entrenados estan en repositorios separados con el patron `iclropen/evidence-audit---<setting>-s<seed>`.

El problema que aborda es la dependencia de evidencia en tareas de video temporal grounding: medir si un modelo que acierta la ventana temporal lo hace realmente por el contenido del video o por atajos. Para ello incluye entrenadores (objetivo con control de placebo, SFT, ablaciones, dos etapas, linea base estilo mDPO, IoU-GRPO nativo y variantes con termino de placebo), una auditoria de probabilidad (likelihood audit), evaluadores de exactitud y comportamiento, y scripts que reconstruyen las tablas y figuras del articulo.

Es relevante ahora porque aporta una metodologia reproducible de auditoria de evidencia y adaptadores LoRA listos para evaluar sobre modelos base multimodales (por ejemplo Qwen2.5-VL-7B-Instruct y TimeLens-8B), con entornos fijados (transformers 5.12 y 4.51.3) y utilidades para evitar que un adaptador se cargue como "no-op".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de pesos; repositorio de codigo suplementario. Los adaptadores usan LoRA sobre modelos base multimodales de video (por ejemplo Qwen2.5-VL-7B-Instruct) |
| Parametros totales | No disponible (repositorio de codigo; tamano en disco 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No aplica (repo de codigo y resultados); los adaptadores se distribuyen como adaptadores PEFT/LoRA con nombres de clave para transformers 4.51 o 5 |

## Arquitectura y entrenamiento
El repositorio organiza el codigo en `code/` (entrenadores, auditoria de probabilidad, evaluadores), `readers/` (conversion de salidas por pregunta a las cantidades reportadas mediante bootstrap sobre videos), `results/`, `tables_and_figures/` (script `make_all.py` que reconstruye todas las tablas y figuras a partir de `results/`), `data_ids/`, `rebuttal/`, `setup/` y `tools/`. Los entrenadores registrados incluyen `code/27_papo_train_qcdro_v3seln_r5.py` (objetivo con control de placebo, SFT, ablaciones y dos etapas, con opciones como `--objective groupdro`, `--npole`, `--dro-group-standardize`, `--alpha`, `--beta`, `--rand-ratio`, `--rand-slack`, `--rand-hinge` y operaciones de perturbacion `swap,mask,blur,tshift,shuffle`), `code/29_grpo_native_iou.py` (IoU-GRPO a 2 fps) y `code/30_grpo_plus_placebo.py` (IoU-GRPO con termino de placebo, `--lam 0.01`).

El conjunto de datos de entrenamiento se referencia como `data_ids/training_pairs_pool_8434.jsonl` (8434 pares), con ejemplos de entrenamiento limitados a 2400 pares, `lr 5e-6`, acumulacion 8 y semilla 0. Los experimentos se ejecutaron sobre dos pilas de software: `requirements-tf5.txt` (transformers 5.12) y `requirements-tf451.txt` (transformers 4.51.3), mas `requirements-analysis.txt` solo CPU para lectores y figuras. Se documentan nodos de computo (nodos 1-6 de los experimentos del articulo y nodos 7-9 con A100 80 GB para la revision). El repositorio advierte que un adaptador debe cargarse en la pila que indique su model card, y aporta `tools/check_lora_keys.py` y `tools/convert_adapter_tf5keys.py` para detectar adaptadores que se cargan silenciosamente como no-op.

## Capacidades
- Auditoria de dependencia de evidencia: mide si el modelo usa la evidencia visual o atajos (perturbaciones `swap`, `mask`, `blur`, `tshift`, `shuffle` y control de placebo).
- Video temporal grounding: localizacion de intervalos temporales en video, con evaluacion IoU y niveles de fps (por ejemplo 2 fps en el baseline IoU-GRPO).
- Entrenamiento de adaptadores LoRA: SFT, objetivos tipo Group DRO, ablaciones, dos etapas y GRPO con o sin termino de placebo.
- Evaluacion de exactitud y de comportamiento, con agregacion por bootstrap sobre videos.
- Evaluacion con implementaciones de atencion forzadas (por ejemplo FlashAttention-2 mediante `setup/attn_launch.py`).
- Reproduccion de resultados: regeneracion de tablas y figuras desde `results/` con `make_all.py`.
- Conjuntos de preguntas de auditoria: incluye `indep600_qids.json` (muestra independiente de 600 preguntas) y datos de Charades-STA y Charades-CD.
- Soporte de tool calling / agentes: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Auditoria de modelos de video temporal grounding en investigacion: ejecutar la auditoria de probabilidad y las perturbaciones sobre un adaptador para cuantificar cuanto depende el acierto de la evidencia visual real; es el proposito central del repositorio.
- Reproduccion de resultados de un articulo ICLR: regenerar tablas y figuras desde `results/` con `tables_and_figures/make_all.py`, lo que permite verificar cifras publicadas sin reentrenar.
- Entrenamiento de adaptadores LoRA sobre un modelo base multimodal: usar `code/27_papo_train_qcdro_v3seln_r5.py` con `--pairs data_ids/training_pairs_pool_8434.jsonl` y los hiperparametros documentados (`--limit 2400 --lr 5e-6 --accum 8`) para obtener un adaptador comparable a los publicados.
- Comparativa de objetivos de entrenamiento: lanzar SFT (`--objective mean --alpha 1.0 --beta 1e-9`), Group DRO con placebo y GRPO (`code/29_grpo_native_iou.py`, `code/30_grpo_plus_placebo.py`) sobre los mismos pares y semilla para aislar el efecto del objetivo.
- Integracion en pipelines de evaluacion propios: `readers/` y los evaluadores con sufijos `tf5meta` y `tf451` permiten agregar salidas por pregunta y obtener intervalos de confianza por bootstrap sobre videos.
- Diagnostico de adaptadores en produccion o CI: `tools/check_lora_keys.py --adapter <repo> --base Qwen/Qwen2.5-VL-7B-Instruct --load` detecta adaptadores entrenados con transformers 4.51 que transformers 5 cargaria como no-op; util antes de cualquier evaluacion o despliegue.
- Investigacion sobre atajos y sesgos en tareas temporales: los placebos, las perturbaciones y el conjunto Charades-CD permiten estudiar comportamiento bajo distribuciones modificadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene los identificadores y resultados por pregunta que alimentan las tablas del articulo (`results/`, `tables_and_figures/`), pero las cifras concretas no aparecen en la model card proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende del modelo base al que se aplique el adaptador; los adaptadores son LoRA/PEFT).
- GPU recomendadas: los nodos de computo de la revision se describen como A100 80 GB; el articulo menciona nodos 1-6 y nodos 7-9 (A100 80 GB con ambas pilas de software).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT/transformers 5.12 o 4.51.3 segun el adaptador; ejecucion con FlashAttention-2 mediante `setup/attn_launch.py`; lectores, tablas y figuras solo en CPU (`requirements-analysis.txt`).
- Latencia y throughput: no disponibles.
- Nota practica: los entrenamientos documentados usan acumulacion 8 y lotes de hasta 2400 pares; no se especifica presupuesto de GPU-horas.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables de la misma categoria; el repositorio incluye una linea base estilo mDPO cuyo entrenador esta en `code/27_papo_train_qcdro_v3seln_mdpo1.py` pero cuyos pesos no se liberan, y una linea base IoU-GRPO de 16 fotogramas cuyos pesos si se referencian (`iclropen/evidence-audit-qwen7b-iougrpo-16frames-step700-s0`).

## Limitaciones y advertencias
- Este repositorio no contiene pesos de un modelo: sin un adaptador y un modelo base compatibles no se puede inferir.
- Los adaptadores entrenados con transformers 4.51 almacenan nombres de modulo que transformers 5 no usa; PEFT los carga silenciosamente como no-op. Es obligatorio ejecutar `tools/check_lora_keys.py` antes de evaluar.
- Cada adaptador exige la pila de software que indica su model card (transformers 5.12 o 4.51.3); mezclarlas invalida los resultados.
- El entrenador de la linea base IoU-GRPO de 16 fotogramas no esta incluido; solo sus pesos.
- Los pesos de la linea base estilo mDPO no se liberan.
- Los scripts dependen de variables de entorno (`DATA_ROOT`, `WORK_ROOT`, `DATASETS_ROOT`, `LOCAL_ROOT`, `SETUP_DIR`, `CHARADES_TEST_ANNO`) y de rutas de datos externas (Charades-STA, videos `Charades_v1_480`); los generadores de trabajos requieren rutas absolutas.
- Los nombres de ejecucion terminan en etiquetas anonimizadas de nodo (`node1` ... `node9`), lo que complica el mapeo a configuraciones de hardware concretas.
- Licencia apache-2.0 en el repositorio; no se detallan restricciones adicionales para uso comercial de los adaptadores o de los modelos base subyacentes, cuyas licencias propias deben verificarse por separado.
- La evaluacion es especifica de video temporal grounding y de Charades-STA/Charades-CD; no hay evidencia de generalizacion a otros dominios o idiomas en la informacion disponible.
- No se reportan sesgos ni tasas de alucinacion en la informacion proporcionada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo mantenido en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
