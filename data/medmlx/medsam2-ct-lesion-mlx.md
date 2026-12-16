# MedMLX/medsam2-ct-lesion-mlx

## Resumen

medsam2-ct-lesion-mlx es un repositorio de pesos del modelo MedSAM2, desarrollado originalmente por Jun Ma, Bo Wang y colaboradores (WangLab), reempaquetado por MedMLX para su ejecución en Apple Silicon mediante el framework MLX. Se trata de un modelo de segmentación de imágenes médicas especializado en lesiones en tomografías computarizadas (CT), que permite inicializar una máscara de lesión con un prompt de caja delimitadora en un corte y propagarla automáticamente a través de cortes adyacentes del volumen 3D.

El modelo resuelve el problema de la segmentación interactiva y rastreo de lesiones en volúmenes CT, reduciendo la necesidad de anotación manual corte a corte. Su relevancia actual radica en que permite ejecutar inferencia de segmentación médica directamente en hardware de consumo Apple (chips de la serie M con Metal), sin depender de GPUs dedicadas en la nube, lo que facilita la investigación y el prototipado en entornos locales.

Este repositorio concreto contiene únicamente el checkpoint de lesiones CT (uno de los cinco checkpoints de MedSAM2), convertido a safetensors para MLX sin reentrenamiento. El tamaño del repositorio es de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de segmentación basado en MedSAM2; detalles arquitectónicos en el paper original) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica; modelo de segmentación de imágenes) |
| Tipos de cuantizacion | No disponible (pesos en safetensors para MLX) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-SA-4.0 (con declaración adicional del autor original de uso solo para investigación y educación) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura y el entrenamiento corresponden al modelo original MedSAM2 de WangLab, descrito en el paper arXiv:2504.03600 ("MedSAM2: Segment Anything in 3D Medical Images and Videos"). No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o si se emplearon técnicas de RLHF/DPO. El modelo está diseñado para segmentación de imágenes médicas en 3D (volúmenes CT) y vídeo, con capacidad de propagación de máscaras entre cortes.

Este repositorio de MedMLX no ha reentrenado el modelo: únicamente ha convertido el checkpoint original de lesiones CT de wanglab/MedSAM2 a formato safetensors compatible con MLX, para su ejecución en Apple Silicon con Metal y Python 3.13.

## Capacidades

- Segmentación de lesiones en imágenes CT a partir de un prompt de caja delimitadora (box prompt) en un corte concreto.
- Propagación de la máscara inicial a través de cortes adyacentes del volumen 3D, en una o ambas direcciones (parámetro `propagation="both"`).
- Procesamiento de volúmenes en formato NIfTI (`.nii.gz`).
- Selección de corte mediante índice de frame (`frame_index`) y rango de cortes (`slice_range`).
- Inferencia local en Apple Silicon mediante MLX y Metal.
- Integración con CLI de MedMLX y servidor MCP.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes; es exclusivamente un modelo de segmentación de imágenes.

## Casos de uso

- Segmentación interactiva de lesiones en CT para investigación: un investigador selecciona una lesión con una caja en un corte y el modelo propaga la máscara a los cortes vecinos, acelerando la anotación de volúmenes para estudios retrospectivos.
- Prototipado de pipelines de análisis radiológico en local: al ejecutarse en Apple Silicon, permite desarrollar y validar flujos de segmentación sin depender de infraestructura GPU en la nube.
- Generación de máscaras de referencia para entrenamiento de otros modelos: las máscaras propagadas pueden servir como pseudoetiquetas para modelos de detección o clasificación de lesiones.
- Evaluación de volumetría lesional: la propagación de máscaras a lo largo de un rango de cortes permite estimar el volumen de una lesión en estudios de seguimiento.
- Docencia y formación en imagen médica: el modelo permite demostrar en un portátil Apple cómo funciona la segmentación asistida por prompts en volúmenes CT.
- Integración en herramientas de anotación asistida: mediante el servidor MCP de MedMLX, el modelo puede conectarse a flujos de trabajo que asistan al anotador en la delineación de lesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 0,2 GB en disco; el checkpoint CT de MedSAM2 es de tamaño reducido, por lo que la inferencia cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon moderno (M1 en adelante).
- GPU recomendadas: chips Apple Silicon (serie M) con soporte Metal; no se especifican GPUs NVIDIA/AMD porque el repositorio está orientado exclusivamente a MLX.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon (Mac, MacBook, iPad con chips M si el entorno lo permite).
- Opciones de despliegue: MLX mediante el paquete `medsam2-mlx>=0.6.0` o la CLI de MedMLX (`medmlx run medsam2`), con servidor MCP opcional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| medsam2-ct-lesion-mlx (este) | Segmentación CT, MLX | Volumen CT + box prompt | CC-BY-SA-4.0 (con restricción de investigación del autor original) | Hugging Face, Apple Silicon |
| wanglab/MedSAM2 | Segmentación médica 3D/vídeo (original) | Volumen CT/MRI + prompts | CC-BY-SA-4.0 (con restricción de investigación) | Hugging Face, múltiples frameworks |
| MedMLX/medsam2-mlx | Paquete con los cinco checkpoints MedSAM2 para MLX | CT, MRI hígado, ecocardiografía, general | CC-BY-SA-4.0 | Hugging Face, Apple Silicon |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: el propio autor indica que es para investigación y educación.
- Ambigüedad de licencia: el checkpoint original declara CC-BY-SA-4.0 (que permite uso comercial) pero también afirma que los pesos solo pueden usarse para investigación y educación; el repositorio preserva ambas declaraciones sin resolver la contradicción, por lo que debe revisarse antes de cualquier uso comercial.
- Obligaciones de atribución y share-alike: al ser CC-BY-SA-4.0, cualquier obra derivada debe mantener la misma licencia y atribuir a los autores originales.
- Solo inglés en metadatos de idioma; el modelo no procesa texto, por lo que el impacto es limitado.
- Específico de lesiones CT: este checkpoint no cubre MRI, ecocardiografía ni segmentación general; para esos casos existen otros checkpoints en MedMLX/medsam2-mlx.
- Dependencia de Apple Silicon: al estar en formato MLX, no es ejecutable directamente en GPUs NVIDIA/AMD sin conversión.
- Riesgo de alucinación en segmentación: como todo modelo de segmentación, puede producir máscaras incorrectas en lesiones de bajo contraste o bordes poco definidos; requiere revisión humana.
- No se proporcionan métricas de precisión (Dice, IoU) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Página del modelo MedMLX: https://medmlx.org/models/medsam2-mlx/
- GitHub de MedMLX MedSAM2: https://github.com/MedMLX/medsam2-mlx
- GitHub de MedMLX CLI: https://github.com/MedMLX/medmlx
- Repositorio original MedSAM2: https://github.com/bowang-lab/MedSAM2
- Paper original MedSAM2: https://arxiv.org/abs/2504.03600
- Pesos originales: https://huggingface.co/wanglab/MedSAM2/tree/e4a6f35edd7e091619cbc0750f462f1574e23955
- Model card original: https://huggingface.co/wanglab/MedSAM2/blob/e4a6f35edd7e091619cbc0750f462f1574e23955/README.md
- Paquete con los cinco checkpoints: https://huggingface.co/MedMLX/medsam2-mlx
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
