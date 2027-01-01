# MedMLX/retinanet-lung-nodule-mlx

## Resumen
`MedMLX/retinanet-lung-nodule-mlx` es un repositorio que reempaqueta el bundle `lung_nodule_ct_detection` de MONAI para ejecutarse con MLX sobre Apple Silicon (Metal). Se trata de un detector de nódulos pulmonares basado en la arquitectura RetinaNet de Tsung-Yi Lin y coautores (arXiv:1708.02002), adaptado a tomografías computarizadas (TC) de tórax en 3D y publicado por MedMLX.

La entrada es un volumen TC de tórax en formato NIfTI y la salida es un conjunto de cajas candidatas con sus puntuaciones de confianza. El valor práctico del repositorio está en permitir la inferencia local en equipos con chip de Apple mediante la librería `medmlx`, sin depender de CUDA ni de infraestructura en la nube.

Los pesos y el modelo pertenecen a MONAI Consortium: MedMLX únicamente los repaqueta para MLX. La licencia es Apache-2.0, el tamaño del repositorio es de 0,1 GB y está declarado para investigación y educación, no para uso clínico validado.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (detector denso de objetos de una etapa, adaptado a volúmenes TC 3D por MONAI) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de detección sobre volúmenes CT, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (según metadatos; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repositorio de 0,1 GB; ejecutable con la librería `medmlx`/`lung-nodule-mlx`) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura RetinaNet descrita en arXiv:1708.02002, un detector de una etapa con FPN y pérdida Focal Loss diseñada para mitigar el desequilibrio extremo entre fondos y objetos. En este caso, el bundle de MONAI la aplica a detección de nódulos pulmonares en volúmenes TC 3D, produciendo cajas candidatas y puntuaciones.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento consolidado (número de volúmenes, procedencia de los escáneres, composición), el número de iteraciones ni las técnicas de refinamiento posteriores. Los pesos provienen del bundle original `MONAI/lung_nodule_ct_detection` del repositorio `Project-MONAI/model-zoo`. La aportación específica de MedMLX es la reimplementación para MLX sobre Apple Silicon (Metal), no un reentrenamiento.

## Capacidades
- Detección de nódulos pulmonares candidatos en TC de tórax 3D en formato NIfTI.
- Generación de cajas delimitadoras y puntuaciones de confianza para cada candidato.
- Ejecución local en Apple Silicon mediante MLX (Metal backend).
- Integración con CLI `medmlx` y con un servidor MCP (`medmlx run lung-nodule`).
- Uso programático desde Python con la función `run(image_path=..., output_dir=...)` del paquete `lung-nodule-mlx`.
- Descarga de pesos anclada a una revisión fijada del repositorio de Hugging Face.
- No soporta tool calling, generación de texto, visión natural, audio ni razonamiento multi-paso: es un modelo de detección de imágenes médicas.
- Multilingüe: no aplica; la única etiqueta de idioma es `en` en metadatos, sin procesamiento lingüístico.

## Casos de uso
- Investigación en detección de nódulos pulmonares: uso del bundle MONAI como referencia de línea base en experimentos de visión médica, con salida directa de cajas y puntuaciones para comparar contra nuevos métodos.
- Prototipado en portátiles Apple Silicon: investigadores con Mac (M1/M2/M3) pueden ejecutar inferencia sobre TC de tórax sin GPU NVIDIA, aprovechando el backend Metal de MLX.
- Integración en flujos de preprocesado downstream: las cajas candidatas pueden servir como entrada a módulos de clasificación (benigno/maligno), segmentación o medición volumétrica.
- Educación y formación: visualización del comportamiento de un detector RetinaNet entrenado para TC en demostraciones docentes con volúmenes NIfTI de ejemplo.
- Automatización de análisis en cohortes de prueba: procesado por lotes con la CLI `medmlx run lung-nodule` para generar detecciones preliminares sobre un conjunto de NIfTI y revisarlas posteriormente.
- Servidor MCP en asistentes locales: exposición del detector como herramienta MCP en aplicaciones de escritorio que orquestan pipelines médicos, con resultados siempre marcados como candidatos a revisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Repositorio de pesos de 0,1 GB; tamaño de memoria en VRAM no especificado.
- Backend: MLX sobre Apple Silicon con Metal; requiere chip de Apple (M1, M2, M3 o posteriores) según la model card.
- Python 3.13 recomendado por el autor (el `uv tool install` fija esa versión).
- Opciones de despliegue: CLI `medmlx`, paquete `lung-nodule-mlx` en Python y servidor MCP integrado en MedMLX.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el modelo no es un LLM.
- Latencia y throughput no disponibles.
- Compatibilidad con CUDA/GPU NVIDIA no está documentada; el repositorio está orientado a Apple Silicon.

## Comparativa con modelos similares
| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/retinanet-lung-nodule-mlx | RetinaNet 3D (bundle MONAI) | Detección de nódulos en TC tórax | Apache-2.0 | Hugging Face, librería `medmlx` (Apple Silicon) |
| MONAI/lung_nodule_ct_detection | RetinaNet 3D (MONAI) | Detección de nódulos en TC tórax | Apache-2.0 | Hugging Face, MONAI |
| Otros detectores de nódulos pulmonares (LUNA16, etc.) | no disponible | Detección de nódulos | no disponible | no disponible |

La comparación estricta es frente al modelo original de MONAI: misma arquitectura y pesos, con la diferencia de que este repositorio permite ejecutar el bundle en Apple Silicon vía MLX.

## Limitaciones y advertencias
- La model card indica explícitamente que las salidas son candidatos que requieren revisión y que el modelo no está validado para uso clínico.
- Uso declarado: investigación y educación únicamente.
- Riesgo de falsos positivos y falsos negativos inherente a la detección en TC; las puntuaciones no deben interpretarse como diagnóstico.
- Sesgos por datasets de entrenamiento del bundle original: no se documentan en la información disponible; pueden existir sesgos respecto a fabricantes de escáner, protocolos y poblaciones.
- Dependencia exclusiva de Apple Silicon/MLX para esta reempaquetadura: no está documentada la compatibilidad con CUDA.
- El modelo no procesa lenguaje ni está etiquetado como multilingüe (`en` en metadatos).
- No hay datos de benchmarks, parámetros totales ni cuantizaciones disponibles, lo que limita la evaluación cuantitativa.
- La licencia Apache-2.0 cubre el binario de pesos; es necesario consultar el `NOTICE` y citar el trabajo original de RetinaNet y de MedMLX según corresponda.

## Enlaces
- Hugging Face: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/lung-nodule-mlx/
- Inicio rápido de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub: https://github.com/MedMLX/lung-nodule-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/tree/main
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper RetinaNet: https://arxiv.org/abs/1708.02002
- Pesos originales: https://huggingface.co/MONAI/lung_nodule_ct_detection/tree/9d6622fda0e52be0a4155fed2e0afb9c17bcd80b
- Documentación de ejecución: https://github.com/MedMLX/lung-nodule-mlx/blob/main/README.md#run
- Licencia en el repositorio: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/blob/main/LICENSE
- Avisos (notices): https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/blob/main/NOTICE
