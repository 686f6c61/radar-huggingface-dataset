# MedMLX/medsam2-mlx

## Resumen

MedSAM2-mlx es un paquete de cinco checkpoints de MedSAM2 convertidos al formato MLX para su ejecución en Apple Silicon. MedSAM2 es un modelo de segmentación de imágenes médicas en 3D (volúmenes CT, MRI y vídeo) desarrollado por Jun Ma, Bo Wang y colaboradores (WangLab), presentado en el artículo arXiv:2504.03600. La segmentación se realiza mediante indicaciones (prompts) tipo caja delimitadora sobre un corte, que el modelo propaga a los cortes adyacentes del volumen.

El repositorio no entrena ni modifica los pesos originales: repaqueta los checkpoints publicados en wanglab/MedSAM2 (revisión `e4a6f35edd7e091619cbc0750f462f1574e23955`) preservando nombres, formas y valores de los parámetros, en archivos safetensors float32. La relevancia actual radica en que permite ejecutar segmentación médica 3D localmente en equipos Apple (Mac con chip M-series) sin GPU dedicada, algo útil para investigación y prototipado clínico.

El paquete incluye cinco checkpoints: `MedSAM2_latest`, `MedSAM2_2411`, `MedSAM2_CTLesion`, `MedSAM2_MRI_LiverLesion` y `MedSAM2_US_Heart`, todos sobre el grafo `sam2.1_hiera_t512`. El tamaño total del repositorio es de 0,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM2 (Segment Anything 2) variante Hiera-T, grafo `sam2.1_hiera_t512` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen/vídeo, no de texto) |
| Tipos de cuantización | float32 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

MedSAM2 es un modelo de segmentación basado en la arquitectura SAM2 con backbone Hiera-T y tamaño de entrada 512 (grafo `sam2.1_hiera_t512`). Está diseñado para segmentación promptable en imágenes médicas 3D y vídeo: el usuario proporciona una caja delimitadora en un corte y el modelo propaga la máscara a los cortes adyacentes (modo `propagation="both"` en el ejemplo de uso). Los detalles completos de arquitectura, datos de entrenamiento, número de tokens y metodología de ajuste están en el artículo original arXiv:2504.03600 y en el repositorio bowang-lab/MedSAM2.

Este repositorio no realiza entrenamiento ni ajuste: es una conversión directa de los pesos de wanglab/MedSAM2 a MLX, sin reentrenamiento, conservando los parámetros originales. Los cinco checkpoints corresponden a distintos dominios clínicos (lesiones CT, lesiones hepáticas en MRI, corazón en ecografía, además de las versiones generales `latest` y `2411`).

## Capacidades

- Segmentación de imágenes médicas 2D y volúmenes 3D (CT, MRI) y vídeo.
- Segmentación guiada por indicaciones (promptable): caja delimitadora (`box_xyxy_pixels`) sobre un corte o frame.
- Propagación de máscaras entre cortes adyacentes (`propagation="both"`).
- Checkpoints especializados por modalidad y órgano: `MedSAM2_CTLesion`, `MedSAM2_MRI_LiverLesion`, `MedSAM2_US_Heart`.
- Ejecución local en Apple Silicon mediante la librería MLX.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es exclusivamente un modelo de visión/segmentación.

## Casos de uso

- Segmentación de lesiones en volúmenes CT: el usuario marca una caja alrededor de la lesión en un corte y el modelo propaga la máscara a los cortes adyacentes con `propagation="both"`, útil para delimitación y medición de volumen tumoral en investigación.
- Segmentación hepática en MRI: con el checkpoint `MedSAM2_MRI_LiverLesion`, se delimita una lesión hepática en un corte y se obtiene la máscara 3D para estudios de volumetría.
- Ecocardiografía: con `MedSAM2_US_Heart`, se segmenta el corazón en vídeo de ultrasonido para análisis de función cardíaca en prototipos de investigación.
- Anotación asistida de datasets médicos: acelerar el etiquetado manual de imágenes para entrenar otros modelos, usando la caja como indicación y revisando la máscara resultante.
- Prototipado en Mac sin GPU dedicada: investigadores con equipos Apple Silicon pueden ejecutar el pipeline completo localmente gracias a la conversión MLX y a los pesos en safetensors.
- Integración en pipelines de análisis de imagen con NIfTI: el ejemplo de la model card acepta `ct.nii.gz` como entrada y devuelve máscaras en `output_dir`, lo que facilita su incorporación en flujos de trabajo existentes.
- Educación y demostraciones: al ser un modelo de investigación con licencia CC-BY-SA-4.0, es adecuado para docencia y presentaciones sobre segmentación médica promptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo original (arXiv:2504.03600) para los resultados de evaluación de MedSAM2.

## Requisitos de hardware

- Repositorio de 0,8 GB en total para los cinco checkpoints en float32; cada checkpoint individual ocupa una fracción de ese tamaño (no se detalla por checkpoint).
- Diseñado para Apple Silicon (MLX); no se documentan requisitos de VRAM concretos.
- Al ser float32 y un backbone Hiera-T con entrada 512, el modelo está pensado para ejecutarse en memoria unificada de chips M-series; no se especifican modelos de chip mínimos.
- Opciones de despliegue: librería `medsam2-mlx` (Python 3.13, instalación con `uv pip install "medsam2-mlx>=0.6.0"`), descarga de pesos con `huggingface-hub` (`hf download`), y la CLI `medmlx run medsam2` para el checkpoint de lesiones CT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedSAM2-mlx (este) | no disponible | entrada 512, volúmenes 3D y vídeo | CC-BY-SA-4.0 | Hugging Face (MLX) |
| MedSAM2 (wanglab) | no disponible | entrada 512, volúmenes 3D y vídeo | CC-BY-SA-4.0 (uso investigación y educación) | Hugging Face / GitHub (PyTorch) |
| SAM2 (Meta) | no disponible | imagen/vídeo 2D | licencia propia de Meta | Hugging Face / GitHub |

La diferencia principal frente a MedSAM2 original es el formato (MLX frente a PyTorch) y el empaquetado de cinco checkpoints; frente a SAM2 genérico, MedSAM2 está ajustado para dominios médicos 3D. No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto únicamente para investigación y educación; no está validado para uso clínico.
- La licencia CC-BY-SA-4.0 impone compartir bajo la misma licencia las obras derivadas y requiere atribución (ver NOTICE); la model card original también restringe a investigación y educación.
- Es un modelo de segmentación de visión: no procesa texto ni idiomas, por lo que no aplica evaluación multilingüe.
- Al ser una conversión sin reentrenamiento, hereda cualquier sesgo o limitación de los pesos originales de MedSAM2.
- Requiere una indicación (caja delimitadora) sobre un corte; la calidad de la máscara depende de la correcta elección de la caja y del frame.
- Riesgo de alucinación de máscaras en regiones sin lesión real; se recomienda revisión humana en cualquier aplicación sensible.
- No se documentan requisitos mínimos de hardware ni rendimiento medido en Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/medsam2-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/medsam2-mlx/
- GitHub de medsam2-mlx: https://github.com/MedMLX/medsam2-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/medsam2-mlx/tree/main
- Artículo MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Modelo base (wanglab/MedSAM2): https://huggingface.co/wanglab/MedSAM2
- Repositorio original: https://github.com/bowang-lab/MedSAM2
- Artículo MedSAM2: https://arxiv.org/abs/2504.03600
- Checkpoint CT lesion (paquete individual): https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Licencia CC-BY-SA-4.0: https://huggingface.co/MedMLX/medsam2-mlx/blob/main/LICENSE_CC_BY_SA_4.0.txt
- NOTICE: https://huggingface.co/MedMLX/medsam2-mlx/blob/main/NOTICE
