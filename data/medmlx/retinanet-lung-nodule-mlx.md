# MedMLX/retinanet-lung-nodule-mlx

## Resumen

RetinaNet · Lung Nodules es un detector de nódulos pulmonares para tomografía computarizada (TC) de tórax en 3D, empaquetado para su ejecución nativa en Apple Silicon mediante el framework MLX. No se trata de un modelo de lenguaje: es un modelo de visión por computador con arquitectura RetinaNet, originalmente publicado por Tsung-Yi Lin y coautores en el artículo "Focal Loss for Dense Object Detection" (arXiv:1708.02002), y cuyos pesos corresponden al bundle `lung_nodule_ct_detection` del consorcio MONAI. El repositorio de MedMLX no entrena ni modifica los pesos: únicamente los reempaqueta para MLX.

El modelo resuelve la tarea de detección de candidatos a nódulo pulmonar en volúmenes de TC, devolviendo cajas delimitadoras (bounding boxes) tridimensionales acompañadas de puntuaciones de confianza. Es relevante para desarrolladores e investigadores que trabajan en imagen médica sobre hardware Apple, ya que permite ejecutar inferencia local sin GPU dedicada ni servicios en la nube, con un repositorio de apenas 0,1 GB.

El proyecto se distribuye bajo licencia Apache-2.0, está etiquetado únicamente para inglés y se posiciona explícitamente como herramienta de investigación y educación, no validada para uso clínico. Su adopción es aún muy reducida (12 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (detector denso de una etapa con Focal Loss) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadato del repositorio; la tarea es de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos para MLX; el repositorio ocupa 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es RetinaNet, un detector de objetos de una sola etapa que introduce la Focal Loss para mitigar el desequilibrio extremo entre ejemplos positivos y negativos en la detección densa. En este caso se aplica sobre volúmenes de TC de tórax en 3D, generando candidatos a nódulo con sus puntuaciones. Los pesos proceden del bundle `lung_nodule_ct_detection` del model zoo de MONAI, que constituye el modelo base declarado en el repositorio.

No se dispone de información sobre el número de tokens o volúmenes de entrenamiento, la composición del dataset, ni sobre si hubo ajuste fino con RLHF o DPO (no procede en un detector). Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de RetinaNet y del empaquetado para MLX. El trabajo de MedMLX consiste en la conversión y el reempaquetado de los pesos originales para su ejecución en Apple Silicon vía Metal.

## Capacidades

- Detección de candidatos a nódulo pulmonar en TC de tórax 3D.
- Entrada en formato NIfTI (`.nii.gz`) y salida de cajas delimitadoras con puntuaciones de confianza.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y con su servidor MCP.
- Uso como librería Python a través del paquete `lung-nodule-mlx`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling genérico, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en detección de nódulos pulmonares: el modelo permite reproducir y experimentar con el pipeline de MONAI sobre hardware Apple, sin necesidad de GPU NVIDIA, facilitando la validación de metodologías en entornos de laboratorio.
- Desarrollo y prototipado de herramientas de imagen médica: un investigador puede integrar la detección de candidatos en un cuaderno o aplicación local usando la API `run()` del paquete, con descarga automática de pesos en la primera ejecución.
- Preprocesado de datasets de TC: el detector puede emplearse para generar candidatos y puntuaciones sobre grandes colecciones de volúmenes, que después se revisan manualmente o se usan como entrada de etapas posteriores.
- Automatización de flujos con agentes: el servidor MCP de MedMLX permite exponer la detección como herramienta invocable desde asistentes compatibles, útil en entornos de investigación que orquestan tareas de análisis de imagen.
- Docencia en imagen médica computacional: el reducido tamaño del repositorio (0,1 GB) y su ejecución en portátiles Apple lo hacen adecuado para demostraciones y prácticas sin infraestructura dedicada.
- Evaluación comparativa de frameworks: sirve para medir el rendimiento de MLX frente a implementaciones PyTorch/MONAI en la misma tarea de detección, en el contexto de estudios sobre portabilidad de modelos médicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en MLX sobre Apple Silicon, utiliza memoria unificada del sistema en lugar de VRAM dedicada.
- GPU recomendadas: no aplica GPU discreta; requiere un equipo Apple Silicon (serie M) con soporte Metal.
- Cabe en consumer GPU: no aplica; está diseñado para chips Apple M, no para GPU NVIDIA o AMD.
- Opciones de despliegue: CLI de MedMLX (`medmlx run`), paquete Python `lung-nodule-mlx`, servidor MCP de MedMLX y descarga manual de pesos vía `huggingface-hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Entorno: Python 3.13, MLX y Metal.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/retinanet-lung-nodule-mlx | RetinaNet (MLX) | Detección de nódulos en TC 3D | Apache-2.0 | Hugging Face, ejecución en Apple Silicon |
| MONAI/lung_nodule_ct_detection | RetinaNet (PyTorch/MONAI) | Detección de nódulos en TC 3D | no disponible en la información | Hugging Face / model zoo de MONAI |
| Otros detectores de nódulos pulmonares | no disponible | Detección en TC | no disponible | no disponible |

La comparación más directa es con el bundle original de MONAI, del que este repositorio deriva y cuyos pesos reutiliza; la diferencia principal es el runtime (MLX frente a PyTorch) y el público objetivo (hardware Apple). No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- No validado para uso clínico: el propio autor indica que es para investigación y educación, y que las salidas son candidatos que requieren revisión.
- Riesgo de falsos positivos y falsos negativos inherente a un detector de una etapa; las puntuaciones no deben interpretarse como probabilidad diagnóstica.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento original, por lo que no puede evaluarse su comportamiento en poblaciones o protocolos de adquisición distintos.
- Idioma: el repositorio está etiquetado solo para inglés; no hay soporte multilingüe documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la ausencia de validación clínica y las advertencias del autor desaconsejan cualquier aplicación médica directa sin evaluación regulatoria independiente.
- Dependencia de hardware Apple Silicon y del framework MLX; no es portable a otros entornos sin conversión adicional.
- Adopción muy baja (12 descargas, 0 likes) y sin métricas publicadas; la madurez y el mantenimiento del proyecto no están contrastados.
- El modelo base pertenece a MONAI; conviene citar el artículo original de RetinaNet y el repositorio de MONAI además del trabajo de MedMLX.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx
- Repositorio original de MONAI model zoo: https://github.com/Project-MONAI/model-zoo
- Pesos originales (MONAI): https://huggingface.co/MONAI/lung_nodule_ct_detection/tree/9d6622fda0e52be0a4155fed2e0afb9c17bcd80b
- Artículo de RetinaNet: https://arxiv.org/abs/1708.02002
- GitHub de MedMLX (lung-nodule-mlx): https://github.com/MedMLX/lung-nodule-mlx
- Documentación de ejecución: https://github.com/MedMLX/lung-nodule-mlx/blob/main/README.md#run
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Artículo de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Sitio web del modelo: https://medmlx.org/models/lung-nodule-mlx/
