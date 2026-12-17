# MedMLX/mlx-generate-ctmr

## Resumen

MLX-Generate-CTMR es un repositorio de pesos convertidos a MLX (el framework de Apple para Apple Silicon) de los modelos NV-Generate de NVIDIA, orientados a la generación incondicional de imágenes médicas 3D sintéticas: tomografía computarizada (CT), máscaras pareadas de CT, resonancia magnética general (MR) y resonancia magnética cerebral (MR-Brain). El trabajo original corresponde a Can Zhao, Pengfei Guo y coautores de NVIDIA, con los artículos MAISI (arXiv:2409.11169) y MAISI-v2 (arXiv:2508.05772).

El repositorio no entrena ningún modelo nuevo: repaqueta los pesos publicados por NVIDIA (NV-Generate-CT, NV-Generate-MR y NV-Generate-MR-Brain) en formato safetensors para su ejecución nativa en Apple Silicon mediante la librería `mlx-generate-ctmr` y la CLI/MCP de MedMLX. Es relevante porque permite ejecutar localmente en Macs con chip de Apple un pipeline de síntesis de imagen médica 3D que originalmente está pensado para GPUs NVIDIA, algo útil en investigación y docencia con recursos limitados.

El repositorio ocupa unos 3,5 GB y se organiza en cuatro directorios (`ct/`, `mask/`, `mr/`, `mr-brain/`), cada uno con su VAE de imagen y su UNet, más un ControlNet en el caso de CT. La licencia es mixta y restrictiva (términos de NVIDIA), con uso limitado a investigación y educación y sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión 3D (VAE de imagen + UNet; ControlNet adicional en CT), según el linaje MAISI / MAISI-v2 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (metadatos del repositorio; el modelo genera volúmenes de imagen, no texto) |
| Licencia | Mixta: NVIDIA OneWay Non-Commercial License (MR general); para CT, máscaras pareadas y MR-Brain, cumplimiento conjunto de NVIDIA Open Model License y NVIDIA Community Model License |
| Formato de pesos | safetensors (nativo MLX) |
| Tamano del repositorio | 3,5 GB |
| Libreria | mlx |
| Pipeline | unconditional-image-generation |
| Modelo base | nvidia/NV-Generate-CT, nvidia/NV-Generate-MR, nvidia/NV-Generate-MR-Brain |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de la familia MAISI de NVIDIA: modelos de difusión para síntesis de imagen médica 3D de alta resolución, compuestos por un VAE de imagen que codifica y decodifica volúmenes y una UNet que actúa como red de denoising. En la variante CT se añade un ControlNet para el control condicional (por ejemplo, máscaras anatómicas pareadas), junto con un VAE y una UNet específicos para máscaras de CT aprendidas. MAISI-v2 introduce rectified flow y una pérdida contrastiva específica por región para acelerar la síntesis 3D de alta resolución, según el artículo arXiv:2508.05772.

Este repositorio concreto no aporta entrenamiento propio: los pesos se convierten a safetensors para MLX sin reentrenamiento, tal como indica la model card. No se documentan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplica a un modelo de difusión). Las innovaciones técnicas destacables pertenecen al trabajo original de NVIDIA (MAISI y MAISI-v2), no a esta conversión.

## Capacidades

- Generación incondicional de volúmenes CT sintéticos 3D de alta resolución.
- Generación de máscaras pareadas de CT aprendidas (VAE y UNet de máscaras).
- Generación de resonancia magnética general (MR) y de resonancia magnética cerebral (MR-Brain) con secuencias configurables (por ejemplo, `mri_t1` en el ejemplo de la model card).
- Control condicional mediante ControlNet en el caso de CT, con mapeo de etiquetas (`label_dict_124_to_132.json`) y base de datos de tamaños anatómicos (`all_anatomy_size_conditions.json`).
- Ejecución nativa en Apple Silicon mediante MLX, con descarga de pesos fijada a una revisión concreta.
- Integración con la CLI y el servidor MCP de MedMLX (`medmlx run mlx-generate-ctmr-ct`).
- Soporte de semilla (`seed`) para reproducibilidad en la generación.
- No es un modelo de lenguaje: no tiene tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Aumento de datos para investigación en imagen médica: generar volúmenes CT o MR sintéticos para ampliar conjuntos de entrenamiento en estudios de segmentación o detección, aprovechando que el modelo produce volúmenes 3D de alta resolución de forma incondicional.
- Docencia y formación radiológica: crear ejemplos sintéticos de CT y RM cerebral con fines ilustrativos, dado que el modelo está declarado para investigación y educación y no para uso clínico.
- Desarrollo y validación de pipelines de imagen médica en Mac: probar código de preprocesado, registro o visualización de volúmenes 3D localmente en Apple Silicon sin depender de GPUs NVIDIA, gracias a los pesos MLX.
- Evaluación de métodos de síntesis condicional: usar el ControlNet y las máscaras pareadas de CT para estudiar cómo el control anatómico afecta a la generación, con el mapeo de etiquetas y la base de datos de tamaños anatómicos incluidos.
- Prototipado de aplicaciones de privacidad diferencial o datos sintéticos: generar volúmenes que no corresponden a pacientes reales para entornos de desarrollo donde no se pueden usar datos clínicos identificables, siempre respetando las restricciones de licencia.
- Integración en flujos automatizados vía MCP: conectar la generación de volúmenes a un servidor MCP de MedMLX para orquestar experimentos reproducibles con semillas fijas y revisiones de pesos ancladas.
- Benchmarking de rendimiento en Apple Silicon: medir tiempos de inferencia y consumo de memoria de un pipeline de difusión 3D en chips M-series, comparando configuraciones CT, MR y MR-Brain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio pesa 3,5 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria más el overhead de activaciones de los volúmenes 3D, que no se documenta.
- GPU recomendadas: el repositorio está diseñado para Apple Silicon (MLX); no se documentan requisitos para GPUs NVIDIA, AMD o Intel.
- Compatibilidad con GPU de consumo: orientado a Macs con chip de Apple (M-series); no se especifican modelos concretos ni cantidades mínimas de memoria unificada.
- Opciones de despliegue: librería `mlx-generate-ctmr` (>=0.9.0), CLI y servidor MCP de MedMLX (`medmlx[generate,mcp]`), y descarga de pesos con `huggingface-hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLX-Generate-CTMR (este) | Difusión 3D médica en MLX | No disponible | No aplica | Mixta NVIDIA (no comercial en MR; restricciones en CT) | Hugging Face, 91 descargas |
| nvidia/NV-Generate-CT | Difusión 3D CT original | No disponible | No aplica | NVIDIA Open Model / Community Model (términos ambiguos según la model card) | Hugging Face |
| nvidia/NV-Generate-MR-Brain | Difusión 3D MR cerebral original | No disponible | No aplica | NVIDIA (términos del modelo base) | Hugging Face |
| nvidia/NV-Generate-MR | Difusión 3D MR general original | No disponible | No aplica | NVIDIA OneWay Non-Commercial | Hugging Face |

La comparativa se limita a los modelos originales de NVIDIA, ya que no se dispone de datos de otros modelos comparables de síntesis de imagen médica 3D en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación, y que la salida sintética no es ground truth.
- Licencia restrictiva y ambigua en CT: los metadatos de NVIDIA para CT apuntan a la Open Model License mientras que el enlace de términos apunta a la Community Model License; hasta que NVIDIA lo aclare, hay que cumplir ambas. La Community Model License restringe algunos usos de las salidas para desarrollar otros modelos de IA y condiciona el uso en producción.
- MR general es solo para investigación no comercial bajo la NVIDIA OneWay Non-Commercial License.
- Riesgo de alucinación en el sentido de generar anatomía plausible pero no real: los volúmenes sintéticos pueden contener estructuras inexistentes o atípicas y no deben interpretarse como hallazgos clínicos.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento original ni posibles sesgos demográficos o anatómicos.
- Solo inglés en metadatos; el modelo no procesa texto, por lo que no hay soporte multilingüe real.
- Dependencia de Apple Silicon: al estar en MLX, no se puede ejecutar en GPUs NVIDIA sin volver a los pesos originales.
- Repositorio con muy poca tracción (91 descargas, 0 likes) y fechas de creación/actualización en 2026; conviene verificar la revisión de pesos anclada antes de usarlo en experimentos reproducibles.
- Requiere descargar pesos de una revisión fijada y, en MR, el archivo `conversion.json` junto a `model.safetensors`; omitirlo puede romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/mlx-generate-ctmr
- Página del modelo en MedMLX: https://medmlx.org/models/mlx-generate-ctmr/
- GitHub del paquete: https://github.com/MedMLX/mlx-generate-ctmr
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original de NVIDIA: https://github.com/NVIDIA-Medtech/NV-Generate-CTMR
- NV-Generate-CT en Hugging Face: https://huggingface.co/nvidia/NV-Generate-CT
- NV-Generate-MR-Brain en Hugging Face: https://huggingface.co/nvidia/NV-Generate-MR-Brain
- Artículo MAISI-v2: https://arxiv.org/abs/2508.05772
- Artículo MAISI: https://arxiv.org/abs/2409.11169
- Artículo MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- DOI MedMLX: https://doi.org/10.64898/2026.10.28.26366762
