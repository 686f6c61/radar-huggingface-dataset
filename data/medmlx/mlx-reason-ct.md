# MedMLX/MLX-Reason-CT

## Resumen

MLX-Reason-CT es una conversión a MLX del modelo NV-Reason-CT de NVIDIA, un modelo de lenguaje y visión (VLM) de 3D orientado al análisis de tomografías computarizadas (CT) de tórax y abdomen. Lo publica MedMLX, un proyecto centrado en llevar IA médica de imagen a Apple Silicon de forma nativa, y su propósito es permitir la generación de informes radiológicos y la respuesta a preguntas sobre volúmenes CT en formato NIfTI directamente en hardware de Apple con Metal.

El modelo original fue desarrollado por Andriy Myronenko y coautores en NVIDIA y se describe en el paper arXiv:2609.27511 ("NV-Reason-CT: 3D Visual Language Model for CT Analysis"). MedMLX no entrena el modelo: repaqueta los pesos liberados por NVIDIA para que funcionen con la librería MLX. El repositorio ocupa 17,4 GB en precisión FP32; la versión 0.11.0 en adelante del paquete `mlx-reason-ct` usa en su lugar la variante en BF16 `MedMLX/mlx-reason-ct-bf16` (8,7 GB).

Es relevante ahora porque demuestra que un VLM 3D médico de tamaño considerable puede ejecutarse en un Mac con memoria unificada, sin GPU de centro de datos, con un pico de memoria de unos 12,5 GB para generar un informe de tórax o abdomen. La licencia es OpenMDW-1.1 y el uso declarado es exclusivamente de investigación y educación, sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM 3D (vision-language model) para volúmenes CT; detalles internos de la arquitectura no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (este repositorio, 17,4 GB) y BF16 (repositorio `MedMLX/mlx-reason-ct-bf16`, 8,7 GB); no se documentan cuantizaciones de menor precisión |
| Idiomas soportados | inglés (`en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Pesos nativos de MLX (librería `mlx`, `custom_code`); no se ofrece GGUF ni safetensors estándar en este repositorio |
| Modalidad de entrada | 3D chest o abdominal CT en NIfTI (`.nii.gz`) |
| Modalidad de salida | Texto: informes y respuestas a preguntas |
| Modelo base | `nvidia/NV-Reason-CT` (finetune de ese modelo) |
| Tamano del repositorio | 17,4 GB |
| Pipeline | `image-text-to-text` |
| Hardware objetivo | Apple Silicon con Metal, Python 3.13 |

## Arquitectura y entrenamiento

MLX-Reason-CT es una conversión de pesos, no un modelo entrenado por MedMLX. La arquitectura subyacente corresponde a NV-Reason-CT, descrito en su paper como un "3D Visual Language Model for CT Analysis": un modelo de visión-lenguaje capaz de ingerir volúmenes CT tridimensionales completos y producir texto en forma de informe radiológico o respuesta a preguntas. La model card de MedMLX no detalla la arquitectura interna (número de capas, encoder visual, mecanismo de atención) ni los datos de entrenamiento de NVIDIA.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La única información de entrenamiento disponible es la referencia al paper original arXiv:2609.27511, al que remite la model card. La innovación práctica de este repositorio es el port a MLX con soporte nativo de Metal y un paquete Python (`mlx-reason-ct`) más un CLI y servidor MCP, que incluye preprocesado de NIfTI y gestión de memoria específica para Apple Silicon.

## Capacidades

- Generación de informes radiológicos a partir de CT de tórax o abdomen en formato NIfTI (3D).
- Respuesta a preguntas sobre el volumen CT mediante un parámetro `prompt`.
- Selección de región anatómica (`anatomy_region="abdomen"` para abdomen; por defecto tórax).
- Razonamiento multimodal 3D: combina imagen volumétrica y texto (etiqueta `3d-vlm`, `nv-reason-ct`).
- Procesamiento local en Apple Silicon con Metal, sin envío de datos a la nube.
- Interfaz programática: paquete Python (`from mlx_reason_ct import run`) y CLI (`medmlx run mlx-reason-ct ...`), más servidor MCP.
- Salida en fichero de texto (`report/report.txt`).
- No se documentan capacidades de tool calling, agentes, visión 2D genérica, audio ni razonamiento multi-paso con etiquetas think.

## Casos de uso

- Generación automática de borradores de informes de CT de tórax en investigación: el modelo toma un `.nii.gz` y produce `report.txt` con la descripción radiológica, útiles como primer borrador para revisión humana en estudios de investigación o docencia.
- Preguntas y respuestas sobre estudios concretos: pasando `prompt` en el CLI o la API, un investigador puede interrogar al modelo sobre hallazgos específicos del volumen cargado.
- Análisis de CT abdominal: con `anatomy_region="abdomen"` el modelo cambia de dominio anatómico, cubriendo dos de las regiones más frecuentes en radiología.
- Prototipado de herramientas de radiología en Mac: desarrolladores pueden construir visores o pipelines de anonimización + informe ejecutables en un MacBook o Mac Studio con memoria unificada, sin infraestructura de GPU.
- Docencia y formación en radiología: generar descripciones textuales de casos de CT para material didáctico revisado por un instructor, dado el uso declarado de educación.
- Integración en agentes MCP: el servidor MCP instalado con `medmlx[mcp]` permite exponer la herramienta de informe CT a asistentes locales que la llamen como una función.
- Evaluación comparativa de modelos VLM médicos: sirve como referencia de inferencia local en estudios de reproducibilidad o comparación de calidad de informes frente a ejecuciones en GPU CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card de MedMLX no incluye métricas (BLEU, ROUGE, MMLU, ni puntuaciones radiológicas como RadGraph). Para resultados de evaluación es necesario consultar el paper original, arXiv:2609.27511, que no forma parte de la información proporcionada.

## Requisitos de hardware

- Memoria: pico de MLX de unos 12,5 GB para generar un informe de tórax o abdomen con la copia FP32; se recomienda margen adicional para preprocesado, macOS y otras aplicaciones (memoria unificada total de 24 GB o más es lo razonable en la práctica).
- Versiones nuevas (`>=0.11.0`) usan BF16 (8,7 GB en disco) y reducen el requisito de memoria frente a esta copia FP32 de 17,4 GB.
- Hardware: Apple Silicon con Metal (M-series); no está soportado en GPU NVIDIA/AMD por CUDA/ROCm en este repositorio. No se especifican modelos concretos de chip (M1/M2/M3/M4).
- Entorno: Python 3.13, `uv`, librería `mlx`.
- Despliegue: CLI `medmlx`, paquete Python `mlx-reason-ct`, servidor MCP `medmlx[mcp]`. No compatible con vLLM, llama.cpp, Ollama ni TGI; la model card indica que los ejemplos de `mlx-vlm` y `mlx-lm` del Hub no pueden cargar el modelo.
- Descarga: el BF16 se descarga automáticamente en el primer uso; la copia FP32 se obtiene con `hf download MedMLX/MLX-Reason-CT --revision e76cd726e3b355e6d0fc6981810d35d89327d26e --local-dir models`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| MLX-Reason-CT (este) | CT 3D + texto | no disponible | no disponible | OpenMDW-1.1 | MLX en Apple Silicon |
| nvidia/NV-Reason-CT | CT 3D + texto | no disponible | no disponible | no disponible en esta ficha | Repositorio original de NVIDIA |
| MedMLX/mlx-reason-ct-bf16 | CT 3D + texto | no disponible | no disponible | OpenMDW-1.1 | MLX en Apple Silicon, 8,7 GB |

Los tres comparten los mismos pesos subyacentes; la única diferencia documentada es la precisión (FP32 frente a BF16) y el repositorio. No se dispone de datos de benchmarks ni de otros modelos VLM 3D médicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso declarado: solo investigación y educación; el modelo no está validado para uso clínico. No debe emplearse en decisiones médicas.
- Licencia OpenMDW-1.1: conviene revisar los términos y el fichero NOTICE antes de cualquier uso comercial o redistribución.
- Solo inglés: no hay soporte documentado de castellano ni otros idiomas.
- Modalidad restringida a CT en NIfTI; no se documenta soporte de RMN, rayos X, ecografía ni DICOM directo (requiere conversión/preprocesado externo).
- Riesgo de alucinación en informes: al ser un VLM generativo, pueden aparecer hallazgos inexistentes; toda salida requiere revisión experta.
- Sesgos: no disponibles; no se documentan análisis de sesgo demográfico ni de dominios de adquisición.
- Memoria: con la copia FP32 el pico de MLX es ~12,5 GB más overhead del sistema; en Mac con 16 GB puede ser insuficiente.
- Ecosistema: incompatible con los ejemplos estándar `mlx-vlm`/`mlx-lm`, vLLM, llama.cpp u Ollama; depende del paquete `mlx-reason-ct` y de Python 3.13.
- Versiones: la copia FP32 solo se usa por defecto en `mlx-reason-ct` 0.10.1 y anteriores; desde 0.11.0 se recomienda la BF16.
- Datos del repositorio: 199 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy temprana.

## Enlaces

- Repositorio HF: https://huggingface.co/MedMLX/MLX-Reason-CT
- Versión BF16: https://huggingface.co/MedMLX/mlx-reason-ct-bf16
- Modelo original: https://huggingface.co/nvidia/NV-Reason-CT
- Pesos originales (revisión): https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original (arXiv): https://arxiv.org/abs/2609.27511
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1 · DOI: https://doi.org/10.64898/2026.10.28.26366762
- Página del modelo: https://medmlx.org/models/mlx-reason-ct/
- Guía de inicio: https://medmlx.org/get-started/
- GitHub mlx-reason-ct: https://github.com/MedMLX/mlx-reason-ct
- README de la versión: https://github.com/MedMLX/mlx-reason-ct/blob/v0.11.0/README.md
- CLI y servidor MCP: https://github.com/MedMLX/medmlx
- Ficheros del repo: https://huggingface.co/MedMLX/MLX-Reason-CT/tree/main
- Licencia: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/NOTICE
