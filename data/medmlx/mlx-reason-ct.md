# MedMLX/MLX-Reason-CT

## Resumen

MLX-Reason-CT es un paquete de pesos en formato MLX del modelo NV-Reason-CT, un modelo de lenguaje y vision (VLM) de 3D desarrollado originalmente por Andriy Myronenko y coautores en NVIDIA, y republicado por MedMLX para su ejecucion nativa en Apple Silicon. El modelo esta especializado en analisis de tomografias computarizadas (CT) de torax y abdomen en 3D, con capacidad de generar informes radiologicos y responder preguntas sobre las imagenes. La arquitectura subyacente es de tipo transformer adaptada a vision-lenguaje 3D, con soporte de razonamiento en cadena (etiquetas think) y entrada de imagenes medicas en formato NIfTI.

El repositorio MedMLX/MLX-Reason-CT no entrena un modelo nuevo: empaqueta los pesos liberados por NVIDIA (nvidia/NV-Reason-CT) en precision fp32 para MLX, con un bundle de 17,4 GB en disco y un pico de memoria de aproximadamente 12,5 GB durante la generacion de un informe de torax o abdomen. Es relevante porque permite ejecutar un VLM medico 3D de forma local en hardware Apple Silicon, sin depender de GPU NVIDIA ni de servicios en la nube, lo que facilita la investigacion y la educacion en imagen medica con soberania de datos.

La licencia es OpenMDW-1.1 y los idiomas soportados se limitan al ingles. El modelo no esta validado para uso clinico y se distribuye exclusivamente para investigacion y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje 3D (VLM 3D) para analisis de CT; arquitectura base no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (empaquetado en MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | MLX (nativo, libreria mlx); bundle de 17,4 GB en disco |
| Pipeline | image-text-to-text |
| Entrada | CT 3D de torax o abdomen en formato NIfTI (.nii.gz) |
| Salida | Informes radiologicos y respuestas a preguntas |
| Modelo base | nvidia/NV-Reason-CT |
| Libreria | mlx |
| Tamano del repo | 17,4 GB |

## Arquitectura y entrenamiento

MLX-Reason-CT hereda la arquitectura y el entrenamiento de NV-Reason-CT, un modelo de vision-lenguaje 3D disenado para analisis de CT. La informacion disponible no detalla el numero de parametros, la composicion del dataset de entrenamiento ni el numero de tokens utilizados; estos datos deben consultarse en el paper original (arXiv:2609.27511) y en el repositorio de NVIDIA. El modelo soporta razonamiento en cadena mediante etiquetas think, lo que indica un entrenamiento orientado a tareas de razonamiento visual y generacion de informes estructurados.

El trabajo de MedMLX consiste exclusivamente en la conversion y el empaquetado de los pesos originales a MLX en fp32 para ejecucion nativa en Apple Silicon con Metal. No se documenta un reentrenamiento ni un ajuste fino adicional por parte de MedMLX; el modelo base declarado es nvidia/NV-Reason-CT con tipo de relacion finetune. La innovacion tecnica destacable es la adaptacion de un VLM 3D medico a un runtime local en Apple Silicon, con un pico de memoria de aproximadamente 12,5 GB para inferencia sobre CT de torax o abdomen.

## Capacidades

- Generacion de informes radiologicos a partir de CT 3D de torax y abdomen en formato NIfTI.
- Respuesta a preguntas sobre la imagen medica mediante el parametro `prompt`.
- Razonamiento visual en cadena (etiquetas think) para tareas de analisis de imagen.
- Soporte de dos regiones anatomicas configurables: torax (por defecto) y abdomen (`anatomy_region="abdomen"`).
- Procesamiento de imagenes medicas 3D como entrada multimodal (image-text-to-text).
- Ejecucion local en Apple Silicon mediante MLX y Metal, con Python 3.13.
- Integracion con CLI y servidor MCP de MedMLX para flujos automatizados.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Generacion automatizada de informes de CT de torax en investigacion: el modelo recibe un archivo `ct.nii.gz` y escribe el informe en `report/report.txt`, lo que permite procesar cohortes de estudios en un entorno local sin enviar datos a la nube.
- Preguntas y respuestas sobre hallazgos radiologicos: pasando un `prompt` especifico, el modelo responde consultas sobre la imagen, util para prototipos de asistencia a radiologos en entornos academicos.
- Analisis de CT abdominal: con `anatomy_region="abdomen"`, el modelo se adapta a estudios abdominales para generar descripciones y responder preguntas sobre organos y hallazgos.
- Investigacion en imagen medica con soberania de datos: al ejecutarse en Apple Silicon con MLX, los estudios permanecen en el equipo del investigador, lo que facilita el cumplimiento de requisitos de privacidad en proyectos de investigacion.
- Educacion y formacion radiologica: el modelo puede generar descripciones de casos de CT para materiales docentes y simulaciones de lectura de estudios.
- Integracion en pipelines de investigacion via MCP: el servidor MCP de MedMLX permite invocar el modelo desde agentes y herramientas automatizadas para procesar lotes de estudios.
- Prototipado de herramientas de soporte a la decision: aunque no validado clinicamente, sirve para explorar interfaces de generacion de informes y QA sobre CT en fases tempranas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas radiologicas; para datos de evaluacion debe consultarse el paper original de NV-Reason-CT (arXiv:2609.27511).

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 12,5 GB de pico en MLX para un informe de torax o abdomen; se recomienda margen adicional para preprocesamiento, macOS y otras aplicaciones.
- Tamano en disco: 17,4 GB para el bundle de pesos en fp32.
- Hardware objetivo: Apple Silicon con Metal (Mac con chip M-series); no se documenta soporte para GPU NVIDIA en este repositorio.
- GPU recomendadas: no disponible para este empaquetado; el modelo base nvidia/NV-Reason-CT puede consultarse en su repositorio para requisitos en GPU NVIDIA.
- Cabe en consumer GPU: no aplica a este empaquetado, que esta orientado a Apple Silicon; el requisito de memoria unificada de ~12,5 GB encaja en Mac con 16 GB o mas, con margen recomendado de 24 GB o superior.
- Opciones de despliegue: CLI de MedMLX (`medmlx run mlx-reason-ct ...`), paquete Python `mlx-reason-ct`, y servidor MCP de MedMLX. Los ejemplos de `mlx-vlm` y `mlx-lm` del Hub no pueden cargar este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLX-Reason-CT | no disponible | no disponible | CT 3D NIfTI (torax/abdomen) | OpenMDW-1.1 | Hugging Face (MLX, Apple Silicon) |
| nvidia/NV-Reason-CT | no disponible | no disponible | CT 3D NIfTI | OpenMDW-1.1 | Hugging Face (pesos originales NVIDIA) |
| Otros VLM medicos 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original de NVIDIA, del que este repositorio es un repackaging en MLX. No se dispone de datos de otros VLM medicos 3D comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No validado para uso clinico: el modelo esta destinado exclusivamente a investigacion y educacion; no debe usarse en diagnostico ni en decisiones clinicas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones o hallazgos inexistentes en la imagen; requiere supervision humana en cualquier uso de investigacion.
- Idioma: solo soporta ingles, lo que limita su uso directo en entornos en castellano.
- Region anatomica limitada: solo torax y abdomen; no se documenta soporte para otras regiones.
- Dependencia de hardware: este empaquetado requiere Apple Silicon con Metal y Python 3.13; no es portable a GPU NVIDIA sin usar los pesos originales.
- Incompatibilidad con herramientas estandar: los ejemplos de `mlx-vlm` y `mlx-lm` del Hub no pueden cargar este modelo; es necesario usar el runtime de MedMLX.
- Licencia OpenMDW-1.1: deben revisarse las condiciones de uso comercial y las obligaciones de atribucion en el archivo LICENSE y NOTICE del repositorio.
- Precisión fp32: el bundle de 17,4 GB y el pico de ~12,5 GB de memoria pueden ser elevados para equipos con poca memoria unificada.
- Datos tecnicos incompletos: no se dispone de numero de parametros, longitud de contexto ni benchmarks en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/MLX-Reason-CT
- Modelo original: https://huggingface.co/nvidia/NV-Reason-CT
- Paper original (NV-Reason-CT): https://arxiv.org/abs/2609.27511
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Pagina del modelo en MedMLX: https://medmlx.org/models/mlx-reason-ct/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub del proyecto: https://github.com/MedMLX/mlx-reason-ct
- GitHub de MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/MLX-Reason-CT/tree/main
- Licencia: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/NOTICE
