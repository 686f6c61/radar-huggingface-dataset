# jasonwei1002/TALE

## Resumen

TALE (Two-stage Alignment Learning for ECG) es un modelo multimodal de interpretación de electrocardiogramas (ECG) desarrollado por Guodao Zhang, Cunnan Wei y colaboradores, aceptado en la revista IEEE Transactions on Multimedia en diciembre de 2026. El modelo combina un codificador visual ViT-S entrenado sobre registros de 12 derivaciones a 500 Hz con un codificador de texto médico (MedCPT-Query-Encoder), y se utiliza para clasificación zero-shot de diagnósticos ECG mediante etiquetas textuales.

TALE destaca por su esquema de preentrenamiento en dos etapas: primero aplica JEPA (Joint Embedding Predictive Architecture) sobre MIMIC-IV-ECG de forma auto-supervisada, y después alinea los embeddings de ECG con informes médicos reales usando una pérdida contrastiva que distingue entre positivos, negativos blandos y negativos duros según la similitud Jaccard de etiquetas diagnósticas. Este enfoque busca mejorar la generalización en conjuntos de datos externos y reducir la dependencia de anotaciones manuales.

Es relevante ahora porque propone un paradigma de alineación ECG-texto de granularidad múltiple (incluyendo alineamiento a nivel de palabra y de parche temporal) en un momento en el que los modelos multimédicos médicos están pasando de clasificadores supervisados hacia modelos fundacionales zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S (encoder ECG) + MedCPT-Query-Encoder (texto), alineados mediante proyección contrastiva |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada fija: 12 × 5000 = 10 s a 500 Hz) |
| Tipos de cuantizacion | No disponible (solo pesos PyTorch completos) |
| Idiomas soportados | No disponible (etiquetas diagnósticas en inglés según MedCPT) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`state_dict` en `.pth` y `.pt`) |

## Arquitectura y entrenamiento

TALE es un modelo multimodal con dos ramas: un ViT-S que procesa la señal ECG de 12 derivaciones, 10 segundos a 500 Hz (12 × 5000 valores normalizados a [0, 1] por registro, en el orden MIMIC-IV-ECG: I, II, III, aVR, aVF, aVL, V1–V6), y un codificador de texto MedCPT-Query-Encoder que procesa informes diagnósticos. Ambos se alinean en un espacio compartido mediante cabezas de proyección y una pérdida contrastiva.

El entrenamiento se divide en dos etapas. La primera (solo ECG) aplica pretraining JEPA sobre MIMIC-IV-ECG predicen parches enmascarados en el espacio latente, con un predictor y un codificador objetivo con EMA. La segunda introduce los informes de MIMIC-IV-ECG y entrena con una pérdida contrastiva que clasifica los pares del batch en positivos, negativos blandos con peso reducido y negativos duros en función del solapamiento Jaccard de las etiquetas diagnósticas. Además, incorpora una pérdida de autoconsistencia unimodal y una pérdida a nivel de token que alinea palabras del informe con parches temporales del ECG. El proceso de entrenamiento no declara uso de RLHF/DPO.

## Capacidades

- Clasificación zero-shot de diagnósticos ECG a partir de etiquetas textuales.
- Extracción de características ECG mediante el codificador ViT-S (uso en linear probing y fine-tuning ligero).
- Representación conjunta ECG-texto para recuperación o similitud semántica.
- Alineación a nivel de token entre palabras de informes y segmentos temporales del ECG (granularidad múltiple).
- Preentrenamiento auto-supervisado JEPA reutilizable como inicialización.
- No dispone de capacidades de generación de texto libre, tool calling ni multi-step reasoning.

## Casos de uso

- Clasificación zero-shot de patologías ECG: usar el modelo con etiquetas diagnósticas en texto (por ejemplo, "fibrilación auricular", "infarto de miocardio") para obtener probabilidades sin reentrenar, útil en escenarios con clases raras.
- Linear probing como baseline en investigación: extraer características del encoder (`tale_vit_small_ecg_encoder.pth`) y entrenar un clasificador lineal sobre conjuntos propios para comparar representaciones ECG.
- Búsqueda y recuperación ECG-texto en archivos clínicos: aprovechar el alineamiento contrastivo para buscar informes asociados a registros ECG y viceversa.
- Detección de hallazgos no supervisados en conjuntos nuevos: el pretraining JEPA latente permite explorar representaciones para clustering o análisis de anomalías en registros ambulatorios.
- Investigación en modelos fundacionales médicos: reutilizar el codificador o los checkpoints JEPA como inicialización para otros modelos ECG-language y comparar paradigmas de alineación.
- Evaluación de transferencia entre bases de datos: usar el pipeline de evaluación sobre seis conjuntos de test externos para analizar el impacto del preprocesado (swap aVL/aVF) y la generalización del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo completo ocupa 512 MB en disco (pesos ViT-S + MedCPT + cabezas), por lo que en fp32 la inferencia debería caber holgadamente en 2-4 GB de VRAM en función del tamaño del batch.
- Checkpoint del encoder ECG: 71 MB; checkpoint JEPA etapa 1: 129 MB.
- GPU recomendadas: no disponible de forma explícita; por tamaño sugiere ejecución viable en GPUs de consumo tipo RTX 3060/4070/4090.
- Cabe en GPUs de consumo: probablemente sí, dado el tamaño de los pesos, aunque no hay medidas publicadas.
- Despliegue: el repositorio GitHub proporciona scripts de inferencia (`zeroshot_bootstrap.py`) y extracción de características (`extract_features.py`) en PyTorch; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Modalidad | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| TALE (este) | Encoder ViT-S + texto MedCPT | ECG 12×5000 a 500 Hz | MIT | Pesos en Hugging Face y código en GitHub |
| Alternativas ECG-texto | No disponible | No disponible | No disponible | No disponible |

No se proporcionan datos sobre modelos comparables en la información disponible.

## Limitaciones y advertencias

- El propio autor declara que estos pesos no son un dispositivo médico y no deben usarse para decisiones clínicas.
- Las métricas de rendimiento no están publicadas en la información disponible; conviene reproducirlas antes de usarlos en producción.
- La entrada está fijada a 12 derivaciones a 500 Hz y 10 s con normalización min-max y un orden concreto de derivaciones; el preprocesado incorrecto (incluido el swap aVL/aVF) degrada resultados.
- El alignment textual depende de MedCPT y presumiblemente de etiquetas en inglés; el soporte multilingüe no está documentado.
- No es un modelo generativo: no debe esperarse capacidad de redactar informes ni de responder preguntas en lenguaje natural.
- La licencia MIT permite uso comercial, pero la naturaleza experimental y médica de los datos subyacentes (MIMIC-IV-ECG) puede requerir cumplimiento adicional de las condiciones de acceso a los conjuntos originales.
- Riesgo de sobreajuste a la distribución de MIMIC-IV-ECG; la generalización a otras poblaciones y dispositivos debe validarse.
- Estado de publicación del paper: aceptado en IEEE TMM en diciembre de 2026, con número de versión de pesos y SHA-256 verificables.

## Enlaces

- Hugging Face: https://huggingface.co/jasonwei1002/TALE
- GitHub (código): https://github.com/jasonwei1002/TALE
- Paper: aceptado en IEEE Transactions on Multimedia (diciembre 2026), sin enlace directo proporcionado en la información disponible.
