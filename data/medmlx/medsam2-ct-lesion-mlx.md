# MedMLX/medsam2-ct-lesion-mlx

## Resumen

MedSAM2 es un modelo de segmentación de imágenes médicas desarrollado por Jun Ma, Bo Wang y colaboradores (WangLab), publicado en arXiv:2504.03600. Resuelve el problema de la segmentación interactiva de lesiones en imágenes médicas 3D (volúmenes CT, MRI y vídeo), permitiendo inicializar una máscara con un prompt de caja (bounding box) en un corte y propagarla automáticamente a lo largo de los cortes adyacentes.

El repositorio MedMLX/medsam2-ct-lesion-mlx es un reempaquetado del checkpoint de lesiones CT de MedSAM2 en formato MLX safetensors para Apple Silicon, sin reentrenamiento. Está pensado para ejecutarse en dispositivos Apple con Metal y Python 3.13 mediante la CLI de MedMLX o el paquete independiente `medsam2-mlx`. El tamaño del repositorio es de 0,2 GB, lo que refleja el peso del checkpoint convertido.

Es relevante ahora porque permite ejecutar inferencia de segmentación médica 3D localmente en hardware Apple Silicon, sin depender de GPUs dedicadas ni de servicios en la nube, con un flujo de trabajo reproducible y con pesos fijados a una revisión concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MedSAM2, segmentación de imágenes médicas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo de segmentación) |
| Tipos de cuantizacion | no disponible (pesos en safetensors MLX) |
| Idiomas soportados | en |
| Licencia | cc-by-sa-4.0 (con restricción adicional de uso solo para investigación y educación según la model card original) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada más allá de que se trata de MedSAM2, un modelo de segmentación de imágenes médicas 3D y vídeo. El modelo base es `wanglab/MedSAM2`, y este repositorio es una conversión del checkpoint de lesiones CT a MLX safetensors sin reentrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de segmentación).

La innovación técnica destacable del flujo es la propagación de máscaras entre cortes: se inicializa una máscara con un prompt de caja en un corte concreto (`frame_index`) y el modelo la propaga en ambas direcciones (`propagation="both"`) dentro de un rango de cortes (`slice_range`), lo que permite segmentar lesiones en volúmenes 3D completos a partir de una única anotación.

## Capacidades

- Segmentación de imágenes médicas CT con prompt de caja (bounding box) a nivel de corte.
- Propagación de máscaras entre cortes adyacentes en ambas direcciones a lo largo del eje de volumen.
- Procesamiento de volúmenes en formato NIfTI (`.nii.gz`).
- Inferencia local en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y con un servidor MCP.
- Uso como librería Python (`medsam2_mlx.run`) con parámetros de rango de cortes y propagación.
- Soporte de idioma inglés en la documentación y metadatos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento (no aplicables a este tipo de modelo).

## Casos de uso

- Segmentación de lesiones en volúmenes CT de investigación: el usuario selecciona una lesión con una caja en un corte y el modelo propaga la máscara a lo largo del volumen, reduciendo el tiempo de anotación manual en estudios de imagen.
- Anotación asistida para creación de datasets: investigadores pueden generar máscaras iniciales que luego se revisan y corrigen, acelerando la construcción de conjuntos de datos etiquetados.
- Análisis cuantitativo de volumen lesional: a partir de las máscaras propagadas se puede estimar el volumen de una lesión a lo largo de los cortes, útil en estudios longitudinales.
- Prototipado de pipelines de imagen médica en local: desarrolladores pueden integrar `medsam2_mlx.run` en scripts Python para procesar lotes de volúmenes sin enviar datos a la nube, lo que ayuda con requisitos de privacidad.
- Evaluación de modelos de segmentación en Apple Silicon: el repositorio permite comparar el rendimiento de MedSAM2 en MLX frente a otras implementaciones en el mismo hardware.
- Integración en herramientas de escritorio con MCP: mediante el servidor MCP de MedMLX se pueden exponer capacidades de segmentación a asistentes o interfaces locales que invoquen la herramienta.
- Educación y formación: el flujo de prompt de caja y propagación es didáctico para enseñar conceptos de segmentación interactiva en imagen médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB, lo que sugiere un checkpoint pequeño, pero no se especifica el pico de memoria durante la propagación de volúmenes.
- GPU recomendadas: hardware Apple Silicon con soporte Metal (el modelo está empaquetado específicamente para MLX en Apple Silicon).
- Cabe en consumer GPU: sí, en equipos Apple Silicon; no se documenta compatibilidad con GPUs NVIDIA/AMD en este repositorio.
- Opciones de despliegue: CLI de MedMLX (`medmlx run medsam2`), paquete Python `medsam2-mlx>=0.6.0`, servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / volumen | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/medsam2-ct-lesion-mlx | Segmentación CT (MLX, Apple Silicon) | Propagación entre cortes en volúmenes 3D | cc-by-sa-4.0 (con restricción de investigación/educación) | Hugging Face, 0,2 GB |
| wanglab/MedSAM2 | Segmentación médica 3D y vídeo (original) | Volúmenes 3D y vídeo | cc-by-sa-4.0 (con restricción de investigación/educación) | Hugging Face, pesos originales |
| MedMLX/medsam2-mlx | Paquete con los cinco checkpoints MedSAM2 (CT, MRI hígado, ecocardio, general 2411/latest) | Múltiples modalidades | cc-by-sa-4.0 | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para comparar numéricamente con alternativas como SAM 2 o nnU-Net; la comparativa se limita a disponibilidad, licencia y tipo de tarea.

## Limitaciones y advertencias

- No validado para uso clínico; la model card indica explícitamente que es para investigación y educación.
- Ambigüedad de licencia: CC-BY-SA-4.0 permite uso comercial, pero la model card original de MedSAM2 restringe los pesos a investigación y educación; el repositorio preserva ambas declaraciones sin resolver la contradicción.
- Solo soporta inglés en metadatos y documentación.
- Requiere hardware Apple Silicon con Metal; no es portable a GPUs NVIDIA/AMD en este formato.
- El flujo depende de un prompt de caja manual por slice inicial; errores en la caja o en el rango de cortes pueden propagar máscaras incorrectas.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones incorrectas en lesiones de bajo contraste o bordes ambiguos.
- El repositorio fija los pesos a una revisión concreta; cambios aguas arriba en MedSAM2 no se reflejan automáticamente.
- No se documentan métricas de rendimiento ni validación externa en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/medsam2-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de MedMLX/medsam2-mlx: https://github.com/MedMLX/medsam2-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original de MedSAM2: https://github.com/bowang-lab/MedSAM2
- Paper original (arXiv:2504.03600): https://arxiv.org/abs/2504.03600
- Pesos originales: https://huggingface.co/wanglab/MedSAM2/tree/e4a6f35edd7e091619cbc0750f462f1574e23955
- Model card original: https://huggingface.co/wanglab/MedSAM2/blob/e4a6f35edd7e091619cbc0750f462f1574e23955/README.md
- Repositorio con los cinco checkpoints: https://huggingface.co/MedMLX/medsam2-mlx
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
