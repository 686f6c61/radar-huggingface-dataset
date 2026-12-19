# MedMLX/nnunet-brats-mlx

## Resumen

nnunet-brats-mlx es un repositorio de Hugging Face que empaqueta los pesos del checkpoint BraTS de nnU-Net para su ejecución nativa en MLX sobre Apple Silicon. El modelo original, desarrollado por Fabian Isensee y coautores (MIC-DKFZ), es un framework de segmentación de imágenes biomédicas auto-configurable; el checkpoint BraTS concreto fue entrenado por Gowtham Krishnan Murugesan, Jeff Van Oss y Diana McCrumb. El repositorio MedMLX no entrena un modelo nuevo: redistribuye los pesos publicados en Zenodo (registro 11582627) en un formato compatible con MLX.

La tarea resuelta es la segmentación de tumores cerebrales a partir de cuatro secuencias de resonancia magnética (T1, T1ce, T2 y FLAIR) en formato NIfTI. Es relevante porque permite ejecutar un modelo de segmentación médica de referencia en hardware de consumo Apple (Metal), sin depender de GPU NVIDIA ni de infraestructura en la nube, lo que facilita la investigación y la educación en imagen médica en equipos locales.

El repositorio ocupa 0,6 GB, declara licencia CC-BY-4.0, idioma inglés y pipeline `image-segmentation`. No es un modelo de lenguaje: es una red convolucional de segmentación 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional 3D auto-configurable para segmentación biomédica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato MLX; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | MLX (repositorio de 0,6 GB; pesos originales de nnU-Net en Zenodo 11582627) |

## Arquitectura y entrenamiento

nnU-Net es un framework de segmentación que configura automáticamente el pipeline (preprocesado, arquitectura, entrenamiento e inferencia) a partir de las propiedades del dataset. La arquitectura subyacente es una U-Net convolucional 3D con normalización por instancia y entrenamiento con aumento de datos; el checkpoint BraTS está entrenado para segmentar regiones tumorales y edema a partir de cuatro canales de entrada (T1, T1ce, T2, FLAIR).

El repositorio MedMLX no aporta detalles sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO (no aplica a un modelo de segmentación). La innovación técnica del repositorio es la portabilidad: reempaqueta los pesos originales de nnU-Net para ejecutarse con MLX en Apple Silicon vía Metal, con Python 3.13. No se documentan técnicas como decodificación especulativa ni atención lineal, por no ser aplicables.

## Capacidades

- Segmentación de tumores cerebrales en MRI a partir de cuatro secuencias (T1, T1ce, T2, FLAIR) en NIfTI.
- Entrada multimodal por canales: las cuatro volúmenes deben compartir la misma rejilla de vóxeles.
- Salida de máscara de segmentación en NIfTI.
- Ejecución local en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y con un servidor MCP.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües (no aplica).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Investigación en neurooncología: segmentar volúmenes BraTS en un Mac para prototipar pipelines de análisis de tumores sin GPU NVIDIA, aprovechando la ejecución nativa en Metal.
- Educación y docencia en imagen médica: ejecutar el modelo en aulas con equipos Apple para mostrar segmentación 3D real sin infraestructura en la nube.
- Validación de preprocesados: comprobar que las cuatro secuencias están alineadas en la misma rejilla de vóxeles antes de entrenar o evaluar otros modelos.
- Integración en flujos MCP: usar el servidor MCP de MedMLX para exponer la segmentación como herramienta en asistentes locales que procesen estudios de imagen.
- Benchmarking local de modelos de segmentación: comparar resultados del checkpoint BraTS frente a otros modelos en el mismo hardware Apple.
- Prototipado de herramientas clínicas de apoyo (no diagnóstico): generar máscaras para revisión por especialistas en entornos de investigación, con la advertencia de que no está validado para uso clínico.
- Automatización de experimentos reproducibles: fijar una revisión concreta del repositorio (`c361d42c...`) y descargar los pesos para garantizar reproducibilidad en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no documenta consumo de memoria; el tamaño del repo es de 0,6 GB).
- GPU recomendadas: Apple Silicon con Metal (requisito explícito del repositorio). No se documentan GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon; no se especifican modelos concretos (M1, M2, M3, M4) ni requisitos mínimos de memoria unificada.
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run nnunet-brats2021 ...`), paquete `nnunet-mlx>=0.12.0` y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-brats-mlx (este) | nnU-Net BraTS en MLX | no disponible | no aplica | CC-BY-4.0 | Hugging Face, Apple Silicon |
| nnU-Net BraTS original (MIC-DKFZ) | nnU-Net BraTS | no disponible | no aplica | según repositorio original | Zenodo 11582627, PyTorch |
| Otros modelos de segmentación BraTS | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: el propio autor indica que es para investigación y educación.
- Requiere las cuatro secuencias MRI alineadas en la misma rejilla de vóxeles; entradas mal alineadas producen resultados incorrectos.
- Dependencia exclusiva de Apple Silicon y Metal; no se documenta soporte para CUDA ni CPU genérica.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el aviso de "no validado para uso clínico" debe respetarse.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de segmentaciones erróneas en casos fuera de distribución.
- No se documentan sesgos conocidos, límites de idioma (solo etiqueta `en`) ni restricciones adicionales más allá de la licencia.
- El repositorio es un reempaquetado: la precisión depende íntegramente de los pesos originales de nnU-Net.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-brats-mlx
- Página del modelo MedMLX: https://medmlx.org/models/nnunet-mlx/
- GitHub MedMLX nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub MedMLX CLI/MCP: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Pesos originales (Zenodo): https://zenodo.org/records/11582627
- Paper nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Paper nnU-Net (Nature Methods): https://doi.org/10.1038/s41592-020-01008-z
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-brats-mlx/tree/main
