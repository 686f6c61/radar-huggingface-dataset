# MedMLX/merlin-five-year

## Resumen

Merlin five-year disease risk es un modelo de clasificación de imagen médica desarrollado originalmente por Louis Blankemeier, Ashwin Kumar y colegas de Stanford (proyecto MIMI) y convertido a MLX por MedMLX para su ejecución en Apple Silicon. El modelo toma un TAC abdominal en unidades Hounsfield y predice la probabilidad de que un paciente sea diagnosticado con cada una de seis enfermedades crónicas en los cinco años siguientes: enfermedad cardiovascular, cardiopatía isquémica, hipertensión, diabetes mellitus, enfermedad renal crónica y osteoporosis.

La conversión mantiene el encoder de imagen del checkpoint original de Stanford (`resnet_clinical_longformer_five_year_disease_prediction.pt`) en FP32, con un total de 117.517.632 parámetros y un tamaño de repositorio de 0,5 GB. Se distribuye bajo licencia MIT y está pensado explícitamente para investigación, no para uso clínico directo.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos médicos de predicción de riesgo basados en imagen 3D sobre hardware de consumo de Apple, algo poco habitual en este dominio, donde la inferencia suele requerir GPUs de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de imagen convolucional (ResNet) con normalización por lotes congelada y cabeza lineal de clasificación; el checkpoint original de Stanford combina encoder de imagen con Longformer clínico |
| Parámetros totales | 117.517.632 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantización | No disponible; el repositorio distribuye pesos en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX): `model.safetensors` (470 MB, convoluciones y batch norm congelada en FP32) y `classifier.safetensors` (cabeza lineal FP32 con una salida por enfermedad) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagen médica 3D: un encoder convolucional tipo ResNet procesa el volumen de TAC y una cabeza lineal produce seis probabilidades independientes, una por enfermedad. En el checkpoint original de Stanford, el encoder de imagen se combina con un Longformer clínico (`resnet_clinical_longformer_five_year_disease_prediction.pt`), aunque esta conversión a MLX se centra en el encoder de imagen y la cabeza de clasificación. La conversión cambia únicamente el layout de tensores para adaptarlo a MLX.

El entrenamiento original de Merlin se realizó de forma que cada enfermedad se aprendió a partir de pacientes que no tenían ese diagnóstico en el momento de la adquisición del TAC, de modo que cada probabilidad predice la aparición futura de la enfermedad en un paciente aún no diagnosticado. Las seis probabilidades son independientes entre sí. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni sobre si se empleó RLHF o DPO, ya que el modelo no es de lenguaje.

## Capacidades

- Clasificación de imagen médica 3D: predicción de riesgo a cinco años para seis enfermedades crónicas a partir de un TAC abdominal.
- Entrada en unidades Hounsfield con metadatos de modalidad, intensidad y unidades espaciales (`Modality: CT`, `IntensityUnits: HU`, `SpatialUnits: mm`).
- Salida de probabilidades independientes por enfermedad, con detalles por predicción.
- Integración con el paquete `merlin-mlx` (Python) y con la CLI `medmlx` (incluye soporte MCP).
- Ejecución nativa en Apple Silicon mediante MLX.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en epidemiología de imagen: estimar la incidencia futura de seis enfermedades crónicas en cohortes con TAC abdominales disponibles, usando las probabilidades como variable de estudio en modelos estadísticos posteriores.
- Selección de pacientes para estudios prospectivos: usar las probabilidades de riesgo a cinco años para priorizar pacientes en ensayos de prevención de enfermedad cardiovascular o diabetes.
- Validación de pipelines de imagen médica: emplear el modelo como referencia reproducible para comprobar que un pipeline de preprocesado de TAC (HU, mm, orientación) produce salidas coherentes.
- Prototipado en portátiles Apple: desarrollar y depurar flujos de inferencia médica en un Mac con Apple Silicon antes de escalar a infraestructura de datacenter, gracias a la conversión MLX.
- Análisis retrospectivo de bases de datos públicas (por ejemplo, HCC-TACE-Seg de TCIA): ejecutar el modelo sobre volúmenes públicos para estudiar la distribución de riesgos en poblaciones concretas.
- Docencia y formación en IA médica: ilustrar el ciclo completo de un modelo de predicción de riesgo basado en imagen 3D, desde la carga del TAC hasta la interpretación de probabilidades por enfermedad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente un ejemplo de salida para el TAC HCC_063 de HCC-TACE-Seg (TCIA, CC BY 4.0), con estas probabilidades a cinco años:

| Enfermedad | Probabilidad a cinco años |
|---|---:|
| Enfermedad cardiovascular | 0,40 |
| Cardiopatía isquémica | 0,34 |
| Hipertensión | 0,59 |
| Diabetes mellitus | 0,38 |
| Enfermedad renal crónica | 0,37 |
| Osteoporosis | 0,30 |

Estos valores son un ejemplo de inferencia, no una evaluación de rendimiento del modelo.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan aproximadamente 470 MB en FP32 (`model.safetensors`) más la cabeza de clasificación; el repositorio completo son 0,5 GB. La memoria adicional depende del volumen de TAC de entrada y del tamaño de lote.
- GPU recomendadas: hardware Apple Silicon (requisito del backend MLX). No se indica compatibilidad con CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el volumen de entrada; no se especifican modelos concretos de chip.
- Opciones de despliegue: MLX mediante el paquete `merlin-mlx` (Python) o la CLI `medmlx` con soporte MCP; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción de riesgo a partir de TAC abdominal ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo de investigación: la model card lo etiqueta como `research`; no está validado para uso clínico ni diagnóstico.
- Las probabilidades son independientes entre sí y se aplican a pacientes no diagnosticados previamente de cada enfermedad; no deben interpretarse como un riesgo conjunto.
- Requiere metadatos correctos de modalidad, unidades Hounsfield y unidades espaciales; una entrada mal especificada puede producir predicciones no válidas.
- Dependencia de Apple Silicon y MLX: no se ofrece conversión para CUDA ni otros backends en este repositorio.
- No se dispone de información sobre sesgos poblacionales, composición del dataset de entrenamiento ni riesgo de alucinación (no aplica en un clasificador, pero sí el riesgo de calibración deficiente).
- Licencia MIT: permite uso comercial, pero la citación de Blankemeier et al., Nature (2026) es solicitada por los autores al usar Merlin.
- El checkpoint original de Stanford combina encoder de imagen y Longformer clínico; esta conversión se centra en el encoder de imagen y la cabeza de clasificación, por lo que puede no reproducir exactamente el comportamiento del modelo completo original.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-five-year
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-five-year/tree/main
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- Página de modelos MedMLX: https://medmlx.org/models/
- GitHub merlin-mlx: https://github.com/MedMLX/merlin-mlx#five-year-disease-risk
- Guía de instalación: https://github.com/MedMLX/merlin-mlx#install
- Checkpoint original de Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Código original de Stanford MIMI: https://github.com/StanfordMIMI/Merlin
- Artículo Nature (2026): https://doi.org/10.1038/s41586-026-10181-8
- Artículo MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Dataset HCC-TACE-Seg (TCIA): https://doi.org/10.7937/TCIA.5FNA-0924
- Licencia: https://huggingface.co/MedMLX/merlin-five-year/blob/main/LICENSE
