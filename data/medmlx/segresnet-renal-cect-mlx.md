# MedMLX/segresnet-renal-cect-mlx

## Resumen

SegResNet · Renal CECT es un modelo de segmentación de imágenes médicas en 3D que identifica cinco estructuras renales a partir de tomografías computarizadas (TC) con contraste en tres fases (arterial, venosa y excretora). El modelo original fue desarrollado por el consorcio MONAI y se basa en la arquitectura SegResNet propuesta por Andriy Myronenko y coautores en 2018 (arXiv:1810.11654). Este repositorio en concreto es un reempaquetado de los pesos oficiales de MONAI para que funcionen de forma nativa sobre Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo de segmentación médica 3D en hardware de consumo Apple (chips M-series) sin necesidad de GPU NVIDIA, algo poco habitual en el ecosistema de imagen médica, dominado por CUDA. El repositorio lo publica MedMLX, un proyecto que adapta modelos de MONAI Model Zoo al stack MLX.

El modelo es de tipo red convolucional 3D (no es un transformer ni un modelo de lenguaje), con aproximadamente 0,1 GB de pesos, licencia Apache-2.0 y orientación exclusiva a investigación y educación, sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegResNet 3D (CNN con autoencoder de regularización) |
| Parametros totales | no disponible (tamaño del repo: 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadatos del modelo; la tarea es de imagen, no lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX nativo (repositorio MLX; no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

SegResNet es una red neuronal convolucional 3D con una estructura de encoder-decoder y una rama de autoencoder de regularización que reconstruye la imagen de entrada a partir de las características latentes. Esta innovación, descrita en el paper original de Myronenko (2018) para segmentación de tumores cerebrales en resonancia magnética, mejora la generalización y reduce el sobreajuste en datasets médicos pequeños. El modelo procesa volúmenes 3D completos y produce máscaras de segmentación voxel a voxel.

Los pesos corresponden al bundle `renalStructures_CECT_segmentation` del MONAI Model Zoo, entrenado para segmentar cinco estructuras renales a partir de TC multifase con contraste. No se dispone en la información proporcionada de detalles sobre el número de tokens, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). La adaptación a MLX consiste en el reempaquetado de los pesos para ejecución nativa en Apple Silicon con Metal.

## Capacidades

- Segmentación 3D de estructuras renales en TC con contraste multifase (arterial, venosa y excretora).
- Producción de cinco etiquetas de estructuras renales por volumen (según la model card).
- Procesamiento de volúmenes NIfTI (`.nii.gz`) con requisito de que las tres fases compartan la misma rejilla de vóxeles.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y su servidor MCP.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Investigación en segmentación renal: uso del modelo como línea base reproducible para comparar algoritmos de segmentación de estructuras renales en TC multifase, aprovechando que los pesos son los oficiales de MONAI.
- Prototipado en portátiles Apple: un investigador puede ejecutar la segmentación en un Mac con chip M-series sin acceso a GPU NVIDIA, gracias a la implementación MLX.
- Docencia en imagen médica: demostraciones prácticas de segmentación 3D en cursos, con instalación vía `uv` y ejecución local.
- Preprocesado de datasets: generación de máscaras renales para pipelines de investigación que requieran volúmenes etiquetados antes de otros análisis (por ejemplo, volumetría).
- Validación de pipelines MLX: uso del modelo como caso de prueba para verificar que una infraestructura basada en MLX reproduce resultados de referencia de MONAI.
- Integración en asistentes vía MCP: exposición de la segmentación como herramienta en un servidor MCP para flujos de trabajo asistidos por agentes de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 0,1 GB, por lo que los pesos son ligeros, pero el consumo de memoria depende del volumen de entrada 3D y del framework MLX (memoria unificada en Apple Silicon).
- GPU recomendadas: Apple Silicon (chips M-series) con Metal; no está diseñado para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no se especifican modelos concretos ni memoria mínima.
- Opciones de despliegue: paquete `segresnet-mlx`, CLI de MedMLX (`medmlx[segment,mcp]`) y servidor MCP; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/segresnet-renal-cect-mlx | SegResNet 3D (MLX) | Segmentación renal en TC CECT | Apache-2.0 | Hugging Face, MLX |
| MONAI/renalStructures_CECT_segmentation | SegResNet 3D (PyTorch) | Segmentación renal en TC CECT | no disponible en la información | Hugging Face, MONAI Model Zoo |
| Otros modelos de segmentación renal de MONAI Model Zoo | no disponible | Segmentación de estructuras renales | no disponible | MONAI Model Zoo |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el modelo de MONAI es el origen directo de este reempaquetado.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es solo para investigación y educación.
- Requiere que las tres fases de TC compartan la misma rejilla de vóxeles; entradas mal alineadas pueden producir resultados incorrectos.
- El modelo está entrenado para TC con contraste multifase; su uso con otras modalidades o protocolos puede degradar el rendimiento.
- No se dispone de información sobre sesgos demográficos ni sobre el dataset de entrenamiento, lo que limita la evaluación de robustez.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de segmentaciones erróneas en casos atípicos.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero la falta de validación clínica desaconseja cualquier uso diagnóstico.
- Dependencia del ecosistema Apple Silicon y MLX; no hay soporte documentado para otras plataformas en esta versión.

## Enlaces

- [Hugging Face: MedMLX/segresnet-renal-cect-mlx](https://huggingface.co/MedMLX/segresnet-renal-cect-mlx)
- [Repositorio original en MONAI Model Zoo](https://github.com/Project-MONAI/model-zoo/tree/dev/models/renalStructures_CECT_segmentation)
- [Paper original SegResNet (arXiv:1810.11654)](https://arxiv.org/abs/1810.11654)
- [Pesos originales MONAI en Hugging Face](https://huggingface.co/MONAI/renalStructures_CECT_segmentation/tree/8ccbcd9573c004dc435d1913c0459ccd1a110ed1)
- [GitHub MedMLX segresnet-mlx](https://github.com/MedMLX/segresnet-mlx)
- [Documentación de ejecución](https://github.com/MedMLX/segresnet-mlx/blob/main/README.md#run)
- [Paper MedMLX (DOI)](https://doi.org/10.64898/2026.10.28.26366762)
- [Sitio web MedMLX](https://medmlx.org/models/segresnet-mlx/)
- [CLI MedMLX](https://github.com/MedMLX/medmlx)
