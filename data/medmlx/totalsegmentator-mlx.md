# MedMLX/totalsegmentator-mlx

## Resumen
MedMLX/totalsegmentator-mlx es un paquete de segmentación de imagen médica para Apple Silicon que reempaqueta los 27 modelos con licencia Apache-2.0 de TotalSegmentator v2 (CT y MRI) en formato SafeTensors compatible con MLX. El desarrollo original corresponde a Jakob Wasserthal, Tugba Akinci D'Antonoli y colegas del University Hospital Basel; este repositorio es una redistribución de MedMLX.

El paquete resuelve la segmentación automática de estructuras anatómicas en tomografías computarizadas y resonancias magnéticas: cubre CT de cuerpo entero con 117 estructuras (`total`), MRI de cuerpo entero con 50 estructuras (`total_mr`) y 25 subtareas clínicas y anatómicas (pulmones, hígado, riñones, vértebras, músculos, estructuras craneofaciales, implantes de cadera, hemorragia cerebral, etc.).

Es relevante para investigación y prototipado local en equipos macOS con chip Apple: permite ejecutar inferencia nnU-Net sin GPU NVIDIA, con paridad verificada en float32 frente a la inferencia CPU upstream de PyTorch. El tamaño del repositorio es de 4,7 GB, con descarga selectiva por carpeta de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional 3D de segmentación; detalles de bloques no disponibles) |
| Parametros totales | No disponible (pesos organizados por carpetas de tarea, 27 tareas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión/segmentación volumétrica); resoluciones de entrenamiento 1,5 mm, 3 mm y 6 mm |
| Tipos de cuantizacion | No disponible (pesos en SafeTensors, paridad float32 verificada) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (.safetensors) con planes nnU-Net y metadatos |

## Arquitectura y entrenamiento
El paquete sigue la metodología nnU-Net aplicada a segmentación volumétrica de CT y MRI, entrenada a resoluciones de 1,5 mm (`standard`), 3 mm (`fast`) y 6 mm (`coarse`), según la tarea. Cada carpeta de tarea incluye los planes nnU-Net, metadatos del dataset, metadatos de conversión y pesos SafeTensors del fold 0.

Los modelos originales fueron entrenados por el University Hospital Basel y publicados en las versiones de pesos v2.0.0, v2.3.0, v2.4.0 y v2.5.0. Este repositorio no entrena modelos nuevos: convierte los pesos PyTorch de TotalSegmentator a MLX/SafeTensors con paridad float32 frente a la inferencia CPU upstream. El número de tokens de entrenamiento, composición del dataset, técnicas de refuerzo (RLHF/DPO) y detalles arquitectónicos internos del backbone no están disponibles en la información proporcionada. El repackaging incluye 27 tareas CT y MRI, con 117 estructuras en CT cuerpo entero y 50 en MRI cuerpo entero.

## Capacidades
- Segmentación automática de órganos y estructuras en CT de cuerpo entero (117 estructuras).
- Segmentación automática en MRI de cuerpo entero (50 estructuras).
- Subtareas clínicas: vasos pulmonares, nódulos pulmonares, derrame pleural/pericárdico, segmentos hepáticos de Couinaud, lesiones hepáticas, quistes renales, cavidades del tronco, músculos abdominales, mamas, implantes de cadera, cuerpos vertebrales y discos, vértebras individuales C1–L5 y sacro en MRI.
- Subtareas craneales y maxilofaciales: hemorragia intracerebral, 12 subpartes del sistema ventricular, 19 glándulas/cavidades/ojos/nervios ópticos de cabeza, músculos masticadores, huesos y vasos de cuello, músculos de cuello y faringe, músculos oculomotores y orbitarios, 7 estructuras craneofaciales, 77 estructuras dentales individuales (FDI) y pulpa en CBCT/CT.
- Inferencia local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- Recorte automático mediante tareas auxiliares (p. ej. `297`, `298`, `300`, `852`, `115`) para subtareas específicas.
- Paridad numérica float32 verificada frente a PyTorch CPU upstream.
- Descarga selectiva por tarea: MedMLX descarga solo las carpetas necesarias.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes ni capacidades multilingües: es un modelo de visión/segmentación.

## Casos de uso
- Cuantificación volumétrica de órganos en CT cuerpo entero: usar `total` en modo `fast` (3 mm) para obtener volúmenes de 117 estructuras en estudios de investigación; el modo `standard` (1,5 mm) aporta mayor detalle cuando el caso lo requiere.
- Análisis de lesiones hepáticas: la tarea `liver_lesions` (CT) o `liver_lesions_mr` (MRI) identifica lesiones dentro de un recorte hepático generado por `297`/`852`, útil en estudios de radiómica y seguimiento oncológico.
- Evaluación de nódulos pulmonares: `lung_nodules` segmenta pulmones y nódulos a partir de un recorte de la tarea `298`, permitiendo contaje y medición de nódulos en pipelines de cribado.
- Planificación quirúrgica maxilofacial y dental: `teeth` (CBCT/CT) segmenta 77 estructuras dentales (FDI) y pulpa, y `craniofacial_structures` segmenta 7 estructuras craneofaciales, útil para planificación de implantes y ortodoncia.
- Análisis musculoesquelético y de columna: `vertebrae_body` (CT) y `vertebrae_mr` (MRI) segmentan vértebras individuales y discos, y `abdominal_muscles` segmenta 22 músculos de pared, aplicable a estudios de sarcopenia y biomecánica.
- Investigación sobre hemorragia intracerebral: `cerebral_bleed` (CT, recorte `298`) delimita hemorragia intracerebral y `ventricle_parts` los 12 subcomponentes ventriculares, útil en estudios de ictus.
- Prototipado y docencia en macOS: investigadores con Mac con Apple Silicon pueden ejecutar segmentación local sin infraestructura GPU NVIDIA, integrándolo en cuadernos y flujos de análisis exploratorio.
- Validación de pipelines clínicos antes de despliegue: la paridad float32 verificada frente a PyTorch CPU permite contrastar resultados de investigación en MLX contra la referencia upstream.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: no disponible en la información proporcionada. El repositorio pesa 4,7 GB en SafeTensors; la memoria necesaria en inferencia depende de la tarea y la resolución (1,5/3/6 mm), y no se cuantifica en la model card.
- GPU recomendadas: Apple Silicon con soporte MLX (chip M-series). No se especifican modelos concretos (M1, M2, M3, M4 o variantes Pro/Max/Ultra) en la información disponible.
- Compatibilidad con GPU consumer NVIDIA: no aplica directamente, ya que el paquete está orientado a MLX; los pesos originales de TotalSegmentator (PyTorch) se distribuyen en el repositorio upstream.
- Opciones de despliegue: librería MLX en macOS; el upstream TotalSegmentator soporta PyTorch en CPU/GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Estructuras / cobertura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/totalsegmentator-mlx | nnU-Net repackaging MLX | 27 tareas, 117 CT / 50 MRI | SafeTensors + MLX | Apache-2.0 | Hugging Face + GitHub |
| TotalSegmentator (wasserth/TotalSegmentator) | nnU-Net original PyTorch | Mismas 27 tareas, mismas estructuras | Pesos PyTorch | Apache-2.0 (pesos) / código con licencia upstream | GitHub + releases v2.0.0–v2.5.0 |
| Otros modelos médicos de segmentación | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa es con el TotalSegmentator original: comparten pesos y epílogos, pero el paquete MLX ofrece ejecución nativa en Apple Silicon con paridad float32, mientras que el original se ejecuta con PyTorch.

## Limitaciones y advertencias
- Es un modelo de segmentación de imagen, no un modelo de lenguaje: no admite texto, chat, agentes ni tool calling.
- Los sesgos concretos no están documentados en la información disponible; al tratarse de un repackaging de pesos upstream, cualquier sesgo de TotalSegmentator aplica igualmente.
- Riesgo de errores de segmentación en anatomías atípicas o patológicas no representadas en los datos de entrenamiento (no se detalla la composición del dataset).
- Las tareas con recorte dependen de una tarea previa (p. ej. `298`, `297`, `300`, `852`, `115`); un fallo en el recorte afecta a la tarea dependiente.
- La licencia Apache-2.0 aplica a los pesos redistribuidos; conviene revisar las condiciones de uso clínico y las restricciones aplicables a datos/resultados derivados (p. ej. la imagen de muestra se publica con CC BY-NC 4.0, y el dataset autoPET-III-Lite puede tener condiciones propias).
- La model card se describe como material de investigación; no se indica certificación clínica ni aprobación regulatoria en la información disponible.
- La model card aparece truncada en la información proporcionada; no se dispone de la totalidad de avisos y detalles de conversión.

## Enlaces
- Hugging Face: https://huggingface.co/MedMLX/totalsegmentator-mlx
- Archivos: https://huggingface.co/MedMLX/totalsegmentator-mlx/tree/main
- Model page: https://medmlx.org/models/totalsegmentator-mlx/
- Get started: https://medmlx.org/get-started/
- GitHub del paquete: https://github.com/MedMLX/totalsegmentator-mlx
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Repositorio upstream TotalSegmentator: https://github.com/wasserth/TotalSegmentator
- Paper TotalSegmentator CT (Radiology: Artificial Intelligence, 2023): https://doi.org/10.1148/ryai.230024
- Paper TotalSegmentator MRI (Radiology, 2025): https://doi.org/10.1148/radiol.241613
- Releases de pesos: https://github.com/wasserth/TotalSegmentator/releases/tag/v2.0.0-weights , https://github.com/wasserth/TotalSegmentator/releases/tag/v2.3.0-weights , https://github.com/wasserth/TotalSegmentator/releases/tag/v2.4.0-weights
- Dataset de muestra autoPET-III-Lite: https://huggingface.co/datasets/YongchengYAO/autoPET-III-Lite
- Paper arXiv citado en tags: https://arxiv.org/abs/2404.03010
