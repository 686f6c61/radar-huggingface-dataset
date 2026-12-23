# MedMLX/swin-unetr-mlx

## Resumen

SwinUNETR MLX es un repositorio de inferencia para segmentación de órganos abdominales en TC 3D, que empaqueta el checkpoint `swin_unetr_btcv_segmentation` del consorcio MONAI para su ejecución nativa en Apple Silicon mediante la librería MLX. No es un modelo de lenguaje ni un modelo generativo: es una red de segmentación semántica 3D basada en Swin Transformer con arquitectura en U (Swin UNETR), desarrollada originalmente por Yucheng Tang y coautores (arXiv:2111.14791) y publicada como bundle en el model zoo de MONAI.

El modelo toma volúmenes de TC abdominal en formato NIfTI y produce una máscara con 13 etiquetas de órganos más fondo. La aportación de este repositorio, mantenido por MedMLX, no es el entrenamiento del modelo sino su repaquetado para MLX, con pesos descargables desde Hugging Face y una CLI y servidor MCP asociados, de modo que la inferencia se ejecuta en GPU integrada de Apple (Metal) sin dependencias de CUDA.

Su relevancia radica en que permite ejecutar segmentación médica 3D en equipos de sobremesa y portátiles Mac, un escenario históricamente limitado a estaciones con GPU NVIDIA. El tamaño del repositorio es de 0,3 GB, lo que refleja unos pesos de escala moderada compatibles con memoria unificada de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin UNETR (encoder Swin Transformer jerárquico con decoder en U y conexiones de salto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en el formato nativo de MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos MLX (repositorio de 0,3 GB); entrada y salida en NIfTI |

## Arquitectura y entrenamiento

Swin UNETR combina un encoder de Swin Transformer, que procesa el volumen 3D mediante ventanas desplazadas y atención jerárquica, con un decoder convolucional en forma de U que reconstruye la resolución espacial mediante conexiones de salto. El método original se describe en "Self-Supervised Pre-Training of Swin Transformers for 3D Medical Image Analysis" (Tang et al., 2021), donde el preentrenamiento auto-supervisado sobre volúmenes médicos 3D precede al ajuste fino para segmentación.

El checkpoint empaquetado aquí es el bundle `swin_unetr_btcv_segmentation` de MONAI, entrenado sobre el dataset BTCV (Beyond the Cranial Vault) para segmentación abdominal multi-órgano. No se documentan en la información disponible el número de tokens o volúmenes de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de refuerzo o preferencia (RLHF/DPO), algo por otra parte poco habitual en modelos de segmentación. La innovación técnica relevante en este repositorio es la portabilidad: los pesos se ejecutan con MLX sobre Metal en Apple Silicon, con descarga fijada a una revisión concreta del repositorio.

## Capacidades

- Segmentación semántica 3D de TC abdominal: genera máscaras con 13 etiquetas de órganos más la clase de fondo.
- Procesamiento de volúmenes en formato NIfTI como entrada y salida de máscara segmentada.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin CUDA.
- Integración con CLI (`medmlx run`) y con servidor MCP para orquestación desde agentes o herramientas.
- Uso como paquete Python independiente (`swin_unetr_mlx.run`) con API programática.
- No soporta generación de texto, razonamiento, código, tool calling genérico ni capacidades multilingües: es exclusivamente un modelo de imagen.

## Casos de uso

- Investigación en imagen médica: ejecución reproducible de un baseline publicado (Swin UNETR sobre BTCV) en un Mac para experimentos de segmentación abdominal sin depender de infraestructura CUDA.
- Docencia y formación: demostración en aula o laboratorio de segmentación 3D de órganos con volúmenes públicos, usando la CLI y la visualización incluida en la model card.
- Prototipado de pipelines de radiómica: extracción de máscaras de órganos como paso previo al cálculo de características cuantitativas en estudios de investigación.
- Validación de preprocesado: comprobar que la cadena de carga NIfTI, reorientación y remuestreo produce máscaras coherentes antes de escalar a un clúster.
- Integración en herramientas asistidas por agentes: el servidor MCP permite exponer la segmentación como herramienta invocable desde un asistente local que organice flujos de análisis de imágenes.
- Benchmarking de portabilidad: comparar tiempos de inferencia en Apple Silicon frente a la implementación original de MONAI en GPU NVIDIA para evaluar el coste de la traducción a MLX.
- Desarrollo de aplicaciones de escritorio: incorporar segmentación abdominal en una app local para Mac dirigida a investigadores, con pesos descargados bajo demanda desde Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (Dice, Hausdorff, etc.) del checkpoint empaquetado ni comparativas de latencia en Apple Silicon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 0,3 GB, por lo que la huella de memoria es moderada y compatible con memoria unificada de equipos Apple Silicon de gama media.
- GPU recomendadas: Apple Silicon con soporte Metal (serie M). No se documentan requisitos para GPU NVIDIA porque el paquete es específico de MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no aplica a GPU de consumo NVIDIA en esta implementación.
- Opciones de despliegue: paquete `swin-unetr-mlx` (Python 3.13), CLI de MedMLX con extra `segment,mcp`, servidor MCP, y descarga de pesos con `huggingface-hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwinUNETR MLX (este) | Segmentación 3D TC abdominal, port MLX | no disponible | no aplica | Apache-2.0 | Hugging Face (MedMLX), pesos MLX |
| MONAI `swin_unetr_btcv_segmentation` | Segmentación 3D TC abdominal, original | no disponible | no aplica | Apache-2.0 | Hugging Face (MONAI), pesos PyTorch |
| Otros segmentadores 3D de MONAI (p. ej. nnU-Net, SegResNet) | Segmentación 3D médica | no disponible | no aplica | según bundle | model zoo de MONAI |

La diferencia principal frente al checkpoint original de MONAI es el runtime: este repositorio ejecuta en MLX/Apple Silicon, mientras que el original está orientado a PyTorch y GPU NVIDIA. No se dispone de datos comparativos de precisión o velocidad entre ambos en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la propia model card indica que es para investigación y educación. No debe emplearse en diagnóstico ni en decisiones médicas.
- Dominio restringido: entrenado para TC abdominal con las 13 etiquetas de BTCV; su comportamiento fuera de ese dominio (otras modalidades, regiones anatómicas o protocolos de adquisición) no está garantizado.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la segmentación: no se documentan métricas de error ni curvas de rendimiento por órgano.
- Dependencia de plataforma: requiere Apple Silicon con Metal y Python 3.13; no es ejecutable en Linux/Windows con GPU NVIDIA en esta implementación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de no validación clínica limita su uso en productos sanitarios regulados.
- Los pesos se descargan fijados a una revisión concreta; conviene verificar la integridad y la revisión al desplegar.
- No se documentan sesgos específicos del dataset BTCV en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MedMLX/swin-unetr-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/swin-unetr-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub del paquete: https://github.com/MedMLX/swin-unetr-mlx
- GitHub de la CLI y servidor MCP: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/swin-unetr-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Paper original de Swin UNETR: https://arxiv.org/abs/2111.14791
- Repositorio original de MONAI model zoo: https://github.com/Project-MONAI/model-zoo
- Pesos originales de MONAI: https://huggingface.co/MONAI/swin_unetr_btcv_segmentation/tree/e3e994c2b1438f84f431162a6b319f2819500c65
- Dataset AMOS22 citado en la visualización: https://doi.org/10.5281/zenodo.7262581
- Licencia: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/NOTICE
