# MedMLX/merlin

## Resumen

Merlin es un modelo de extracción de características de imagen médica desarrollado por Louis Blankemeier, Ashwin Kumar y colegas en la Universidad de Stanford, publicado en *Nature* en 2026. Este repositorio concreto (MedMLX/merlin) contiene una conversión a MLX del checkpoint original, pensada para ejecutarse en Apple Silicon, que incluye el codificador de imagen FP32 y el clasificador de fenotipos.

El modelo procesa volúmenes de TC (tomografía computarizada) en unidades Hounsfield y produce un vector global de 2.048 valores junto con cuatro rejillas espaciales, además de puntuar 1.692 fenotipos (phecodes de PheWAS) con probabilidad independiente. Resuelve el problema de extraer representaciones biomédicas estandarizadas de imagen médica 3D sin necesidad de reentrenamiento por cada tarea aguas abajo.

Es relevante ahora porque la conversión a MLX permite ejecutar un codificador originalmente orientado a GPU de datacenter sobre ordenadores con Apple Silicon, y porque forma parte de un ecosistema modular (encoder, modelo de texto, modelo de riesgo a cinco años y generador de informes) publicado en repositorios separados. El modelo tiene 117,5 millones de parámetros y está bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone i3_resnet (encoder 3D convolucional con normalización por lotes congelada) + cabeza lineal clasificadora |
| Parámetros totales | 117.517.632 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos distribuidos en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La conversión selecciona el backbone `encode_image.i3_resnet` del checkpoint original `i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt` de Stanford MIMI, junto con su clasificador, y reorganiza el layout de tensores para MLX. El codificador está compuesto por convoluciones 3D y capas de normalización por lotes congeladas en FP32 (470 MB), y genera un vector global no normalizado de 2.048 valores más cuatro rejillas espaciales. La cabeza clasificadora (14 MB en FP32) puntúa 1.692 fenotipos PheWAS a partir del vector pooled.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO al codificador. Se indica que el modelo original se entrenó con el objetivo de alineamiento CLIP clínico, según se deduce del nombre del checkpoint (`clinical_longformer_best_clip`), aunque no se aportan más detalles sobre el procedimiento. Para usar el modelo se requiere una TC 3D en unidades Hounsfield y metadatos que indiquen modalidad CT, intensidad HU y unidades espaciales milimétricas.

## Capacidades

- Extracción de características de volúmenes de TC 3D en Hounsfield: produce un vector pooled de 2.048 valores y cuatro rejillas espaciales.
- Clasificación de 1.692 fenotipos PheWAS con probabilidad independiente por fenotipo.
- Selección de salida: `output_selection="pooled"` devuelve un vector por volumen.
- Reutilización del codificador para cohortes de múltiples exploraciones.
- Ejecución nativa en Apple Silicon mediante MLX.
- Integración con el ecosistema MedMLX (herramienta CLI y paquete `merlin-mlx>=0.2.2`).
- No soporta texto, tool calling, agentes ni otras modalidades: es exclusivamente un modelo de visión médica para extracción de características.

## Casos de uso

- **Extracción de representaciones para estudios de asociación fenotípica (PheWAS)**: el modelo puntúa 1.692 fenotipos directamente, de modo que un investigador puede correlacionar hallazgos radiológicos con códigos clínicos sin entrenar un modelo propio.
- **Análisis de cohortes en cohortes retrospectivas de TC**: reutilizando el codificador entre exploraciones, se pueden generar embeddings de miles de volúmenes y agruparlos para descubrir subtipos o trayectorias de enfermedad.
- **Investigación clínica en Apple Silicon**: investigadores o grupos con equipos Mac pueden procesar sus propios volúmenes de TC localmente en FP32 sin enviar datos de paciente a servicios en la nube, lo que simplifica el cumplimiento de privacidad.
- **Alimentación de modelos aguas abajo**: el vector de 2.048 dimensiones y las rejillas espaciales sirven como entrada congelada para clasificadores, modelos de regresión de riesgo o generadores de informes (por ejemplo, el módulo `merlin-five-year` de riesgo a cinco años).
- **Prototipado en radiología con metadatos normalizados**: con un archivo `ct.json` que declare modalidad CT, unidades HU y unidades milimétricas, la CLI `medmlx run` produce tanto las características como los fenotipos más probables en una sola orden.
- **Auditoría y reproducibilidad**: al distribuirse los pesos en safetensors FP32 con licencia MIT y referenciarse el commit exacto del checkpoint original, es posible reproducir las inferencias en distintos entornos y verificar los resultados.
- **Medición de sesgo y calibración por subgrupos**: al generar probabilidades independientes por fenotipo, se pueden analizar diferencias de rendimiento entre subpoblaciones antes de integrar el modelo en un flujo clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: los pesos FP32 ocupan aproximadamente 484 MB (470 MB del codificador + 14 MB del clasificador); el pico de memoria dependerá del tamaño del volumen de TC y de la profundidad de las rejillas espaciales internas, pero no se ha publicado una cifra.
- **GPUs recomendadas**: no se indican GPUs específicas; el modelo está empaquetado para MLX y Apple Silicon, no para CUDA.
- **Consumer GPU**: no se documenta compatibilidad con GPUs NVIDIA; en Apple Silicon se asume una implementación MLX, pero no se publican requisitos mínimos de chip ni de memoria unificada.
- **Opciones de despliegue**: MLX (librería nativa) a través del paquete `merlin-mlx` y la CLI `medmlx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedMLX/merlin | Encoder 3D convolucional + clasificador fenotipos | 117,5 M | no disponible | TC 3D (HU) | MIT | Hugging Face |
| stanfordmimi/Merlin | Checkpoint original (incluye i3_resnet y clinical longformer) | no disponible | no disponible | TC 3D (HU) + texto clínico | MIT | Hugging Face (GitHub: StanfordMIMI/Merlin) |
| MedMLX/merlin-text | Encoder/decoder de texto asociado | no disponible | no disponible | Texto | MIT | Hugging Face |
| MedMLX/merlin-five-year | Modelo de riesgo a cinco años | no disponible | no disponible | Métrico/riesgo | MIT | Hugging Face |
| MedMLX/merlin-report | Generador de informes | no disponible | no disponible | TC + texto | MIT | Hugging Face |

La conversión de MedMLX se diferencia del checkpoint original de Stanford en que descarta el longformer clínico y se centra en el backbone de imagen y el clasificador, optimizada para MLX. Los repositorios hermanos (`merlin-text`, `merlin-five-year`, `merlin-report`) cubren el resto del sistema original y no son directamente comparables como alternativas al encoder de imagen.

## Limitaciones y advertencias

- No se han publicado sesgos conocidos ni evaluaciones de equidad en la información disponible; conviene auditar subgrupos antes de cualquier uso clínico.
- No hay datos sobre tasas de alucinación, aunque al ser un modelo de clasificación con probabilidades independientes por fenotipo el riesgo se manifiesta como falsos positivos o negativos, no como texto inventado.
- El modelo requiere metadatos verificados (modalidad CT, unidades HU, unidades milimétricas); si los datos de adquisición no son fiables, las características resultantes pueden ser inválidas.
- Es un modelo de investigación (`research` en las etiquetas); no se ha validado para uso clínico directo.
- No incluye el longformer clínico del checkpoint original, por lo que pierde la capacidad de fusionar texto clínico con imagen.
- La licencia MIT permite uso comercial con atribución; no hay restricciones documentadas por encima de ello, pero se debe citar Blankemeier et al., *Nature* (2026).
- Las cuantizaciones pérdidas (INT8, fp16) no se distribuyen ni se documentan, por lo que la inferencia debe hacerse en FP32 y en Apple Silicon para la ruta MLX.
- El número de descargas (100) y la ausencia de validación comunitaria externa no constituyen una garantía de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/merlin
- Modelo base original: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Código original de Stanford: https://github.com/StanfordMIMI/Merlin
- Guía del modelo MedMLX: https://medmlx.org/models/merlin-mlx/
- Empezar con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de la conversión: https://github.com/MedMLX/merlin-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin/tree/main
- Paper de MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Publicación de Merlin en *Nature* (2026): https://doi.org/10.1038/s41586-026-10181-8
- Modelo de texto asociado: https://huggingface.co/MedMLX/merlin-text
- Modelo de riesgo a cinco años: https://huggingface.co/MedMLX/merlin-five-year
- Generador de informes: https://huggingface.co/MedMLX/merlin-report
- Lista de fenotipos PheWAS: https://github.com/StanfordMIMI/Merlin/blob/e1552df771367aa2589ec7dcfd3151dc91f8ce74/documentation/phenotypes.csv
- Dataset de ejemplo (TotalSegmentator): https://doi.org/10.5281/zenodo.10047263
- Licencia MIT: https://huggingface.co/MedMLX/merlin/blob/main/LICENSE
