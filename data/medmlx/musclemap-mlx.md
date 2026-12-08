# MedMLX/musclemap-mlx

## Resumen

MuscleMap v1.4 para MLX es un modelo de segmentación de imágenes médicas que identifica 113 estructuras musculares y óseas en volúmenes 3D de resonancia magnética (MRI) y tomografía computarizada (CT) en formato NIfTI. Los pesos originales son obra del consorcio MuscleMap (McKay et al.), publicado en el Journal of Imaging en 2024; este repositorio de MedMLX se limita a reempaquetar esos pesos para su ejecución nativa en Apple Silicon mediante MLX y Metal, sin reentrenamiento ni cuantización.

El modelo es una UNet 2D de MONAI con una única canal de entrada y 114 canales de salida (113 estructuras anatómicas más fondo), y un total de 26.216.968 parámetros. La conversión preserva exactamente los 46 tensores float32 del checkpoint original, por lo que el comportamiento numérico es equivalente al de la referencia PyTorch/MONAI.

Su relevancia radica en que permite ejecutar segmentación anatómica de cuerpo completo en hardware de consumo Apple (chips M-series) sin depender de GPU NVIDIA ni de servicios en la nube, lo que facilita flujos de investigación y análisis de imagen médica local. La licencia MIT del checkpoint original se mantiene en este bundle.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNet 2D de MONAI (1 canal de entrada, 114 canales de salida) |
| Parámetros totales | 26.216.968 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantización | no disponible; el bundle preserva los tensores float32 originales sin cuantizar |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La arquitectura es una UNet 2D de MONAI con una sola canal de entrada y 114 canales de salida. Los identificadores de salida corresponden a identificadores anatómicos originales, no a índices consecutivos de canal; el archivo `labels.json` conserva todos los identificadores, nombres, lados y regiones anatómicas originales. El archivo `config.json` contiene la configuración del publicador.

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni sobre si hubo RLHF/DPO, ya que no es un modelo generativo de lenguaje. La conversión a MLX preserva exactamente los 46 tensores float32 del checkpoint original de MuscleMap v1.4 (Zenodo 21929873, revisión de código fuente 35a2138) sin entrenamiento ni cuantización; el archivo `conversion.json` registra el inventario de tensores y la revisión de origen. El pipeline nativo en Metal restaura los logits a la rejilla de entrada antes del argmax, remapea los canales a los identificadores anatómicos originales y conserva el mayor componente conectado por etiqueta. El tamaño de chunk afecta a la normalización, por lo que debe usarse el mismo tamaño de chunk en comparaciones.

## Capacidades

- Segmentación de 113 estructuras musculares y óseas en volúmenes 3D de MRI y CT en formato NIfTI.
- Procesamiento por chunks de cortes (por ejemplo, chunks de ocho cortes con solapamiento gaussiano del 90 %), lo que permite manejar volúmenes de gran tamaño.
- Restauración de logits a la rejilla de entrada y remapeo de canales a identificadores anatómicos originales.
- Retención del mayor componente conectado por etiqueta para reducir fragmentación de la segmentación.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI y el servidor MCP de MedMLX, y con el paquete independiente `musclemap-mlx`.
- Soporte de rutas de pesos locales mediante el parámetro `weights_path`.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Análisis de composición corporal en investigación: el modelo segmenta 113 estructuras musculares y óseas en volúmenes de MRI de cuerpo completo, lo que permite cuantificar volúmenes musculares por región y lado en estudios longitudinales.
- Segmentación de CT para planificación quirúrgica: a partir de un CT en NIfTI, el pipeline genera máscaras anatómicas de músculo y hueso que pueden superponerse a la imagen original para revisión clínica preliminar.
- Procesamiento local en portátiles Apple: investigadores con MacBook o Mac Studio pueden ejecutar la segmentación sin GPU NVIDIA ni conexión a la nube, gracias a la implementación MLX/Metal.
- Integración en flujos automatizados de imagen médica: la CLI de MedMLX y el servidor MCP permiten encadenar la segmentación con otras herramientas de análisis dentro de un pipeline reproducible.
- Docencia y validación de algoritmos: el paquete conserva los identificadores anatómicos originales y el mayor componente conectado, lo que facilita comparar resultados frente a la referencia PyTorch/MONAI con el mismo tamaño de chunk.
- Preprocesado para modelos posteriores: las máscaras de músculo y hueso generadas pueden alimentar modelos de clasificación o cuantificación que operen sobre regiones anatómicas concretas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre Apple Silicon, los volúmenes médicos no necesitan salir del dispositivo del investigador.

## Benchmarks y rendimiento

La model card reporta resultados de paridad de implementación, no de precisión anatómica frente a segmentaciones manuales. Con MONAI 1.3.2 y PyTorch 2.4.1 como referencia float32, el pipeline nativo en Metal coincidió en todos los vóxeles finales sobre los volúmenes de test compactos de TotalSegmentator CT (122x101x30) y MRI (117x91x20), en la revisión de código fuente `d89e47f73d24f5fba732a715aeb6fdc0ae34526b`. Ambos usaron chunks de ocho cortes y solapamiento gaussiano del 90 %.

| Prueba | Volumen | Error máximo de logits restaurados | Tolerancia | Coincidencia de vóxeles |
|---|---|---|---|---|
| TotalSegmentator compact CT | 122x101x30 | 9,92e-5 | atol=5e-4, rtol=1e-5 | Todos los vóxeles finales |
| TotalSegmentator compact MRI | 117x91x20 | 1,03e-4 | atol=5e-4, rtol=1e-5 | Todos los vóxeles finales |

Estos resultados miden paridad de implementación en dos ejemplos compactos y no la precisión anatómica frente a segmentaciones manuales ni la cobertura de todas las estructuras. No se han publicado resultados de benchmarks de precisión anatómica en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 26,2 M de parámetros en float32 (aproximadamente 105 MB de pesos) y el repo ocupa 0,1 GB, por lo que la memoria necesaria depende principalmente del tamaño del volumen de entrada y del chunk.
- GPU recomendadas: Apple Silicon (chips M-series) con MLX y Metal; no se mencionan requisitos para GPU NVIDIA en esta implementación.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se especifican modelos concretos de GPU NVIDIA.
- Opciones de despliegue: CLI de MedMLX (`medmlx run musclemap`), servidor MCP de MedMLX, paquete independiente `musclemap-mlx>=0.3.1` con API Python (`from musclemap_mlx import run`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada. El modelo original MuscleMap (checkpoint del consorcio, en PyTorch/MONAI) es la referencia directa de paridad, pero no se aportan métricas comparativas de precisión anatómica ni de latencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuscleMap v1.4 MLX (este) | 26.216.968 | no aplica | Paridad de implementación con la referencia float32 | MIT | Hugging Face (MedMLX/musclemap-mlx) |
| MuscleMap v1.4 original (PyTorch/MONAI) | no disponible | no aplica | Referencia float32 | MIT | Zenodo 21929873 |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de paridad reportados se limitan a dos volúmenes compactos de TotalSegmentator y no miden la precisión anatómica frente a segmentaciones manuales ni la cobertura de las 113 estructuras.
- El tamaño de chunk afecta a la normalización; comparaciones entre ejecuciones deben usar el mismo tamaño de chunk que la referencia.
- El modelo está pensado para MRI y CT en formato NIfTI; no se documentan otros formatos o modalidades.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No se han publicado datos sobre sesgos, riesgo de alucinación (no aplica en el sentido generativo) ni limitaciones por idioma.
- La licencia MIT del checkpoint y la configuración original se mantiene; el bundle incluye `LICENSE` y `NOTICE` con la atribución completa. Debe citarse el trabajo de McKay et al. y, si se usa MedMLX, el paper de MedMLX.
- Uso clínico: los resultados son de investigación; no se documenta validación regulatoria ni uso diagnóstico.
- La implementación depende de MLX y Metal, por lo que no es portable a otros backends sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx
- Página del modelo: https://medmlx.org/models/musclemap-mlx/
- GitHub de MedMLX (paquete): https://github.com/MedMLX/musclemap-mlx
- Repositorio original de MuscleMap: https://github.com/MuscleMap/MuscleMap
- Revisión de código fuente original: https://github.com/MuscleMap/MuscleMap/tree/35a2138a4a3a63be713bae5584632ffc6433b960
- Checkpoint original en Zenodo: https://zenodo.org/records/21929873
- Paper de MuscleMap (J Imaging, 2024): https://doi.org/10.3390/jimaging10110262
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Documentación técnica del paquete: https://github.com/MedMLX/musclemap-mlx/blob/main/docs/technical.md
- Paquete PyPI: https://pypi.org/project/musclemap-mlx/
- Repositorio MedMLX: https://github.com/MedMLX/medmlx
- Archivos del modelo: https://huggingface.co/MedMLX/musclemap-mlx/tree/main
