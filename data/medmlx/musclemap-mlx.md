# MedMLX/musclemap-mlx

## Resumen

MuscleMap v1.4 es un modelo de segmentacion de imagenes medicas en 3D desarrollado por el consorcio MuscleMap (McKay et al.) y republicado en formato MLX por MedMLX para su ejecucion en Apple Silicon. Segmenta 113 estructuras musculares y oseas en volumenes NIfTI de resonancia magnetica (MRI) y tomografia computarizada (CT), tarea que tradicionalmente requiere infraestructura de servidor con GPU dedicadas. La relevancia actual reside en que permite ejecutar el pipeline completo de segmentacion en local sobre hardware de consumo de Apple (chips M-series con Metal), sin enviar datos clinicos a la nube.

El modelo es una red 2D MONAI UNet con una unica entrada y 114 salidas (113 estructuras anatomicas mas fondo), con 26.216.968 parametros totales. Esta orientada a segmentacion por bloques de slices con solapamiento gaussiano, y su salida se remapea a los IDs anatomicos originales definidos en `labels.json`. El repositorio de Hugging Face solo contiene la conversion de pesos a MLX; no se ha realizado entrenamiento ni cuantizacion adicional, y los 46 tensores float32 se preservan exactamente respecto al checkpoint original publicado en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MONAI UNet 2D (1 canal de entrada, 114 canales de salida) |
| Parametros totales | 26.216.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (aplica a modelos de texto; aqui opera por slices con chunking configurable) |
| Tipos de cuantizacion | no disponible; precisiones de ejecucion: `fast-fp16` (float16, por defecto) y `source-fp32` (float32, referencia upstream) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 46 tensores float32 |

## Arquitectura y entrenamiento

MuscleMap emplea una UNet 2D de MONAI con una entrada monocanal y 114 canales de salida, donde los IDs de salida corresponden a los IDs anatomicos originales (no a indices consecutivos de canal). El pipeline procesa volumenes NIfTI por bloques de slices con solapamiento gaussiano del 90% (configuracion de referencia: chunks de 8 slices), restaura los logits a la rejilla de entrada antes del argmax, remapea canales a IDs anatomicos y conserva la componente conectada mayor por etiqueta.

No se ha realizado entrenamiento adicional en esta conversion: el repositorio de MedMLX solo repaqueta los pesos publicados por el consorcio MuscleMap (checkpoint v1.4 en Zenodo 21929873, revision fuente 35a2138). Los 46 tensores float32 se preservan exactamente. La validacion de paridad se realizo contra MONAI 1.3.2 y PyTorch 2.4.1 como referencia float32: en `source-fp32` se obtuvo coincidencia voxel a voxel en volumenes compactos de TotalSegmentator (CT 122x101x30 y MRI 117x91x20), con errores maximos de logit restaurado de 9.92e-5 y 1.03e-4 (atol=5e-4, rtol=1e-5); en `fast-fp16` hubo diferencias en 17 de 369.660 voxeles de CT y 10 de 212.940 de MRI. No se documentan detalles sobre datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Segmentacion 3D de 113 estructuras musculares y oseas en imagenes MRI y CT en formato NIfTI.
- Salida con IDs anatomicos originales, nombres, lados y regiones preservados en `labels.json`.
- Procesamiento por chunks de slices con solapamiento gaussiano configurable.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal.
- Dos modos de precision: `fast-fp16` (rapido) y `source-fp32` (paridad con la referencia upstream).
- Integracion via CLI de MedMLX, servidor MCP y paquete Python `musclemap-mlx`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Analisis de composicion corporal en estudios de investigacion: el modelo segmenta 113 estructuras en volumenes MRI/CT completos, permitiendo cuantificar masa muscular y osea por region sin depender de servidores externos.
- Evaluacion de sarcopenia y caquexia en cohortes clinicas: la segmentacion automatica de musculo y hueso permite calcular areas y volumenes por estructura de forma reproducible en lotes de NIfTI.
- Procesamiento local de datos sensibles: al ejecutarse en Apple Silicon con MLX, los volumenes clinicos no salen del equipo, lo que facilita el cumplimiento de requisitos de privacidad en entornos hospitalarios o de investigacion.
- Planificacion quirurgica y radioterapia: la identificacion de estructuras anatomicas con IDs y lados preservados sirve como base para delimitacion de organos en riesgo o volumenes de interes.
- Integracion en pipelines de imagen medica via MCP: el servidor MCP de MedMLX permite invocar la segmentacion desde agentes o herramientas que orquesten flujos de analisis de imagen.
- Validacion y control de calidad de segmentaciones manuales: la paridad voxel a voxel en `source-fp32` frente a la referencia MONAI/PyTorch permite usar el modelo como referencia reproducible en estudios de concordancia.
- Docencia y prototipado en imagen medica: el paquete `musclemap-mlx` y la CLI permiten probar segmentacion 3D en un portatil Apple sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta resultados de paridad de implementacion frente a MONAI 1.3.2 / PyTorch 2.4.1 en dos volumenes compactos de TotalSegmentator:

| Prueba | Precision | Volumen | Voxeles distintos vs. referencia |
|---|---|---|---|
| Paridad CT | `source-fp32` | 122x101x30 | 0 (coincidencia total) |
| Paridad MRI | `source-fp32` | 117x91x20 | 0 (coincidencia total) |
| Paridad CT | `fast-fp16` | 122x101x30 | 17 de 369.660 |
| Paridad MRI | `fast-fp16` | 117x91x20 | 10 de 212.940 |

Error maximo de logit restaurado en `source-fp32`: 9.92e-5 (CT) y 1.03e-4 (MRI), dentro de atol=5e-4 y rtol=1e-5. Estos datos miden paridad de implementacion, no precision anatomica frente a segmentaciones manuales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 26,2 M de parametros y precision float16/float32 el modelo es muy ligero, pero el consumo depende del tamano del volumen y del chunk de slices.
- GPU recomendadas: Apple Silicon con Metal (chips M-series); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se indica compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: MLX (libreria nativa), paquete `musclemap-mlx` (Python >= 3.13), CLI de MedMLX (`medmlx run musclemap ...`) y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para modelos de segmentacion muscular/osea 3D. Como referencia contextual, la model card menciona TotalSegmentator como origen de los volumenes de prueba, pero no ofrece comparativa de rendimiento ni de arquitectura con MuscleMap.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MuscleMap v1.4 (MLX) | 26.216.968 | NIfTI 3D por chunks | MIT | Hugging Face (MedMLX/musclemap-mlx) |
| TotalSegmentator | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de paridad reportados corresponden solo a dos volumenes compactos de TotalSegmentator y no miden precision anatomica frente a segmentaciones manuales ni cobertura de todas las estructuras.
- El modelo es una UNet 2D que procesa slices por chunks; el tamano de chunk afecta a la normalizacion y debe mantenerse identico al comparar resultados.
- `fast-fp16` introduce pequenas diferencias respecto a la referencia float32 (17 y 10 voxeles en los volumenes de prueba); para reproducir mascaras upstream debe usarse `source-fp32`.
- Requiere Apple Silicon con Metal; no hay soporte documentado para CUDA ni para CPU generica.
- No se documentan sesgos, tasas de alucinacion (no aplica a segmentacion) ni cobertura de idiomas.
- La licencia MIT del checkpoint y la configuracion la otorga el publicador original; la conversion de MedMLX incluye `LICENSE` y `NOTICE` con la atribucion completa, que debe conservarse.
- El uso clinico en produccion requiere validacion local contra datos y protocolos propios; el modelo no sustituye la revision de un especialista.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx
- Pagina del modelo MedMLX: https://medmlx.org/models/musclemap-mlx/
- Repositorio GitHub de la conversion: https://github.com/MedMLX/musclemap-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/musclemap-mlx/tree/main
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Repositorio original MuscleMap: https://github.com/MuscleMap/MuscleMap
- Revision fuente de MuscleMap: https://github.com/MuscleMap/MuscleMap/tree/35a2138a4a3a63be713bae5584632ffc6433b960
- Checkpoint original en Zenodo: https://zenodo.org/records/21929873
- Paper de MuscleMap (J Imaging 2024): https://doi.org/10.3390/jimaging10110262
- Paquete PyPI: https://pypi.org/project/musclemap-mlx/
- Repositorio MedMLX: https://github.com/MedMLX/medmlx
- Documentacion tecnica de la conversion: https://github.com/MedMLX/musclemap-mlx/blob/main/docs/technical.md
