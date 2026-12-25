# MedMLX/MLX-Reason-CT

## Resumen

MLX-Reason-CT es un paquete de pesos de NV-Reason-CT (desarrollado originalmente por Andriy Myronenko y coautores en NVIDIA) adaptado por MedMLX para ejecutarse en Apple Silicon mediante MLX. Se trata de un modelo de vision-lenguaje tridimensional especializado en imagen médica: recibe volúmenes CT (tomografía computarizada) en formato NIfTI de tórax o abdomen y genera informes radiológicos o respuestas a preguntas clínicas sobre el estudio. El pipeline declarado es `image-text-to-text`.

La relevancia de este repositorio no está en un nuevo entrenamiento, sino en el reempaquetado de los pesos de `nvidia/NV-Reason-CT` en formato nativo MLX con precisión fp32, orientado a inferencia local en ordenadores Mac con chip de Apple (Metal, Python 3.13). El bundle ocupa 17,4 GB en disco y el pico de memoria MLX durante la generación de un informe de tórax o abdomen se sitúa en torno a 12,5 GB, lo que lo hace viable en equipos Apple Silicon con suficiente memoria unificada y sin GPU dedicada.

El modelo se distribuye bajo licencia OpenMDW-1.1 con la advertencia explícita de uso para investigación y educación, no validado para uso clínico. Solo declara soporte de inglés. El modelo base es `nvidia/NV-Reason-CT` y la ficha remite al paper arXiv:2609.27511 para la metodología y los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje 3D (3D-VLM) para volúmenes CT; arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (nativo MLX); no se documentan otras |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | MLX nativo (bundle de 17,4 GB); soporta `custom_code`; no se ofrecen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

MLX-Reason-CT es una adaptación de inferencia de NV-Reason-CT, un modelo de vision-lenguaje 3D diseñado para analizar tomografías computarizadas. El repositorio no reentrena el modelo: reempaqueta los pesos liberados por NVIDIA (`nvidia/NV-Reason-CT`, revisión `386b93e034983f6c1fc841a43833a1b6a0cd9c13`) para su ejecución nativa en MLX sobre Apple Silicon. La model card no detalla el número de capas, la dimensión oculta ni la composición del dataset de entrenamiento; esos datos corresponden al paper original, arXiv:2609.27511.

El flujo de inferencia documentado es específico de este ecosistema: se instala el CLI `medmlx` o el paquete `mlx-reason-ct` (versión >= 0.10.1), se descargan los pesos de forma fija anclados a una revisión, y se ejecuta con `image_path`, `output_dir`, `anatomy_region` (opcional, por ejemplo `abdomen`) y `prompt` opcional para preguntas. Los pesos se cargan en fp32 en Metal. La model card advierte que los ejemplos genéricos de `mlx-vlm` y `mlx-lm` del Hub no pueden cargar este modelo, lo que implica que se requiere el paquete específico `mlx-reason-ct`.

## Capacidades

- Generación de informes radiológicos estructurados a partir de CT 3D de tórax o abdomen en formato NIfTI.
- Respuesta a preguntas clínicas concretas sobre el volumen CT cuando se pasa el parámetro `prompt`.
- Comprensión vision-lenguaje de volúmenes 3D, no solo de imágenes 2D.
- Selección de región anatómica mediante `anatomy_region` (por ejemplo tórax por defecto, `abdomen` para abdominal).
- Salida en texto plano escrito a un archivo (`report/report.txt` en el flujo CLI).
- Ejecución conversacional mediante pipeline `image-text-to-text`.
- Integración con el servidor MCP de MedMLX y API Python (`mlx_reason_ct.run`) para automatización.
- Capacidad en inglés únicamente.
- Tool calling, agentes multi-paso, matemáticas, código: no documentados en la información disponible.

## Casos de uso

- **Generación automática de borradores de informe radiológico**: a partir de un CT de tórax en NIfTI, el modelo produce un informe de texto que un radiólogo puede revisar y editar, reduciendo el tiempo de redacción inicial en estudios de rutina.
- **Triage y priorización en investigación clínica**: procesar lotes de CT para detectar y describir hallazgos preliminares y ordenar la revisión humana por sospecha, usando `mlx_reason_ct.run` desde un script Python.
- **Control de calidad retrospectivo en datasets hospitalarios**: generar descripciones breves de cientos de estudios archivados para validar metadatos, citar informes o construir un corpus anotado.
- **Formación y educación radiológica**: casos de CT con preguntas dirigidas (`prompt`) para que residentes contrasten su razonamiento con la salida del modelo en un entorno local sin enviar datos a un servicio externo.
- **Investigación en percepción 3D sobre Apple Silicon**: usar el repositorio como referencia de ejecución fp32 en MLX para experimentos de ablation o comparación de modelos 3D-VLM en estaciones de trabajo Mac.
- **Procesamiento local con privacidad de datos**: inferencia on-device en macOS evita mover volúmenes médicos sensibles a la nube; adecuado para prototipos de I+D con datos bajo NDA o comités éticos.
- **Desarrollo de herramientas MCP clínicas**: exponer el modelo mediante el servidor MCP de MedMLX para integrarlo en asistentes de investigación o pipelines internos de imagen médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha no reporta métricas sobre MMLU, HumanEval, GSM8K ni sobre benchmarks específicos de imagen médica como CheXpert, RadGraph o MIMIC-CXR; los resultados metodológicos del modelo original deben consultarse en arXiv:2609.27511.

## Requisitos de hardware

- **Memoria**: bundle de pesos de 17,4 GB en disco; pico de memoria MLX en torno a 12,5 GB para un informe de tórax o abdomen. La model card recomienda reservar memoria adicional para preprocesado, macOS y otras aplicaciones (orientativamente, equipos con 32 GB o más de memoria unificada resultan cómodos).
- **GPU**: solo Apple Silicon con Metal; el modelo está empaquetado en fp32 con cuantización no documentada. No se soporta CUDA en este repositorio.
- **GPU de consumidor**: pensado para Macs con chip de Apple (serie M). No cabe en GPUs NVIDIA estándar con este paquete; para hardware NVIDIA se debe usar el repositorio original `nvidia/NV-Reason-CT`.
- **Opciones de despliegue**: CLI de MedMLX (`uv tool install --python 3.13 "medmlx[generate,mcp]"`), paquete Python `mlx-reason-ct>=0.10.1`, servidor MCP de MedMLX. No es compatible con los cargadores genéricos `mlx-vlm` ni `mlx-lm`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta información.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Desarrollador | Modalidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLX-Reason-CT | MedMLX (reempaquetado de NVIDIA) | 3D-VLM para CT, fp32 MLX | no disponible | OpenMDW-1.1 | Hugging Face, 199 descargas, 0 likes |
| NV-Reason-CT | NVIDIA | 3D-VLM para CT | no disponible | no disponible en esta información | Hugging Face, repositorio original |
| Alternativas 3D-VLM de imagen médica | no disponible | 3D-VLM | no disponible | no disponible | no disponible |

Únicamente se dispone de datos comparativos frente a su propio modelo base, `nvidia/NV-Reason-CT`, del que este repositorio hereda los pesos y la metodología; la diferencia es el backend de ejecución (MLX en Apple Silicon en lugar de CUDA) y el formato de empaquetado. No se dispone de información sobre otros modelos comparables.

## Limitaciones y advertencias

- **No validado para uso clínico**: la model card indica explícitamente "For research and education. Not validated for clinical use". No debe emplearse en decisiones diagnósticas o terapéuticas sin validación regulatoria y revisión profesional.
- **Riesgo de alucinación**: como modelo generativo de lenguaje, puede producir hallazgos, mediciones o descripciones plausibles pero inexistentes; los informes deben revisarse por personal cualificado antes de cualquier uso.
- **Idioma**: solo inglés; cualquier uso en castellano o en sistemas multilingües requiere validación adicional.
- **Licencia**: OpenMDW-1.1; deben revisarse los términos del archivo `LICENSE` y las `NOTICE` del repositorio para uso comercial o redistribución.
- **Compatibilidad**: no funciona con los ejemplos de `mlx-vlm` o `mlx-lm` del Hub; requiere el paquete `mlx-reason-ct` y su flujo específico.
- **Hardware**: paquete orientado exclusivamente a Apple Silicon y Metal; en otras plataformas es necesario recurrir al modelo base de NVIDIA.
- **Memoria**: 17,4 GB de pesos y ~12,5 GB de pico MLX; en equipos con menos de 32 GB de memoria unificada la ejecución puede fallar por presión de memoria.
- **Sesgos**: no hay información específica sobre sesgos de la distribución de datos de entrenamiento; aplicar las advertencias generales de modelos radiológicos de imagen médica.
- **Estado del repositorio**: 0 likes y 199 descargas a fecha de la ficha; comunidad mínima, mantenimiento dependiente de MedMLX y del modelo base de NVIDIA.
- **Disponibilidad de pesos**: los pesos se descargan automáticamente desde una revisión fijada; un cambio o retirada del repositorio puede romper el flujo de instalación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/MLX-Reason-CT
- Archivos del repositorio: https://huggingface.co/MedMLX/MLX-Reason-CT/tree/main
- Modelo base original (NVIDIA): https://huggingface.co/nvidia/NV-Reason-CT
- Pesos originales de NVIDIA: https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original: https://arxiv.org/abs/2609.27511
- Documentación MLX-Reason-CT (v0.10.0): https://github.com/MedMLX/mlx-reason-ct/blob/v0.10.0/README.md
- Repositorio GitHub: https://github.com/MedMLX/mlx-reason-ct
- Página del modelo en MedMLX: https://medmlx.org/models/mlx-reason-ct/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Licencia: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/NOTICE
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
