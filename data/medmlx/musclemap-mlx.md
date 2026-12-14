# MedMLX/musclemap-mlx

## Resumen

MuscleMap v1.4 es un modelo de segmentación de imágenes médicas desarrollado por el consorcio MuscleMap (McKay et al.) y empaquetado para Apple Silicon por MedMLX. Segmenta 113 estructuras musculares y óseas en volúmenes 3D de resonancia magnética (MRI) y tomografía computarizada (CT) en formato NIfTI. El modelo original se publicó en 2024 en la revista *J Imaging* y este repositorio constituye una conversión de los pesos publicados en Zenodo para su ejecución con MLX y Metal.

Arquitectónicamente es una UNet 2D de MONAI con una capa de entrada y 114 canales de salida (113 estructuras anatómicas más el fondo). Con 26.216.968 parámetros (unos 26,2 millones), es un modelo compacto orientado a la inferencia en dispositivo, no a la generación de texto. No dispone de ventana de contexto en el sentido de los modelos de lenguaje: procesa volúmenes de imagen por bloques (chunks) de ocho cortes con solapamiento gaussiano del 90 %.

La relevancia actual reside en que permite ejecutar un pipeline de segmentación anatómica completo en hardware Apple Silicon sin GPU dedicada, manteniendo paridad numérica con la referencia en PyTorch/MONAI cuando se usa precisión float32. La conversión preserva exactamente los 46 tensores float32 originales, sin reentrenamiento ni cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet 2D de MONAI (1 canal de entrada, 114 canales de salida) |
| Parametros totales | 26.216.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; procesa por chunks de 8 cortes) |
| Tipos de cuantizacion | float16 (`fast-fp16`, por defecto) y float32 (`source-fp32`); no se aplicó cuantización en la conversión |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (46 tensores float32), librería MLX |

## Arquitectura y entrenamiento

El modelo es una UNet 2D de MONAI con una única capa de entrada (imagen médica en escala de grises) y 114 canales de salida. Los identificadores de salida corresponden a identificadores anatómicos originales, no a índices consecutivos de canal; el fichero `labels.json` conserva todos los identificadores, nombres, lados y regiones anatómicas originales. La inferencia se realiza por bloques de ocho cortes con solapamiento gaussiano del 90 %, y el paquete restaura los logits a la rejilla de entrada antes del argmax, remapea los canales a los identificadores anatómicos y conserva la componente conexa más grande por etiqueta.

El entrenamiento y los pesos originales son obra del consorcio MuscleMap (McKay et al.), publicados en *J Imaging* en 2024. Este repositorio no ha realizado entrenamiento ni ajuste fino: es una conversión que preserva exactamente los 46 tensores float32 del checkpoint original (Zenodo 21929873, revisión de código 35a2138) para su ejecución nativa en Metal. El fichero `conversion.json` registra el inventario de tensores y la revisión de origen. No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni técnicas de RLHF/DPO, por no ser aplicables a este tipo de modelo.

## Capacidades

- Segmentación semántica 3D de 113 estructuras musculares y óseas en volúmenes de MRI y CT en formato NIfTI.
- Procesamiento por chunks con solapamiento gaussiano para volúmenes de gran tamaño.
- Preservación de identificadores anatómicos originales (nombres, lados y regiones) mediante `labels.json`.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, con precisión float16 (rápida) o float32 (paridad con la referencia).
- Integración con la CLI y el servidor MCP de MedMLX (`medmlx run musclemap`).
- API Python programática a través del paquete `musclemap-mlx`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión/segmentación.

## Casos de uso

- Análisis de composición corporal en investigación: cuantificación de masa muscular y ósea en estudios de cohorte con MRI de cuerpo completo, aprovechando la cobertura de 113 estructuras y la conservación de etiquetas anatómicas.
- Análisis clínico de sarcopenia: medición de área y volumen muscular en cortes de CT abdominal o de cadera para evaluar pérdida de masa muscular en pacientes, ejecutable en un portátil con Apple Silicon.
- Preprocesado para pipelines de radiómica: generación de máscaras anatómicas que alimenten extracción de características de textura y forma en estudios oncológicos o musculoesqueléticos.
- Planificación quirúrgica ortopédica: segmentación de estructuras óseas y musculares en CT de cadera para visualización 3D previa a intervención.
- Docencia y prototipado en imagen médica: despliegue local sin infraestructura GPU para demostraciones de segmentación anatómica con el CLI de MedMLX.
- Investigación reproducible en dispositivo: validación de pipelines de segmentación con paridad numérica frente a la referencia PyTorch/MONAI usando `precision="source-fp32"`.
- Integración en asistentes clínicos vía MCP: exposición del modelo como herramienta de segmentación a agentes que orquesten flujos de análisis de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión anatómica (Dice, IoU) en la información disponible. La model card solo reporta resultados de paridad de implementación frente a la referencia MONAI 1.3.2 / PyTorch 2.4.1 en float32:

| Prueba | Volumen | Vóxeles totales | Discrepancias `fast-fp16` | Error máximo de logits restaurados |
|---|---|---|---|---|
| CT compacto (TotalSegmentator) | 122x101x30 | 369.660 | 17 vóxeles | 9,92e-5 |
| MRI compacto (TotalSegmentator) | 117x91x20 | 212.940 | 10 vóxeles | 1,03e-4 |

En modo `source-fp32` la coincidencia fue total (todos los vóxeles finales) en ambos volúmenes, con tolerancias atol=5e-4 y rtol=1e-5. Estos resultados miden paridad de implementación en dos ejemplos compactos, no precisión anatómica frente a segmentaciones manuales.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo (26,2 M de parámetros) ocupa aproximadamente 0,1 GB en float32, por lo que la memoria unificada necesaria es mínima.
- Hardware objetivo: Apple Silicon con MLX y Metal (chips de la familia M). No se documenta soporte para GPU NVIDIA en este repositorio.
- GPU consumer: cabe holgadamente en cualquier Mac con Apple Silicon; el cuello de botella es el tamaño del volumen de entrada, no los pesos.
- Despliegue: paquete `musclemap-mlx` (PyPI), CLI de MedMLX (`medmlx[segment,mcp]`) y servidor MCP. Requiere Python 3.13 para la instalación vía `uv`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuscleMap v1.4 (este) | 26,2 M | UNet 2D, segmentación muscular/ósea | Volúmenes NIfTI por chunks | MIT | Hugging Face, Zenodo, GitHub |
| TotalSegmentator | no disponible | Segmentación anatómica general | Volúmenes CT/MRI | no disponible | Usado como referencia de validación en la model card |
| MONAI UNet de referencia | no disponible | UNet genérica | Configurable | no disponible | Framework open source |

No se dispone de datos de rendimiento comparativo (Dice/IoU) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo lingüístico: no genera texto, no razona y no soporta tool calling ni agentes por sí mismo.
- Los resultados de paridad reportados son de implementación en dos volúmenes compactos; no miden precisión anatómica frente a segmentaciones manuales ni cobertura de todas las estructuras.
- El modo `fast-fp16` introduce pequeñas discrepancias (17 de 369.660 vóxeles en CT; 10 de 212.940 en MRI) frente a la referencia float32.
- El tamaño de chunk afecta a la normalización; para comparaciones reproducibles debe usarse el mismo tamaño de chunk que la referencia.
- Riesgo de sesgo no documentado: no se dispone de información sobre la demografía o procedencia del dataset de entrenamiento original.
- Uso clínico: no se documenta validación regulatoria ni certificación como dispositivo médico; no debe usarse para diagnóstico sin supervisión facultativa.
- Licencia MIT permite uso comercial, pero debe citarse el trabajo original de McKay et al. y respetarse los ficheros `LICENSE` y `NOTICE` incluidos en el bundle.
- Dependencia de hardware Apple Silicon para la ruta MLX/Metal de este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/musclemap-mlx/
- Repositorio GitHub de la conversión: https://github.com/MedMLX/musclemap-mlx
- Documentación técnica: https://github.com/MedMLX/musclemap-mlx/blob/main/docs/technical.md
- Paquete PyPI: https://pypi.org/project/musclemap-mlx/
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original MuscleMap: https://github.com/MuscleMap/MuscleMap
- Revisión de código original: https://github.com/MuscleMap/MuscleMap/tree/35a2138a4a3a63be713bae5584632ffc6433b960
- Pesos originales en Zenodo: https://zenodo.org/records/21929873
- Paper original (J Imaging, 2024): https://doi.org/10.3390/jimaging10110262
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
