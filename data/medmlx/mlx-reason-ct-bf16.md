# MedMLX/mlx-reason-ct-bf16

## Resumen
MLX-Reason-CT es una conversión nativa a MLX del modelo NVIDIA NV-Reason-CT, un modelo de lenguajes visual 3D especializado en el análisis de tomografías computarizadas (TC) y en la generación de informes radiológicos además de responder preguntas sobre la imagen. Lo publica MedMLX, un proyecto que empaqueta pesos originales de terceros para ejecutarlos localmente en Apple Silicon usando el framework MLX y bfloat16. El repositorio no introduce entrenamiento nuevo: la model card indica explícitamente que los pesos y el método pertenecen a Andriy Myronenko y coautores de NVIDIA (arXiv:2609.27511).

La relevancia actual radica en que permite ejecutar un modelo de visión-lenguaje médico 3D sobre hardware de consumo Apple (Metal) en lugar de depender exclusivamente de GPUs de centro de datos con CUDA. Recibe volúmenes NIfTI de TC de tórax o abdomen y devuelve informes o respuestas conversacionales, con un pico de memoria MLX indicado de unos 12,5 GB para informes de tórax o abdomen. Es un repositorio muy reciente (creado el 25 de diciembre de 2026, 38 descargas) y solo está etiquetado para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | modelo de visión-lenguaje 3D (3D-VLM) conversacional; arquitectura interna detallada no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (repositorio sin cuantizar); el bundle guarda los valores BF16 de NVIDIA exactamente; el FP32 se ofrece en MedMLX/MLX-Reason-CT |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors de MLX, bfloat16 (biblioteca `mlx`), 8,7 GB en disco |

Datos adicionales: pipeline `image-text-to-text`; entrada en NIfTI (`ct.nii.gz`); requiere Python 3.13, Apple Silicon con Metal y `mlx-reason-ct > 0.10.1`.

## Arquitectura y entrenamiento
La model card describe un VLM 3D conversacional orientado a radiología, capaz de procesar volúmenes CT de tórax y abdomen y de generar informes o responder preguntas. No publica detalles de la arquitectura (número de capas, tipo de tower visual o de encoder 3D, mecanismo de atención, tamaño del modelo) ni datos del corpus de entrenamiento, número de tokens, composición del dataset o uso de RLHF/DPO. El campo de etiquetas indica `custom_code`, por lo que la carga requiere implementación propia más allá de los ejemplos estándar de `mlx-vlm` y `mlx-lm`, que según la card no pueden cargar este modelo.

El trabajo original (NVIDIA, NV-Reason-CT, arXiv:2609.27511) es la fuente del método de entrenamiento y de los pesos; este repositorio solo los reempaqueta para Apple Silicon. Se anuncia como conversión de valores BF16 exactos, sin cuantización adicional ni destilación.

## Capacidades
- Generación de informes radiológicos a partir de TC 3D de tórax y abdomen en formato NIfTI.
- Respuesta a preguntas sobre el estudio mediante el parámetro `prompt` (modo conversacional image-text-to-text).
- Razonamiento multimodal sobre volumen 3D (no imagen 2D aislada), lo que permite describir hallazgos de forma anatómicamente localizada según la card.
- Selección de región anatómica con `anatomy_region="abdomen"` para estudios abdominales.
- Salida en texto plano (`report/report.txt`) integrable en flujos automatizados.
- Ejecución local en Apple Silicon con Metal, sin depender de CUDA.
- Según las etiquetas del repositorio: capacidades conversacionales y de razonamiento médico-imagen, aunque no se documentan detalles de tool calling ni de agentes multi-paso.
- No se documentan capacidades de visión general fuera del dominio CT, ni audio, ni otros idiomas distintos del inglés.

## Casos de uso
- Investigación en radiología asistida: ejecutar el modelo localmente en un Mac de gama alta para investigar generación de borradores de informe sobre TC de tórax, con 12,5 GB de pico de memoria MLX y sin enviar datos fuera del equipo.
- Evaluación académica de VLM médicos: comparar la reproducibilidad de salidas sobre un conjunto propio de estudios NIfTI usando pesos BF16 exactos, lo que evita variaciones por cuantización.
- Desarrollo de prototipos clínicos preclínicos: generar borradores de informe de abdomen mediante `anatomy_region="abdomen"` como base de pruebas antes de cualquier validación reguladora.
- Sistemas de pregunta-respuesta sobre estudios: pasar un `prompt` para consultar hallazgos concretos de un TC y construir interfaces de revisión por parte del radiólogo.
- Integración en pipelines de investigación con el CLI `medmlx`: automatizar el procesado por lotes de series de TC convertidas a NIfTI y volcar informes en `report/report.txt` para su indexación.
- Uso como componente de agentes de experimentación vía servidor MCP (`medmlx[mcp]`), exponiendo la generación de informes como herramienta de un asistente de investigación interno.
- Validación de hardware alternativo: emplear Apple Silicon como plataforma de pruebas de modelos médicos 3D en entornos donde no hay GPUs NVIDIA disponibles, aprovechando que Metal cubre el backend.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta métricas sobre MMLU, HumanEval, GSM8K ni sobre métricas radiológicas (por ejemplo, BLEU, ROUGE o informes clínicos). Si los hubiera, corresponderían al trabajo original arXiv:2609.27511, no a esta conversión a MLX.

## Requisitos de hardware
- Memoria: pico MLX de ~12,5 GB para generar un informe de tórax o abdomen; la card advierte que hay que dejar más margen para el preprocesamiento, macOS y otras aplicaciones.
- Almacenamiento: 8,7 GB para el bundle BF16.
- GPU recomendadas: Apple Silicon con Metal (no se documentan modelos concretos de chip en la ficha); no soportado por el cargador estándar de `mlx-vlm`/`mlx-lm`.
- Cabida en GPU de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada, según el pico indicado; conviene 24 GB o más para evitar presión de memoria.
- Opciones de despliegue: CLI `medmlx run`, paquete Python `mlx-reason-ct` (`run(image_path=..., output_dir=...)`), servidor MCP `medmlx[mcp]`. No se anuncia soporte de vLLM, llama.cpp, Ollama ni TGI (son ecosistemas CUDA/no Apple Silicon).
- Latencia y throughput: no disponibles.
- Entorno: Python 3.13, Apple Silicon, Metal; `hf download MedMLX/mlx-reason-ct-bf16 --revision dbaf3dd1eb289dfe3567ba263fd1b2ba2bb4642e` para fijar los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| MedMLX/mlx-reason-ct-bf16 | no disponible | no disponible | openmdw-1.1 | Apple Silicon (MLX) | Conversión BF16 de NV-Reason-CT; 8,7 GB; solo inglés |
| nvidia/NV-Reason-CT | no disponible | no disponible | no disponible en la información | No disponible | Modelo original de NVIDIA; pesos y método de referencia |
| MedMLX/MLX-Reason-CT | no disponible | no disponible | no disponible en la información | Apple Silicon (MLX) | Bundle FP32 previo, leído por `mlx-reason-ct` 0.10.1 o anterior |

No se dispone de datos de otros VLM médicos 3D comparables en la información proporcionada.

## Limitaciones y advertencias
- Uso exclusivamente de investigación y educación; la card indica explícitamente que no está validado para uso clínico.
- Solo inglés: cualquier solicitud en castellano u otro idioma no está soportada oficialmente.
- Dominio muy acotado a TC de tórax y abdomen; no hay evidencia de comportamiento sobre otras modalidades.
- Riesgo de alucinación relevante por tratarse de un modelo generativo médico: los informes no deben interpretarse como diagnóstico.
- No se documentan sesgos, composición del dataset ni evaluación de subgrupos; la evaluación de equidad queda pendiente.
- No es compatible con las utilidades estándar `mlx-vlm`/`mlx-lm`; requiere `mlx-reason-ct > 0.10.1` o el CLI `medmlx` (las versiones 0.10.1 y anteriores solo leen el bundle FP32).
- Licencia openmdw-1.1: conviene revisar sus términos y el archivo NOTICE antes de cualquier uso más allá de investigación; no se garantiza uso comercial.
- El repositorio es una conversión de terceros: los errores del modelo original no se corrigen aquí y el mantenimiento depende de MedMLX.
- La descarga de pesos en el primer uso se hace desde un pin de revisión concreto; actualizar el pin puede romper la reproducibilidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MedMLX/mlx-reason-ct-bf16
- Archivos del repositorio: https://huggingface.co/MedMLX/mlx-reason-ct-bf16/tree/main
- Licencia: https://huggingface.co/MedMLX/mlx-reason-ct-bf16/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/mlx-reason-ct-bf16/blob/main/NOTICE
- Modelo original: https://huggingface.co/nvidia/NV-Reason-CT
- Revisión de pesos originales: https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original (arXiv): https://arxiv.org/abs/2609.27511
- Página del modelo en MedMLX: https://medmlx.org/models/mlx-reason-ct/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub del proyecto: https://github.com/MedMLX/mlx-reason-ct
- CLI MedMLX: https://github.com/MedMLX/medmlx
- Documentación (v0.11.0): https://github.com/MedMLX/mlx-reason-ct/blob/v0.11.0/README.md
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Bundle FP32 previo: https://huggingface.co/MedMLX/MLX-Reason-CT
- Banner: https://huggingface.co/MedMLX/MLX-Reason-CT/resolve/main/banner.png
- Imagen de ejemplo: https://huggingface.co/MedMLX/MLX-Reason-CT/resolve/main/showcase.png
