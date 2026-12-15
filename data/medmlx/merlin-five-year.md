# MedMLX/merlin-five-year

## Resumen

Merlin five-year disease risk es un modelo de clasificación de imágenes médicas que predice la probabilidad de que un paciente desarrolle seis enfermedades crónicas en los cinco años posteriores a un TAC abdominal. Desarrollado originalmente por Louis Blankemeier, Ashwin Kumar y colegas de Stanford (artículo publicado en Nature, 2026), el modelo ha sido convertido al formato MLX para su ejecución en Apple Silicon por el proyecto MedMLX.

El modelo es un codificador de imágenes (encoder) con aproximadamente 117,5 millones de parámetros, basado en una arquitectura de convoluciones con normalización batch congelada y una cabeza lineal de clasificación con una salida por enfermedad. Las enfermedades cubiertas son enfermedad cardiovascular, cardiopatía isquémica, hipertensión, diabetes mellitus, enfermedad renal crónica y osteoporosis. Cada probabilidad es independiente y se aplica a pacientes que aún no habían sido diagnosticados en el momento de la adquisición del TAC.

Su relevancia radica en la predicción temprana de riesgo a partir de datos de imagen ya adquiridos en la práctica clínica habitual, sin necesidad de pruebas adicionales, y en su disponibilidad en formato MLX para investigación en equipos Apple Silicon.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional (basado en Merlin de Stanford) con cabeza lineal de clasificación |
| Parametros totales | 117.517.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No disponible (modelo de imagen, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), FP32 |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `resnet_clinical_longformer_five_year_disease_prediction.pt` de Stanford MIMI, que combina un encoder de imágenes con una cabeza de predicción de riesgo a cinco años. La conversión a MLX reorganiza la disposición de los tensores para Apple Silicon, manteniendo los pesos en FP32. El repositorio contiene `model.safetensors` (470 MB de tensores de convolución y normalización batch congelada), `classifier.safetensors` (cabeza lineal con una salida por enfermedad) y `config.json` con la configuración del encoder.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del uso de técnicas de ajuste como RLHF o DPO. El modelo aprende cada enfermedad a partir de pacientes sin ese diagnóstico en el momento de la adquisición del TAC, lo que permite que las probabilidades estimadas sean interpretables como riesgo de diagnóstico futuro.

## Capacidades

- Clasificación de imágenes médicas 3D: TAC abdominal en unidades Hounsfield (HU).
- Predicción independiente de probabilidad a cinco años para seis enfermedades crónicas: cardiovascular, cardiopatía isquémica, hipertensión, diabetes mellitus, enfermedad renal crónica y osteoporosis.
- Entrada con metadatos estructurados (`ct.json`) que declaran modalidad, unidades de intensidad y unidades espaciales.
- Ejecución nativa en Apple Silicon mediante MLX.
- Integración con el ecosistema MedMLX (paquete `merlin-mlx` y CLI `medmlx`).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües.

## Casos de uso

- **Evaluación de riesgo cardiovascular en cohortes retrospectivas**: aplicar el modelo sobre TAC abdominales ya adquiridos para estimar la probabilidad de diagnóstico cardiovascular a cinco años y priorizar pacientes en estudios poblacionales.
- **Apoyo a la decisión clínica preventiva**: integrar las probabilidades como señal adicional en informes de radiología para pacientes sin diagnóstico previo de las seis enfermedades objetivo.
- **Investigación en imagen médica**: usar el encoder congelado como extractor de características para estudios sobre biomarcadores de imagen en TAC abdominal.
- **Validación de pipelines de IA médica**: servir como referencia reproducible en formato MLX para comparar conversiones y evaluar robustez en Apple Silicon.
- **Triaje en programas de cribado**: identificar pacientes con riesgo elevado de enfermedad renal crónica o diabetes a partir de TAC ya realizados, sin pruebas adicionales.
- **Docencia y formación en radiología computacional**: ejecutar inferencias locales en portátiles Apple Silicon para demostraciones con volúmenes TAC en formato NIfTI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos en FP32: 470 MB de tensores de encoder más la cabeza de clasificación; el repositorio ocupa 0,5 GB.
- VRAM/unified memory estimada: aproximadamente 1-2 GB en inferencia, dependiendo del volumen TAC de entrada.
- Diseñado para Apple Silicon (MLX); no se especifican requisitos para GPU NVIDIA.
- Cabe en cualquier Mac con Apple Silicon (M1 o posterior) con memoria unificada de 8 GB o superior.
- Despliegue: paquete `merlin-mlx` (Python 3.13) y CLI `medmlx`; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidad | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merlin five-year (MedMLX/MLX) | 117,5 M | TAC abdominal 3D | Predicción de riesgo a 5 años (6 enfermedades) | MIT | Hugging Face, MLX |
| Merlin (Stanford MIMI, original) | No disponible | TAC abdominal 3D | Predicción de riesgo a 5 años | MIT | Hugging Face, PyTorch |
| Otros modelos de riesgo basados en imagen | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigación: no está validado para uso clínico ni diagnóstico.
- Las probabilidades son independientes por enfermedad y se aplican solo a pacientes sin diagnóstico previo en el momento del TAC.
- Requiere entrada en formato NIfTI con unidades Hounsfield y metadatos correctos (`ct.json`); entradas mal normalizadas pueden degradar las predicciones.
- No se documentan sesgos demográficos ni análisis de subgrupos en la información disponible.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí riesgo de calibración deficiente en poblaciones distintas a las de entrenamiento.
- Licencia MIT permite uso comercial, pero el uso clínico requiere validación regulatoria independiente.
- Dependencia de Apple Silicon (MLX); para otros entornos es necesario usar el checkpoint original de Stanford.
- Sin datos de benchmarks públicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-five-year
- Model guide: https://medmlx.org/models/merlin-mlx/
- GitHub: https://github.com/MedMLX/merlin-mlx#five-year-disease-risk
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-five-year/tree/main
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Checkpoint original Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Código original Stanford MIMI: https://github.com/StanfordMIMI/Merlin
- Artículo Nature: https://doi.org/10.1038/s41586-026-10181-8
- Guía de instalación: https://github.com/MedMLX/merlin-mlx#install
- Dataset HCC-TACE-Seg: https://doi.org/10.7937/TCIA.5FNA-0924
