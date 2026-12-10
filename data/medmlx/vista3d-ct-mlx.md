# MedMLX/vista3d-ct-mlx

## Resumen

VISTA-3D es un modelo fundacional de segmentacion para imagen medica 3D desarrollado por NVIDIA, concretamente por Yufan He y coautores, y presentado en CVPR 2025. Resuelve el problema de la segmentacion automatica de estructuras anatomicas en volumenes de tomografia computarizada (CT) completos, sin necesidad de reentrenar por cada anatomia: un unico modelo cubre decenas de clases anatomicas y permite ademas segmentacion guiada por prompts. Este repositorio, `MedMLX/vista3d-ct-mlx`, no es el modelo original, sino un reempaquetado de los pesos liberados por NVIDIA (`nvidia/NV-Segment-CT`) para ejecutarse de forma nativa sobre MLX en Apple Silicon.

La relevancia practica del repositorio es la portabilidad: traslada un modelo fundacional de segmentacion CT de gran volumen a un runtime optimizado para Metal, permitiendo inferencia local en equipos Mac con GPU integrada o unificada. El paquete asociado (`mlx-segment-ct`) procesa ficheros NIfTI y devuelve mascaras de segmentacion, con opcion de seleccionar clases concretas o segmentar todas las disponibles.

El modelo esta pensado exclusivamente para investigacion y educacion; el autor advierte explicitamente que no ha sido validado para uso clinico. La licencia es la NVIDIA Open Model License, que impone condiciones adicionales mas alla de las licencias open source habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal 3D para segmentacion de imagen medica (VISTA-3D, modelo fundacional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: entrada volumetrica 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | NVIDIA Open Model License (etiquetada como `other` / `nvidia-open-model`) |
| Formato de pesos | pesos MLX nativos (repositorio de 0,9 GB), derivados de los pesos originales de NVIDIA |
| Libreria de inferencia | MLX (Apple Silicon, Metal) |
| Pipeline | image-segmentation |
| Modelo base | nvidia/NV-Segment-CT (finetune / reempaquetado) |
| Entrada | volumenes CT en formato NIfTI (`.nii.gz`) |
| Salida | mascaras de segmentacion anatomica |

## Arquitectura y entrenamiento

La arquitectura subyacente es VISTA-3D, un modelo fundacional de segmentacion para imagen medica 3D descrito en el paper arXiv:2406.05285 y publicado en CVPR 2025. El modelo original de NVIDIA se entreno para segmentar de forma unificada estructuras anatomicas en volumenes 3D, combinando segmentacion automatica de clases predefinidas con segmentacion guiada por prompts. Los detalles concretos de composicion del dataset, numero de volumenes de entrenamiento, uso de RLHF/DPO (no aplicable en segmentacion) y tecnicas de aumento no estan disponibles en la informacion proporcionada; deben consultarse en el paper original.

Este repositorio concreto no entrena nada nuevo: toma los pesos liberados por NVIDIA en `nvidia/NV-Segment-CT` (revision fijada `afb5151...`) y los repaqueta para MLX. La innovacion tecnica del repositorio es la implementacion nativa en MLX sobre Metal, que permite ejecutar el modelo en Apple Silicon sin CUDA. El paquete `mlx-segment-ct` (version >= 0.4.2) gestiona la descarga de pesos en una revision fijada y expone una API Python (`mlx_segment_ct.run`) y una CLI (`medmlx run`). No se documentan en la informacion disponible innovaciones adicionales como decodificacion especulativa o atencion lineal, que por otra parte no aplican a un modelo de segmentacion.

## Capacidades

- Segmentacion automatica de volumenes CT 3D completos en multiples clases anatomicas.
- Segmentacion selectiva por clases: permite pasar una lista de clases (por ejemplo `classes="liver, spleen"`) o segmentar todas las disponibles si no se especifican prompts.
- Procesamiento de ficheros NIfTI (`.nii.gz`) como formato de entrada estandar en imagen medica.
- Salida de mascaras de segmentacion por clase.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal, sin dependencia de CUDA.
- Integracion con CLI (`medmlx run`) y con servidor MCP (`medmlx[segment,mcp]`).
- API programatica en Python para integrar en pipelines.
- Capacidades multilingues: no aplica (modelo de vision, no de lenguaje); el unico idioma declarado es `en` para documentacion.

## Casos de uso

- Investigacion en segmentacion medica: usar el modelo como linea base para comparar algoritmos de segmentacion 3D sobre volumenes CT, aprovechando que es un modelo fundacional ya entrenado y que corre en local.
- Prototipado rapido en Mac: un investigador puede descargar el paquete, pasar un `ct.nii.gz` y obtener mascaras en minutos sin configurar CUDA ni infraestructura de GPU dedicada, gracias al runtime MLX.
- Preprocesamiento de datasets: segmentar lotes de volumenes CT para generar etiquetas anatomicas que alimenten etapas posteriores de analisis (extraccion de regiones de interes, calculo de volumenes por organo).
- Educacion y docencia: demostrar en un portatil Apple Silicon como funciona un modelo fundacional de segmentacion 3D, con ejemplos reproducibles y sin dependencias de servidores.
- Integracion en pipelines de investigacion via API Python: llamar a `mlx_segment_ct.run` desde scripts para incorporar la segmentacion a flujos de analisis de imagen medica.
- Automatizacion asistida por agentes: exponer el modelo a traves del servidor MCP (`medmlx[segment,mcp]`) para que un agente orqueste la segmentacion como una herramienta mas.
- Seleccion dirigida de estructuras: usar el parametro `classes` para segmentar solo los organos de interes en estudios donde el resto no es relevante, reduciendo el coste de postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio MLX. El paper original de VISTA-3D (arXiv:2406.05285, CVPR 2025) contiene las evaluaciones del modelo de NVIDIA, pero sus cifras no se reproducen aqui al no estar incluidas en la informacion proporcionada.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (MLX sobre Metal). No se soporta CUDA ni GPUs NVIDIA con este repositorio; para esas plataformas debe usarse el modelo original de NVIDIA.
- Tamano del repositorio de pesos: 0,9 GB, lo que sugiere un modelo relativamente compacto y viable en equipos de consumo con memoria unificada.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de pesos (0,9 GB) es previsible que quepa en Mac con memoria unificada de 8-16 GB o superior, aunque el consumo real durante la inferencia sobre volumenes 3D no se documenta.
- GPU recomendadas: cualquier chip Apple Silicon con Metal (series M1, M2, M3, M4 y posteriores); no disponible la lista exacta de chips validados.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon; no aplica a GPUs de consumo NVIDIA/AMD con este repositorio.
- Opciones de despliegue: paquete `mlx-segment-ct` (>= 0.4.2), CLI `medmlx`, servidor MCP, API Python; descarga de pesos via `huggingface-hub` con revision fijada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tipo | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vista3d-ct-mlx (este) | MedMLX (reempaquetado de NVIDIA) | Segmentacion CT 3D fundacional | Apple Silicon / MLX | NVIDIA Open Model License | Hugging Face, 17 descargas |
| nvidia/NV-Segment-CT | NVIDIA | Segmentacion CT 3D fundacional | CUDA / GPU NVIDIA | NVIDIA Open Model License | Hugging Face (modelo original) |
| Otros modelos de segmentacion medica 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con el modelo original de NVIDIA, del que este repositorio es un reempaquetado: comparten pesos y licencia, pero difieren en plataforma de ejecucion (MLX/Metal frente a CUDA) y en el envoltorio de inferencia. No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No validado para uso clinico: el autor indica explicitamente que es para investigacion y educacion; no debe usarse para diagnostico ni decision medica.
- Licencia NVIDIA Open Model License: no es una licencia open source estandar; impone condiciones adicionales que deben revisarse antes de cualquier uso, incluido el comercial.
- Plataforma restringida: solo funciona en Apple Silicon via MLX; no es portable a CUDA, ROCm ni CPU generica con este repositorio.
- Idioma: solo `en` declarado; la documentacion y metadatos estan en ingles.
- Riesgo de error de segmentacion: al ser un modelo estadistico, puede producir mascaras incorrectas en anatomias atipicas, artefactos de imagen o protocolos de adquisicion distintos a los de entrenamiento; requiere validacion por expertos.
- Dependencia de revision fijada de pesos: el paquete descarga una revision concreta (`e6f4585...`); cambios en el repositorio upstream podrian afectar a la reproducibilidad.
- Comunidad pequena: 17 descargas y 1 like en el momento de la ficha, lo que limita el soporte y la validacion independiente.
- Sin benchmarks publicados para esta implementacion MLX: el rendimiento numerico respecto al original de NVIDIA no esta documentado.
- Parametros y detalles de entrenamiento no disponibles en la model card: para evaluar sesgos o cobertura anatomica hay que acudir al paper original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/vista3d-ct-mlx
- Pesos originales de NVIDIA: https://huggingface.co/nvidia/NV-Segment-CT/tree/afb51518689f71e6abb367ee6301b2cd0225c66a
- Repositorio original de NVIDIA: https://github.com/NVIDIA-Medtech/NV-Segment-CTMR
- Paper original (arXiv): https://arxiv.org/abs/2406.05285
- DOI del paper (CVPR 2025): https://doi.org/10.1109/CVPR52734.2025.01943
- Repositorio GitHub de MedMLX (mlx-segment-ct): https://github.com/MedMLX/mlx-segment-ct
- Documentacion de ejecucion: https://github.com/MedMLX/mlx-segment-ct/blob/main/README.md#run
- Paquete MedMLX: https://github.com/MedMLX/medmlx
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Sitio web del modelo: https://medmlx.org/models/mlx-segment-ct/
- Ficheros del repositorio: https://huggingface.co/MedMLX/vista3d-ct-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/NOTICE
