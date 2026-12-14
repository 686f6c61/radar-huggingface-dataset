# MedMLX/MLX-Reason-CT

## Resumen

MLX-Reason-CT es una reempaquetado para Apple Silicon del modelo NV-Reason-CT, un modelo de lenguaje y visión (VLM) en 3D desarrollado por Andriy Myronenko y coautores en NVIDIA. El modelo original está disenado para analizar tomografías computarizadas (TC) de tórax y abdomen en formato volumétrico 3D (NIfTI) y generar informes radiológicos o responder preguntas sobre el estudio. Esta versión concreta, publicada por MedMLX, adapta los pesos originales al framework MLX de Apple para que puedan ejecutarse localmente en equipos con chips de la serie M mediante Metal.

El problema que resuelve es la inferencia local de un modelo médico multimodal 3D sin depender de infraestructura en la nube ni de GPUs NVIDIA. El bundle ocupa 17,4 GB en disco y el pico de memoria MLX durante la generación de un informe de tórax o abdomen ronda los 12,5 GB. La arquitectura subyacente corresponde a un transformer multimodal con codificador visual 3D y un modelo de lenguaje Qwen3.5, según las etiquetas del repositorio, aunque los detalles exactos de parámetros no se especifican en la información disponible.

Es relevante ahora porque demuestra que modelos médicos de razonamiento sobre volúmenes 3D pueden ejecutarse en hardware de consumo de Apple, lo que abre la puerta a prototipado e investigación clínica sin grandes inversiones en infraestructura. No obstante, el propio autor advierte que no está validado para uso clínico y que su uso previsto es la investigación y la educación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal 3D (VLM) con codificador visual volumétrico y LLM Qwen3.5 (según etiquetas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (pesos en precisión completa según etiqueta) |
| Idiomas soportados | en (inglés) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | MLX nativo (safetensors adaptados a MLX); no compatible con mlx-vlm ni mlx-lm genéricos |

## Arquitectura y entrenamiento

La arquitectura es un modelo de visión-lenguaje 3D (3D-VLM) que procesa volúmenes de TC en formato NIfTI y genera texto en inglés, ya sea un informe radiológico estructurado o respuestas a preguntas sobre el estudio. Según las etiquetas del repositorio, el componente de lenguaje se basa en Qwen3.5 y el modelo incorpora un codificador visual específico para volúmenes 3D. El pipeline declarado es image-text-to-text con soporte conversacional.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información proporcionada; se remite al paper original arXiv:2609.27511 para obtener esa información. Esta versión de MedMLX no reentrena el modelo: únicamente reempaqueta los pesos publicados por NVIDIA en el repositorio nvidia/NV-Reason-CT para que funcionen con MLX en Apple Silicon, en precisión fp32 y con un paquete Python específico (`mlx-reason-ct`) que gestiona la carga y el preprocesamiento de volúmenes.

## Capacidades

- Generación de informes radiológicos estructurados a partir de TC de tórax y abdomen en 3D.
- Respuesta a preguntas sobre el estudio (CT question answering) mediante el parámetro `prompt`.
- Procesamiento de volúmenes 3D completos en formato NIfTI (`.nii.gz`), no solo cortes 2D aislados.
- Soporte de regiones anatómicas configurables mediante `anatomy_region` (tórax por defecto, abdomen opcional).
- Razonamiento multimodal: combina información visual volumétrica con generación de texto.
- Interfaz conversacional y modo de pregunta-respuesta de un solo turno.
- Integración con CLI y servidor MCP de MedMLX para uso local.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni thinking mode explícito en la información disponible.

## Casos de uso

- Generación automatizada de borradores de informes de TC de tórax: el modelo recibe un volumen NIfTI y produce un informe estructurado que el radiólogo puede revisar y editar, reduciendo el tiempo de dictado inicial en investigación y docencia.
- Preguntas ad hoc sobre un estudio concreto: un investigador puede pasar un `prompt` para consultar hallazgos específicos (por ejemplo, presencia de determinadas estructuras o anomalías) sin redactar un informe completo.
- Docencia en radiología: permite a estudiantes explorar cómo un modelo interpreta volúmenes 3D y contrastar sus descripciones con la lectura del tutor en un entorno local y controlado.
- Prototipado de herramientas clínicas en Apple Silicon: equipos de desarrollo pueden validar pipelines de preprocesamiento, inferencia y postprocesamiento en un Mac antes de migrar a infraestructura con GPU.
- Investigación en visión 3D médica: sirve como baseline reproducible para comparar arquitecturas de VLM 3D en tareas de generación de informes y VQA sobre TC.
- Evaluación de privacidad y despliegue local: al ejecutarse íntegramente en el dispositivo, permite estudiar flujos de trabajo donde los datos de pacientes no salen del equipo, útil para análisis de cumplimiento normativo en entornos de investigación.
- Análisis de TC abdominales: con `anatomy_region="abdomen"` se pueden generar descripciones de estudios abdominales, útil en proyectos de investigación sobre anatomía abdominal asistida por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas comparativas (MMLU, HumanEval, GSM8K ni métricas específicas de radiología como BLEU, ROUGE o RadGraph) para esta versión MLX. Para resultados del modelo original debe consultarse el paper arXiv:2609.27511 y el repositorio nvidia/NV-Reason-CT.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de aproximadamente 12,5 GB de memoria MLX para generar un informe de tórax o abdomen; se recomienda dejar margen adicional para preprocesamiento, macOS y otras aplicaciones.
- Espacio en disco: 17,4 GB para el bundle de pesos.
- Hardware objetivo: Apple Silicon (chips de la serie M) con Metal; requiere Python 3.13.
- ¿Cabe en hardware de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente (se recomienda 24 GB o más para operar con holgura; 16 GB puede ser insuficiente por el pico de 12,5 GB más el sistema).
- GPUs NVIDIA: no aplica a esta versión; para CUDA debe usarse el modelo original nvidia/NV-Reason-CT.
- Opciones de despliegue: paquete `mlx-reason-ct` (standalone) o CLI/MCP de MedMLX (`medmlx[generate,mcp]`); no es compatible con cargadores genéricos `mlx-vlm` ni `mlx-lm`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLX-Reason-CT (esta ficha) | no disponible | no disponible | TC 3D + texto | OpenMDW-1.1 | Hugging Face, MLX/Apple Silicon |
| nvidia/NV-Reason-CT | no disponible | no disponible | TC 3D + texto | OpenMDW-1.1 | Hugging Face, CUDA (modelo original) |
| Otros VLM médicos 3D | no disponible | no disponible | Volumétrico + texto | variable | no disponible |

La comparación más directa es con el modelo original de NVIDIA, del que este repositorio es una adaptación de pesos sin cambios en el entrenamiento. No se dispone de información sobre otros modelos comparables de VLM 3D médicos en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: el autor indica explícitamente que es para investigación y educación; no debe usarse para diagnóstico ni toma de decisiones médicas.
- Solo inglés: el modelo únicamente soporta inglés, lo que limita su uso en entornos clínicos hispanohablantes sin traducción posterior.
- Riesgo de alucinación: como todo modelo generativo, puede producir hallazgos inexistentes o descripciones plausibles pero incorrectas; requiere revisión experta.
- Sesgos desconocidos: no se documentan análisis de sesgo demográfico, de equipamiento ni de protocolo de adquisición en la información disponible.
- Restricciones de licencia: OpenMDW-1.1 permite uso comercial según los términos de la licencia, pero el uso previsto declarado es investigación y educación; conviene revisar la licencia completa y el NOTICE antes de cualquier despliegue comercial.
- Compatibilidad limitada: requiere el paquete `mlx-reason-ct` y no funciona con cargadores genéricos de MLX; los pesos están en fp32, lo que eleva el consumo de memoria frente a cuantizaciones.
- Contexto y límites de entrada: no se especifica la longitud de contexto ni el tamaño máximo de volumen admitido; volúmenes muy grandes pueden requerir preprocesamiento adicional.
- Dependencia de hardware Apple: no se puede ejecutar en GPUs NVIDIA ni en CPU sin adaptación; para CUDA debe usarse el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/MLX-Reason-CT
- Página del modelo en MedMLX: https://medmlx.org/models/mlx-reason-ct/
- GitHub de MedMLX Reason-CT: https://github.com/MedMLX/mlx-reason-ct
- Documentación: https://github.com/MedMLX/mlx-reason-ct/blob/v0.9.1/README.md
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Modelo original en Hugging Face: https://huggingface.co/nvidia/NV-Reason-CT
- Pesos originales (revisión concreta): https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original (arXiv): https://arxiv.org/abs/2609.27511
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/NOTICE
