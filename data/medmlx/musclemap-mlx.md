# MedMLX/musclemap-mlx

## Resumen

MuscleMap v1.4 es un modelo de segmentación semántica 3D de imágenes médicas (MRI y CT de cuerpo completo) que identifica 113 estructuras musculares y óseas. El modelo original es obra del consorcio MuscleMap (McKay et al.), publicado en *J Imaging* en 2024; el repositorio que nos ocupa, MedMLX/musclemap-mlx, es una conversión de los pesos originales al framework MLX de Apple para ejecución en Apple Silicon mediante Metal. La conversión la realiza el proyecto MedMLX y no implica reentrenamiento ni cuantización: preserva los 46 tensores float32 del checkpoint original.

Técnicamente se trata de una UNet 2D de MONAI con un canal de entrada y 114 canales de salida (113 estructuras anatómicas más fondo), que procesa volúmenes NIfTI en rodajas (chunks) de 8 slices con 90% de solape gaussiano y reconstruye la máscara 3D final. Con 26.216.968 parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto pensado para inferencia local en equipos de sobremesa y portátiles con chip Apple.

Su relevancia actual reside en la disponibilidad de un pipeline médico de segmentación de cuerpo completo ejecutable sin GPU dedicada ni servicios en la nube, con una verificación de paridad numérica frente a la referencia PyTorch/MONAI publicada por el autor de la conversión. La licencia MIT tanto del checkpoint original como del bundle facilita su integración en herramientas clínicas de investigación y en flujos de análisis morfométrico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNet 2D de MONAI (1 canal de entrada, 114 canales de salida) |
| Parámetros totales | 26.216.968 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; procesa chunks de 8 slices) |
| Tipos de cuantización | no se aplica cuantización; precisión fp16 (`fast-fp16`, por defecto) y fp32 (`source-fp32`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (46 tensores float32, conversión exacta del checkpoint original) |

## Arquitectura y entrenamiento

La red es una UNet 2D de MONAI con un único canal de entrada y 114 canales de salida. Los identificadores de salida corresponden a IDs anatómicos originales, no a índices consecutivos de canal; el archivo `labels.json` conserva nombres, lados y regiones de las 113 estructuras. El pipeline de inferencia restaura los logits a la rejilla de entrada antes del argmax, remapea los canales a los IDs anatómicos y conserva la componente conectada más grande por etiqueta. El procesamiento se realiza por chunks de 8 slices con 90% de solape gaussiano, y el tamaño de chunk afecta a la normalización, por lo que debe mantenerse constante en comparaciones.

El entrenamiento no forma parte de este repositorio: los pesos proceden del checkpoint del editor MuscleMap v1.4 (Zenodo 21929873, revisión de código 35a2138) y la conversión a MLX no introduce entrenamiento ni cuantización. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset, ni uso de RLHF/DPO (no aplicables a un modelo de segmentación). La innovación destacable es la conversión fiel a MLX/Metal con verificación de paridad: en precisión `source-fp32` el pipeline nativo coincide en todos los vóxeles finales con la referencia MONAI 1.3.2 / PyTorch 2.4.1 sobre los volúmenes de test compactos de TotalSegmentator (CT 122x101x30 y MRI 117x91x20), con errores máximos de logits restaurados de 9,92e-5 y 1,03e-4 (dentro de atol=5e-4, rtol=1e-5).

## Capacidades

- Segmentación 3D de 113 estructuras musculares y óseas en imágenes MRI y CT de cuerpo completo en formato NIfTI.
- Procesamiento por chunks de 8 slices con solape gaussiano del 90% para volúmenes de gran tamaño.
- Salida con IDs anatómicos originales, nombres, lados y regiones preservados vía `labels.json`.
- Postprocesado integrado: restauración de logits a la rejilla de entrada, remapeo de canales y retención de la componente conectada mayor por etiqueta.
- Dos modos de precisión: `fast-fp16` (por defecto) y `source-fp32` (reproduce las máscaras de referencia del upstream).
- Ejecución en Apple Silicon mediante MLX y Metal, sin necesidad de GPU dedicada.
- Integración con la CLI y el servidor MCP de MedMLX, y paquete standalone `musclemap-mlx`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Análisis morfométrico de músculo y hueso en cohortes de investigación: el modelo segmenta 113 estructuras en volúmenes MRI/CT de cuerpo completo, permitiendo calcular áreas y volúmenes por región con IDs anatómicos estables entre estudios.
- Cuantificación de sarcopenia y pérdida de masa muscular: la segmentación por lados y regiones permite comparar masa muscular entre visitas de un mismo paciente en un portátil con Apple Silicon, sin subir datos clínicos a la nube.
- Planificación de radioterapia y cirugía ortopédica: la identificación de estructuras óseas y musculares concretas sirve como base para delimitación de órganos en riesgo y para la planificación de abordajes.
- Investigación en composición corporal: el modelo permite extraer métricas de grasa y músculo en estudios de imagen de cuerpo completo dentro de pipelines reproducibles con la CLI de MedMLX.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, los estudios no salen del equipo, lo que facilita el cumplimiento en entornos clínicos con datos sensibles.
- Prototipado y validación de pipelines de imagen médica: la paridad numérica verificada frente a MONAI/PyTorch permite usar el modelo como referencia rápida en Mac durante el desarrollo, antes de escalar a infraestructura con GPU.
- Automatización por agentes vía MCP: el servidor MCP de MedMLX permite invocar la segmentación desde asistentes y flujos automatizados de análisis de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión anatómica (Dice, IoU) en la información disponible. Los únicos datos cuantitativos son de paridad de implementación frente a la referencia MONAI 1.3.2 / PyTorch 2.4.1:

| Prueba | Volumen | Resultado |
|---|---|---|
| Paridad `source-fp32` vs referencia | CT TotalSegmentator compacto (122x101x30) | Coincidencia en todos los vóxeles finales; error máx. de logits restaurados 9,92e-5 |
| Paridad `source-fp32` vs referencia | MRI TotalSegmentator compacto (117x91x20) | Coincidencia en todos los vóxeles finales; error máx. de logits restaurados 1,03e-4 |
| Diferencia `fast-fp16` vs referencia | CT (369.660 vóxeles) | 17 vóxeles distintos |
| Diferencia `fast-fp16` vs referencia | MRI (212.940 vóxeles) | 10 vóxeles distintos |

Estos resultados miden paridad de implementación sobre dos ejemplos compactos, no exactitud anatómica frente a segmentaciones manuales ni cobertura de todas las estructuras.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo (26,2 M de parámetros, repo de 0,1 GB) cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon. El consumo depende del tamaño del volumen y del chunk de 8 slices.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal. No está pensado para GPU NVIDIA/AMD en este repositorio.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: CLI de MedMLX (`medmlx run musclemap ...`), servidor MCP de MedMLX, paquete Python standalone `musclemap-mlx>=0.4.0`, o uso directo con MLX pasando `weights_path` a una copia local del bundle.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuscleMap v1.4 (MedMLX/musclemap-mlx) | 26,2 M | Volúmenes NIfTI 3D, chunks de 8 slices | Segmentación de 113 estructuras músculo-hueso en MRI/CT | MIT | Hugging Face, PyPI, GitHub |
| Checkpoint original MuscleMap v1.4 (Zenodo 21929873) | 26,2 M | Idéntico | Idéntico | MIT | Zenodo, GitHub |
| TotalSegmentator (referencia usada en la validación) | no disponible | Volúmenes CT/MRI | Segmentación anatómica general | no disponible en esta ficha | no disponible en esta ficha |

La comparativa se limita al checkpoint original, del que este repositorio es una conversión exacta, y a TotalSegmentator, empleado como referencia de paridad en la validación del autor. No se dispone de datos de rendimiento comparativo frente a otros modelos de segmentación muscular.

## Limitaciones y advertencias

- Los resultados de paridad se obtuvieron sobre dos volúmenes compactos de TotalSegmentator; no miden exactitud anatómica frente a segmentaciones manuales ni cobertura de las 113 estructuras.
- El tamaño de chunk afecta a la normalización; comparaciones entre ejecuciones deben usar el mismo chunk (8 slices) y el mismo solape (90%).
- `fast-fp16` (por defecto) no es idéntico a la referencia: difiere en 17 de 369.660 vóxeles CT y 10 de 212.940 vóxeles MRI. Para reproducir las máscaras upstream debe usarse `source-fp32`.
- Modelo de investigación: no se han publicado validaciones clínicas ni datos de sesgo por población, equipo o protocolo de adquisición en la información disponible.
- Riesgo de fallo en estructuras no representadas en el entrenamiento original o en imágenes con artefactos, metales o campos de visión parciales.
- Requiere imágenes en formato NIfTI; no procesa DICOM directamente según la documentación disponible.
- Licencia MIT permite uso comercial, pero debe conservarse la atribución a McKay et al. y citarse el paper original y el paper de MedMLX.
- Dependencia del ecosistema Apple Silicon (MLX/Metal); no es ejecutable en GPU NVIDIA sin conversión adicional.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/musclemap-mlx/
- GitHub de la conversión: https://github.com/MedMLX/musclemap-mlx
- Documentación técnica de la conversión: https://github.com/MedMLX/musclemap-mlx/blob/main/docs/technical.md
- Paquete PyPI: https://pypi.org/project/musclemap-mlx/
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original de MuscleMap: https://github.com/MuscleMap/MuscleMap
- Revisión de código original: https://github.com/MuscleMap/MuscleMap/tree/35a2138a4a3a63be713bae5584632ffc6433b960
- Paper original (J Imaging, 2024): https://doi.org/10.3390/jimaging10110262
- Checkpoint original (Zenodo): https://zenodo.org/records/21929873
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
