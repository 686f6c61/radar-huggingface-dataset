# MedMLX/nnunet-autopet-mlx

## Resumen

nnunet-autopet-mlx es un paquete de pesos del checkpoint autoPET II de nnU-Net, reempaquetado por MedMLX para su ejecución nativa en MLX sobre Apple Silicon. El modelo original lo desarrollaron Fabian Isensee y Klaus H. Maier-Hein (MIC-DKFZ) y resuelve la segmentación automática de lesiones tumorales a partir de volúmenes emparejados de TC y PET FDG en formato NIfTI.

La relevancia de este repositorio es de despliegue: no aporta un modelo nuevo, sino que adapta los pesos liberados en Zenodo (registro 8362371) para que puedan ejecutarse en hardware Apple con Metal, sin depender de CUDA ni de PyTorch. El repositorio ocupa 2,0 GB y se distribuye bajo licencia CC-BY-4.0, con uso declarado para investigación y educación.

Se trata de un modelo de segmentación de imágenes médicas, no de un modelo de lenguaje: no genera texto ni razona, sino que produce máscaras de segmentación a partir de dos canales de entrada (TC y PET SUV).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional tipo U-Net configurada automáticamente por el framework nnU-Net) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (etiqueta `en`; no aplica a la tarea de segmentación) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos MLX (librería `mlx`); entrada y salida en NIfTI |
| Entrada | TC + PET SUV (volúmenes NIfTI alineados) |
| Salida | máscara de segmentación tumoral |
| Tamaño del repositorio | 2,0 GB |
| Librería / runtime | MLX (Apple Silicon, Metal, Python 3.13) |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentación médica que configura automáticamente la arquitectura (U-Net con bloques convolucionales), el preprocesado y el esquema de entrenamiento a partir de las propiedades del dataset. En este caso se trata del checkpoint de la AutoPET II challenge, cuyo entrenamiento y ajuste se describen en el paper "Look Ma, no code: fine tuning nnU-Net for the AutoPET II challenge by only adjusting its JSON plans" (arXiv:2309.13747), donde el ajuste se realiza modificando los planes JSON del framework en lugar de reescribir código.

El repositorio de MedMLX no documenta detalles adicionales sobre número de tokens, composición del dataset de entrenamiento ni uso de RLHF/DPO, que no aplican a un modelo de segmentación. La innovación de este paquete es de infraestructura: una reimplementación nativa en MLX que permite ejecutar la inferencia en Apple Silicon con Metal, con pesos descargados a una revisión fijada del repositorio y una API Python (`nnunet_mlx.named_models.autopet.run`) más una CLI (`medmlx run nnunet-autopet`).

## Capacidades

- Segmentación de lesiones tumorales a partir de volúmenes emparejados de TC y PET FDG.
- Procesamiento de entrada multimodal: dos canales, TC y PET SUV, en formato NIfTI.
- Inferencia nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y con un servidor MCP.
- API Python programática para ejecutar la segmentación y obtener la ruta de la máscara de salida.
- Descarga automática de pesos desde Hugging Face a una revisión fijada.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo de visión por computador médico.

## Casos de uso

- Investigación en oncología: segmentar automáticamente lesiones en estudios PET/TC FDG para cuantificar carga tumoral en cohortes de investigación, aprovechando que el modelo está pensado para uso en investigación y educación.
- Reproducción de resultados de la AutoPET II challenge: ejecutar el checkpoint oficial en un Mac con Apple Silicon para validar pipelines de segmentación sin disponer de GPU NVIDIA.
- Preprocesado de datasets médicos: generar máscaras de lesión como paso previo a la extracción de características radiómicas o al entrenamiento de modelos posteriores.
- Prototipado rápido en escritorio: probar flujos de segmentación PET/TC en local con la CLI de MedMLX o el servidor MCP, sin infraestructura de servidor.
- Integración en herramientas de anotación: usar la máscara generada como propuesta inicial que un especialista revisa y corrige, acelerando el etiquetado de volúmenes.
- Docencia y formación: ilustrar el funcionamiento de nnU-Net y de pipelines multimodales TC/PET en entornos con hardware Apple, dado el carácter educativo declarado del paquete.
- Evaluación comparativa de hardware: medir el rendimiento de inferencia de nnU-Net en MLX frente a implementaciones con PyTorch/CUDA en el mismo conjunto de volúmenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Metal (el paquete está etiquetado como `apple-silicon` y usa MLX).
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,0 GB, pero no se documenta el pico de memoria durante la inferencia.
- GPU recomendadas: no disponible; el runtime es MLX, por lo que no se ejecuta en GPU NVIDIA (A100, H100, RTX 4090) sin otra implementación.
- Compatibilidad con GPU de consumo: orientado a chips Apple Silicon (familia M); no se especifican modelos concretos ni requisitos mínimos de memoria unificada.
- Opciones de despliegue: paquete `nnunet-mlx>=0.12.0` con Python 3.13, CLI de MedMLX (`medmlx run nnunet-autopet`) y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-autopet-mlx (este) | nnU-Net autoPET II | TC + PET SUV (NIfTI) | MLX (Apple Silicon) | CC-BY-4.0 | Hugging Face, 131 descargas |
| nnU-Net autoPET II original (MIC-DKFZ) | nnU-Net autoPET II | TC + PET SUV (NIfTI) | PyTorch (CUDA/CPU) | según repositorio original | GitHub MIC-DKFZ/nnUNet y pesos en Zenodo 8362371 |
| Otros modelos de segmentación PET/TC | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es frente al checkpoint original de MIC-DKFZ: mismos pesos y misma tarea, pero distinto runtime (MLX frente a PyTorch). No se dispone de datos de rendimiento comparativo entre ambas implementaciones.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Requiere volúmenes de TC y PET SUV alineados; entradas desalineadas o con canales mal nombrados producen resultados incorrectos.
- Solo se ejecuta en Apple Silicon con MLX; no hay soporte documentado para CUDA ni para CPU genérica en este repositorio.
- Sesgos conocidos: no disponibles. Al ser un modelo entrenado con datos de la AutoPET II challenge, su generalización a otras poblaciones, trazadores o protocolos de adquisición no está documentada en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación, sin métricas publicadas en este repositorio.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el uso clínico queda excluido por la propia advertencia del autor.
- Los pesos son de terceros (MIC-DKFZ); conviene citar el paper original (arXiv:2309.13747) y el paper de MedMLX.
- El repositorio fija una revisión concreta para la descarga de pesos; cambios de revisión pueden alterar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-autopet-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-autopet-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper original (arXiv:2309.13747): https://arxiv.org/abs/2309.13747
- Pesos originales (Zenodo): https://zenodo.org/records/8362371
- Licencia: https://huggingface.co/MedMLX/nnunet-autopet-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/nnunet-autopet-mlx/blob/main/NOTICE
