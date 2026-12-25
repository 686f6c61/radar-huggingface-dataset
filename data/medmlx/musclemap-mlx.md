# MedMLX/musclemap-mlx

## Resumen

MuscleMap v1.4 en formato MLX es una conversión de los pesos oficiales del modelo MuscleMap, desarrollado por el consorcio MuscleMap (McKay et al.), empaquetada por MedMLX para su ejecución en Apple Silicon mediante MLX y Metal. El modelo realiza segmentación semántica en 3D de 113 estructuras musculares y óseas sobre imágenes médicas de resonancia magnética (MRI) y tomografía computarizada (CT) en formato NIfTI.

Técnicamente es una MONAI UNet 2D con un canal de entrada y 114 canales de salida, con 26.216.968 parámetros en total. El modelo procesa volúmenes apilando cortes en chunks (por defecto de ocho slices con un 90 % de solapamiento gaussiano) y restaura los logits a la rejilla original antes del argmax. La conversión preserva exactamente los 46 tensores en float32 del checkpoint original sin entrenamiento ni cuantización adicional; el paquete ofrece además una precisión `fast-fp16` por defecto.

Su relevancia actual radica en que permite ejecutar análisis de composición corporal y segmentación anatómica en un portátil con Apple Silicon, sin GPU dedicada ni servicio en la nube, lo que facilita flujos de investigación clínica y prototipado on-device con datos sensibles. La licencia MIT y la disponibilidad en Hugging Face y PyPI reducen la fricción de integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MONAI UNet 2D (1 canal de entrada, 114 canales de salida) |
| Parametros totales | 26.216.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; procesa volúmenes NIfTI en chunks de 8 slices con 90 % de solapamiento gaussiano) |
| Tipos de cuantizacion | no disponible; el paquete soporta `fast-fp16` (float16, por defecto) y `source-fp32` (float32) |
| Idiomas soportados | no aplica (modelo de segmentación de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 46 tensores float32 en el checkpoint convertido |

## Arquitectura y entrenamiento

El modelo es una red MONAI UNet 2D que opera corte a corte sobre volúmenes médicos 3D. Recibe un único canal de entrada (imagen MRI o CT) y produce 114 canales de salida: 113 estructuras anatómicas más el fondo. Los IDs de salida son IDs anatómicos originales, no índices consecutivos de canal, y el archivo `labels.json` conserva nombres, lados y regiones de cada estructura. El pipeline de inferencia restaura los logits a la rejilla del volumen de entrada antes de aplicar argmax, remapea los canales a los IDs anatómicos originales y conserva la componente conexa más grande por etiqueta.

El entrenamiento, los datos y los pesos originales corresponden al consorcio MuscleMap (McKay et al., J Imaging 2024) y al repositorio MuscleMap/MuscleMap; esta conversión no ha entrenado ni modificado el modelo, solo repaqueta el checkpoint del editor (Zenodo 21929873, revisión de origen `35a2138`). La validación de paridad del pipeline Metal frente a una referencia MONAI 1.3.2 + PyTorch 2.4.1 en float32 sobre los volúmenes compactos de TotalSegmentator (CT 122×101×30 y MRI 117×91×20) con chunks de 8 slices y 90 % de solapamiento gaussiano da: coincidencia total de vóxeles en `source-fp32` (error máximo de logits restaurados de 9,92e-5 en CT y 1,03e-4 en MRI, dentro de atol=5e-4 y rtol=1e-5) y divergencia en 17 de 369.660 vóxeles CT y 10 de 212.940 vóxeles MRI en `fast-fp16`. Estos resultados miden paridad de implementación, no exactitud anatómica frente a segmentaciones manuales.

## Capacidades

- Segmentación semántica 3D de 113 estructuras musculares y óseas en imágenes MRI y CT en formato NIfTI.
- Salida con IDs anatómicos originales, nombres, lados y regiones (`labels.json`).
- Pipeline de inferencia con restauración de logits a la rejilla original, remapeo de canales y retención de la componente conexa más grande por etiqueta.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Dos precisiones seleccionables: `fast-fp16` (por defecto, float16) y `source-fp32` (float32, reproduce las máscaras de referencia upstream).
- Procesado por chunks configurable (size afecta a la normalización; por defecto ocho slices con 90 % de solapamiento gaussiano).
- Integración por CLI y servidor MCP de MedMLX, y mediante el paquete Python `musclemap-mlx`.
- No dispone de generación de texto, razónamiento, tool calling ni capacidades multilingües; no son aplicables.

## Casos de uso

- Investigación en composición corporal: segmentación automática de 113 estructuras musculares y óseas en cohortes de MRI/CT para cuantificar áreas y volúmenes musculares en estudios longitudinales; la salida con IDs anatómicos originales permite agregar por región y lado.
- Preprocesado de estudios en hospitales o laboratorios con portátiles Apple: inferencia on-device de volúmenes NIfTI sin enviar datos sensibles a la nube, usando MLX y Metal sobre Apple Silicon.
- Segmentación en procedimientos de imagen musculoesquelética: obtener máscaras de referencia rápida antes de revisiones radiológicas o para construir métricas de calidad.
- Integración en flujos de anotación: generar máscaras iniciales que el anotador corrige, reduciendo tiempo en tareas de válvulas débilmente supervisadas de MRI/CT.
- Automatización de pipelines de análisis: invocar el CLI `medmlx run musclemap` o el paquete `musclemap-mlx` desde scripts y servidores MCP para procesar lotes de estudios y devolver máscaras NIfTI.
- Comparación de protocolos y reproducibleidad: usar `source-fp32` para reproducir las máscaras de referencia upstream en validaciones de paridad y `fast-fp16` para iteración rápida con pérdida mínima (17 de 369.660 vóxeles CT, 10 de 212.940 vóxeles MRI en los volúmenes de prueba).
- Prototipado de productos de salud digital en entornos sin GPU: ejecución en equipos con Apple Silicon para desarrollar funciones clínicas antes de escalar a infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de exactitud anatómica en la información disponible. La model card solo reporta resultados de paridad de implementación del pipeline Metal frente a la referencia MONAI/PyTorch en float32:

| Prueba | Volumen | Coincidencia exacta de vóxeles (source-fp32) | Error máximo de logits restaurados | Divergencia fast-fp16 |
|---|---|---|---|---|
| Paridad CT | TotalSegmentator compact CT (122×101×30) | 100 % (369.660/369.660) | 9,92e-5 | 17 de 369.660 vóxeles |
| Paridad MRI | TotalSegmentator compact MRI (117×91×20) | 100 % (212.940/212.940) | 1,03e-4 | 10 de 212.940 vóxeles |

Condiciones: MONAI 1.3.2 y PyTorch 2.4.1 como referencia, chunks de 8 slices, 90 % de solapamiento gaussiano, atol=5e-4 y rtol=1e-5. Estos datos miden paridad de implementación, no exactitud clínica.

## Requisitos de hardware

- Diseñado y validado para Apple Silicon mediante MLX y Metal; no se documentan requisitos para GPU NVIDIA/AMD en la información disponible.
- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio de pesos ocupa 0,1 GB, lo que sugiere una huella de memoria moderada compatible con equipos Apple Silicon de consumo, aunque no se confirma un mínimo concreto.
- GPU recomendadas: Apple Silicon (series M) con soporte de MLX y Metal. No se mencionan A100, H100 ni RTX 4090 en la documentación disponible.
- Compatibilidad con GPU de consumo: orientado a equipos Apple Silicon de consumo; no hay datos sobre otras GPUs.
- Opciones de despliegue: CLI y servidor MCP de MedMLX (`uv tool install --python 3.13 "medmlx[segment,mcp]"`), paquete Python `musclemap-mlx>=0.5.1`, y paquete independiente con MLX. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada. La documentación advierte que el tamaño de chunk afecta a la normalización y que debe usarse el mismo chunk para comparaciones justas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo está orientado a segmentación anatómica de cuerpo completo con una salida de 113 estructuras músculo-óseas, pero no se incluyen resultados de terceros (por ejemplo, TotalSegmentator o nnU-Net) que permitan una comparación cuantitativa fiable. No disponible.

## Limitaciones y advertencias

- Los resultados publicados son de paridad de implementación sobre dos volúmenes compactos de TotalSegmentator (CT y MRI); no miden exactitud anatómica frente a segmentaciones manuales ni cobertura de todas las estructuras.
- No es un modelo de lenguaje: no soporta texto, tool calling, razonamiento multi-paso ni capacidades multilingües.
- El rendimiento puede variar según el tamaño de chunk; la documentación indica que la normalización depende de ello y recomienda usar el mismo chunk para comparaciones.
- `fast-fp16` introduce divergencias menores frente a la referencia (17 de 369.660 vóxeles CT y 10 de 212.940 vóxeles MRI en las pruebas); para reproducir las máscaras upstream debe usarse `source-fp32`.
- Destinado a segmentación en MRI y CT en formato NIfTI; no se documenta soporte para otras modalidades, formatos ni dominios fuera de las etiquetas anatómicas incluidas.
- Licencia MIT, permisiva para uso comercial; se exige conservar `LICENSE` y `NOTICE` y citar los trabajos originales de MuscleMap (McKay et al., J Imaging 2024) y MedMLX.
- Idoneidad clínica no acreditada: no se reportan validaciones regulatorias ni estudios clínicos en la información disponible; no debe usarse como herramienta diagnóstica sin validación independiente.
- La conversión no ha entrenado ni cuantizado el modelo; preserva los 46 tensores float32 del checkpoint original, pero el ecosistema depende de MLX y Metal (Apple Silicon), lo que limita el despliegue en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx
- Página del modelo: https://medmlx.org/models/musclemap-mlx/
- Get started con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub del conversor: https://github.com/MedMLX/musclemap-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Documentación técnica del paquete: https://github.com/MedMLX/musclemap-mlx/blob/main/docs/technical.md
- Paquete PyPI: https://pypi.org/project/musclemap-mlx/
- Checkpoint original (Zenodo): https://zenodo.org/records/21929873
- Repositorio original del modelo: https://github.com/MuscleMap/MuscleMap
- Revisión de origen del modelo: https://github.com/MuscleMap/MuscleMap/tree/35a2138a4a3a63be713bae5584632ffc6433b960
- Paper MuscleMap (J Imaging 2024): https://doi.org/10.3390/jimaging10110262
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
