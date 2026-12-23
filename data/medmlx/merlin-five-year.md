# MedMLX/merlin-five-year

## Resumen

Merlin five-year disease risk es un modelo de clasificación de imagen médica desarrollado originalmente por el equipo MIMI de Stanford (Louis Blankemeier, Ashwin Kumar y colaboradores) y redistribuido en formato MLX por MedMLX para su ejecución en Apple Silicon. El modelo toma un TC abdominal en unidades Hounsfield y estima la probabilidad de que un paciente sea diagnosticado de cada una de seis enfermedades crónicas en los cinco años siguientes: enfermedad cardiovascular, cardiopatía isquémica, hipertensión, diabetes mellitus, enfermedad renal crónica y osteoporosis.

Técnicamente es un codificador convolucional de tipo ResNet (con batch normalization congelada) seguido de una cabeza lineal con una salida por enfermedad; el checkpoint completo tiene 117.517.632 parámetros almacenados en FP32 (aproximadamente 470 MB en `model.safetensors` más la cabeza en `classifier.safetensors`). La conversión a MLX cambia únicamente la disposición de los tensores respecto al checkpoint original de Stanford, por lo que las predicciones son equivalentes.

Su relevancia radica en que demuestra la extracción de señales de riesgo a cinco años a partir de imagen rutinaria (TC abdominal) sin necesidad de datos clínicos adicionales, y en que la versión MLX permite ejecutar inferencia local en equipos Apple sin GPU dedicada, algo poco habitual en modelos médicos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional tipo ResNet con batch normalization congelada y cabeza lineal de clasificación (una salida por enfermedad) |
| Parametros totales | 117.517.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto; la entrada es un volumen TC 3D) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX): `model.safetensors` (470 MB FP32) y `classifier.safetensors` (cabeza lineal FP32) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `resnet_clinical_longformer_five_year_disease_prediction.pt` de Stanford MIMI, que combina un codificador de imagen convolucional (ResNet) con normalización por lotes congelada y una cabeza lineal que produce seis probabilidades independientes, una por enfermedad. La conversión de MedMLX reorganiza los tensores al formato esperado por MLX y mantiene la precisión FP32; no se ha reentrenado ni cuantizado. La configuración se describe en `config.json` (formato del codificador, profundidades de etapa, número de salidas, tipo de dato y disposición de la entrada).

Según la documentación del autor, Merlin aprendió cada enfermedad a partir de pacientes que no tenían ese diagnóstico en el momento de la adquisición del TC, de modo que cada probabilidad es aplicable a un paciente aún no diagnosticado y las seis salidas son estadísticamente independientes entre sí. No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de ajuste fino con refuerzo o preferencias; el artículo de referencia es Blankemeier et al., Nature (2026).

## Capacidades

- Predicción de riesgo a cinco años para seis enfermedades crónicas a partir de un TC abdominal 3D en unidades Hounsfield: enfermedad cardiovascular, cardiopatía isquémica, hipertensión, diabetes mellitus, enfermedad renal crónica y osteoporosis.
- Clasificación de imagen médica volumétrica (pipeline `image-classification`).
- Salidas probabilísticas independientes por enfermedad, interpretables como probabilidad de diagnóstico futuro en pacientes no diagnosticados en el momento del escaneo.
- Ejecución local en Apple Silicon mediante la librería MLX, sin dependencia de GPU NVIDIA.
- Integración con el ecosistema MedMLX: CLI `medmlx run` y API Python `merlin_mlx.five_year.run`, con soporte de metadatos (`ct.json`) para declarar modalidad, unidades de intensidad y unidades espaciales.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Triaje de riesgo cardiovascular en radiología: al procesar un TC abdominal ya adquirido por otra indicación, el modelo añade seis probabilidades de riesgo a cinco años sin coste adicional de exploración, lo que permite priorizar seguimiento de pacientes con riesgo elevado.
- Estudios de cohorte retrospectivos: aplicar el modelo sobre grandes volúmenes de TC almacenados en PACS para etiquetar fenotipos de riesgo y cruzar las predicciones con diagnósticos posteriores registrados en historia clínica.
- Investigación en imagen médica: usar las probabilidades como variable derivada de imagen en análisis de asociación con biomarcadores, genética o desenlaces clínicos, aprovechando que las salidas son independientes y continuas.
- Prototipado en equipos Apple: investigadores sin acceso a GPU NVIDIA pueden ejecutar inferencia local en un Mac con Apple Silicon gracias a la conversión MLX, lo que facilita validaciones rápidas y demos.
- Selección de pacientes para ensayos clínicos: filtrar candidatos con probabilidad alta de una enfermedad concreta (por ejemplo, enfermedad renal crónica) a partir de TC ya disponibles, reduciendo el cribado manual.
- Auditoría de modelos de riesgo: comparar las probabilidades de Merlin con scores clínicos tradicionales (Framingham, FINDRISC, etc.) sobre la misma cohorte para evaluar si la imagen aporta información incremental.
- Educación y documentación técnica: servir como ejemplo reproducible de conversión de un checkpoint médico de PyTorch a MLX, con pesos y configuración abiertos bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente un ejemplo cualitativo de probabilidades para un TC concreto del dataset HCC-TACE-Seg (HCC_063, TCIA, CC BY 4.0):

| Enfermedad | Probabilidad a cinco años (ejemplo) |
|---|---:|
| Enfermedad cardiovascular | 0,40 |
| Cardiopatía isquémica | 0,34 |
| Hipertensión | 0,59 |
| Diabetes mellitus | 0,38 |
| Enfermedad renal crónica | 0,37 |
| Osteoporosis | 0,30 |

No se proporcionan métricas agregadas (AUROC, AUPRC, calibración) ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en FP32 ocupan aproximadamente 470 MB (`model.safetensors`) más la cabeza lineal, por lo que la inferencia cabe holgadamente en memoria unificada de cualquier Mac con Apple Silicon; el consumo real depende del volumen del TC de entrada y del tamaño de lote.
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que el entorno objetivo son chips Apple M1/M2/M3/M4 (y variantes Pro/Max/Ultra). No hay soporte oficial documentado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el checkpoint original de Stanford en PyTorch podría ejecutarse en GPU NVIDIA de gama media, aunque no se documenta en esta ficha.
- Opciones de despliegue: librería MLX, CLI `medmlx run` (instalable con `uv tool install --python 3.13 --with "merlin-mlx>=0.2.0" "medmlx[mcp]>=0.13.1"`) y API Python `merlin_mlx.five_year.run`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Merlin en la información proporcionada, por lo que la comparación se limita a características estructurales frente a alternativas del mismo ámbito (predicción de riesgo a partir de TC abdominal).

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merlin five-year (MedMLX, conversión MLX) | 117,5 M | Volumen TC 3D en HU | Riesgo a 5 años de 6 enfermedades crónicas | MIT | Hugging Face, MLX |
| Merlin original (Stanford MIMI) | 117,5 M | Volumen TC 3D en HU | Riesgo a 5 años de 6 enfermedades crónicas | MIT | Hugging Face (PyTorch) |
| Modelos de riesgo clínico tabular (p. ej. Framingham, FINDRISC) | no aplica | Variables clínicas tabulares | Riesgo cardiovascular o de diabetes | Varía | Públicos |
| Modelos de segmentación o clasificación de TC abdominal (p. ej. TotalSegmentator, modelos TCIA) | Variable | Volumen TC 3D | Segmentación de órganos o clasificación de hallazgos | Varía (a menudo no comercial) | Hugging Face, GitHub |

No se han encontrado en la información disponible comparativas cuantitativas con otros modelos de predicción de riesgo basados en imagen.

## Limitaciones y advertencias

- Modelo de investigación: la propia model card lo etiqueta como `research`; no se documenta validación regulatoria ni uso clínico autorizado.
- Las probabilidades son independientes por enfermedad y solo aplican a pacientes no diagnosticados en el momento del TC; no deben interpretarse como diagnóstico ni como riesgo condicional a diagnósticos previos.
- Requiere entrada en formato correcto: TC 3D en unidades Hounsfield y con metadatos que declaren modalidad, unidades de intensidad y unidades espaciales (`ct.json`). Una entrada mal especificada puede producir predicciones sin sentido.
- No se documentan métricas de calibración ni de rendimiento por subgrupo, por lo que no se puede evaluar el sesgo por edad, sexo, etnia o equipo de adquisición.
- No se documentan idiomas ni capacidades de texto: el modelo no procesa informes clínicos ni datos tabulares.
- La licencia MIT permite uso comercial, pero el uso clínico real exige validación local, cumplimiento normativo (MDR, FDA) y evaluación de responsabilidad.
- La conversión MLX está vinculada a un commit concreto del checkpoint de Stanford; cambios futuros en el repositorio original podrían no estar reflejados.
- El repositorio tiene muy pocas descargas (69) y cero likes en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/merlin-five-year
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-five-year/tree/main
- Licencia: https://huggingface.co/MedMLX/merlin-five-year/blob/main/LICENSE
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de merlin-mlx: https://github.com/MedMLX/merlin-mlx#five-year-disease-risk
- Checkpoint original de Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Código original de Merlin: https://github.com/StanfordMIMI/Merlin
- Artículo en Nature (2026): https://doi.org/10.1038/s41586-026-10181-8
- Artículo MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Dataset HCC-TACE-Seg (TCIA): https://doi.org/10.7937/TCIA.5FNA-0924
