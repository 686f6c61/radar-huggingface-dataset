# MedMLX/merlin-five-year

## Resumen

Merlin five-year disease risk es un modelo de clasificación de imagen médica que estima la probabilidad de diagnóstico de seis enfermedades crónicas (cardiovascular, cardiopatía isquémica, hipertensión, diabetes mellitus, enfermedad renal crónica y osteoporosis) en los cinco años siguientes a la adquisición de un TC abdominal. Desarrollado originalmente por Louis Blankemeier, Ashwin Kumar y colegas de Stanford dentro del proyecto Merlin, este repositorio de MedMLX contiene una conversión a MLX del checkpoint FP32 original para su ejecución en Apple Silicon.

El modelo combina un codificador de imagen ResNet tridimensional para el volumen TC con un codificador de texto tipo Longformer para el contexto clínico, y una cabeza lineal que produce una probabilidad independiente por enfermedad. Cuenta con 117.517.632 parámetros en FP32 y un repo de 0,5 GB, con pesos en safetensors. Es relevante ahora porque permite ejecutar localmente en hardware Apple un modelo médico entrenado en Stanford y publicado en Nature en 2026, orientado a investigación y a la exploración de predicción de riesgo a partir de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet 3D (codificador de imagen) + Longformer (codificador clínico) + cabeza lineal |
| Parámetros totales | 117.517.632 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el texto se procesa con Longformer) |
| Tipos de cuantización | FP32 (conversión MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); `model.safetensors` (470 MB) y `classifier.safetensors` |
| Entrada | TC 3D en unidades Hounsfield (HU) y milímetros, más metadatos (`ct.json`) |
| Salida | Probabilidad independiente para 6 enfermedades a 5 años |
| Librería | mlx |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal de imagen y clínica: un codificador de imagen ResNet 3D procesa el TC abdominal en unidades Hounsfield y un Longformer procesa la información clínica asociada; sobre las representaciones combinadas se aplica una cabeza lineal FP32 con una salida por enfermedad. La conversión a MLX cambia únicamente el layout de los tensores respecto al checkpoint original de Stanford (`resnet_clinical_longformer_five_year_disease_prediction.pt`).

El entrenamiento se realizó sobre pacientes que no tenían el diagnóstico de la enfermedad en el momento de la adquisición del TC, de modo que cada probabilidad se interpreta como el riesgo de ser diagnosticado en los cinco años siguientes. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Predicción de riesgo a cinco años para seis enfermedades crónicas: enfermedad cardiovascular, cardiopatía isquémica, hipertensión, diabetes mellitus, enfermedad renal crónica y osteoporosis.
- Procesamiento de TC abdominal 3D en unidades Hounsfield con metadatos de modalidad, unidades de intensidad y unidades espaciales.
- Clasificación de imagen médica con probabilidades independientes por enfermedad.
- Integración con el ecosistema MedMLX y ejecución en Apple Silicon vía MLX.
- Exposición mediante CLI (`medmlx run`) y API Python (`merlin_mlx.five_year.run`).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión general fuera del dominio médico.

## Casos de uso

- Investigación en predicción de riesgo clínico: estimar la probabilidad de diagnóstico a cinco años para cohortes de pacientes con TC abdominal ya adquirido, usando el modelo como herramienta de análisis retrospectivo.
- Reproducibilidad académica: validar y reproducir los resultados del artículo de Merlin en Nature (2026) sobre hardware Apple local, gracias a la conversión MLX y a la licencia MIT.
- Triaje de población en estudios de imagen: priorizar pacientes con TC abdominal existente para seguimiento según las probabilidades de riesgo de enfermedad cardiovascular o diabetes.
- Desarrollo de prototipos en Apple Silicon: prototipar herramientas clínicas locales sin GPU dedicada, mediante la librería `merlin-mlx` y el formato safetensors.
- Integración en pipelines de investigación: incorporar la predicción de riesgo en flujos con MCP (`medmlx[mcp]`) para automatizar el análisis por lotes de estudios TC.
- Validación externa en datasets públicos: aplicar el modelo sobre datasets como HCC-TACE-Seg (TCIA) para comparar tasas de riesgo estimadas con resultados clínicos observados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card muestra un único ejemplo de salida de probabilidades sobre un TC concreto (HCC_063 del dataset HCC-TACE-Seg): enfermedad cardiovascular 0,40; cardiopatía isquémica 0,34; hipertensión 0,59; diabetes mellitus 0,38; enfermedad renal crónica 0,37; osteoporosis 0,30. Se trata de un ejemplo ilustrativo, no de una métrica de rendimiento agregada.

## Requisitos de hardware

- Modelo diseñado para Apple Silicon mediante MLX; el repositorio ocupa 0,5 GB y los pesos suman 470 MB en FP32.
- VRAM/memoria estimada para inferencia en FP32: aproximadamente 0,5 GB solo de pesos, más el volumen TC 3D y los buffers intermedios de convolución, no disponibles con precisión.
- GPU recomendadas: hardware Apple Silicon (series M); no se documenta soporte en GPU NVIDIA.
- No se documenta compatibilidad con GPU de consumo NVIDIA (RTX 4090, etc.) ni con vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato MLX.
- Despliegue: paquete `merlin-mlx>=0.2.2` con `medmlx[mcp]>=0.15.0` vía `uv tool install --python 3.13`; CLI `medmlx run` o API Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX merlin-five-year | 117,5 M (FP32) | TC 3D en HU + Longformer | Riesgo a 5 años de 6 enfermedades | MIT | MLX safetensors |
| Stanford MIMI Merlin (checkpoint original) | Misma arquitectura | TC 3D + clínica | Riesgo a 5 años de 6 enfermedades | MIT | PyTorch `.pt` |
| Modelos explicables de predicción de riesgo por TC (Fleming et al.) | no disponible | TC abdominal | Predicción de riesgo clínico | no disponible | PyTorch |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Cada probabilidad es independiente y corresponde a pacientes sin ese diagnóstico en el momento del TC; no debe interpretarse como un diagnóstico.
- Modelo concebido para investigación; no se documenta validación clínica prospectiva ni aprobación regulatoria.
- Requiere TC en unidades Hounsfield y milímetros declarados en metadatos (`ct.json`); entradas fuera de ese formato pueden producir resultados no fiables.
- No se documentan sesgos, pero al entrenarse con datos clínicos de un entorno concreto puede heredar sesgos de población y de adquisición.
- Las probabilidades de salida no están calibradas por enfermedad con datos publicados en la información disponible; riesgo de sobreconfianza.
- Licencia MIT: uso comercial permitido, pero con la responsabilidad de no presentar el resultado como dispositivo médico.
- La conversión a MLX solo está documentada en FP32 y para Apple Silicon; no se ofrecen cuantizaciones ni despliegue estándar en servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/merlin-five-year
- Archivos del repo: https://huggingface.co/MedMLX/merlin-five-year/tree/main
- Licencia: https://huggingface.co/MedMLX/merlin-five-year/blob/main/LICENSE
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- Inicio con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub: https://github.com/MedMLX/merlin-mlx
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper original (Nature): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original de Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Código original: https://github.com/StanfordMIMI/Merlin
- Dataset HCC-TACE-Seg (TCIA): https://doi.org/10.7937/TCIA.5FNA-0924
- Portal de modelos MedMLX: https://medmlx.org/models/
