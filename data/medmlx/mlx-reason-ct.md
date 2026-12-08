# MedMLX/MLX-Reason-CT

## Resumen

MLX-Reason-CT es una conversión a MLX del modelo NVIDIA NV-Reason-CT, un modelo de visión-lenguaje (VLM) tridimensional especializado en el análisis de tomografías computarizadas (TC) de tórax y abdomen. El modelo original fue desarrollado por Andriy Myronenko y coautores en NVIDIA; este repositorio lo empaqueta para su ejecución local en Apple Silicon mediante el framework MLX, manteniendo los pesos y el método de entrenamiento originales.

El modelo resuelve dos tareas principales: la generación automática de informes radiológicos a partir de volúmenes de TC en formato NIfTI y la respuesta a preguntas en lenguaje natural sobre dichos volúmenes (CT question answering). Es relevante porque permite ejecutar un VLM médico 3D de forma local en hardware de consumo de Apple, sin depender de infraestructura en la nube, lo que facilita la investigación y la docencia en entornos con requisitos de privacidad.

La arquitectura se etiqueta como qwen3_5 en los metadatos del repositorio y se describe como un VLM 3D nativo en MLX, con pesos en fp32. El bundle ocupa 17,4 GB en disco y el pico de memoria MLX durante la inferencia de un informe se sitúa en torno a 12,5 GB. El modelo está pensado exclusivamente para investigación y educación, y no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM 3D basada en qwen3_5 (según metadatos), adaptada a MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (pesos publicados en fp32); no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX nativo (custom_code); no compatible con cargadores genéricos mlx-vlm ni mlx-lm |
| Tamano del repositorio | 17,4 GB |
| Region anatomica | TC de torax y abdomen |
| Entrada | Volumenes 3D en formato NIfTI (.nii.gz) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un VLM tridimensional que procesa volúmenes de TC completos junto con instrucciones textuales para generar informes o responder preguntas. La arquitectura subyacente se etiqueta como qwen3_5 en los metadatos, combinada con un codificador visual 3D capaz de ingerir volúmenes NIfTI de tórax y abdomen. El repositorio de MedMLX es una conversión de pesos, no un reentrenamiento: los pesos, el método de entrenamiento y la innovación técnica pertenecen al trabajo original de NVIDIA (NV-Reason-CT, arXiv:2609.27511).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. La model card tampoco documenta innovaciones específicas de decodificación o atención. La conversión a MLX mantiene los pesos en fp32 y requiere un paquete dedicado (`mlx-reason-ct`) con código personalizado, lo que indica que la integración con MLX no es estándar y depende de implementaciones específicas para el procesamiento de volúmenes 3D.

## Capacidades

- Generación de informes radiológicos a partir de volúmenes de TC de tórax y abdomen en formato NIfTI.
- Respuesta a preguntas en lenguaje natural sobre el contenido de un volumen de TC (CT question answering).
- Procesamiento de imágenes médicas 3D nativas, no solo cortes 2D aislados.
- Selección de región anatómica mediante el parámetro `anatomy_region` (por defecto tórax; `abdomen` para abdomen).
- Entrada multimodal imagen-texto a texto (pipeline image-text-to-text).
- Ejecución local en Apple Silicon mediante Metal y MLX.
- Integración con CLI y servidor MCP a través del ecosistema MedMLX.
- Soporte de prompts personalizados para formular preguntas concretas sobre el estudio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Generación de borradores de informes radiológicos: el modelo recibe un volumen de TC de tórax o abdomen y produce un informe estructurado, útil como punto de partida para revisión por parte de un radiólogo en entornos de investigación.
- Docencia en radiología: permite a estudiantes formular preguntas sobre un estudio concreto y obtener respuestas en lenguaje natural, facilitando el aprendizaje interactivo sobre hallazgos en TC.
- Investigación en imagen médica: sirve como línea base reproducible para experimentos de generación de informes y VQA médica sobre datos públicos, ejecutándose localmente en un Mac.
- Prototipado con privacidad de datos: al ejecutarse en local en Apple Silicon, los volúmenes de TC no salen del dispositivo, lo que resulta adecuado para entornos con restricciones de confidencialidad en fase de investigación.
- Automatización de flujos de anotación: el modelo puede generar descripciones iniciales de estudios que luego se revisan y corrigen, acelerando la creación de datasets etiquetados.
- Integración en asistentes clínicos experimentales vía MCP: el servidor MCP de MedMLX permite conectar el modelo a agentes que consulten estudios y devuelvan informes o respuestas dentro de un pipeline de investigación.
- Comparación de modalidades y regiones anatómicas: con el parámetro `anatomy_region` se pueden evaluar diferencias de comportamiento entre TC de tórax y de abdomen en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: pico de memoria MLX de aproximadamente 12,5 GB para generar un informe de tórax o abdomen; se recomienda dejar margen adicional para preprocesamiento, macOS y otras aplicaciones.
- Espacio en disco: 17,4 GB para el bundle de pesos.
- Hardware objetivo: Apple Silicon con Metal; el modelo está empaquetado específicamente para MLX, no para CUDA.
- GPU recomendadas: no disponible (el modelo no está pensado para GPU NVIDIA en este repositorio); se requiere un Mac con Apple Silicon y memoria unificada suficiente, preferiblemente 16 GB o más.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se documentan requisitos para GPU discretas.
- Opciones de despliegue: paquete `mlx-reason-ct` (v0.9.1 o superior), CLI de MedMLX con soporte MCP, o descarga manual de pesos vía `huggingface-hub` con revisión fijada. Los cargadores genéricos `mlx-vlm` y `mlx-lm` son incompatibles.
- Latencia y throughput: no disponible.
- Entorno: Python 3.13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Plataforma |
|---|---|---|---|---|---|
| MLX-Reason-CT | no disponible | no disponible | TC 3D (NIfTI) | openmdw-1.1 | Apple Silicon (MLX) |
| NV-Reason-CT (original) | no disponible | no disponible | TC 3D (NIfTI) | openmdw-1.1 (según este repo) | CUDA / framework original de NVIDIA |
| VLM médicos 2D genéricos | variable | variable | Imagen 2D | variable | variable |

La comparación más directa es con el modelo original NV-Reason-CT, del que este repositorio es una conversión: comparten pesos, capacidades y licencia, pero difieren en el runtime (MLX frente al framework original de NVIDIA) y en el hardware objetivo (Apple Silicon frente a GPU NVIDIA). No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con otros VLM médicos.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación; no debe usarse para diagnóstico ni decisiones médicas.
- Idiomas: solo se declara soporte de inglés; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación: como todo modelo generativo, puede producir hallazgos o descripciones inexistentes en el volumen de TC; requiere revisión experta.
- Sesgos: no se documentan en la información disponible; el comportamiento puede variar según la procedencia y características de los datos de entrenamiento originales.
- Restricciones de licencia: OpenMDW-1.1; conviene revisar los términos y el archivo NOTICE antes de cualquier uso, especialmente comercial.
- Compatibilidad: no funciona con cargadores genéricos `mlx-vlm` ni `mlx-lm`; requiere el paquete `mlx-reason-ct` y una revisión de pesos fijada.
- Hardware: limitado a Apple Silicon; el pico de memoria de 12,5 GB exige equipos con memoria unificada suficiente y margen para el sistema.
- Formato de entrada: restringido a volúmenes NIfTI de TC de tórax o abdomen; no se documenta soporte para otras modalidades o formatos.
- Atribución: los pesos y el método son de NVIDIA; cualquier uso debe citar el paper original y respetar sus condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/MLX-Reason-CT
- Modelo original: https://huggingface.co/nvidia/NV-Reason-CT
- Pesos originales: https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original (arXiv): https://arxiv.org/abs/2609.27511
- GitHub de MedMLX: https://github.com/MedMLX/mlx-reason-ct
- Documentación: https://github.com/MedMLX/mlx-reason-ct/blob/v0.9.1/README.md
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Web oficial: https://medmlx.org/models/mlx-reason-ct/
- Archivos del repositorio: https://huggingface.co/MedMLX/MLX-Reason-CT/tree/main
- Licencia: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/NOTICE
- CLI de MedMLX: https://github.com/MedMLX/medmlx
