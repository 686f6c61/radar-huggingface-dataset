# MedMLX/retinanet-lung-nodule-mlx

## Resumen

RetinaNet lung nodule detection MLX es un checkpoint de deteccion de objetos en imagenes medicas que detecta candidatos a nodulos pulmonares en tomografias computarizadas (CT) de torax en 3D. Lo publica MedMLX como repackaging nativo para MLX del bundle `lung_nodule_ct_detection` del consorcio MONAI, que a su vez se basa en la arquitectura RetinaNet de Lin y coautores (arXiv:1708.02002). El modelo original y los pesos pertenecen a MONAI; este repositorio solo adapta el bundle para ejecucion en Apple Silicon con el framework MLX.

El modelo resuelve una tarea concreta de vision por computador medica: localizar y puntuar regiones candidatas a nodulos en volumenes CT en formato NIfTI. Recibe un volumen 3D y devuelve cajas delimitadoras (bounding boxes) junto con sus puntuaciones de confianza. Es relevante para desarrolladores e investigadores que trabajan en pipelines de imagen medica en Mac con Apple Silicon, porque permite ejecutar inferencia local sin depender de CUDA ni de servicios en la nube.

El repositorio ocupa aproximadamente 0,1 GB, usa la libreria `mlx`, tiene licencia Apache-2.0 y esta etiquetado con `inference: false` en la model card, lo que indica que no se expone una API de inferencia alojada en Hugging Face. El autor advierte explicitamente que las salidas son candidatos que requieren revision y que el modelo no esta validado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (detector denso de objetos con Focal Loss), adaptado a CT 3D segun el bundle MONAI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada es volumen CT 3D en NIfTI) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos del bundle MONAI descargados desde el repositorio; tamano del repo ~0,1 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RetinaNet descrita en el articulo "Focal Loss for Dense Object Detection" (Lin et al., 2017, arXiv:1708.02002), caracterizada por una red backbone con feature pyramid y cabezas de clasificacion y regresion de cajas, entrenada con Focal Loss para mitigar el desbalance extremo entre ejemplos positivos y negativos en deteccion densa. La implementacion concreta corresponde al bundle `lung_nodule_ct_detection` del consorcio MONAI, orientado a deteccion de nodulos pulmonares en CT de torax 3D.

No se proporcionan en la informacion disponible datos sobre el numero de tokens, la composicion del dataset de entrenamiento, el uso de RLHF/DPO (no aplica a un detector de objetos) ni innovaciones tecnicas adicionales mas alla del repackaging para MLX en Apple Silicon. El repositorio de MedMLX no reentrena el modelo: redistribuye los pesos liberados por MONAI y anade el codigo de inferencia para MLX. La model card remite al repositorio original `Project-MONAI/model-zoo` y a los pesos originales en `MONAI/lung_nodule_ct_detection` para cualquier detalle de entrenamiento.

## Capacidades

- Deteccion de objetos en imagenes medicas: localiza nodulos pulmonares candidatos en CT de torax 3D y devuelve cajas delimitadoras con puntuaciones.
- Procesamiento de volumenes 3D en formato NIfTI como entrada.
- Inferencia local en Apple Silicon mediante MLX y Metal.
- Integracion con CLI y servidor MCP de MedMLX (`medmlx run lung-nodule ...`) y con el paquete independiente `lung-nodule-mlx`.
- Descarga automatica de pesos desde el repositorio con revision fijada (pinned revision).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingues mas alla de la etiqueta `en` del repositorio.
- No dispone de soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Revision asistida de CT de torax en investigacion: el modelo genera cajas candidatas sobre el volumen NIfTI que un radiologo o investigador revisa manualmente, acelerando el triaje de estudios en conjuntos de datos de investigacion.
- Pipelines de imagen medica en Mac: equipos que desarrollan con Apple Silicon pueden ejecutar la deteccion en local gracias al backend MLX/Metal, sin necesidad de GPU NVIDIA ni de infraestructura en la nube.
- Preprocesado y etiquetado de datasets: usar las detecciones como propuesta inicial para anotacion semi-automatica de nodulos en conjuntos de CT de investigacion, con revision humana posterior.
- Educacion y formacion: demostraciones docentes de deteccion de objetos en imagen medica 3D y de despliegue de modelos MONAI en entornos Apple.
- Integracion en herramientas MCP: el servidor MCP de MedMLX permite exponer la deteccion como herramienta invocable desde asistentes o flujos automatizados de investigacion.
- Prototipado de sistemas CAD (computer-aided detection): base para experimentar con umbrales de confianza, post-procesado de cajas y comparacion con otros detectores antes de abordar validacion formal.
- Benchmarking de rendimiento MLX frente a PyTorch/MONAI: comparar latencia y resultados del mismo bundle en Apple Silicon y en GPU convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa ~0,1 GB, lo que sugiere un modelo pequeno, pero no se detalla el consumo de memoria durante la inferencia sobre volumenes CT 3D.
- GPU recomendadas: el modelo esta disenado para Apple Silicon con Metal; no se indican GPU NVIDIA ni CUDA como objetivo.
- Cabe en consumer GPU: si, en equipos Apple Silicon (Mac con chip M-series); no se especifican modelos concretos ni requisitos minimos de memoria unificada.
- Opciones de despliegue: MLX (framework nativo), CLI de MedMLX (`medmlx run lung-nodule`), servidor MCP de MedMLX, paquete Python `lung-nodule-mlx>=0.4.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponible.
- Entorno: Python 3.13, instalacion via `uv`; pesos descargados con `huggingface-hub` en la revision `ea44bf53244fb23b90495e9cba63e8dc5d1a4387`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/retinanet-lung-nodule-mlx | Detector RetinaNet (MLX) | no disponible | CT 3D NIfTI | Apache-2.0 | Hugging Face, MLX |
| MONAI/lung_nodule_ct_detection | Detector RetinaNet (MONAI/PyTorch) | no disponible | CT 3D NIfTI | Apache-2.0 (segun repositorio original) | Hugging Face, MONAI model-zoo |
| Otros detectores de nodulos pulmonares | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el bundle original de MONAI: mismo modelo y mismos pesos, con la diferencia de que MedMLX lo empaqueta para MLX en Apple Silicon. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- No validado para uso clinico: la model card indica explicitamente "For research and education. Not validated for clinical use."
- Las salidas son candidatos que requieren revision humana; no deben interpretarse como diagnostico.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: la entrada debe ser CT de torax en NIfTI; no se documentan otros formatos ni modalidades.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de uso exclusivamente investigador y educativo limita su aplicacion en produccion clinica.
- La model card marca `inference: false`: no hay inferencia alojada en Hugging Face; hay que ejecutar el modelo localmente.
- Dependencia de Apple Silicon y Metal: no es portable a CUDA sin usar el bundle original de MONAI.
- El repositorio es un repackaging; los pesos y el modelo son de MONAI y los autores piden citar su paper y el articulo de RetinaNet.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/lung-nodule-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de MedMLX lung-nodule-mlx: https://github.com/MedMLX/lung-nodule-mlx
- GitHub de MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/tree/main
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper original de RetinaNet: https://arxiv.org/abs/1708.02002
- Pesos originales MONAI: https://huggingface.co/MONAI/lung_nodule_ct_detection/tree/9d6622fda0e52be0a4155fed2e0afb9c17bcd80b
- Documentacion de ejecucion: https://github.com/MedMLX/lung-nodule-mlx/blob/main/README.md#run
- Licencia: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/blob/main/NOTICE
