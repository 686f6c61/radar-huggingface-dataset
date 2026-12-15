# MedMLX/nnunet-autopet-mlx

## Resumen

`MedMLX/nnunet-autopet-mlx` es un repositorio que redistribuye los pesos del checkpoint autoPET II de nnU-Net, originalmente desarrollado por Fabian Isensee y Klaus H. Maier-Hein (MIC-DKFZ), adaptados para ejecutarse de forma nativa sobre Apple Silicon mediante el framework MLX. El modelo realiza segmentación de lesiones tumorales a partir de volúmenes emparejados de TC (CT) y PET con FDG (SUV) en formato NIfTI, una tarea clásica de imagen médica multimodal.

La relevancia de este repositorio radica en que permite ejecutar inferencia de un modelo de segmentación médica 3D de gran tamaño (repo de 2,0 GB) en hardware de consumo de Apple (chips M-series con Metal), sin necesidad de GPU NVIDIA ni de infraestructura en la nube. No es un modelo de lenguaje: es un modelo de segmentación de imágenes médicas, por lo que las secciones habituales sobre razonamiento, tool calling o generación de texto no aplican y se marcan como no disponibles cuando corresponda.

El modelo se distribuye bajo licencia CC-BY-4.0, está etiquetado como `research` y explícitamente no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional 3D, configuracion autoPET II) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo MLX) |
| Idiomas soportados | en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | MLX nativo (repo de 2,0 GB); pesos originales en Zenodo 8362371 |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, una red neuronal convolucional 3D diseñada para segmentación de imágenes médicas. El checkpoint concreto corresponde a la solución de la AutoPET II challenge, en la que Isensee y Maier-Hein ajustaron el plan JSON de nnU-Net sin escribir código nuevo, según el paper "Look Ma, no code: fine tuning nnU-Net for the AutoPET II challenge by only adjusting its JSON plans" (arXiv:2309.13747).

La entrada son dos canales volumétricos: TC y PET con valores SUV (Standardized Uptake Value), alineados espacialmente. La salida es una máscara de segmentación de lesiones tumorales. No se dispone de información sobre número de tokens, composición del dataset ni técnicas de RLHF/DPO, ya que no aplica a un modelo de segmentación. Tampoco se detalla en la información proporcionada el número exacto de parámetros ni la arquitectura interna capa a capa.

## Capacidades

- Segmentación de lesiones tumorales a partir de volúmenes emparejados de TC y PET (FDG SUV) en formato NIfTI.
- Procesamiento de imágenes médicas 3D multicanal (dos canales de entrada: CT y PET).
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin CUDA.
- Integración con la CLI de MedMLX y con un servidor MCP (`medmlx[segment,mcp]`).
- Uso programático mediante Python (`nnunet_mlx.named_models.autopet.run`).
- No soporta generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es un modelo de segmentación de imágenes.

## Casos de uso

- Investigación en oncología: segmentación automática de lesiones en estudios FDG PET/CT para cuantificar carga tumoral en cohortes de investigación, aprovechando la ventana de contexto volumétrico completo de la red 3D.
- Análisis retrospectivo de datasets públicos: procesamiento por lotes de volúmenes NIfTI en equipos Apple Silicon para generar máscaras de referencia en estudios de reproducibilidad.
- Prototipado de pipelines de imagen médica: validación de flujos de preprocesado (alineamiento CT/PET, normalización SUV) antes de escalar a infraestructura clínica.
- Educación y formación: ejecución local en portátiles Mac para demostrar el funcionamiento de nnU-Net en casos de ejemplo sin depender de servidores.
- Integración en herramientas MCP: uso del servidor MCP de MedMLX para exponer la segmentación como herramienta invocable desde agentes o asistentes de investigación.
- Evaluación comparativa de hardware: medición de latencia y throughput de inferencia MLX frente a implementaciones CUDA en el mismo checkpoint.
- Desarrollo de aplicaciones de escritorio para radiología experimental: incorporación de segmentación on-device en prototipos para macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de pesos ocupa 2,0 GB, por lo que la memoria unificada necesaria será superior durante la inferencia 3D.
- GPU recomendadas: Apple Silicon (M-series) con Metal; el modelo está empaquetado específicamente para MLX y no para CUDA.
- Cabe en hardware de consumo Apple: sí, en equipos con memoria unificada suficiente (no se especifica el mínimo exacto).
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run nnunet-autopet`), paquete `nnunet-mlx>=0.11.0`, servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/nnunet-autopet-mlx | nnU-Net autoPET II en MLX | no aplica (volumen 3D) | CC-BY-4.0 | Hugging Face, MLX |
| nnU-Net autoPET II original (MIC-DKFZ) | nnU-Net autoPET II en PyTorch/CUDA | no aplica | según repositorio original | GitHub MIC-DKFZ, Zenodo 8362371 |
| Otros modelos de segmentación PET/CT | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al checkpoint original de MIC-DKFZ: mismos pesos, distinto runtime (MLX/Apple Silicon frente a PyTorch/CUDA). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos/negativos en la segmentación de lesiones.
- Limitaciones de idioma: el modelo está etiquetado solo para inglés (`en`), aunque al ser un modelo de imagen el idioma es poco relevante.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero la model card restringe el uso a investigación y educación y lo desaconseja para clínica.
- Requiere volúmenes CT y PET alineados y en formato NIfTI; errores de alineamiento degradarán la segmentación.
- Dependencia de Apple Silicon y MLX: no ejecutable en GPU NVIDIA sin adaptación.
- El repositorio es un repackaging de pesos ajenos; la responsabilidad científica recae en el trabajo original de MIC-DKFZ.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-autopet-mlx
- Pagina del modelo MedMLX: https://medmlx.org/models/nnunet-mlx/
- GitHub MedMLX nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub MedMLX CLI: https://github.com/MedMLX/medmlx
- Repositorio original MIC-DKFZ/nnUNet: https://github.com/MIC-DKFZ/nnUNet
- Paper original (arXiv:2309.13747): https://arxiv.org/abs/2309.13747
- Pesos originales (Zenodo 8362371): https://zenodo.org/records/8362371
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-autopet-mlx/tree/main
