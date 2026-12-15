# deep-plasma-phenotyping/somascan-ad-regression-tabpfn-v2

## Resumen

El repositorio `deep-plasma-phenotyping/somascan-ad-regression-tabpfn-v2` contiene 69 modelos ligeros de regresión tabular que predicen fenotipos continuos relacionados con la enfermedad de Alzheimer (cognición global, carga de neuropatología, medidas motoras y funcionales, demografía, un score de riesgo genético y cambios longitudinales) a partir de proteómica plasmática SomaScan. Lo desarrolla el equipo del Rush Alzheimer's Disease Center (RADC) y la Global Neurodegeneration Proteomics Consortium (GNPC), en el marco del artículo de Tasaki et al. publicado en *Nature Aging* (2026).

Técnicamente, cada modelo es un estudiante TabM (un ensamblado de MLP parametralmente eficiente con embeddings lineales a trozos) destilado de un profesor TabPFN v2. El profesor se usó para ajustar un modelo fundacional de regresión tabular sobre las 500 proteínas más relevantes seleccionadas con CatBoost, y el estudiante reproduce sus predicciones con un coste computacional mucho menor: cada artefacto pesa unos 22 MB en formato `.pt` de PyTorch.

Su relevancia radica en que permite aplicar fenotipado profundo de Alzheimer a cohortes globales sin necesidad de ejecutar el modelo fundacional TabPFN en inferencia, manteniendo (y en media superando ligeramente) el rendimiento del profesor en validación cruzada agrupada por persona. Es un caso representativo de destilación de modelos fundacionales tabulares aplicada a biomedicina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TabM (ensamblado de MLP con embeddings lineales a trozos), destilado de TabPFN v2 |
| Parámetros totales | No disponible (cada estudiante pesa ~22 MB en `.pt`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de 500 aptámeros seleccionados por fenotipo) |
| Tipos de cuantización | No disponible (pesos PyTorch `.pt` en precisión nativa) |
| Idiomas soportados | No aplica (entrada numérica tabular) |
| Licencia | Prior Labs License (Apache 2.0 con requisito adicional de atribución) |
| Formato de pesos | PyTorch `.pt` (un fichero por fenotipo, `models/<id>_student_tabm.pt`) |

## Arquitectura y entrenamiento

El pipeline de construcción tiene cuatro etapas. Primero, un pre-filtrado de características con CatBoost reduce la entrada a los 500 aptámeros más informativos por fenotipo, únicamente para respetar el límite de entrada de TabPFN (no es selección de características en sentido estricto). Segundo, se entrena un profesor TabPFN v2 regressor (`tabpfn-v2-regressor.ckpt`) sobre esos 500 aptámeros. Tercero, se destila un estudiante TabM sobre un conjunto de transferencia aumentado con mezclas gaussianas (`gmm:10000`), usando una pérdida pinball de 5 cuantiles; la estimación puntual publicada es la media de la integral de cuantiles. Cuarto, se descarta el profesor y solo se distribuyen el estudiante y los metadatos de preprocesado.

La entrada son mediciones SomaScan 7K (v4.1) normalizadas con ANML y expresadas como logaritmo natural de RFU (`ln(RFU)`, no log2 ni log10), con aptámeros nombrados por SeqId (por ejemplo, `seq.10001.7`). El esquema de entrada completo contiene 7.287 aptámeros (`input_schema.csv`), pero cada modelo usa su propio subconjunto de unos 500. Los modelos se entrenaron con datos completos y no incluyen imputador: cualquier celda NaN se rechaza en inferencia. No se aplica escalado de características.

## Capacidades

- Regresión tabular sobre 69 fenotipos continuos relacionados con Alzheimer: cognición global, carga de neuropatología, medidas motoras y funcionales, demografía, score de riesgo genético y cambio longitudinal.
- Predicción de todos los fenotipos a la vez (salida ancha: `sample_id` más una columna por fenotipo) o de un subconjunto seleccionado por nombre o `target_id`.
- Inferencia standalone con dependencias públicas únicamente (`torch`, `tabm`, `rtdl_num_embeddings`, `numpy`, `pandas`).
- Entrada flexible: CSV o TSV con columna de identificador de muestra opcional; el orden de columnas es irrelevante y las columnas extra se ignoran.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un modelo de regresión numérica.
- Los fenotipos discretos (uso de medicación, genotipo APOE) están en el repositorio compañero `somascan-ad-classification-tabpfn-v2`.

## Casos de uso

- Fenotipado de cohortes de Alzheimer a gran escala: dado un panel SomaScan de plasma de una cohorte, el modelo predice en una sola pasada los 69 fenotipos continuos, lo que permite escalar estudios de asociación a cohortes globales sin ejecutar el profesor TabPFN.
- Investigación de biomarcadores plasmáticos: al disponer de predicciones por fenotipo y de la lista de proteínas seleccionadas por modelo (`meta/<id>.json`), se pueden identificar qué aptámeros contribuyen a cada rasgo clínico o neuropatológico.
- Estudios longitudinales de envejecimiento: los fenotipos de cambio longitudinal incluidos permiten modelar trayectorias de deterioro cognitivo o funcional a partir de muestras repetidas de plasma.
- Validación cruzada reproducible: el repositorio incluye `parity_table.csv` con el detalle profesor-estudiante por fenotipo y pliegue, útil para replicar o comparar particiones en nuevos conjuntos de datos.
- Integración en pipelines de análisis bioinformático: `predict.py` actúa como CLI independiente que acepta TSV de entrada y produce CSV de salida, fácil de encadenar en flujos de procesamiento de datos proteómicos.
- Evaluación de riesgo genético y demográfico a partir de proteómica: el score de riesgo genético y las variables demográficas predichas pueden usarse como covariables en modelos de supervivencia o de progresión.
- Docencia y prototipado de destilación tabular: el par profesor TabPFN v2 / estudiante TabM sirve como ejemplo reproducible de destilación de un modelo fundacional tabular a un artefacto desplegable de 22 MB.

## Benchmarks y rendimiento

Evaluación en la partición exacta del manuscrito: validación cruzada de 10 pliegues agrupada por persona, con el estudiante destilado por separado dentro de cada pliegue.

| Conjunto | n | R² profesor (media) | R² estudiante (media) | Brecha media (profesor−estudiante) | Estudiante ≥ profesor |
|---|---|---|---|---|---|
| Regresión (todos) | 69 | 0,097 | 0,109 | −0,012 | 87 % |

Los números por fenotipo están en `parity_table.csv` y en el navegador de resultados del RADC. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de regresión tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; cada estudiante pesa ~22 MB en `.pt` y la entrada es una matriz de 500 características numéricas por muestra. Cabe holgadamente en cualquier GPU consumer, e incluso en CPU para lotes moderados.
- GPU recomendadas: no se requieren GPU de datacenter; cualquier GPU con soporte PyTorch (RTX 3060 o superior) es suficiente. Para procesar cohorts grandes en lote, una RTX 4090 o A100 acelera el throughput, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB de VRAM libre; también en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante `predict.py` (dependencias públicas: `torch`, `tabm`, `rtdl_num_embeddings`, `numpy`, `pandas`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| somascan-ad-regression-tabpfn-v2 (este) | Estudiante TabM destilado de TabPFN v2 | 500 aptámeros SomaScan por fenotipo | 69 fenotipos continuos | Prior Labs License (Apache 2.0 + atribución) | Hugging Face, 1,5 GB |
| somascan-ad-classification-tabpfn-v2 | Clasificación tabular (repositorio compañero) | SomaScan | Fenotipos discretos (medicación, APOE) | No disponible en la información | Hugging Face (repositorio compañero) |
| TabPFN v2 regressor (profesor) | Modelo fundacional tabular | Hasta el límite de entrada de TabPFN | Regresión | Prior Labs License | Prior-Labs/TabPFN-v2-reg |
| TabM (arquitectura estudiante) | Ensamblado de MLP tabular | Características numéricas | Regresión o clasificación | No disponible en la información | Librería `tabm` |

El estudiante iguala o supera al profesor en el 87 % de los fenotipos con un artefacto de ~22 MB frente al checkpoint completo de TabPFN v2, lo que justifica su uso en despliegues con recursos limitados.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo diagnóstico y las predicciones son estimaciones a nivel poblacional.
- Específico de plataforma: entrenado con mediciones de aptámeros SomaScan; no es transferible a otras plataformas proteómicas sin recalibración.
- Sin imputador: los valores NaN en los aptámeros se rechazan; es obligatorio proporcionar datos completos.
- Entrada restringida: cada modelo usa ~500 aptámeros seleccionados; las columnas fuera de ese subconjunto se ignoran y el orden no importa, pero la nomenclatura debe ser por SeqId.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de predicciones poco fiables en fenotipos con R² bajo; consultar `parity_table.csv` por fenotipo antes de usar una predicción concreta.
- Restricciones de licencia: los pesos son derivados destilados de TabPFN v2 bajo Prior Labs License (Apache 2.0 con requisito adicional de atribución). Se permite redistribución y uso comercial siempre que se preserve la atribución a Prior Labs / TabPFN.
- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de datos de cohortes del RADC/GNPC, la generalización a otras poblaciones debe validarse empíricamente.
- Limitaciones de contexto o idioma: no aplican (modelo numérico tabular).

## Enlaces

- Hugging Face: https://huggingface.co/deep-plasma-phenotyping/somascan-ad-regression-tabpfn-v2
- Artículo (Nature Aging, 2026): https://doi.org/10.1038/s43587-026-01280-2
- Pipeline de entrenamiento: https://github.com/stasaki/tabpfn-pipeline
- Navegador de resultados por fenotipo: https://www.radc.rush.edu/projects/blood-phenome/index.htm
- Licencia Prior Labs: https://priorlabs.ai/tabpfn-license/
- Repositorio compañero de clasificación: `somascan-ad-classification-tabpfn-v2` (Hugging Face)
