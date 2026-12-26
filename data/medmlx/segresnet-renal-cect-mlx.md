# MedMLX/segresnet-renal-cect-mlx

## Resumen

SegResNet renal CECT MLX es un checkpoint de segmentación de imágenes médicas que identifica cinco estructuras renales a partir de tomografía computarizada (CT) trifásica con contraste. El modelo original fue desarrollado por el consorcio MONAI y se basa en la arquitectura SegResNet propuesta por Andriy Myronenko en 2018 (arXiv:1810.11654). Este repositorio, mantenido por MedMLX, no introduce cambios en los pesos: repaqueta el bundle `MONAI/renalStructures_CECT_segmentation` para ejecutarlo de forma nativa con MLX sobre Apple Silicon (Metal).

La relevancia actual del modelo radica en que permite ejecutar segmentación renal 3D en hardware de consumo Apple (Mac con chip M-series) sin depender de GPU NVIDIA ni de frameworks pesados, lo que facilita la investigación y la docencia en imagen médica. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0, con la advertencia explícita de que no está validado para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SegResNet (red convolucional 3D con regularización por autoencoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos en formato nativo MLX) |
| Idiomas soportados | inglés (etiqueta `en`; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | nativo MLX (librería `mlx`; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

SegResNet es una red neuronal convolucional 3D diseñada originalmente para segmentación de tumores cerebrales en resonancia magnética. Su innovación principal es la regularización mediante un autoencoder auxiliar que reconstruye la imagen de entrada durante el entrenamiento, lo que mejora la generalización con datasets pequeños. La arquitectura emplea bloques residuales con normalización de grupo y conexiones de salto, y produce una máscara de segmentación voxel a voxel.

El checkpoint aquí distribuido corresponde al bundle `renalStructures_CECT_segmentation` de MONAI, entrenado para segmentar cinco estructuras renales a partir de tres fases de CT con contraste (arterial, venosa y excretora). No se proporcionan en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). Tampoco se detalla el esquema de aumento de datos ni el número de épocas.

## Capacidades

- Segmentación 3D de cinco estructuras renales en CT trifásica con contraste (fases arterial, venosa y excretora).
- Procesamiento de volúmenes NIfTI (`.nii.gz`) con las tres fases alineadas en la misma rejilla de vóxeles.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin dependencia de CUDA.
- Integración con la CLI de MedMLX y con un servidor MCP para flujos automatizados.
- Uso como librería Python (`segresnet_mlx.run`) para integrar la inferencia en pipelines propios.
- No soporta generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es exclusivamente un modelo de segmentación de imagen.

## Casos de uso

- Investigación en imagen médica renal: segmentar estructuras renales en cohortes de CT trifásica para estudios de volumetría y caracterización de lesiones, aprovechando la ejecución local en Mac sin necesidad de infraestructura GPU.
- Docencia y formación: ejecutar el modelo en un portátil Apple Silicon para que estudiantes de radiología o ingeniería biomédica visualicen la segmentación renal en casos públicos (por ejemplo, CPTAC-CCRCC) sin montar un servidor.
- Preprocesado en pipelines de investigación: generar máscaras renales automáticamente antes de análisis posteriores (radiómica, registro, cuantificación de contraste) mediante la API Python `segresnet_mlx.run`.
- Prototipado de herramientas clínicas de apoyo: validar flujos de segmentación renal en fase de investigación antes de migrar a soluciones certificadas, usando la CLI de MedMLX o el servidor MCP.
- Automatización de experimentos: integrar el modelo en scripts que procesen lotes de estudios NIfTI y almacenen las máscaras resultantes en un directorio de salida, facilitando la reproducibilidad.
- Desarrollo de aplicaciones de escritorio para Apple Silicon: empaquetar la inferencia con MLX en herramientas locales que funcionen sin conexión y sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en la memoria unificada de cualquier Mac con chip M-series.
- GPU recomendadas: Apple Silicon (M-series) con Metal; no se indica soporte para GPU NVIDIA, AMD ni CPU genérica.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon (MacBook, Mac mini, Mac Studio) con memoria unificada suficiente para el volumen CT de entrada y la máscara de salida.
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run segresnet-renal-cect`), servidor MCP de MedMLX y paquete Python `segresnet-mlx>=0.7.1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tipo de tarea | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedMLX/segresnet-renal-cect-mlx | SegResNet 3D | Segmentación renal en CT trifásica | Apache-2.0 | Hugging Face, librería MLX | Repaquete de MONAI para Apple Silicon |
| MONAI/renalStructures_CECT_segmentation | SegResNet 3D | Segmentación renal en CT trifásica | Apache-2.0 (según repositorio original) | Hugging Face, MONAI Model Zoo | Modelo original; pesos idénticos |
| Otros modelos de segmentación renal | no disponible | Segmentación renal | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Requiere las tres fases de CT (arterial, venosa y excretora) alineadas en la misma rejilla de vóxeles; si la alineación no es correcta, la segmentación puede degradarse.
- Dependencia de Apple Silicon y Metal: no funciona en GPU NVIDIA ni en entornos Linux/Windows sin adaptación.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la segmentación cuando la calidad de imagen, el contraste o la anatomía se alejan de la distribución de entrenamiento.
- Sesgos potenciales derivados del dataset de entrenamiento original (no se detalla su composición demográfica ni la diversidad de equipos de CT).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de no validación clínica debe respetarse; cualquier uso en producción sanitaria requeriría validación regulatoria adicional.
- El modelo solo procesa imagen; no admite texto ni instrucciones en lenguaje natural.
- La información sobre cuantización y requisitos exactos de memoria no está disponible, lo que dificulta planificar despliegues con volúmenes CT grandes.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/segresnet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MedMLX SegResNet: https://github.com/MedMLX/segresnet-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original MONAI Model Zoo: https://github.com/Project-MONAI/model-zoo/tree/dev/models/renalStructures_CECT_segmentation
- Paper original SegResNet: https://arxiv.org/abs/1810.11654
- Pesos originales: https://huggingface.co/MONAI/renalStructures_CECT_segmentation/tree/8ccbcd9573c004dc435d1913c0459ccd1a110ed1
- Documentación de ejecución: https://github.com/MedMLX/segresnet-mlx/blob/main/README.md#run
- Dataset CPTAC-CCRCC: https://doi.org/10.7937/k9/tcia.2018.oblamn27
- Licencia: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/blob/main/NOTICE
