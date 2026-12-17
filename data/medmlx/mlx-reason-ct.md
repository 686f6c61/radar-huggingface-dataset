# MedMLX/MLX-Reason-CT

## Resumen

MLX-Reason-CT es un paquete de pesos en formato MLX nativo para Apple Silicon del modelo NVIDIA NV-Reason-CT, un modelo de lenguaje visual 3D (3D VLM) especializado en análisis de tomografías computarizadas (CT). Lo publica MedMLX, un proyecto independiente que no ha entrenado el modelo: simplemente reempaqueta los pesos liberados por NVIDIA, desarrollados por Andriy Myronenko y coautores, para que puedan ejecutarse en hardware Apple con Metal y Python 3.13.

El modelo resuelve dos tareas concretas sobre volúmenes CT en formato NIfTI: generación automática de informes radiológicos (tórax o abdomen) y respuesta a preguntas sobre el estudio. Es relevante porque permite ejecutar un VLM médico 3D de forma local en un Mac, sin GPU NVIDIA ni envío de datos clínicos a la nube, algo que en imagen médica tiene implicaciones de privacidad y cumplimiento normativo.

El bundle ocupa 17,4 GB en disco y el pico de memoria MLX durante la generación de un informe es de aproximadamente 12,5 GB. La licencia es OpenMDW-1.1 y el modelo solo está disponible en inglés. No está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM 3D (vision-language) sobre base Qwen3.5, segun los tags del repositorio; detalles de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (unico formato publicado en este repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | MLX nativo (pesos para Apple Silicon, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card de MedMLX no describe la arquitectura interna del modelo. Los tags del repositorio indican que se trata de un modelo de vision-lenguaje 3D ("3d-vlm", "vision-language") construido sobre Qwen3.5, con pipeline `image-text-to-text` y capacidad conversacional. El modelo acepta como entrada volúmenes CT 3D en NIfTI y produce texto: informes radiológicos o respuestas a preguntas. El modelo original es NVIDIA NV-Reason-CT, y la arquitectura completa, el método de entrenamiento y la composición del dataset están descritos en el paper arXiv:2609.27511, que no se incluye en la información disponible.

No hay datos en la información proporcionada sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. MedMLX no ha realizado ningún entrenamiento: únicamente ha convertido y empaquetado los pesos de NVIDIA (revisión 386b93e034983f6c1fc841a43833a1b6a0cd9c13) para MLX en Apple Silicon, en precisión FP32.

## Capacidades

- Generación de informes radiológicos a partir de CT de tórax o abdomen en formato NIfTI.
- Respuesta a preguntas sobre el estudio radiológico (modo conversacional, mediante el parámetro `prompt`).
- Comprensión de imagen médica 3D volumétrica (CT), no solo cortes 2D.
- Selección de región anatómica mediante el parámetro `anatomy_region` (`abdomen` para CT abdominal; tórax por defecto).
- Salida en texto en inglés.
- Integración con CLI y servidor MCP (MedMLX) para flujos de herramientas.
- No se ha documentado soporte de tool calling, agentes, modo thinking, audio ni otras modalidades en la información disponible.

## Casos de uso

- Generación de borradores de informes de CT de tórax: el modelo recibe un `ct.nii.gz` y escribe `report/report.txt` con el informe; útil para investigación en radiólogos y grupos que estudian automatización de informes sin depender de infraestructura cloud.
- Investigación en imagen médica con privacidad de datos: al ejecutarse localmente en Apple Silicon con Metal, los volúmenes CT no salen del equipo, lo que facilita trabajar con datos sujetos a restricciones de confidencialidad.
- Preguntas y respuestas sobre estudios concretos: pasando `prompt` al paquete `mlx-reason-ct`, se pueden formular consultas específicas sobre el volumen (por ejemplo, hallazgos en una región) para prototipos de asistencia a la lectura.
- Docencia y formación radiológica: generar informes de referencia sobre casos de ejemplo y compararlos con los del estudiante, en un entorno controlado y sin uso clínico.
- Validación de pipelines de imagen médica: usar el modelo como componente de referencia en pruebas de preprocesado NIfTI, conversión de formatos y evaluación de calidad de volúmenes CT.
- Prototipos de herramientas MCP: el servidor MCP de MedMLX permite exponer la generación de informes como herramienta a agentes locales en un Mac, para experimentar con flujos asistidos de análisis de estudios.
- Evaluación comparativa de modelos médicos 3D: al ser un repackaging de NV-Reason-CT, sirve para reproducir en Apple Silicon los resultados del modelo original en tareas de informe y QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de MedMLX no incluye métricas; los resultados del modelo original estarían en arXiv:2609.27511, que no forma parte de la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de aproximadamente 12,5 GB en MLX para generar un informe de tórax o abdomen; el bundle en disco ocupa 17,4 GB. Hay que reservar memoria adicional para preprocesado, macOS y otras aplicaciones.
- Hardware objetivo: Apple Silicon con Metal (la model card no especifica chips mínimos; por el pico de 12,5 GB, equipos con 16 GB unificados o más son el mínimo razonable, y 24 GB o más deja margen).
- GPU NVIDIA: no aplica; este repositorio es MLX nativo y los ejemplos `mlx-vlm` y `mlx-lm` del Hub no pueden cargar el modelo.
- Despliegue: paquete Python `mlx-reason-ct>=0.10.0` (Python 3.13) o CLI/MCP de MedMLX (`uv tool install --python 3.13 "medmlx[generate,mcp]"`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLX-Reason-CT (MedMLX) | No disponible | No disponible | CT 3D + texto, solo ingles | OpenMDW-1.1 | MLX / Apple Silicon |
| NV-Reason-CT (NVIDIA) | No disponible | No disponible | CT 3D + texto | OpenMDW-1.1 (segun este repo) | Pesos originales en el Hub de NVIDIA |
| Otros VLM medicos 3D | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo original NVIDIA NV-Reason-CT, del que este repositorio es un repackaging: mismos pesos, distinto runtime (MLX en Apple Silicon frente al entorno original de NVIDIA). No hay datos en la información proporcionada para comparar parámetros, contexto o rendimiento con otras alternativas.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Solo inglés: el modelo no soporta castellano ni otros idiomas según los metadatos.
- Riesgo de alucinación: como cualquier VLM generativo, puede producir hallazgos o descripciones no presentes en el volumen; en un contexto médico esto es crítico y exige supervisión experta.
- Sesgos: no hay información sobre sesgos del modelo en la documentación disponible.
- Restricciones de licencia: OpenMDW-1.1; hay que revisar los términos del modelo original de NVIDIA y el fichero NOTICE del repositorio antes de cualquier uso que no sea investigación o educación.
- Dependencia de runtime: requiere Apple Silicon, Metal y Python 3.13; no funciona con `mlx-vlm` ni `mlx-lm` estándar, y no hay formatos GGUF ni safetensors en este repositorio.
- Memoria: el pico de 12,5 GB más el preprocesado limita su ejecución en equipos con 16 GB unificados si hay otras aplicaciones abiertas.
- Entrada restringida: solo CT de tórax o abdomen en NIfTI; no se documentan otras modalidades (RM, rayos X) ni otros formatos de imagen.
- Precisión FP32: el bundle de 17,4 GB no ofrece cuantizaciones más ligeras en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/MLX-Reason-CT
- Pagina del modelo en MedMLX: https://medmlx.org/models/mlx-reason-ct/
- GitHub de mlx-reason-ct: https://github.com/MedMLX/mlx-reason-ct
- Documentacion (v0.10.0): https://github.com/MedMLX/mlx-reason-ct/blob/v0.10.0/README.md
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Modelo original NVIDIA NV-Reason-CT: https://huggingface.co/nvidia/NV-Reason-CT
- Pesos originales (revision fijada): https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original (arXiv): https://arxiv.org/abs/2609.27511
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/MLX-Reason-CT/blob/main/NOTICE
