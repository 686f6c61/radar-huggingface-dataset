# MedMLX/totalsegmentator-mlx

## Resumen

TotalSegmentator v2 en formato MLX es un paquete de modelos de segmentación de imagen médica (TC y RM de cuerpo entero) redistribuido por MedMLX a partir de los pesos originales Apache-2.0 desarrollados por Jakob Wasserthal, Tugba Akinci D'Antonoli y colaboradores del University Hospital Basel. No es un modelo de lenguaje: es un conjunto de 27 tareas de segmentación basadas en nnU-Net, empaquetadas como SafeTensors para ejecutarse en Apple Silicon mediante el framework MLX.

El paquete cubre la tarea `total` de TC de cuerpo entero (117 estructuras), `total_mr` de RM de cuerpo entero (50 estructuras) y 25 subtareas clínicas y anatómicas (pulmones, hígado, riñones, vértebras, cerebro, cabeza y cuello, dientes, etc.). Cada carpeta incluye los planes de nnU-Net, metadatos del dataset, metadatos de conversión y los pesos del fold 0 verificados con paridad exacta en float32 frente a la inferencia CPU en PyTorch del proyecto original.

Su relevancia radica en que permite ejecutar segmentación médica de cuerpo entero localmente en equipos Mac con chip Apple Silicon, sin GPU NVIDIA ni dependencia de PyTorch, manteniendo la fidelidad numérica respecto al modelo de referencia. El repositorio ocupa 4,7 GB y la descarga es selectiva por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional U-Net con preprocesado y entrenamiento auto-configurados) |
| Parametros totales | no disponible (depende de la tarea; el repositorio contiene 27 tareas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors verificados en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (MLX), con planes nnU-Net y metadatos de dataset y conversion |

## Arquitectura y entrenamiento

La arquitectura subyacente es nnU-Net, un framework de segmentación que configura automáticamente el pipeline de preprocesado, la arquitectura U-Net (profundidad, canales, parches de entrenamiento) y las estrategias de aumento de datos según las propiedades del dataset. Los modelos originales fueron entrenados por el equipo del University Hospital Basel sobre datos de TC y RM; los detalles de composición del dataset y número de volúmenes no se especifican en la información disponible.

La aportación de este repositorio es la conversión de los pesos originales de PyTorch a SafeTensors para MLX, con verificación de paridad exacta en float32 contra la inferencia CPU de PyTorch. Se incluyen los planes de nnU-Net y los metadatos de cada tarea, de modo que la inferencia reproduce el comportamiento del modelo original. Las tareas de cuerpo entero (`total`, `total_mr`) disponen de modos `standard` (1,5 mm), `fast` (3 mm) y `coarse` (6 mm), lo que permite intercambiar resolución y coste computacional. Las subtareas suelen depender de un recorte previo (por ejemplo, `lung_vessels` se recorta mediante la carpeta `297` y `liver_segments` mediante `298`).

## Capacidades

- Segmentación de TC de cuerpo entero con 117 estructuras anatómicas (`total`).
- Segmentación de RM de cuerpo entero con 50 estructuras (`total_mr`).
- Segmentación de tronco y extremidades en TC (`body`) y RM (`body_mr`).
- Subtareas torácicas: vasos pulmonares, nódulos pulmonares y derrame pleural/pericárdico.
- Subtareas hepáticas: 8 segmentos de Couinaud en TC y RM, y lesiones hepáticas en TC y RM.
- Subtareas renales: quistes renales bilaterales.
- Subtareas musculoesqueléticas: 22 músculos abdominales y torácicos, cuerpos vertebrales y discos intervertebrales, 25 vértebras individuales (C1-L5) y sacro en RM, implantes de cadera.
- Subtareas neurológicas: hemorragia intracerebral y 12 subpartes del sistema ventricular.
- Subtareas de cabeza y cuello: 19 glándulas, cavidades, ojos y nervios ópticos; 11 músculos masticadores; 12 cartílagos, huesos, arterias carótidas y venas yugulares; 23 músculos cervicales y faríngeos; 19 músculos orbitarios y extraoculares; 7 huesos craneofaciales, senos y arcadas dentales.
- Subtarea dental: 77 estructuras maxilofaciales, dientes individuales (FDI) y pulpa dental en CBCT/TC.
- Ejecución nativa en Apple Silicon mediante MLX, con descarga selectiva de las carpetas necesarias para cada tarea.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Planificación quirúrgica asistida: segmentar TC de cuerpo entero con `total` para obtener contornos de órganos y estructuras vasculares que alimenten herramientas de planificación preoperatoria en un Mac local, sin enviar datos de pacientes a la nube.
- Cuantificación de carga tumoral hepática: usar `liver_segments` y `liver_lesions` para medir volumen por segmento de Couinaud y volumen de lesiones, útil en seguimiento de pacientes oncológicos.
- Evaluación de nódulos pulmonares: combinar `lung_nodules` con el recorte previo para detectar y medir nódulos en estudios de cribado de cáncer de pulmón.
- Investigación en imagen médica: ejecutar las 27 tareas sobre datasets públicos (por ejemplo, autoPET-III-Lite) para generar máscaras de referencia en estudios de reproducibilidad, aprovechando la paridad float32 con el modelo original.
- Análisis de composición corporal: usar `body` y `abdominal_muscles` para cuantificar masa muscular y tejido adiposo en estudios de sarcopenia o metabolismo.
- Odontología y cirugía maxilofacial: aplicar `teeth` y `craniofacial_structures` sobre CBCT para segmentar dientes individuales, pulpa y estructuras óseas en planificación de implantes.
- Neuroimagen de urgencia: emplear `cerebral_bleed` y `ventricle_parts` para cuantificar hemorragia intracerebral y volumen ventricular en TC craneal.
- Docencia y prototipado: probar pipelines de segmentación en un portátil Mac antes de escalar a infraestructura con GPU, gracias a la descarga selectiva por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que los pesos se han verificado con paridad exacta en float32 frente a la inferencia CPU en PyTorch del proyecto original, pero no incluye métricas de Dice, sensibilidad ni comparativas numéricas.

## Requisitos de hardware

- El repositorio completo ocupa 4,7 GB, pero la descarga es selectiva por tarea; el espacio en disco necesario depende de las carpetas descargadas.
- Diseñado para Apple Silicon mediante MLX; no se especifican requisitos de VRAM ni de memoria unificada en la información disponible.
- No se indican GPU NVIDIA recomendadas ni compatibilidad con CUDA en este paquete.
- No se especifican opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de segmentación); el despliegue es mediante MLX en macOS.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Estructuras | Licencia | Disponibilidad |
|---|---|---|---|---|
| TotalSegmentator v2 (MLX, este repo) | nnU-Net en MLX | 117 en TC, 50 en RM, más 25 subtareas | Apache-2.0 | Hugging Face (MedMLX) |
| TotalSegmentator v2 original (PyTorch) | nnU-Net en PyTorch | Las mismas 27 tareas | Apache-2.0 | GitHub (wasserth/TotalSegmentator) y releases de pesos |
| TotalSegmentator v1 | nnU-Net en PyTorch | 104 estructuras en TC | Apache-2.0 | GitHub (wasserth/TotalSegmentator) |

La diferencia principal frente al original es el runtime (MLX en Apple Silicon frente a PyTorch) y el formato de pesos (SafeTensors frente a checkpoints de PyTorch), con paridad numérica declarada en float32. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-turno.
- La información disponible no detalla sesgos demográficos ni sesgos por tipo de escáner o protocolo; en imagen médica estos sesgos pueden afectar a la generalización entre centros.
- Riesgo de errores de segmentación en anatomía atípica, artefactos metálicos, implantes o estudios de baja calidad; los resultados deben revisarse por personal clínico cualificado.
- Las subtareas dependen de recortes previos (carpetas `297`, `298`, `300`, `852`, `115`), por lo que un fallo en el recorte puede propagarse a la segmentación final.
- Solo se incluyen los pesos del fold 0 de cada tarea, no un ensamblado de múltiples folds.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el uso clínico requiere validación regulatoria adicional; el paquete está etiquetado como `research`.
- El paquete está orientado exclusivamente a Apple Silicon con MLX; no se documenta soporte para otras plataformas.
- Los pesos originales pertenecen a sus creadores (University Hospital Basel); este repositorio es una redistribución.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/totalsegmentator-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/totalsegmentator-mlx/
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/totalsegmentator-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/totalsegmentator-mlx/tree/main
- Artículo de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Proyecto original TotalSegmentator: https://github.com/wasserth/TotalSegmentator
- Artículo de TotalSegmentator CT (Radiology: Artificial Intelligence, 2023): https://doi.org/10.1148/ryai.230024
- Artículo de TotalSegmentator MRI (Radiology, 2025): https://doi.org/10.1148/radiol.241613
- Pesos originales v2.0.0: https://github.com/wasserth/TotalSegmentator/releases/tag/v2.0.0-weights
- Pesos originales v2.3.0: https://github.com/wasserth/TotalSegmentator/releases/tag/v2.3.0-weights
- Pesos originales v2.4.0: https://github.com/wasserth/TotalSegmentator/releases/tag/v2.4.0-weights
- Pesos originales v2.5.0: https://github.com/wasserth/TotalSegmentator/releases/tag/v2.5.0-weights
- Dataset autoPET-III-Lite: https://huggingface.co/datasets/YongchengYAO/autoPET-III-Lite
