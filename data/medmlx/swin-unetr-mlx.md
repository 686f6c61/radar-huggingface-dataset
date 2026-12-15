# MedMLX/swin-unetr-mlx

## Resumen

Swin UNETR MLX es un repositorio de inferencia que empaqueta el checkpoint `swin_unetr_btcv_segmentation` del consorcio MONAI para su ejecución nativa en Apple Silicon mediante el framework MLX. El modelo subyacente es Swin UNETR, una arquitectura híbrida transformer-U-Net diseñada para segmentación de imágenes médicas 3D, desarrollada originalmente por Yucheng Tang y coautores (arXiv:2111.14791). La tarea concreta es la segmentación de 13 órganos abdominales más el fondo en volúmenes de TC abdominal en formato NIfTI.

El valor de este repositorio no está en un modelo nuevo, sino en la portabilidad: permite ejecutar un modelo de segmentación médica 3D en hardware Apple Silicon (Metal) sin depender de CUDA ni de PyTorch, a través de un paquete Python (`swin-unetr-mlx`) y una CLI/MCP server de MedMLX. El repositorio ocupa 0,3 GB y está etiquetado como `inference: false` en la model card, aunque el README documenta el procedimiento de inferencia.

Es relevante para investigadores y desarrolladores que trabajan en imagen médica en entornos macOS y necesitan prototipar segmentación abdominal sin infraestructura GPU dedicada. La licencia es Apache-2.0 y el uso declarado es exclusivamente de investigación y educación, sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin UNETR (híbrido Swin Transformer + U-Net para segmentación 3D) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio MLX; el README indica descarga de pesos desde el repo con `hf download`) |

## Arquitectura y entrenamiento

Swin UNETR combina un encoder basado en Swin Transformer con un decoder tipo U-Net para segmentación volumétrica 3D. El método original (Tang et al., 2021) emplea preentrenamiento autosupervisado de Swin Transformers sobre imágenes médicas 3D y después fine-tuning para la tarea de segmentación. El checkpoint empaquetado aquí es el bundle `swin_unetr_btcv_segmentation` de MONAI, entrenado sobre el dataset BTCV (Beyond the Cranial Vault) para segmentar 13 órganos abdominales.

Este repositorio no entrena ni modifica los pesos: los repaqueta para MLX en Apple Silicon. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF/DPO (no aplica a un modelo de segmentación). La innovación técnica relevante es la ejecución nativa en Metal mediante MLX, con un paquete Python (`swin-unetr-mlx>=0.4.1`) y una CLI/MCP server de MedMLX.

## Capacidades

- Segmentación 3D de TC abdominal: entrada NIfTI, salida de 13 etiquetas de órganos más fondo.
- Procesamiento de volúmenes médicos 3D completos (no imágenes 2D aisladas).
- Ejecución nativa en Apple Silicon mediante Metal y MLX, sin CUDA.
- Integración con CLI de MedMLX (`medmlx run swin-unetr ...`) y con un MCP server.
- Uso como librería Python: `from swin_unetr_mlx import run`.
- Descarga de pesos desde Hugging Face con revisión fijada (`--revision b8895437...`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo de visión/segmentación.

## Casos de uso

- Prototipado de segmentación abdominal en macOS: investigadores que desarrollan en Apple Silicon pueden ejecutar el checkpoint BTCV sin configurar CUDA ni PyTorch, usando MLX y Metal para obtener máscaras de 13 órganos a partir de un NIfTI.
- Validación de pipelines de imagen médica: integrar `swin_unetr_mlx.run()` en notebooks o scripts de evaluación para comparar segmentaciones contra anotaciones de referencia en datasets de investigación.
- Preprocesado para estudios de volumetría: generar máscaras de órganos abdominales que alimenten cálculos de volumen o análisis morfológicos en proyectos de investigación y educación.
- Demostraciones y docencia: el repositorio incluye un GIF de demostración con TC axial y vista 3D rotatoria, útil para explicar segmentación volumétrica en cursos de imagen médica.
- Integración en flujos MCP: usar el MCP server de MedMLX para exponer la segmentación como herramienta invocable desde asistentes o agentes que operen sobre archivos NIfTI locales.
- Reproducibilidad de resultados MONAI en hardware Apple: ejecutar el mismo checkpoint BTCV en un entorno MLX para verificar coherencia de máscaras frente a la implementación original en PyTorch/MONAI.
- Evaluación comparativa de arquitecturas: servir como referencia de Swin UNETR en estudios que comparen métodos de segmentación 3D en un entorno controlado de Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,3 GB, lo que sugiere un modelo de tamaño moderado, pero no se especifica el consumo de memoria durante la inferencia 3D.
- GPU recomendadas: Apple Silicon con Metal (el repositorio está diseñado específicamente para Apple Silicon). No se indican modelos concretos de chip (M1, M2, M3, M4).
- Cabe en consumer GPU: sí, en Apple Silicon; no se documenta compatibilidad con GPU NVIDIA ni CUDA.
- Opciones de despliegue: paquete Python `swin-unetr-mlx>=0.4.1`, CLI de MedMLX (`medmlx run swin-unetr ...`), MCP server de MedMLX, y uso directo como librería (`from swin_unetr_mlx import run`). Requiere Python 3.13 y `uv`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/swin-unetr-mlx | Swin UNETR (MLX) | Segmentación TC abdominal 3D (13 órganos) | Apache-2.0 | Hugging Face, Apple Silicon |
| MONAI/swin_unetr_btcv_segmentation | Swin UNETR (PyTorch/MONAI) | Segmentación TC abdominal 3D (13 órganos) | Apache-2.0 | Hugging Face, MONAI model zoo |
| Otros modelos de segmentación abdominal 3D | no disponible | no disponible | no disponible | no disponible |

El modelo base `MONAI/swin_unetr_btcv_segmentation` es el equivalente directo en PyTorch/MONAI; este repositorio solo cambia el runtime a MLX. No se dispone en la información proporcionada de comparativas con otros modelos de segmentación abdominal 3D (por ejemplo, nnU-Net) ni de métricas de rendimiento.

## Limitaciones y advertencias

- Uso declarado exclusivamente para investigación y educación; no validado para uso clínico. No debe emplearse en diagnóstico ni en decisiones médicas.
- El repositorio está marcado con `inference: false` en la model card, aunque el README documenta el procedimiento de inferencia; conviene verificar el estado real del paquete antes de integrarlo en producción.
- Restringido a Apple Silicon y Metal; no hay soporte documentado para CUDA, GPU NVIDIA ni CPU genérica.
- Requiere Python 3.13 y el gestor `uv`; puede suponer fricción en entornos con versiones anteriores.
- Idioma declarado: inglés (`en`); no aplica en la práctica a una tarea de segmentación de imagen, pero limita la documentación y las etiquetas a ese idioma.
- No se documentan sesgos, tasas de alucinación ni métricas de precisión en la información disponible.
- La licencia Apache-2.0 permite uso comercial según los términos de la licencia, pero el autor restringe el uso a investigación y educación en la model card; conviene revisar el NOTICE y la licencia antes de cualquier despliegue comercial.
- Los pesos se descargan desde una revisión fijada (`b8895437...`); cambios en el repositorio podrían afectar la reproducibilidad si no se fija la revisión.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/swin-unetr-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/swin-unetr-mlx/tree/main
- Página del modelo: https://medmlx.org/models/swin-unetr-mlx/
- GitHub del repositorio: https://github.com/MedMLX/swin-unetr-mlx
- Documentación de ejecución: https://github.com/MedMLX/swin-unetr-mlx/blob/main/README.md#run
- CLI MedMLX: https://github.com/MedMLX/medmlx
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Paper original Swin UNETR: https://arxiv.org/abs/2111.14791
- Repositorio original MONAI model zoo: https://github.com/Project-MONAI/model-zoo
- Pesos originales MONAI: https://huggingface.co/MONAI/swin_unetr_btcv_segmentation/tree/e3e994c2b1438f84f431162a6b319f2819500c65
- Licencia: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/NOTICE
- Dataset AMOS22 (imagen de demostración): https://doi.org/10.5281/zenodo.7262581
