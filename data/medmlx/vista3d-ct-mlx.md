# MedMLX/vista3d-ct-mlx

## Resumen

`MedMLX/vista3d-ct-mlx` es un reempaquetado en formato MLX de los pesos de VISTA-3D, un modelo fundacional de segmentacion de imagenes medicas 3D desarrollado originalmente por Yufan He y coautores en NVIDIA. MedMLX se limita a adaptar los pesos liberados en `nvidia/NV-Segment-CT` para su ejecucion nativa en Apple Silicon (Metal), de modo que puedan usarse en Mac sin GPU dedicada. El modelo resuelve la segmentacion automatica de volumenes completos de tomografia computarizada (TC) en NIfTI, produciendo mascaras anatomicas de clases seleccionables o de todas las clases a la vez.

Su relevancia practica radica en que traslada un modelo de segmentacion medica de referencia a un entorno de escritorio: con el CLI de MedMLX o el paquete `mlx-segment-ct` basta un comando para obtener la segmentacion de un estudio CT, y el repositorio ocupa unicamente 0,9 GB. El modelo tiene un unico idioma declarado (ingles) y su licencia es la NVIDIA Open Model License, orientada a investigacion y educacion. La model card indica explicitamente que no esta validado para uso clinico.

El modelo original VISTA-3D se publico junto al articulo arXiv:2406.05285 y fue presentado en CVPR 2025. Esta ficha recoge la informacion disponible sobre el reempaquetado, sin datos adicionales de arquitectura o entrenamiento que la model card no detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentacion 3D (VISTA-3D); detalles de arquitectura no disponibles en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Open Model License (`other` / `nvidia-open-model`) |
| Formato de pesos | pesos MLX (libreria `mlx`), descargables por revision fija; tamano del repositorio 0,9 GB |

Datos adicionales de la ficha de Hugging Face: pipeline `image-segmentation`, tarea `image-segmentation`, modelo base `nvidia/NV-Segment-CT` (`finetune`), autor `MedMLX`, creado el 2026-10-13, actualizado el 2026-12-24, 135 descargas y 1 like.

## Arquitectura y entrenamiento

VISTA3D se presenta en su articulo original como un modelo fundacional unificado para segmentacion en imagen medica 3D. La model card de este reempaquetado no describe la arquitectura interna, el numero de parametros, la composicion del dataset ni el proceso de entrenamiento; toda esa informacion corresponde al articulo arXiv:2406.05285 y al repositorio original `NVIDIA-Medtech/NV-Segment-CTMR`, que el autor enlaza como fuente.

El trabajo de MedMLX es de portabilidad, no de entrenamiento: se reempaquetan los pesos publicados de `nvidia/NV-Segment-CT` (revision concreta `afb51518689f71e6abb367ee6301b2cd0225c66a`) para ejecutarse con MLX sobre Metal en Apple Silicon. La model card marca `inference: false` y no documenta innovaciones tecnicas propias mas alla de la conversion a MLX.

## Capacidades

- Segmentacion automatica de volumenes completos de TC en formato NIfTI (`ct.nii.gz`), con salida de mascara anatomica.
- Modo sin prompts: segmenta todas las clases disponibles del modelo.
- Seleccion de clases mediante prompt textual de etiquetas, por ejemplo `classes="liver, spleen"`.
- Generacion de mascaras 3D de anatomia prevista, segun la captura de ejemplo de la model card.
- Ejecucion nativa en Apple Silicon mediante Metal y Python 3.13.
- Integracion por CLI (`medmlx run mlx-segment-ct ...`) y por API de Python (`mlx_segment_ct.run`).
- Servidor MCP disponible a traves del extra `medmlx[segment,mcp]`.
- Capacidades de vision en lenguaje natural, tool calling, generacion de texto, razonamiento o multilingue: no disponibles (el modelo es exclusivamente de imagen).

## Casos de uso

- Segmentacion de organos en investigacion radiologica: procesar series de TC en NIfTI y obtener mascaras por clase (por ejemplo, higado o bazo) para analisis volumetrico en estudios academicos.
- Prototipado de pipelines de imagen medica en equipos Mac: usar la ejecucion nativa en Apple Silicon para probar segmentacion sin GPU dedicada antes de mover el flujo a infraestructura NVIDIA.
- Docencia en imagen medica: demostrar segmentacion 3D automatica en aula o laboratorio sobre ordenadores de sobremesa de Apple, con una instalacion de un solo comando via `uv`.
- Preprocesamiento para flujos de anotacion: generar mascaras iniciales sobre volumenes CT que luego revisen anotadores expertos, reduciendo el trabajo manual en herramientas de anotacion.
- Integracion en agentes o asistentes mediante MCP: exponer la segmentacion como herramienta consumible por un servidor MCP en un entorno local de investigacion.
- Validacion comparativa de metodos: ejecutar VISTA-3D en MLX y contrastarlo con ejecuciones alternativas para estudiar diferencias de salida entre backends.
- Analisis cuantitativo de volumen: extraer mascaras de clases concretas (`classes=...`) para calcular volumenes por region en estudios retrospectivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio de pesos ocupa 0,9 GB; la memoria necesaria en inferencia no esta documentada.
- Plataforma objetivo: Apple Silicon con Metal y Python 3.13. La model card no menciona soporte para GPU CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para esta version MLX; el modelo base `nvidia/NV-Segment-CT` es la referencia para entornos NVIDIA.
- Despliegue: MLX via `mlx-segment-ct>=0.6.0`, CLI y servidor MCP de MedMLX (`medmlx[segment,mcp]`); vLLM, llama.cpp, Ollama y TGI no aplican a este formato de modelo de imagen.
- Latencia y throughput: no disponibles.
- Descarga de pesos: `hf download MedMLX/vista3d-ct-mlx --revision cafcdc6e05973bb49f307f1f3d183dee15d3d626 --local-dir models`, con carga posterior mediante `weights_path="models"`.

## Comparativa con modelos similares

| Modelo | Tipo | Plataforma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `MedMLX/vista3d-ct-mlx` | Reempaquetado MLX de VISTA-3D | Apple Silicon (Metal) | NVIDIA Open Model License | Hugging Face, 0,9 GB | Conversion de `nvidia/NV-Segment-CT` para MLX |
| `nvidia/NV-Segment-CT` | Modelo original | Entorno NVIDIA | NVIDIA Open Model License | Hugging Face | Pesos y entrenamiento originales |
| Otros modelos de segmentacion 3D de imagen medica | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- No validado para uso clinico: la model card lo restringe a investigacion y educacion. No debe usarse en decision clinica.
- Licencia NVIDIA Open Model License: para este repositorio se declara uso en investigacion y educacion; conviene revisar el texto completo de la licencia y el archivo NOTICE antes de cualquier uso comercial.
- Modelo base y propiedad intelectual de NVIDIA: los pesos, el metodo y el entrenamiento son de Yufan He y coautores en NVIDIA; MedMLX solo reempaqueta. Se recomienda citar el articulo original y el de MedMLX.
- Idioma declarado: ingles (`en`). No se documenta soporte de otros idiomas para los prompts de clase.
- Segmentacion limitada a TC: la model card describe entrada 3D CT en NIfTI; no se documentan otras modalidades.
- Riesgo de alucinacion o segmentaciones erroneas: no hay datos de evaluacion publicados en la model card para valorar fiabilidad cuantitativa.
- Revision fija de pesos: las instrucciones fijan `cafcdc6e05973bb49f307f1f3d183dee15d3d626`; versiones posteriores pueden cambiar el comportamiento.
- Dependencia de Apple Silicon y Python 3.13: no hay ruta documentada para Linux o Windows en este reempaquetado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/vista3d-ct-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/vista3d-ct-mlx/tree/main
- Licencia (copia en el repositorio): https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/NOTICE
- Pagina del modelo en MedMLX: https://medmlx.org/models/mlx-segment-ct/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/mlx-segment-ct
- Documentacion de ejecucion (README): https://github.com/MedMLX/mlx-segment-ct/blob/main/README.md#run
- Repositorio original de NVIDIA: https://github.com/NVIDIA-Medtech/NV-Segment-CTMR
- Articulo original VISTA3D: https://arxiv.org/abs/2406.05285
- DOI del articulo CVPR: https://doi.org/10.1109/CVPR52734.2025.01943
- Pesos originales: https://huggingface.co/nvidia/NV-Segment-CT/tree/afb51518689f71e6abb367ee6301b2cd0225c66a
- Articulo MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Articulo MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
