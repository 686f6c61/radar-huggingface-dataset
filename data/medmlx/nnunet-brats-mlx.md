# MedMLX/nnunet-brats-mlx

## Resumen

MedMLX/nnunet-brats-mlx es un repositorio de pesos del checkpoint BraTS de nnU-Net, reempaquetado por MedMLX para su ejecución nativa con MLX sobre Apple Silicon. El modelo original lo desarrollaron Gowtham Krishnan Murugesan, Jeff Van Oss y Diana McCrumb, y se entrenó con el framework nnU-Net de Fabian Isensee y colaboradores; MedMLX no lo entrena, solo adapta los pesos liberados en Zenodo (registro 11582627) al formato MLX.

Resuelve la segmentación de tumores cerebrales a partir de resonancia magnética multimodal: recibe las cuatro secuencias BraTS (T1, T1ce, T2 y FLAIR) en NIfTI y devuelve la máscara de segmentación de las regiones tumorales y el edema circundante. Su relevancia radica en que permite ejecutar inferencia médica de forma local en ordenadores con chip Apple (unified memory y Metal) sin depender de GPU NVIDIA ni de infraestructura en la nube, con un tamaño de repositorio de 0,6 GB.

Es un modelo de segmentación de imágenes (pipeline `image-segmentation`), no un modelo de lenguaje: no tiene ventana de contexto de tokens, capacidades generativas ni soporte multilingüe más allá del inglés en la documentación. Licencia CC-BY-4.0 y declarado para investigación y educación, sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (CNN U-Net configurada automáticamente), reempaquetada para MLX |
| Parametros totales | no disponible (el repositorio ocupa 0,6 GB, pero no se indica el número de parámetros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes; entra una RM 3D con sus cuatro canales) |
| Tipos de cuantizacion | no disponible (pesos en formato MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (documentación e idioma declarado) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos MLX descargables de Hugging Face (revisión fijada `c361d42c15d4623a59b0c1090ece1c5c462fe243`); no se detalla el sufijo de fichero |
| Entrada | Volúmenes NIfTI con claves `t1`, `t1ce`, `t2`, `flair`, todas en la misma rejilla de vóxeles |
| Salida | Máscara de segmentación de tumor cerebral (`result["outputs"]["mask"]`) |
| Librería / runtime | mlx (native-mlx), Python 3.13, Metal, Apple Silicon |
| Tarea | image-segmentation |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura base es nnU-Net, el framework de auto-configuración publicado por Isensee et al. (Nature Methods, 2021): una red convolutional de tipo U-Net cuyos hiperparámetros (preprocesado, resolución, profundidad, esquema de parches y aumentos de datos) se derivan automáticamente de la huella del dataset. El checkpoint está entrenado sobre BraTS2021 y espera las cuatro secuencias habituales de ese desafío: T1, T1ce, T2 y FLAIR, que deben aportarse como canales de un mismo volumen NIfTI alineado en la misma rejilla de vóxeles.

No se documentan en la información disponible el número de tokens-parche, la composición detallada del dataset de entrenamiento ni si hubo fases de ajuste adicional; el trabajo original de nnU-Net, y el del checkpoint BraTS, no detalla aquí estos extremos. La innovación propia de este repositorio no es arquitectónica sino de portabilidad: la traducción de los pesos originales a MLX para ejecutarse en GPU integradas de Apple mediante Metal, con descarga automática de pesos en una revisión fijada y una API `run(...)` de alto nivel. Tampoco se documentan técnicas de decodificación especulativa, atención lineal ni aceleraciones equivalentes, que no aplican a un modelo de segmentación de imágenes.

## Capacidades

- Segmentación de tumores cerebrales sobre RM multimodal con las secuencias T1, T1ce, T2 y FLAIR.
- Delimitación de regiones tumorales y del edema circundante (según la imagen de ejemplo de la model card).
- Procesamiento de volúmenes 3D en formato NIfTI.
- Ejecución local en Apple Silicon mediante MLX y Metal, con memoria unificada y sin GPU NVIDIA.
- Descarga gestionada de pesos desde Hugging Face en una revisión fijada.
- Uso vía CLI de MedMLX (`medmlx run nnunet-brats2021 ...`), servidor MCP, o paquete Python `nnunet-mlx` con la función `run(image_paths=..., output_dir=...)`.
- Soporte de integración programática: devuelve rutas de salida (`result["outputs"]["mask"]`).
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling, ni agentes, ni capacidades multilingües, ni modalidad de visión general (solo segmentación médica).

## Casos de uso

- Investigación académica en segmentación de tumores cerebrales: el modelo permite reproducir y comparar resultados sobre imágenes propias o de conjuntos públicos BraTS sin depender de clústeres con GPU NVIDIA, gracias a su ejecución en Apple Silicon.
- Evaluación de pipelines de preprocesado en laboratorio: al cargar cuatro volúmenes NIfTI desde un notebook o script de Python (`run(image_paths={...})`) se puede comprobar rápidamente si la rejilla de vóxeles y las secuencias son correctas antes de enviar datos a un flujo de experimentación mayor.
- Integración en herramientas de anotación con MCP: el servidor MCP de MedMLX permite exponer la segmentación a un agente o asistente local que, con permisos del investigador, lance segmentaciones desde una interfaz conversacional.
- Reproducción de experimentos publicados: al ser el checkpoint original de nnU-Net BraTS, sirve como línea base fiable para comparativas frente a otros métodos en trabajos de investigación que citen nnU-Net.
- Prototipado de aplicaciones médicas de escritorio: con un Mac Apple Silicon y la CLI `medmlx`, se puede montar una demo local que reciba un estudio de RM y devuelva la máscara para revisión manual por parte del investigador.
- Generación de máscaras para análisis volumétrico en estudios retrospectivos: la salida de segmentación permite medir volúmenes de tumor y edema en cohortes de investigación, siempre bajo revisión cualificada y con la advertencia de que no está validado clínicamente.
- Educación y formación en imagen médica: la model card y la ejecución local facilitan demostrar cómo funciona nnU-Net sobre RM cerebral en sesiones docentes sin infraestructura de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Apple Silicon obligatorio en la práctica: la librería MLX y la model card declaran Apple Silicon, Metal y Python 3.13, por lo que no hay soporte documentado para GPU NVIDIA ni CPU x86 en este repositorio.
- Tamaño de pesos: 0,6 GB de repositorio, por lo que encaja con holgura en la memoria unificada de cualquier Mac con chip M-series.
- VRAM/memoria unificada estimada para inferencia: no disponible (depende del tamaño del volumen NIfTI y del esquema de parches de nnU-Net); conviene reservar al menos varios GB adicionales al tamaño de los pesos para el volumen y las activaciones.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta en GPU integradas de Apple Silicon (M1 en adelante, presumiblemente); no está documentado para RTX 4090 ni similares.
- Opciones de despliegue documentadas: paquete `nnunet-mlx>=0.13.1` en un entorno virtual con Python 3.13 (`uv`), CLI de MedMLX (`uv tool install "medmlx[segment,mcp]"`) y servidor MCP; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de segmentación.
- Descarga de pesos: `hf download MedMLX/nnunet-brats-mlx --revision c361d42c15d4623a59b0c1090ece1c5c462fe243 --local-dir models`, o descarga automática en el primer uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Runtime / plataforma | Disponibilidad | Comentario |
|---|---|---|---|---|---|---|
| MedMLX/nnunet-brats-mlx | Segmentación 3D (nnU-Net BraTS) | T1, T1ce, T2, FLAIR (NIfTI) | CC-BY-4.0 | MLX sobre Apple Silicon | Hugging Face (0,6 GB) | Reempaquetado del checkpoint BraTS de nnU-Net para MLX |
| nnU-Net BraTS original (MIC-DKFZ / Zenodo 11582627) | Segmentación 3D (nnU-Net BraTS) | T1, T1ce, T2, FLAIR | Según el repositorio original (no detallada aquí) | PyTorch / GPU NVIDIA | Zenodo y GitHub | Fuente original de los pesos; misma calidad que este paquete |
| nnU-Net framework (MIC-DKFZ/nnUNet) | Framework de segmentación auto-configurable | Volúmenes NIfTI multicanales | Según el repositorio original | PyTorch | GitHub | Permite entrenar con otros datasets, no solo BraTS |
| Otros modelos de segmentación de tumores cerebrales (p. ej. variantes de U-Net o transformers) | Segmentación 3D | RM multimodal | Variable | Variable | Variable | No disponible en la información proporcionada; sin datos concretos para comparar |

## Limitaciones y advertencias

- No validado para uso clínico: la propia model card indica "For research and education. Not validated for clinical use." No debe usarse para diagnóstico ni decisiones terapéuticas.
- Riesgo de error de segmentación y de alucinación visual: como toda red convolucional, puede producir máscaras plausibles pero incorrectas en casos atípicos, artefactos de imagen o distribuciones distintas a BraTS; requiere revisión humana cualificada.
- Entrada estricta: exige las cuatro secuencias T1, T1ce, T2 y FLAIR alineadas en la misma rejilla de vóxeles; faltar una, reordenar canales o usar rejillas distintas provoca fallos o resultados inválidos.
- Plataforma restringida: solo Apple Silicon con MLX y Python 3.13; no hay soporte documentado en NVIDIA, x86 o ARM Linux.
- Licencia: CC-BY-4.0 obliga a atribuir autoría (Isensee et al. y los autores del checkpoint BraTS) y conservar el aviso; es compatible con uso comercial en términos de licencia, pero la advertencia clínica impide utilizar los resultados en entornos asistenciales sin validación adicional.
- Repositorio de terceros: MedMLX no entrena el modelo, solo repaqueta pesos ajenos; los problemas o mejoras deben reportarse contra el proyecto original o MedMLX, y la corresponsabilidad sobre el comportamiento del modelo recae en el checkpoint original.
- Idioma limitado al inglés en la documentación y metadatos; el modelo en sí no procesa texto, así que no hay capacidades multilingües que evaluar.
- Sin cuantizaciones oficiales documentadas: el uso de tamaños reducidos o menor precisión no está avalado por la model card.

## Enlaces

- Repositorio del modelo: https://huggingface.co/MedMLX/nnunet-brats-mlx
- Ficheros del repositorio: https://huggingface.co/MedMLX/nnunet-brats-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/NOTICE
- Revisión de pesos fijada: https://huggingface.co/MedMLX/nnunet-brats-mlx/tree/c361d42c15d4623a59b0c1090ece1c5c462fe243
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Documentación de ejecución: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- Repositorio GitHub de MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- Artículo MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Artículo nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Artículo nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Pesos originales en Zenodo: https://zenodo.org/records/11582627
