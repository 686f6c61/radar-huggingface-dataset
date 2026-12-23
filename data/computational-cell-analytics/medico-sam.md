# computational-cell-analytics/medico-sam

## Resumen

MedicoSAM es un modelo de segmentación de imágenes médicas desarrollado por el grupo Computational Cell Analytics (Universidad de Gottinga), basado en Segment Anything (SAM) de Meta y ajustado fino (finetuning) para imágenes médicas. Resuelve el problema de segmentar estructuras en imagenes medicas donde SAM original rinde de forma insuficiente por la diferencia de dominio respecto a las imagenes naturales de su entrenamiento.

Se distribuye en dos ficheros: `vit_b_medical_imaging.pt`, el modelo SAM con backbone ViT-Base para segmentacion interactiva mediante puntos (prompts), y `vit_b_medical_imaging_decoder.pt`, un decoder UNETR preentrenado para inicializar el entrenamiento de segmentacion semantica en datos propios. Publicado en IEEE Transactions on Medical Imaging (2026) con articulo en arXiv:2501.11734, usa la libreria `micro-sam` como interfaz de inferencia y el repo ocupa 0.4 GB en formato de punto de control PyTorch (`.pt`).

Es relevante porque ofrece un punto de partida robusto y con licencia MIT para segmentacion interactiva y semantica en imagen medica, integrable via `huggingface_hub` y `micro-sam` sin tener que reentrenar SAM desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segment Anything (SAM) con backbone ViT-Base; decoder UNETR para segmentacion semantica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` sin cuantizacion publicada) |
| Idiomas soportados | no disponible (modelo de vision, sin entradas de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`.pt`) via `huggingface_hub`; libreria `micro-sam` |

## Arquitectura y entrenamiento

MedicoSAM hereda la arquitectura SAM de Meta: un image encoder ViT-Base causal que procesa la imagen junto con prompts (coordenadas de punto con etiqueta positiva/negativa) y un prompt encoder y mask decoder que generan mascaras. A diferencia de SAM, el checkpoint `vit_b_medical_imaging.pt` ha sido ajustado fino sobre datos de imagen medica; el articulo (Archit, Freckmann, Pape, IEEE TMI 2026) reporta una mejora robusta de SAM en segmentacion medica.

Adicionalmente, `vit_b_medical_imaging_decoder.pt` contiene pesos de un decoder UNETR entrenado, pensado para inicializar el entrenamiento de segmentacion semantica multi-clase sobre datos propios (se elimina la capa de salida `out_conv` y se inicializa segun el numero de clases). No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO (no aplicables tipicamente a segmentacion).

## Capacidades

- Segmentacion interactiva de objetos en imagenes medicas mediante prompts de puntos (e.g., `(x, y)` con etiqueta positiva/negativa).
- Segmentacion semantica multi-clase tras entrenamiento con el decoder UNETR preentrenado sobre datos propios.
- Salida de multiples mascaras con puntuaciones (`masks, scores`) y soporte de `multimask_output`.
- Integracion en el ecosistema `micro-sam` (descarga automatica por nombre de modelo y utilidades `get_sam_model`, `get_unetr`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de modo de vision generativo (solo prediccion de mascaras).

## Casos de uso

- Segmentacion interactiva en anotacion de datasets medicos: un anotador coloca puntos positivos y negativos sobre una imagen y el modelo genera la mascara del organo o lesion, acelerando la creacion de datos etiquetados con `micro-sam`.
- Delineado de estructuras en imagenes de microscopia: el checkpoint ViT-Base ajustado en imagen medica segmenta celulas u organulos a partir de unos pocos puntos, dado el origen bioimaging del ecosistema `micro-sam`.
- Segmentacion semantica de organos en TC/RM: inicializando un UNETR con `vit_b_medical_imaging_decoder.pt` y reentrenando `out_conv` segun las clases, se obtiene un segmentador multi-clase desde un punto de partida robusto.
- Pre-etiquetado en pipelines de radiomica: generar mascaras preliminares de lesiones para extraer caracteristicas y luego revisarlas manualmente, reduciendo el tiempo de anotacion.
- Control de calidad en segmentacion asistida: usar las puntuaciones (`scores`) de las multiples mascaras para marcar casos de baja confianza y priorizar su revision.
- Prototipado de investigacion con licencia MIT: integrar el modelo en un notebook o servicio Python con `huggingface_hub` y `micro-sam` sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo MedicoSAM (IEEE TMI 2026, arXiv:2501.11734) para las metricas, pero no se incluyen tablas de resultados (MMLU, HumanEval, Dice, IoU u otras) en la informacion proporcionada.

## Requisitos de hardware

- Tamano del repo de 0.4 GB; el checkpoint ViT-Base (`.pt`) y el decoder UNETR ocuparon ese espacio en disco.
- VRAM estimada para inferencia: no disponible de forma explicita; al ser un ViT-Base de SAM, suele caber en GPU consumer de gama media-alta, pero sin cifras confirmadas en la informacion aportada.
- GPU recomendadas: no disponibles; el ecosistema `micro-sam` funciona con PyTorch (CPU o GPU CUDA).
- Despliegue: inferencia mediante Python con `micro-sam` + `huggingface_hub`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de segmentacion de imagenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Interfaz | Licencia | Notas |
|---|---|---|---|---|
| MedicoSAM | ViT-Base (SAM) ajustado en imagen medica | `micro-sam` | MIT | Checkpoint medica + decoder UNETR preentrenado |
| SAM (Meta) | ViT-B/L/H, original en imagenes naturales | `segment-anything` | Apache 2.0 (no confirmado en la informacion) | Rendimiento insuficiente en dominio medico segun el articulo |
| μSAM | Familia basada en SAM para bioimaging | `micro-sam` | MIT (segun ecosistema) | Mismo ecosistema, orientado a microscopia |

No se dispone de datos comparativos de rendimiento (metricas) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere finetuning para segmentacion semantica multi-clase: el decoder UNETR no predice clases sin entrenamiento; la capa `out_conv` se inicializa de cero segun el numero de clases.
- Riesgo de sesgo: no se ha detallado la composicion del dataset de entrenamiento (modalidades, organos, origen geografico), por lo que no se puede evaluar su generalizacion a dominios no representados.
- Riesgo de alucinacion de mascaras: como SAM, puede producir mascaras plausibles pero incorrectas en estructuras mal definidas o con poco contraste.
- Entrada esperada: imagenes RGB de 8 bits segun el ejemplo de uso; la aplicacion a imagenes medicas convencionales exige adaptar rango y canales.
- Sin informacion sobre idiomas ni capacidades de texto: no aplicable a tareas NLP.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los componentes de origen (SAM, UNETR/micro-sam) en el repositorio de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/computational-cell-analytics/medico-sam
- Repositorio de codigo: https://github.com/computational-cell-analytics/medico-sam
- Articulo MedicoSAM (DOI): https://doi.org/10.1109/TMI.2025.3644811
- Articulo MedicoSAM (arXiv): https://arxiv.org/abs/2501.11734
- Articulo μSAM (Nature Methods): https://www.nature.com/articles/s41592-024-02580-4
- Articulo SAM (ICCV 2023): https://doi.org/10.1109/ICCV51070.2023.00371
- Repositorio SAM: https://github.com/facebookresearch/segment-anything
- Documentacion micro-sam: https://computational-cell-analytics.github.io/micro-sam/
