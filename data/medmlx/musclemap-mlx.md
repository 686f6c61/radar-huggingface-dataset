# MedMLX/musclemap-mlx

## Resumen

MuscleMap v1.4 es un modelo de segmentación de imagen médica desarrollado por el consorcio MuscleMap (McKay et al.) y redistribuido en formato MLX por MedMLX para su ejecución en Apple Silicon. Su tarea es segmentar 113 estructuras musculares y óseas en volúmenes 3D de resonancia magnética (MRI) y tomografía computarizada (CT) en formato NIfTI. La arquitectura es una UNet 2D de MONAI con una única entrada y 114 canales de salida (el canal 0 corresponde al fondo y los 113 restantes a identificadores anatómicos).

El repositorio MedMLX/musclemap-mlx no entrena ni cuantiza el modelo: repaqueta los pesos oficiales publicados en Zenodo (registro 21929873) preservando los 46 tensores float32 exactos. El interés actual radica en que permite ejecutar inferencia médica local sobre hardware de consumo Apple (Metal/MLX) sin depender de GPU dedicadas ni de servicios en la nube, algo relevante para flujos clínicos y de investigación que manejan datos sensibles de pacientes.

El modelo tiene 26.216.968 parámetros, un tamaño de repositorio de 0,1 GB y se distribuye bajo licencia MIT. No se han publicado resultados de benchmarks de precisión anatómica frente a segmentaciones manuales en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet 2D de MONAI (1 canal de entrada, 114 canales de salida) |
| Parametros totales | 26.216.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible; el bundle preserva 46 tensores float32 sin cuantizar; la inferencia admite `fast-fp16` (float16) y `source-fp32` (float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo es una UNet 2D de MONAI con una sola entrada y 114 canales de salida. Los identificadores de salida son IDs anatómicos originales, no índices consecutivos de canal; el archivo `labels.json` conserva los IDs, nombres, lados y regiones anatómicas originales. La inferencia se realiza por chunks de slices (por ejemplo, chunks de 8 slices con 90 % de solapamiento gaussiano), y el paquete restaura los logits a la rejilla de entrada antes del argmax, remapea los canales a los IDs anatómicos y conserva la componente conectada más grande por etiqueta.

El entrenamiento, el método y los pesos originales pertenecen al consorcio MuscleMap (McKay et al.), publicados en J Imaging 2024. No se dispone en la información proporcionada de datos sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicó RLHF/DPO (no aplica a un modelo de segmentación). La conversión a MLX no realizó entrenamiento ni cuantización: preserva los 46 tensores float32 exactos del checkpoint original, y `conversion.json` registra su inventario y la revisión de origen (35a2138).

## Capacidades

- Segmentación 3D de 113 estructuras musculares y óseas en volúmenes MRI y CT en formato NIfTI.
- Procesamiento por chunks de slices con solapamiento gaussiano para volúmenes de gran tamaño.
- Restauración de logits a la rejilla de entrada y remapeo a IDs anatómicos originales.
- Retención de la componente conectada más grande por etiqueta como postprocesado.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Dos modos de precisión: `fast-fp16` (por defecto) y `source-fp32` (paridad con la referencia upstream).
- Integración mediante CLI de MedMLX, servidor MCP y paquete Python independiente `musclemap-mlx`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Análisis cuantitativo de composición corporal en investigación: el modelo segmenta 113 estructuras musculares y óseas en volúmenes MRI/CT, lo que permite calcular áreas y volúmenes musculares por región para estudios de sarcopenia, obesidad o envejecimiento.
- Planificación quirúrgica ortopédica: la segmentación de hueso y músculo en CT permite generar modelos 3D de referencia para planificar intervenciones y evaluar márgenes anatómicos.
- Flujos clínicos con datos sensibles en local: al ejecutarse en Apple Silicon con MLX, el modelo permite procesar NIfTI de pacientes sin enviar imágenes a servicios en la nube, reduciendo exposición de datos.
- Investigación en imagen médica reproducible: el modo `source-fp32` reproduce las máscaras de referencia upstream, lo que facilita la comparación entre centros y la validación de pipelines.
- Prototipado en estaciones de trabajo Mac: investigadores con MacBook o Mac Studio pueden ejecutar segmentación whole-body sin GPU dedicada, usando el CLI de MedMLX o el servidor MCP.
- Integración en pipelines de análisis automatizado: el paquete Python `musclemap-mlx` expone una función `run()` que devuelve rutas de salida (máscara), lo que permite encadenar la segmentación con cálculos morfométricos posteriores.
- Docencia y formación en radiología: la salida de etiquetas anatómicas con IDs, nombres, lados y regiones sirve para generar material didáctico y comprobar la identificación de estructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión anatómica (Dice, Hausdorff, etc.) en la información disponible. Los únicos datos cuantitativos son de paridad de implementación frente a la referencia MONAI 1.3.2 / PyTorch 2.4.1 en float32, sobre dos volúmenes compactos de TotalSegmentator:

| Prueba | Volumen | Modo | Resultado |
|---|---|---|---|
| Paridad de vóxeles finales | CT compacto (122x101x30) | `source-fp32` | Coincidencia total de vóxeles |
| Paridad de vóxeles finales | MRI compacto (117x91x20) | `source-fp32` | Coincidencia total de vóxeles |
| Error máximo de logits restaurados | CT compacto | `source-fp32` | 9,92e-5 (dentro de atol=5e-4, rtol=1e-5) |
| Error máximo de logits restaurados | MRI compacto | `source-fp32` | 1,03e-4 (dentro de atol=5e-4, rtol=1e-5) |
| Diferencia de vóxeles frente a referencia | CT compacto | `fast-fp16` | 17 de 369.660 vóxeles |
| Diferencia de vóxeles frente a referencia | MRI compacto | `fast-fp16` | 10 de 212.940 vóxeles |

Estos resultados miden paridad de implementación, no precisión anatómica frente a segmentaciones manuales ni cobertura de todas las estructuras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 26,2 M de parámetros y 46 tensores float32, el peso del modelo ocupa del orden de 0,1 GB, por lo que la memoria dominante será la del volumen de entrada y los chunks de slices.
- GPU recomendadas: hardware Apple Silicon con soporte Metal (MLX); no se especifican modelos concretos de GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon (Mac con chip de la serie M); no se indica compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: CLI de MedMLX (`medmlx run musclemap ...`), servidor MCP de MedMLX, paquete Python `musclemap-mlx>=0.5.0` con función `run()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de segmentación muscular whole-body (por ejemplo, TotalSegmentator u otras UNet médicas) en parámetros, contexto, rendimiento o licencia. La única referencia mencionada es TotalSegmentator, empleado como fuente de los volúmenes de prueba de paridad, no como modelo comparable en rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuscleMap v1.4 (MedMLX/musclemap-mlx) | 26.216.968 | no aplica | paridad de implementación verificada; precisión anatómica no disponible | MIT | Hugging Face, Zenodo, GitHub |
| Alternativas de segmentación muscular whole-body | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de paridad se limitan a dos volúmenes compactos de TotalSegmentator (CT de 122x101x30 y MRI de 117x91x20); no miden precisión anatómica frente a segmentaciones manuales ni cobertura de las 113 estructuras.
- El modo por defecto `fast-fp16` introduce diferencias menores frente a la referencia float32 (17 de 369.660 vóxeles en CT y 10 de 212.940 en MRI); para reproducir máscaras upstream debe usarse `source-fp32`.
- El tamaño de chunk afecta a la normalización; deben usarse chunks idénticos al comparar resultados.
- El modelo está orientado a Apple Silicon con MLX/Metal; no se documenta soporte para otras plataformas en esta información.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingüismo.
- La licencia MIT del checkpoint y la configuración es del publicador; el bundle incluye `LICENSE` y `NOTICE` con la atribución completa, que debe respetarse.
- No se han publicado benchmarks de precisión clínica ni validación externa en la información disponible; su uso en decisiones clínicas requeriría validación adicional.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx
- Página del modelo: https://medmlx.org/models/musclemap-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub del paquete MLX: https://github.com/MedMLX/musclemap-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/musclemap-mlx/tree/main
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Repositorio original MuscleMap: https://github.com/MuscleMap/MuscleMap
- Paper original (J Imaging, 2024): https://doi.org/10.3390/jimaging10110262
- Checkpoint original (Zenodo): https://zenodo.org/records/21929873
- Revisión de origen: https://github.com/MuscleMap/MuscleMap/tree/35a2138a4a3a63be713bae5584632ffc6433b960
- Paquete PyPI: https://pypi.org/project/musclemap-mlx/
- Documentación técnica: https://github.com/MedMLX/musclemap-mlx/blob/main/docs/technical.md
