# MedMLX/merlin

## Resumen

Merlin es un codificador de imágenes médicas en 3D desarrollado por Louis Blankemeier, Ashwin Kumar y colegas de Stanford (Stanford MIMI), publicado en Nature en 2026. Este repositorio, MedMLX/merlin, es una conversión a MLX del codificador de imagen FP32 y del clasificador de fenotipos del checkpoint original, optimizada para Apple Silicon. El modelo procesa volúmenes de tomografía computarizada (CT) en unidades Hounsfield y produce representaciones vectoriales de 2.048 dimensiones, además de cuatro rejillas espaciales intermedias.

La relevancia de esta conversión radica en que permite ejecutar extracción de características médicas 3D en hardware Apple Silicon sin GPU dedicada, algo poco habitual en modelos de imagen médica volumétrica. El modelo original forma parte de un ecosistema mayor (Merlin) que incluye codificador de texto, modelo de riesgo a cinco años y generador de informes, disponibles en repositorios separados. La arquitectura del codificador es una ResNet 3D (i3_resnet) con normalización por lotes congelada y un clasificador lineal que puntúa 1.692 fenotipos PheWAS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet 3D (i3_resnet) con normalizacion por lotes congelada y cabeza clasificadora lineal |
| Parametros totales | 117.517.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32 (pesos en safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), FP32 |

## Arquitectura y entrenamiento

El codificador es una ResNet 3D (i3_resnet) que procesa volúmenes CT en unidades Hounsfield y milímetros. La conversión selecciona el backbone `encode_image.i3_resnet` del checkpoint original `i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt` de Stanford MIMI, junto con su clasificador, y adapta el layout de tensores para MLX. El modelo produce un vector no normalizado de 2.048 valores y cuatro rejillas espaciales; el clasificador lineal (14 MB, FP32) asigna una probabilidad independiente a cada uno de los 1.692 fenotipos PheWAS a partir del vector agrupado.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El checkpoint original proviene de un entrenamiento con objetivo CLIP (según el nombre del fichero) y un componente clínico Longformer, aunque esta conversión solo incluye el codificador de imagen y el clasificador. La innovación técnica destacable es la conversión a MLX para ejecución nativa en Apple Silicon, con reutilización del codificador para cohortes de múltiples escaneos.

## Capacidades

- Extracción de características de volúmenes CT 3D en unidades Hounsfield.
- Generación de un vector agrupado de 2.048 dimensiones por volumen.
- Producción de cuatro rejillas espaciales intermedias (mapas de características).
- Clasificación de 1.692 fenotipos PheWAS con probabilidad independiente por fenotipo.
- Procesamiento de cohortes reutilizando el codificador entre escaneos.
- Ejecución en Apple Silicon mediante MLX.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo de visión puro).

## Casos de uso

- Extracción de características para investigación en imagen médica: el modelo genera un vector de 2.048 dimensiones por CT que puede usarse como entrada para modelos downstream (clasificación, regresión, clustering) en estudios de cohorte, aprovechando que el codificador puede reutilizarse entre escaneos.
- Fenotipado automatizado en estudios PheWAS: el clasificador asigna probabilidades a 1.692 fenotipos, lo que permite asociar volúmenes CT con códigos clínicos en análisis genéticos o epidemiológicos.
- Análisis de cohortes en equipos con Apple Silicon: al estar convertido a MLX, permite procesar estudios de imagen médica en Mac con chip Apple sin depender de GPU NVIDIA, útil para grupos con recursos limitados.
- Preprocesamiento para pipelines de riesgo clínico: el vector agrupado sirve como entrada al modelo de riesgo a cinco años (merlin-five-year) del mismo ecosistema.
- Generación de informes asistida: las características extraídas alimentan el generador de informes (merlin-report) para producir texto clínico a partir de la imagen.
- Búsqueda y recuperación de casos similares: los vectores de 2.048 dimensiones permiten indexar volúmenes CT y recuperar casos con características similares en bases de datos de imagen médica.
- Control de calidad y análisis exploratorio: las rejillas espaciales intermedias permiten inspeccionar mapas de características (como se muestra en la model card con proyecciones coronales) para validar el comportamiento del codificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del codificador ocupan 470 MB en FP32 y el clasificador 14 MB; el tamaño total del repositorio es de 0,5 GB. La memoria adicional depende del tamaño del volumen CT de entrada y de las activaciones intermedias.
- GPU recomendadas: el modelo está convertido a MLX, por lo que el hardware objetivo es Apple Silicon (chips M-series). No se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada; no se especifican modelos concretos de chip.
- Opciones de despliegue: MLX (librería nativa), paquete `merlin-mlx` (>=0.2.0) y `medmlx[mcp]` (>=0.13.1) mediante `uv tool install`; también ejecución directa con Python (`from merlin_mlx import run`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de extracción de características de imagen médica 3D. El ecosistema Merlin incluye modelos complementarios (merlin-text, merlin-five-year, merlin-report) que cubren otras etapas del pipeline, pero no son alternativas directas a este codificador.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/merlin | 117.517.632 | No aplica (vision) | MIT | Hugging Face (MLX) |
| Stanford MIMI Merlin (original) | No disponible | No aplica (vision) | MIT | Hugging Face (PyTorch) |
| Alternativas de extraccion de caracteristicas CT 3D | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de extracción de características y clasificación de fenotipos, no un modelo generativo: no produce texto ni responde a instrucciones.
- Requiere volúmenes CT en unidades Hounsfield y milímetros; es necesario proporcionar metadatos correctos (`Modality`, `IntensityUnits`, `SpatialUnits`) para un funcionamiento adecuado.
- El vector de salida es no normalizado; para comparaciones entre volúmenes puede ser necesario normalizarlo.
- La conversión solo incluye el codificador de imagen y el clasificador; el codificador de texto, el modelo de riesgo y el generador de informes están en repositorios separados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades de fenotipos deben interpretarse con cautela y validarse clínicamente.
- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado con datos clínicos, puede heredar sesgos de la población de entrenamiento.
- Restricciones de licencia: MIT, permite uso comercial con atribución; se solicita citar Blankemeier et al., Nature (2026).
- Caveat para producción: el modelo está orientado a investigación (`research` en los tags); no se documenta validación regulatoria ni uso clínico directo.
- El número de descargas (77) y likes (0) indica una adopción muy limitada; la documentación y el soporte comunitario son escasos.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub: https://github.com/MedMLX/merlin-mlx
- Ficheros del modelo: https://huggingface.co/MedMLX/merlin/tree/main
- Artículo MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Publicación Nature: https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Código original: https://github.com/StanfordMIMI/Merlin
- Lista de fenotipos PheWAS: https://github.com/StanfordMIMI/Merlin/blob/e1552df771367aa2589ec7dcfd3151dc91f8ce74/documentation/phenotypes.csv
- Modelo de texto: https://huggingface.co/MedMLX/merlin-text
- Modelo de riesgo a cinco años: https://huggingface.co/MedMLX/merlin-five-year
- Generador de informes: https://huggingface.co/MedMLX/merlin-report
- TotalSegmentator (dataset citado): https://doi.org/10.5281/zenodo.10047263
