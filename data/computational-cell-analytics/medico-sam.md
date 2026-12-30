# computational-cell-analytics/medico-sam

## Resumen

MedicoSAM es un ajuste fino (finetune) de Segment Anything (SAM) de Meta para segmentacion de imagenes medicas, desarrollado por computational-cell-analytics. Se construye sobre el checkpoint `facebook/sam-vit-base` (ViT-Base) y mantiene el enfoque interactivo de SAM: el usuario aporta puntos (o cajas) como prompts y el modelo devuelve la mascara del objeto solicitado. Ademas del checkpoint interactivo, se distribuye un decoder UNETR preentrenado que sirve como inicializacion para entrenar segmentacion semantica en datos propios.

El modelo se enmarca en el ecosistema `micro-sam` y en la publicacion en IEEE Transactions on Medical Imaging "MedicoSAM: Robust Improvement of SAM for Medical Imaging" (arXiv:2501.11734). Es relevante porque adapta SAM, entrenado originalmente sobre imagenes naturales, a datos medicos con el fin de mejorar la robustez de la segmentacion interactiva sin cambiar la arquitectura base. El repositorio ocupa 0,4 GB y se distribuye con licencia MIT.

El alcance de esta ficha se limita a la informacion publicada en la model card y la metadata del repositorio; no se han encontrado detalles completos de composicion de datos de entrenamiento ni resultados de benchmarks numericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM (ViT-Base) para segmentacion interactiva; decoder UNETR preentrenado para segmentacion semantica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen); idiomas no disponibles |
| Licencia | MIT (heredando el checkpoint base SAM de Meta bajo Apache 2.0) |
| Formato de pesos | PyTorch `.pt` (`vit_b_medical_imaging.pt`, `vit_b_medical_imaging_decoder.pt`) |

## Arquitectura y entrenamiento

MedicoSAM es un ajuste fino de SAM con encoder ViT-Base (`facebook/sam-vit-base`, relacion `finetune` en la metadata). Mantiene el esquema de SAM: un image encoder de Vision Transformer y un prompt encoder + mask decoder que acepta coordenadas de puntos y sus etiquetas (positiva o negativa) para generar mascaras candidatas. Adicionalmente, el repositorio incluye un decoder UNETR (`vit_b_medical_imaging_decoder.pt`) preentrenado para inicializar el entrenamiento de segmentacion semantica con el image encoder de SAM.

El modelo se ha ajustado fino sobre imagenes medicas; la model card remite a la publicacion de MedicoSAM (IEEE TMI) para la descripcion detallada de los datos de entrenamiento. No se indica en la informacion disponible el numero de tokens ni de imagenes empleadas, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones adicionales fuera del ajuste fino. El decoder preentrenado sirve como punto de partida y no predice clases por si mismo sin reentrenarse.

## Capacidades

- Segmentacion interactiva de imagenes medicas a partir de puntos (coordenadas x, y con etiqueta positiva o negativa) mediante el predictor de `micro_sam`.
- Salida con multiples mascaras candidatas y puntuaciones (`masks, scores`), con opcion de desactivar `multimask_output`.
- Inicializacion de modelos UNETR para segmentacion semantica (multi-clase, incluyendo fondo), eliminando la capa de salida `out_conv` e inicializandola desde cero para adaptar el numero de clases.
- Integracion con el paquete `micro-sam` v1, que permite descargar y cargar el modelo por nombre (`vit_b_medical_imaging`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Delineado asistido de estructuras anatomicas en imagen medica: cargando `vit_b_medical_imaging.pt` con `get_sam_model`, el profesional o investigador indica un punto sobre una estructura y obtiene una mascara candidata con puntuacion, reduciendo el tiempo de anotacion manual.
- Anotacion acelerada de datasets para entrenamiento: usar el modelo interactivo para generar mascaras iniciales sobre lotes de imagenes y revisar o corregir manualmente, aprovechando el modo interactivo de promp con puntos.
- Generacion de datos de entrenamiento para segmentacion semantica: aplicar el modelo interactivo para pre-etiquetar regiones y usar esas etiquetas como base para entrenar el decoder UNETR inicializado con `vit_b_medical_imaging_decoder.pt`.
- Segmentacion semantica multi-clase en modalidades medicas: construir un UNETR con el image encoder de SAM, el decoder preentrenado y un `out_channels` ajustado al numero de clases del estudio, y entrenarlo con los scripts del repositorio `medico-sam`.
- Integracion en herramientas de microscopia y analisis celular: el ecosistema `micro-sam` esta orientado a segmentacion en microscopia, por lo que el modelo encaja en pipelines de analisis de celulas y tejidos con revision interactiva.
- Preseleccion de regiones en flujos de experimentacion en biomedicina: usar el modelo para obtener mascaras preliminares de objetos de interes y calcular metricas de area o forma antes de un analisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la publicacion de IEEE Transactions on Medical Imaging (arXiv:2501.11734) para la evaluacion detallada, pero no se proporcionan cifras en el contenido indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; al tratarse de un ajuste fino de SAM ViT-Base, el requisito sera coherente con el checkpoint base `facebook/sam-vit-base` (no cuantificado aqui).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no indicada en la informacion disponible.
- Opciones de despliegue: carga mediante el paquete `micro-sam` (`get_sam_model`), descarga de checkpoints desde Hugging Face mediante `hf_hub_download` y ejecucion con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedicoSAM (este) | no disponible en la ficha | no aplica | MIT | Hugging Face + `micro-sam` |
| facebook/sam-vit-base | no disponible en la ficha | no aplica | Apache 2.0 | Hugging Face + Meta SAM |
| Otros modelos de segmentacion medica ajustados sobre SAM | no disponible | no aplica | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparables de rendimiento ni de parametros para otros modelos de la misma categoria; la comparativa se limita a la disponibilidad y licencia conocidas.

## Limitaciones y advertencias

- Al tratarse de un ajuste fino de SAM sobre imagenes medicas, el dominio de aplicacion se acota a imagenes medicas; no se garantiza el comportamiento en imagenes naturales ni en otras modalidades no cubiertas por los datos de entrenamiento.
- El decoder UNETR preentrenado no predice clases sin reentrenamiento: la capa `out_conv` dependen del numero de clases y se inicializa desde cero.
- No se proporcionan datos de composicion demografica ni de sesgos del dataset de entrenamiento en la informacion disponible.
- Riesgo de alucinacion aplicado al dominio visual: el modelo puede devolver mascaras candidatas erroneas con puntuaciones no calibradas; se recomienda revision humana.
- La licencia del modelo es MIT, pero hereda el checkpoint base SAM de Meta bajo Apache 2.0; conviene revisar `LICENSE-SAM.txt` antes de un uso comercial.
- No se documentan requisitos de hardware, cuantizacion ni latencia, por lo que la planificacion en produccion requerira medir el consumo real con el checkpoint descargado.

## Enlaces

- Hugging Face: https://huggingface.co/computational-cell-analytics/medico-sam
- Repositorio de codigo: https://github.com/computational-cell-analytics/medico-sam
- Documentacion de micro-sam: https://computational-cell-analytics.github.io/micro-sam/
- Publicacion MedicoSAM (IEEE TMI): https://doi.org/10.1109/TMI.2025.3644811
- arXiv MedicoSAM: https://arxiv.org/abs/2501.11734
- Publicacion uSAM (Nature Methods): https://www.nature.com/articles/s41592-024-02580-4
- Publicacion SAM (ICCV): https://doi.org/10.1109/ICCV51070.2023.00371
- Repositorio oficial de Segment Anything: https://github.com/facebookresearch/segment-anything
