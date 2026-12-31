# MedMLX/nnunet-liver-mlx

## Resumen

nnunet-liver-mlx es un repositorio de MedMLX que empaqueta los pesos del modelo nnU-Net para segmentación de hígado y tumores en TC (tomografía computarizada) 3D, convertidos al framework MLX de Apple para ejecución nativa en Apple Silicon (Metal). El modelo original procede de la suite nnU-Net de Fabian Isensee y coautores (MIC-DKFZ/nnUNet), y los pesos del checkpoint de hígado fueron entrenados por Abbu J. Este repositorio únicamente redistribuye los pesos publicados en Zenodo (registro 18807203) en formato compatible con MLX, acompañados de código Python para inferencia local.

El problema que resuelve es la segmentación automática de dos etiquetas (hígado y tumor hepático) a partir de volúmenes NIfTI de TC 3D, ejecutándose íntegramente en el dispositivo sin requerir GPU dedicada ni servicios en la nube. Es relevante porque permite a investigadores en imagen médica procesar estudios en un Mac con chip Apple Silicon, facilitando prototipado, educación e investigación con datos sensibles que pueden permanecer locales.

El paquete se distribuye como modelo MLX con pipeline `image-segmentation`, licencia CC-BY-4.0, idioma inglés y un tamaño de repositorio de aproximadamente 0,1 GB. Está etiquetado explícitamente como modelo de investigación, no validado para uso clínico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (CNN de segmentación 3D, configuración auto-adaptada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de segmentación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | MLX (compatible con el paquete `nnunet-mlx`); pesos originales nnU-Net redistribuidos |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, una arquitectura de red convolucional (typically una U-Net 3D adaptada automáticamente a las características del dataset, incluyendo resolución, parches y número de canales). nnU-Net se caracteriza por su estrategia de auto-configuración que ajusta el pipeline de entrenamiento a las propiedades de los datos sin intervención manual significativa. El checkpoint concreto corresponde a la tarea de segmentación de hígado y tumor hepático, con dos clases de salida sobre volúmenes de TC.

Los pesos originales fueron publicados en Zenodo (registro 18807203) por el equipo de MIC-DKFZ y este repositorio los repaqueta para MLX sin reentrenamiento. No se dispone de información en la model card sobre número de tokens (no aplica), composición del dataset de entrenamiento, tamaño del conjunto de volúmenes usados ni detalles de procesos de RLHF o DPO (no aplicables a modelos de segmentación). La innovación técnica principal del repositorio es la portabilidad a MLX, permitiendo inferencia nativa en Apple Silicon con Metal, que constituye el objetivo declarado de MedMLX (on-device medical imaging AI).

## Capacidades

- Segmentación de hígado y tumor hepático en volúmenes de TC 3D en formato NIfTI.
- Procesamiento de imágenes médicas 3D con salida como máscara (mask) en el directorio de salida.
- Ejecución local en Apple Silicon sin dependencia de GPU dedicada ni servicios en la nube.
- Integración con la CLI de MedMLX y un servidor MCP (Model Context Protocol) para uso como herramienta.
- Uso programático mediante Python (`nnunet_mlx.named_models.liver.run`).
- Descarga automática de pesos desde Hugging Face en una revisión fijada (revisión `3305c7d4ced25e41fbd47a62de52971e6624eaf5`).
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión genérica, tool calling conversacional, agentes ni multilingüismo (solo etiqueta `en`).

## Casos de uso

- Investigación en imagen médica: procesar cohortes de TC hepática para obtener máscaras de hígado y tumor y calcular volúmenes o métricas de segmentación sin enviar datos a la nube, gracias a la ejecución local en Apple Silicon.
- Prototipado rápido de pipelines de análisis hepático: usar la CLI de MedMLX para ejecutar `medmlx run nnunet-liver image_path=ct.nii.gz output_dir=nnunet-liver` y validar resultados en un Mac antes de escalar a infraestructura dedicada.
- Educación y formación: demostrar segmentación 3D en entornos docentes con hardware de consumo Apple, sin necesidad de GPUs NVIDIA ni de configurar frameworks de deep learning complejos.
- Integración en flujos asistidos por agentes: exponer el modelo a través del servidor MCP de MedMLX para que un agente o asistente pueda invocar la segmentación como herramienta dentro de un pipeline de investigación (por ejemplo, automatización de análisis de estudios en un entorno controlado).
- Validación de datos anonimizados localmente: al ejecutarse en el dispositivo, los NIfTI pueden mantenerse dentro del entorno del investigador durante la generación de máscaras, reduciendo la exposición de datos sensibles.
- Comparación y referencia metodológica: emplear este checkpoint como baseline reproducible de nnU-Net para hígado frente a modelos propios, aprovechando que los pesos originales y la metodología están documentados y citables (Nature Methods, 2021).
- Desarrollo de herramientas de ahorro de tiempo para radiólogos (en contexto de investigación): generar contornos preliminares de hígado y tumor para revisión humana, sin uso clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa aproximadamente 0,1 GB, pero no se detalla el consumo de memoria durante la inferencia 3D.
- GPU recomendadas: Apple Silicon con Metal (requisito declarado por el repositorio: "Apple Silicon · Metal · Python 3.13"). No se especifican modelos concretos de chip (M1, M2, M3, M4, Pro, Max, Ultra).
- Cabe en consumer GPU: sí, en equipos Apple Silicon; no se indica compatibilidad con GPUs NVIDIA, AMD ni CPUs x86 en esta información.
- Opciones de despliegue: MLX (paquete `nnunet-mlx`), CLI de MedMLX (`medmlx[segment,mcp]`), servidor MCP, y uso programático desde Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| nnunet-liver-mlx | nnU-Net 3D (MLX) | Volumen TC 3D NIfTI | CC-BY-4.0 | Hugging Face (MLX) |
| nnU-Net original (checkpoint hígado, Zenodo 18807203) | nnU-Net 3D (PyTorch) | Volumen TC 3D NIfTI | CC-BY-4.0 (según repositorio) | Zenodo / MIC-DKFZ/nnUNet |
| Otros modelos de segmentación hepática (p. ej. TotalSegmentator, modelos MONAI) | Varias (CNN/transformer) | Volumen TC 3D | no disponible en esta información | no disponible en esta información |

Nota: la información disponible no permite establecer comparaciones cuantitativas de rendimiento con alternativas; los datos de licencia de terceros no están verificados en este documento.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use".
- Sesgos conocidos: no disponibles; el modelo se entrenó presumiblemente con datos de un dominio concreto de TC hepática, sin información sobre composición demográfica ni de centros.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de segmentaciones erróneas o falsos positivos/negativos en tumores pequeños o anomalías de realce; no se documentan métricas de precisión.
- Limitaciones de contexto o idioma: solo etiqueta `en`; la salida son máscaras, no texto; no hay información sobre rango de intensidades, tamaño de vóxel o preprocesado requerido más allá de la entrada NIfTI.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el uso clínico está excluido por los propios avisos del repositorio; deben citarse nnU-Net (Isensee et al., 2021) y MedMLX (Sandoval et al., 2026).
- Dependencia de plataforma: requiere Apple Silicon con Metal y Python 3.13, lo que limita su portabilidad fuera del ecosistema Apple.
- Reproducibilidad: los pesos se descargan en una revisión fijada (`3305c7d4ced25e41fbd47a62de52971e6624eaf5`); conviene fijar esa revisión en producción.
- Inferencia: el campo `inference: false` en los metadatos de la model card sugiere que no está integrada en el pipeline `image-segmentation` de Hugging Face, sino que se ejecuta mediante el paquete `nnunet-mlx`.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-liver-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-liver-mlx/tree/main
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper original nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Preprint nnU-Net (arXiv:1809.10486): https://arxiv.org/abs/1809.10486
- Pesos originales (Zenodo 18807203): https://zenodo.org/records/18807203
- Licencia: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/LICENSE
- Avisos legales (NOTICE): https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/NOTICE
