# MedMLX/MLX-Reason-CT

## Resumen

MLX-Reason-CT es una conversión nativa a MLX del modelo NV-Reason-CT de NVIDIA, un modelo de visión-lenguaje (VLM) 3D especializado en el análisis de tomografías computarizadas (TC) de tórax y abdomen. El modelo original, desarrollado por Andriy Myronenko y colaboradores en NVIDIA, resuelve la tarea de generar informes radiológicos y responder preguntas clínicas a partir de volúmenes CT en formato NIfTI. MedMLX se limita a reempaquetar los pesos liberados por NVIDIA para su ejecución local en Apple Silicon mediante MLX y Metal.

La relevancia de esta conversión radica en que permite ejecutar un VLM médico 3D de forma local en hardware de consumo de Apple, sin depender de GPUs de centro de datos ni de servicios en la nube. El bundle ocupa 17,4 GB en disco y el pico de memoria MLX para generar un informe de tórax o abdomen ronda los 12,5 GB, lo que lo sitúa al alcance de equipos Mac con memoria unificada abundante.

La arquitectura subyacente se etiqueta como `qwen3_5` con código personalizado, lo que indica que el modelo original de NVIDIA se apoya en un backbone de la familia Qwen 3.5 adaptado a entrada visual 3D. La licencia es OpenMDW-1.1 y el uso previsto es exclusivamente de investigación y educación, sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje 3D (tag `qwen3_5`, `custom_code`); backbone de la familia Qwen 3.5 adaptado a entrada CT volumétrica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en fp32 segun los tags |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX nativo (librería `mlx`); bundle de 17,4 GB en disco |

## Arquitectura y entrenamiento

El modelo es un VLM 3D que combina un codificador visual para volúmenes CT con un modelo de lenguaje de la familia Qwen 3.5, según los tags del repositorio (`qwen3_5`, `3d-vlm`, `vision-language`). La entrada es un volumen CT en formato NIfTI y la salida es texto: informes radiológicos estructurados o respuestas a preguntas sobre el estudio. El repositorio emplea `custom_code`, lo que implica que los cargadores genéricos `mlx-vlm` y `mlx-lm` no son compatibles y se requiere el paquete específico `mlx-reason-ct`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card remite al paper original de NVIDIA (arXiv:2609.27511) para los detalles de entrenamiento. La conversión de MedMLX se limita a portar los pesos originales a MLX con precisión fp32, sin cambios en el método de entrenamiento.

## Capacidades

- Generación de informes radiológicos a partir de volúmenes CT 3D de tórax y abdomen.
- Preguntas y respuestas (QA) sobre el estudio CT: el parámetro `prompt` permite formular consultas específicas.
- Procesamiento de imagen médica volumétrica en formato NIfTI (`.nii.gz`).
- Selección de región anatómica mediante el parámetro `anatomy_region` (`chest` por defecto, `abdomen` configurable).
- Salida de texto conversacional estructurada con el informe en `result["details"]["report"]`.
- Ejecución local en Apple Silicon mediante MLX y Metal.
- Integración con CLI y servidor MCP del ecosistema MedMLX.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación en radiología asistida por IA: el modelo permite generar informes preliminares de TC de tórax y abdomen en local, útil para estudiar la viabilidad de VLMs 3D en entornos de investigación sin infraestructura de GPU dedicada.
- Docencia y formación médica: los estudiantes pueden cargar volúmenes CT de ejemplo y obtener descripciones textuales de los hallazgos, usando el modelo como herramienta de apoyo en la interpretación de imágenes.
- Prototipado de pipelines clínicos en Mac: gracias a la integración con la CLI de MedMLX y el servidor MCP, se pueden construir prototipos de flujos de trabajo que procesen NIfTI y produzcan informes sin salir del portátil.
- Evaluación comparativa de VLMs médicos: al ser una conversión de NV-Reason-CT, permite reproducir y comparar resultados del modelo original en hardware Apple frente a implementaciones en CUDA.
- Investigación en QA visual médica: el parámetro `prompt` habilita experimentos de pregunta-respuesta sobre estudios CT concretos, útil para estudiar el razonamiento del modelo sobre hallazgos específicos.
- Desarrollo de herramientas de anonimización y preprocesado: el requisito de entrada en NIfTI y el flujo de MedMLX facilitan integrar el modelo en cadenas de procesado de imagen médica para investigación.
- Automatización de informes en entornos de investigación multicéntricos: con 12,5 GB de pico de memoria, un Mac Studio o MacBook Pro de gama alta puede procesar estudios de forma local, simplificando el cumplimiento de requisitos de privacidad al no enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de aproximadamente 12,5 GB de memoria MLX para generar un informe de tórax o abdomen; se recomienda dejar margen adicional para preprocesado, macOS y otras aplicaciones.
- Espacio en disco: 17,4 GB para el bundle de pesos.
- Hardware objetivo: Apple Silicon (MLX + Metal), con Python 3.13.
- GPU recomendadas: equipos Apple Silicon con memoria unificada suficiente; no se especifican modelos concretos de Mac en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no aplica a GPUs NVIDIA/AMD convencionales por ser una conversión MLX.
- Opciones de despliegue: paquete `mlx-reason-ct` (>=0.9.1), CLI de MedMLX (`medmlx run mlx-reason-ct`) y servidor MCP de MedMLX. Los cargadores genéricos `mlx-vlm` y `mlx-lm` son incompatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLX-Reason-CT (MedMLX) | no disponible | no disponible | CT 3D + texto | openmdw-1.1 | MLX / Apple Silicon |
| NV-Reason-CT (NVIDIA) | no disponible | no disponible | CT 3D + texto | no disponible en la información | Pesos originales en Hugging Face |
| Otros VLM médicos 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el modelo original de NVIDIA, del que esta conversión deriva y cuyos pesos reempaqueta. No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación; no debe usarse en diagnóstico ni en decisiones médicas.
- Riesgo de alucinación: como todo modelo generativo, puede producir hallazgos o descripciones inexistentes en el volumen CT; requiere revisión por un profesional.
- Idiomas: solo inglés; no hay soporte documentado para castellano ni otras lenguas.
- Licencia OpenMDW-1.1: conviene revisar los términos concretos para uso comercial; la model card restringe el uso a investigación y educación.
- Compatibilidad: requiere el paquete específico `mlx-reason-ct`; los cargadores genéricos de MLX no funcionan.
- Hardware: exclusivo de Apple Silicon; no se puede desplegar en GPUs NVIDIA o AMD con esta conversión.
- Región anatómica: orientado a TC de tórax y abdomen; no se documentan otras regiones.
- Sesgos: no se dispone de información sobre sesgos demográficos o de adquisición en la información proporcionada.
- Datos de entrenamiento y benchmarks: no disponibles; se remite al paper original para evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/MLX-Reason-CT
- Modelo original: https://huggingface.co/nvidia/NV-Reason-CT
- Pesos originales (revisión): https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original: https://arxiv.org/abs/2609.27511
- GitHub: https://github.com/MedMLX/mlx-reason-ct
- Documentación: https://github.com/MedMLX/mlx-reason-ct/blob/v0.9.1/README.md
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Web: https://medmlx.org/models/mlx-reason-ct/
- Archivos del repositorio: https://huggingface.co/MedMLX/MLX-Reason-CT/tree/main
- Licencia: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/NOTICE
