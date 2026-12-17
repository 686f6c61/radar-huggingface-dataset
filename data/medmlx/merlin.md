# MedMLX/merlin

## Resumen

Merlin es un modelo de extracción de características de imagen médica desarrollado originalmente por Louis Blankemeier, Ashwin Kumar y colegas de Stanford (Stanford MIMI). Este repositorio, mantenido por MedMLX, contiene una conversión a MLX para Apple Silicon del encoder de imagen en FP32 y del clasificador de fenotipos del checkpoint original de Stanford. El modelo está diseñado específicamente para tomografía computarizada (CT) en unidades Hounsfield.

El modelo resuelve el problema de obtener representaciones vectoriales y puntuaciones de fenotipos clínicos a partir de volúmenes 3D de CT sin necesidad de reentrenamiento. El encoder produce un vector no normalizado de 2.048 valores junto con cuatro rejillas espaciales, y el clasificador asigna una probabilidad independiente a cada uno de los 1.692 fenotipos PheWAS (phecodes). Con 117.517.632 parámetros totales y un tamaño de repositorio de 0,5 GB, está orientado a investigación y extracción de características, no a generación de texto.

Su relevancia radica en que permite ejecutar un modelo médico publicado en Nature (2026) en hardware Apple Silicon mediante MLX, facilitando la reproducibilidad de investigación y el prototipado en equipos de sobremesa sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone i3_resnet (encoder de imagen 3D) con cabeza clasificadora lineal |
| Parámetros totales | 117.517.632 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantización | FP32 (pesos en safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen médica, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo emplea un backbone de tipo i3_resnet, una red convolucional 3D con normalización por lotes congelada, que procesa volúmenes de CT en unidades Hounsfield. El checkpoint original de Stanford corresponde al archivo `i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt`, lo que indica un entrenamiento con objetivos contrastivos tipo CLIP y un componente clínico Longformer en el pipeline original. Esta conversión a MLX selecciona únicamente el backbone `encode_image.i3_resnet` y su clasificador, adaptando el layout de tensores para MLX.

El encoder genera un vector agrupado (pooled) de 2.048 valores no normalizados y cuatro rejillas espaciales. El clasificador, de 14 MB en FP32, es una cabeza lineal que puntúa 1.692 fenotipos PheWAS a partir del vector agrupado. Los detalles concretos del dataset de entrenamiento, número de tokens o volúmenes, y si hubo RLHF/DPO no están disponibles en la información proporcionada; se trata de un modelo de visión médica, por lo que esos conceptos de texto no aplican directamente. La innovación destacable es la conversión a MLX para ejecución nativa en Apple Silicon, manteniendo precisión FP32.

## Capacidades

- Extracción de características de imagen médica 3D (CT) en unidades Hounsfield.
- Generación de un vector agrupado de 2.048 valores por volumen.
- Producción de cuatro rejillas espaciales de características.
- Clasificación de 1.692 fenotipos PheWAS con probabilidad independiente por fenotipo.
- Salida de los fenotipos más probables (`top_phenotypes`) por volumen.
- Procesamiento por lotes mediante reutilización del encoder para cohortes.
- Ejecución en Apple Silicon vía MLX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión, no de lenguaje).

## Casos de uso

- **Investigación en imagen médica**: extraer representaciones vectoriales de cohortes de CT para estudios de asociación fenotípica (PheWAS) y análisis estadístico posterior, aprovechando el vector de 2.048 dimensiones y las probabilidades por fenotipo.
- **Clasificación automatizada de fenotipos clínicos**: puntuar volúmenes de CT contra los 1.692 phecodes para priorizar casos en estudios retrospectivos, usando la cabeza clasificadora lineal incluida.
- **Prototipado en equipos de sobremesa con Apple Silicon**: ejecutar el encoder en Mac con MLX sin GPU dedicada, gracias a los 117,5 M de parámetros y 0,5 GB de repositorio.
- **Reproducibilidad de resultados publicados**: replicar el pipeline de Blankemeier et al. (Nature, 2026) en local para validar hallazgos o comparar con el checkpoint original de Stanford.
- **Generación de características para modelos posteriores**: usar los vectores agrupados y las rejillas espaciales como entrada de modelos de riesgo o de generación de informes (los repositorios `merlin-five-year` y `merlin-report` del mismo autor).
- **Procesamiento por lotes de cohortes**: reutilizar el encoder cargado en memoria para procesar múltiples escaneos con `output_selection="pooled"`, obteniendo un vector por volumen de forma eficiente.
- **Integración en pipelines MCP**: ejecutar el modelo mediante la herramienta `medmlx run` con soporte MCP (`medmlx[mcp]`), facilitando su orquestación en flujos de trabajo de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio pesa 0,5 GB (470 MB de encoder FP32 + 14 MB de clasificador). En inferencia, el consumo de memoria es del orden de 1-2 GB, dependiendo del tamaño del volumen de CT y del lote.
- **GPU recomendadas**: hardware Apple Silicon (serie M) por ser una conversión MLX; no se documentan requisitos para GPU NVIDIA.
- **Consumer GPU**: cabe en Apple Silicon de gama de entrada (M1/M2 con memoria unificada de 8 GB o superior) al tratarse de un modelo de 117,5 M de parámetros.
- **Opciones de despliegue**: MLX (librería nativa), paquete `merlin-mlx` (>=0.2.0) y la herramienta `medmlx` con soporte MCP. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas. Como referencia cualitativa, el checkpoint original de Stanford (`stanfordmimi/Merlin`) es la alternativa directa, con la misma arquitectura y licencia MIT, pero orientado a PyTorch en lugar de MLX.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/merlin (este) | 117,5 M | No aplica (visión) | MIT | Hugging Face, MLX |
| stanfordmimi/Merlin (original) | No disponible en la info | No aplica (visión) | MIT | Hugging Face, PyTorch |

## Limitaciones y advertencias

- **Dominio restringido**: diseñado exclusivamente para CT en unidades Hounsfield; no debe usarse con otras modalidades de imagen sin validación.
- **Metadatos obligatorios**: requiere declarar modalidad, unidades de intensidad y unidades espaciales (`ct.json` con `Modality`, `IntensityUnits`, `SpatialUnits`) para un funcionamiento correcto.
- **Sesgos**: no se documentan sesgos específicos, pero al ser un modelo médico entrenado con datos clínicos, puede heredar sesgos de la población de entrenamiento (no disponible en la información).
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero las probabilidades por fenotipo deben interpretarse como puntuaciones de investigación, no como diagnóstico clínico.
- **Uso clínico**: orientado a investigación (`research`); no está validado para uso clínico ni diagnóstico directo.
- **Licencia**: MIT, permite uso comercial, pero se recomienda citar Blankemeier et al., Nature (2026).
- **Plataforma**: la conversión MLX está optimizada para Apple Silicon; en otras plataformas habría que usar el checkpoint original de Stanford.
- **Componentes ausentes**: el encoder de texto, el modelo de riesgo a cinco años y el generador de informes están en repositorios separados (`merlin-text`, `merlin-five-year`, `merlin-report`), no en este.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- GitHub: https://github.com/MedMLX/merlin-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin/tree/main
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper original (Nature, 2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original de Stanford: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Código original de Stanford: https://github.com/StanfordMIMI/Merlin
- Lista de fenotipos PheWAS: https://github.com/StanfordMIMI/Merlin/blob/e1552df771367aa2589ec7dcfd3151dc91f8ce74/documentation/phenotypes.csv
- Modelo de texto relacionado: https://huggingface.co/MedMLX/merlin-text
- Modelo de riesgo a cinco años: https://huggingface.co/MedMLX/merlin-five-year
- Generador de informes: https://huggingface.co/MedMLX/merlin-report
- TotalSegmentator (dataset de ejemplo): https://doi.org/10.5281/zenodo.10047263
