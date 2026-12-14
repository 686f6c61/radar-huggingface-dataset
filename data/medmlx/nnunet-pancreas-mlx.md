# MedMLX/nnunet-pancreas-mlx

## Resumen

nnunet-pancreas-mlx es un repositorio de pesos del modelo nnU-Net especializado en segmentación de páncreas y cáncer pancreático sobre tomografías computarizadas (CT) 3D, empaquetado para su ejecución en Apple Silicon mediante el framework MLX. El modelo original, denominado PancCTMultiTalentV2 ResEncUNet-L, es obra de Omer Durugol, Maximilian Rokuss y coautores, y se distribuye a través de Zenodo bajo licencia CC-BY-4.0. MedMLX se limita a convertir el checkpoint publicado a safetensors de MLX y a adaptar los metadatos de fold y trainer, sin reentrenamiento.

El problema que resuelve es la segmentación automática de estructuras anatómicas y lesiones tumorales en imagen médica volumétrica, una tarea crítica para planificación quirúrgica, seguimiento oncológico y cuantificación de carga tumoral. La relevancia de esta versión radica en que permite ejecutar inferencia de un modelo nnU-Net de tamaño L en hardware de consumo Apple (chips M-series), algo que tradicionalmente requiere GPUs dedicadas con CUDA, lo que facilita prototipado e investigación en entornos locales.

Arquitectura: nnU-Net con encoder ResEncUNet-L (variante de U-Net con bloques residuales), operando sobre volúmenes 3D. El contexto no es aplicable en el sentido de modelos de lenguaje; el modelo procesa parches volumétricos de CT. El tamaño del repositorio es de 0,4 GB y la inferencia se realiza vía Metal en Python 3.13. Está orientado exclusivamente a investigación y educación, sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net con encoder ResEncUNet-L (U-Net residual 3D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors MLX; no se documentan cuantizaciones) |
| Idiomas soportados | en (metadatos del modelo; la tarea es de imagen, no lingüística) |
| Licencia | cc-by-4.0 (checkpoint original); datos de entrenamiento con términos adicionales (PANORAMA CC-BY-NC-4.0, dataset.json CC-BY-SA-4.0) |
| Formato de pesos | safetensors (convertidos a MLX) |

## Arquitectura y entrenamiento

El modelo es un nnU-Net con encoder ResEncUNet-L, una variante de U-Net con bloques residuales diseñada para segmentación médica volumétrica. El checkpoint PancCTMultiTalentV2 se construye en dos fases: primero un preentrenamiento multi-dataset siguiendo el método MultiTalent (arXiv:2303.14444), que entrena sobre múltiples conjuntos de datos médicos heterogéneos para aprender representaciones robustas; después, un ajuste fino multi-etapa y ensembling específico para segmentación de tumores pancreáticos en MRI y CT, descrito en el paper PANTHER (arXiv:2508.21775).

La conversión de MedMLX no modifica los pesos ni reentrena: solo transforma el checkpoint publicado en Zenodo (registro 17212158) a safetensors de MLX y adapta los metadatos de fold y trainer. El modelo procesa entradas NIfTI de CT pancreático 3D y produce máscaras de segmentación de páncreas y cáncer. No se documentan en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset ni detalles de RLHF/DPO (no aplica a segmentación). El entrenamiento original incluyó datasets como PANORAMA.

## Capacidades

- Segmentación 3D de páncreas en CT abdominal.
- Segmentación de cáncer pancreático (lesiones tumorales) en CT.
- Procesamiento de volúmenes NIfTI como entrada y salida de máscaras de segmentación.
- Inferencia en Apple Silicon mediante Metal y MLX.
- Ejecución vía CLI de MedMLX o paquete standalone `nnunet-mlx`.
- Integración con servidor MCP (Model Context Protocol) de MedMLX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Planificación quirúrgica asistida: el modelo genera máscaras volumétricas del páncreas y lesiones tumorales a partir de CT, que el cirujano puede superponer en software de navegación para delimitar resecciones. Es adecuado por su resolución 3D y su entrenamiento específico en páncreas.
- Cuantificación de carga tumoral: permite medir volumen tumoral de forma automatizada en estudios seriados, útil para evaluar respuesta a tratamiento oncológico en investigación clínica.
- Prototipado de pipelines de imagen médica en portátiles Apple: investigadores sin acceso a GPUs CUDA pueden ejecutar inferencia local en chips M-series, acelerando iteraciones de preprocesado y validación.
- Docencia y formación en segmentación médica: sirve como ejemplo práctico de nnU-Net ejecutado en MLX para cursos de imagen médica computacional.
- Preprocesado para radiómica: las máscaras generadas alimentan extracción de features radiómicas en estudios de investigación sobre cáncer pancreático.
- Integración en asistentes clínicos vía MCP: el servidor MCP de MedMLX permite que herramientas de agentes soliciten segmentaciones bajo demanda en entornos de investigación.
- Validación cruzada de anotaciones: comparación automática de segmentaciones del modelo con anotaciones manuales para control de calidad en estudios retrospectivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para memoria unificada de Apple Silicon.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal. No se documenta soporte CUDA en esta versión.
- Cabe en consumer hardware Apple: sí, al estar empaquetado para MLX y con un repositorio de 0,4 GB.
- Opciones de despliegue: CLI de MedMLX (`medmlx run nnunet-pancreas`), paquete Python `nnunet-mlx>=0.11.0`, servidor MCP de MedMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a segmentación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-pancreas-mlx (este) | ResEncUNet-L 3D | Segmentación páncreas/cáncer en CT | no aplica | CC-BY-4.0 | Hugging Face, MLX |
| nnU-Net original (MIC-DKFZ) | nnU-Net | Segmentación médica general | no aplica | Apache-2.0 (código) | GitHub, PyTorch |
| Checkpoint PancCTMultiTalentV2 original | ResEncUNet-L 3D | Segmentación páncreas/cáncer | no aplica | CC-BY-4.0 | Zenodo 17212158 |

La diferencia principal frente al checkpoint original es el formato y el runtime (MLX vs. PyTorch/CUDA), no el rendimiento del modelo, que es idéntico al no haber reentrenamiento. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: el propio autor indica que es para investigación y educación; no debe usarse en decisiones diagnósticas o terapéuticas.
- Licencia y datos: aunque el checkpoint es CC-BY-4.0, el entrenamiento usó PANORAMA (CC-BY-NC-4.0) y el `dataset.json` incluye un campo CC-BY-SA-4.0; las implicaciones para uso downstream no están resueltas independientemente, lo que puede afectar a uso comercial.
- Riesgo de alucinación en el sentido de segmentaciones erróneas: falsos positivos/negativos en lesiones pequeñas o en CT con artefactos, baja calidad o protocolos distintos a los de entrenamiento.
- Limitación de dominio: entrenado para páncreas en CT (y parcialmente MRI según el paper PANTHER); no generaliza a otras anatomías ni modalidades sin validación.
- Dependencia de hardware: esta versión solo funciona en Apple Silicon con MLX; no hay soporte CUDA documentado en este repositorio.
- Sin imágenes de entrenamiento incluidas: el repositorio solo contiene pesos convertidos, lo que limita la reproducibilidad del entrenamiento.
- Idiomas: metadatos en inglés; no es un modelo lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-pancreas-mlx
- Página del modelo MedMLX: https://medmlx.org/models/nnunet-mlx/
- GitHub MedMLX nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub MedMLX (CLI/MCP): https://github.com/MedMLX/medmlx
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper PANTHER (arXiv:2508.21775): https://arxiv.org/abs/2508.21775
- Paper MultiTalent (arXiv:2303.14444): https://arxiv.org/abs/2303.14444
- Pesos originales en Zenodo: https://zenodo.org/records/17212158
- DOI Zenodo: https://doi.org/10.5281/zenodo.17212158
- Documentación de ejecución: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
