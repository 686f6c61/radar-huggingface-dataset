# khuhm/DAGG

## Resumen

DAGG (Decouple and Reason) es un modelo de investigación para segmentación y grounding visual en TC de tórax 3D a partir de hallazgos descritos en texto libre. Lo desarrollan Kwang-Hyun Uhm, Inhwa Son y Sung-Jea Ko, y se presenta en MICCAI 2026 con el título "Decouple and Reason: Anatomically Guided Two-Stage Voxel-Level Grounding of Free-Text Findings in 3D Chest CT". Resuelve el problema de llevar una frase clínica (por ejemplo, un hallazgo radiológico) a una región voxel a voxel en el volumen de TC, algo necesario para informes estructurados, cuantificación de lesiones y control de calidad de radiología asistida.

El repositorio publicado no contiene un modelo único, sino dos checkpoints de inferencia correspondientes a una arquitectura de dos etapas (Stage 1 y Stage 2): el Stage 1 produce una unión anatómica a nivel de voxel y el Stage 2 refina el grounding guiado por anatomía. El paquete ocupa 0,9 GB en el repositorio de Hugging Face, con pesos en formato PyTorch (`model.pth`), contratos de inferencia en JSON, particiones exactas de casos y documentación de reproducibilidad.

Es relevante ahora porque el código y la documentación de la publicación están en actualización: los checkpoints liberados son reentrenamientos que pueden diferir de los resultados del paper, y el autor advierte explícitamente de que no son los checkpoints históricos del artículo ni los de la competición. Además, el modelo no es un dispositivo médico y no está validado para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se describe en la información proporcionada; pipeline de dos etapas con decouple y reason guiado por anatomía) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen/vídeo 3D, no de texto) |
| Tipos de cuantizacion | No disponible (solo checkpoints de inferencia en PyTorch; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pth`: `stage1/model.pth`, `stage2/model.pth`) |
| Tarea | Segmentación 3D y grounded visual grounding de hallazgos en texto libre sobre TC de tórax |
| Entrada | Volumen CT nativo (`.nii.gz` en el ejemplo de uso) |
| Tamaño del repo | 0,9 GB |
| Librería | PyTorch |
| Fecha de creación | 2026-12-06 |
| Última actualización | 2026-12-27 |

## Arquitectura y entrenamiento

La información disponible describe DAGG como una aproximación de "Decouple and Reason" en dos etapas con guiado anatómico para grounding a nivel de voxel de hallazgos en texto libre sobre TC de tórax en 3D. La implementación nativa del Stage 1 está fijada al commit `7d545c573d8b5359f08789e481fd036305da23e3` del repositorio de GitHub `khuhm/DAGG`, y el pipeline se invoca mediante `stage1_native.py` con un fichero `configs/stage1.json`, un checkpoint `stage1/model.pth` y salida en `.nii.gz`.

Ambos checkpoints liberados se entrenaron con la misma partición de 2.693 casos de entrenamiento y 299 de validación interna, extraída del pool de entrenamiento del Challenge de 2.992 casos. El autor advierte de que la partición por defecto del código público (2.692/300) no describe estos pesos; las listas exactas de IDs están en `splits/stage1_epoch0085.json` y `splits/stage2_epoch0053.json`. Los números de época asociados son 85 para Stage 1 y 53 para Stage 2. No se dispone de datos sobre tokens de entrenamiento, composición del dataset, número de parámetros congelados ni si se empleó RLHF o DPO; tampoco se especifica si el codificador de texto está incluido, de hecho la model card indica que los pesos del codificador de texto y de terceros no se incluyen en el repositorio.

## Capacidades

- Segmentación 3D de volúmenes de TC de tórax a nivel de voxel, con salida en formato NIfTI (`.nii.gz`) en el ejemplo de inferencia nativa.
- Grounding visual de hallazgos descritos en texto libre: mapear una frase de un informe a una región anatómica concreta.
- Flujo de dos etapas: Stage 1 genera una unión anatómica a nivel de voxel y Stage 2 aplica una etapa de razonamiento guiada por anatomía.
- Capacidad de comprobar geometría en CPU mediante `python stage1_native.py --geometry-check`, pensada como test sintético; la inferencia real está orientada a GPU.
- Auditoría de reproducibilidad publicada: contratos de inferencia, particiones exactas, procedencia (`RELEASE_PROVENANCE.md`) y sumas SHA256.
- No se reportan capacidades de generación de texto, tool calling, agentes, visión general ni audio.
- El repositorio no incluye datasets, datos de pacientes, pesos del codificador de texto ni pesos de modelos de terceros.

## Casos de uso

- Cuantificación de lesiones en TC: dado un hallazgo textual (por ejemplo, "nódulo en lóbulo superior derecho"), el pipeline produce una máscara de voxeles que permite medir volumen y diámetro de forma reproducible antes y después de un tratamiento.
- Investigación en grounding radiológico: usar los checkpoints como baseline para comparar métodos de grounding de texto libre en 3D sobre el pool de entrenamiento del Challenge, gracias a las particiones y IDs publicadas en `splits/`.
- Validación interna de modelos de informe automático: generar informes de radiología y después comprobar con DAGG si cada frase está respaldada por la región anatómica correspondiente en la imagen.
- Control de calidad de anotaciones: segmentación previa en conjuntos de TC para comparar con anotaciones humanas y detectar desviaciones en la delimitación de estructuras.
- Preparación de datasets de investigación clínica: generar máscaras de unión anatómica del Stage 1 para filtrar o enriquecer volúmenes antes de entrenar otros modelos de visión médica.
- Reproducción académica: seguir el commit fijado del repositorio de GitHub, verificar las sumas SHA256 y reproducir la partición exacta de entrenamiento/validación para comparar resultados con el paper de MICCAI 2026.
- Integración en pipelines de investigación hospitalaria (no clínica): procesamiento por lotes de volúmenes `.nii.gz` con checkpoints de inferencia-only para explorar hallazgos en cohortes retrospectivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados obtenidos con los checkpoints actualmente liberados pueden diferir de los reportados en el paper, y no se incluyen métricas numéricas.

## Requisitos de hardware

- El tamaño del repositorio es de 0,9 GB, mayoritariamente pesos PyTorch en `stage1/model.pth` y `stage2/model.pth`; no se dispone del desglose exacto por checkpoint ni del número de parámetros, por lo que no se puede estimar la VRAM exacta de inferencia.
- La model card indica que la inferencia real está orientada a GPU; el único modo CPU documentado es el test sintético de geometría (`--geometry-check`).
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) ni si el modelo cabe en GPU de consumo.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama, TGI ni herramientas equivalentes; el único camino publicado es ejecutar el código Python nativo del repositorio de GitHub en el commit `7d545c573d8b5359f08789e481fd036305da23e3` con `stage1_native.py` y `--device cuda`.
- Latencia y throughput no disponibles.
- El flujo requiere `snapshot_download(repo_id="khuhm/DAGG")` desde `huggingface_hub`, verificación con `sha256sum -c SHA256SUMS` y la instalación de `requirements-stage1.txt`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación 3D o grounding de texto en TC de tórax, ni datos de rendimiento para establecer una comparación fiable.

## Limitaciones y advertencias

- Los checkpoints publicados son reentrenamientos de Stage 1 y Stage 2 y no corresponden a los checkpoints históricos del paper ni a los de la competición; los resultados pueden diferir de los reportados en MICCAI 2026.
- El código público y la documentación de publicación están en proceso de actualización, por lo que el estado del repositorio puede cambiar.
- No es un dispositivo médico y no ha sido validado para la toma de decisiones clínicas; su uso queda restringido a investigación.
- La partición de entrenamiento/validación de los pesos (2.693/299) no coincide con la partición por defecto del código público (2.692/300); usar `splits/` para reproducir.
- El repositorio no incluye datasets, datos de pacientes, pesos del codificador de texto ni pesos de terceros, que quedan sujetos a sus propios términos.
- Requiere cumplimiento normativo adicional para uso con datos de pacientes (RGPD y regulación de dispositivos médicos en la UE, por ejemplo); la licencia MIT cubre el código y los pesos, no el uso clínico.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni robustez fuera de las cohortes empleadas.
- Se recomienda verificar la integridad de los ficheros con `SHA256SUMS` antes de cualquier uso, dada la naturaleza de investigación del release.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khuhm/DAGG
- Repositorio de código en GitHub: https://github.com/khuhm/DAGG
- Commit fijado de la implementación nativa del Stage 1: https://github.com/khuhm/DAGG/tree/7d545c573d8b5359f08789e481fd036305da23e3
- Artículo: Kwang-Hyun Uhm, Inhwa Son, Sung-Jea Ko. "Decouple and Reason: Anatomically Guided Two-Stage Voxel-Level Grounding of Free-Text Findings in 3D Chest CT." MICCAI 2026.
- Ficheros de auditoría y procedencia en el propio repositorio: `docs/reproducibility.md`, `RELEASE_PROVENANCE.md`, `SHA256SUMS`, `splits/stage1_epoch0085.json`, `splits/stage2_epoch0053.json`, `configs/stage1.json`, `configs/stage2.json`.
