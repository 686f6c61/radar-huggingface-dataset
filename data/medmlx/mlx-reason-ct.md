# MedMLX/MLX-Reason-CT

## Resumen

MLX-Reason-CT es una conversión nativa a MLX del modelo NV-Reason-CT de NVIDIA, un modelo de visión-lenguaje (VLM) en 3D especializado en el análisis de tomografías computarizadas (CT) de tórax y abdomen. El modelo original, desarrollado por Andriy Myronenko y coautores en NVIDIA, resuelve la tarea de generar informes radiológicos y responder preguntas sobre volúmenes CT en formato NIfTI. MedMLX se limita a reempaquetar los pesos liberados por NVIDIA para que puedan ejecutarse localmente en Apple Silicon mediante Metal, sin modificar el modelo ni su método de entrenamiento.

La relevancia de esta ficha radica en que permite ejecutar un VLM médico 3D de forma local en hardware de consumo de Apple, algo poco habitual en el ecosistema de imagen médica. El bundle ocupa 17,4 GB en disco y el pico de memoria MLX para generar un informe de tórax o abdomen ronda los 12,5 GB, lo que lo sitúa en el rango de equipos con memoria unificada de 16 GB o superior. La arquitectura subyacente corresponde a la familia Qwen 3.5 según los tags del repositorio, con pesos en fp32 y pipeline image-text-to-text.

El modelo está pensado exclusivamente para investigación y educación, y no ha sido validado para uso clínico. La licencia OpenMDW-1.1 y la dependencia de un paquete Python específico (`mlx-reason-ct`) condicionan su despliegue: no es compatible con los cargadores genéricos `mlx-vlm` ni `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM 3D basada en la familia Qwen 3.5 (tag `qwen3_5`), conversión nativa MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (pesos en precisión completa; no se documentan otras cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | MLX nativo (bundle de 17,4 GB); no se distribuye en safetensors ni GGUF estándar |
| Pipeline | image-text-to-text |
| Entrada | CT 3D en formato NIfTI (`.nii.gz`) |
| Salida | Informes radiológicos y respuesta a preguntas sobre CT |
| Modelo base | nvidia/NV-Reason-CT |
| Hardware objetivo | Apple Silicon con Metal, Python 3.13 |
| Memoria pico MLX | ~12,5 GB para informe de tórax o abdomen |
| Tamaño del repo | 17,4 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo original NV-Reason-CT es un VLM 3D para análisis de CT, según se describe en el paper arXiv:2609.27511. Los tags del repositorio apuntan a la familia Qwen 3.5 como base del componente de lenguaje, combinada con un codificador visual capaz de procesar volúmenes CT tridimensionales. La conversión de MedMLX mantiene los pesos en fp32 y los adapta al backend MLX para ejecución en Apple Silicon mediante Metal.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card original de NVIDIA y el paper arXiv:2609.27511 son las fuentes primarias para estos datos, pero su contenido no se ha incluido en la información disponible.

## Capacidades

- Generación de informes radiológicos a partir de volúmenes CT 3D de tórax y abdomen.
- Respuesta a preguntas sobre el estudio CT (CT question answering) mediante el parámetro `prompt`.
- Procesamiento de imagen médica 3D en formato NIfTI (`.nii.gz`).
- Selección de región anatómica mediante `anatomy_region="abdomen"` para CT abdominal.
- Pipeline image-text-to-text con salida conversacional.
- Ejecución local en Apple Silicon con Metal.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni thinking mode en la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en radiólogos asistentes: el modelo puede generar un borrador de informe a partir de un CT de tórax o abdomen, útil para estudiar la viabilidad de asistentes de dictado radiológico en entornos de investigación.
- Educación médica: estudiantes y residentes pueden cargar un volumen CT y formular preguntas en lenguaje natural sobre hallazgos, usando el parámetro `prompt` para explorar la interpretación del modelo.
- Prototipado en Apple Silicon: investigadores que desarrollan herramientas de imagen médica en Mac pueden integrar el modelo localmente sin depender de GPU NVIDIA, gracias al backend MLX y al pico de ~12,5 GB de memoria.
- Evaluación de VLM médicos 3D: sirve como referencia reproducible para comparar el rendimiento de modelos de visión-lenguaje en tareas de CT, al estar los pesos originales de NVIDIA disponibles y ser la conversión fiel.
- Anotación asistida de datasets: el modelo puede generar descripciones textuales de volúmenes CT para preetiquetar corpus de investigación, que luego se revisan manualmente.
- Docencia en procesamiento de imagen médica: el paquete `mlx-reason-ct` permite demostrar en clase el flujo completo desde un NIfTI hasta un informe generado, con instrucciones de instalación reproducibles.
- Desarrollo de pipelines de investigación multi-turno: aunque no se documenta explícitamente el soporte conversacional multi-turno, el pipeline image-text-to-text permite encadenar preguntas sucesivas sobre el mismo estudio en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de ~12,5 GB de memoria MLX para generar un informe de tórax o abdomen; se recomienda margen adicional para preprocesamiento, macOS y otras aplicaciones.
- Espacio en disco: 17,4 GB para el bundle de pesos en fp32.
- GPU recomendadas: Apple Silicon con Metal (memoria unificada). No se documenta soporte para A100, H100 ni RTX 4090, ya que la conversión es específica de MLX.
- Cabe en equipos Apple Silicon con 16 GB de memoria unificada o superior, siempre que se reserve margen para el sistema.
- Opciones de despliegue: paquete `mlx-reason-ct>=0.7.0` sobre Python 3.13 con entorno `uv`. No es compatible con `mlx-vlm` ni `mlx-lm` genéricos, ni con vLLM, llama.cpp, Ollama o TGI, al ser un formato MLX nativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLX-Reason-CT | no disponible | no disponible | CT 3D + texto | OpenMDW-1.1 | Hugging Face (MLX) |
| nvidia/NV-Reason-CT | no disponible | no disponible | CT 3D + texto | no disponible en la información | Hugging Face (original) |
| VLM médicos 2D genéricos | no disponible | no disponible | imagen 2D + texto | variable | variable |

La comparación directa con alternativas de la misma categoría (VLM médicos 3D para CT) no está disponible en la información proporcionada. El modelo original de NVIDIA es la referencia inmediata; esta conversión se distingue por su formato MLX y su ejecución en Apple Silicon.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación.
- Idiomas: solo inglés; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: no se documenta una evaluación específica de hallucination en la información disponible, pero es un riesgo inherente a los VLM generativos en dominio médico.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; la composición del dataset de entrenamiento no está disponible.
- Licencia OpenMDW-1.1: conviene revisar los términos completos y el fichero NOTICE antes de cualquier uso, incluido el comercial, ya que las restricciones no se detallan en la información disponible.
- Dependencia de un paquete específico: requiere `mlx-reason-ct>=0.7.0`; los cargadores genéricos `mlx-vlm` y `mlx-lm` no son compatibles.
- Hardware restringido: solo Apple Silicon con Metal; no hay soporte para GPU NVIDIA ni CUDA en esta conversión.
- Pesos en fp32: el bundle de 17,4 GB y el pico de ~12,5 GB limitan su ejecución a equipos con memoria unificada suficiente.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar conversaciones multi-turno largas.
- Reproducibilidad: los pesos se descargan a una revisión fijada (`5e5b5202fd04ac9f63ede203ebc9327aa676ae94`); cambios en el repositorio podrían afectar a la reproducibilidad si no se fija la revisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/MLX-Reason-CT
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NV-Reason-CT
- Pesos originales: https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original (arXiv): https://arxiv.org/abs/2609.27511
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/mlx-reason-ct
- Documentación: https://github.com/MedMLX/mlx-reason-ct/blob/v0.9.0/README.md
- Ficheros del repositorio: https://huggingface.co/MedMLX/MLX-Reason-CT/tree/main
- Licencia: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/NOTICE
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
