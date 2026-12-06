# Astaxanthin/MOSAIC

## Resumen

MOSAIC es un modelo multimodal desarrollado por el grupo MAGIC-AI4Med (publicado bajo el handle Astaxanthin en Hugging Face) orientado a la predicción de supervivencia en oncología computacional. Integra tres modalidades de datos clínicos: características de parches de imágenes de patología de portaobjetos completos (WSI), información clínica estructurada (edad, sexo, estadio) y datos genómicos (listas de genes con variantes SNV y CNV). A partir de estas entradas devuelve puntuaciones de riesgo para supervivencia global (OS) y supervivencia libre de progresión (PFS), además de un embedding de 768 dimensiones de la WSI cuando se aportan características de imagen.

El modelo resuelve el problema de la integración heterogénea de datos en pronóstico oncológico: en lugar de entrenar modelos separados por modalidad, MOSAIC permite inferencia con cualquier subconjunto de las tres fuentes (solo clínica, solo visión, o combinaciones), lo que lo hace útil en entornos donde no siempre se dispone de todas las pruebas. Con 185,8 millones de parámetros y un repositorio de 0,7 GB en formato safetensors, es un modelo compacto que cabe en GPU de consumo.

Su relevancia actual radica en la creciente demanda de herramientas de apoyo a la decisión clínica que combinen patología digital y genómica, un área donde los modelos multimodales específicos de dominio son escasos. La licencia MIT facilita su adopción tanto en investigación como en desarrollo de producto, aunque su uso clínico real requiere validación regulatoria adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención Nystrom (custom_code), integración de parches WSI, clínica y genómica |
| Parametros totales | 185.802.299 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Dependencias | torch>=2.6, transformers==4.57.1, nystrom-attention==0.0.14, safetensors>=0.4, numpy>=1.26, h5py |
| Entrada WSI | features [N, 768] + coords [N, 2] extraídas con KEEP |
| Salida | OS risk, PFS risk, WSI embedding [1, 768] |

## Arquitectura y entrenamiento

MOSAIC emplea una arquitectura transformer con atención Nystrom (implementada mediante el paquete `nystrom-attention`), una variante de atención aproximada que reduce el coste cuadrático para secuencias largas. Esta elección es coherente con el procesamiento de conjuntos de parches de WSI, que pueden ser numerosos por portaobjetos. El modelo integra tres codificadores de modalidad: uno para características de parches visuales (768 dimensiones, extraídas con el modelo KEEP del mismo autor), uno para datos clínicos estructurados y uno para listas de genes con alteraciones SNV/CNV. La fusión produce cabezas de predicción independientes para riesgo OS y PFS.

El modelo gestiona automáticamente "vistas espaciales" de la WSI y aplica max-pooling independiente sobre las puntuaciones de riesgo de cada vista. No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (poco probables en un modelo de pronóstico). La model card remite al repositorio de GitHub para los protocolos de evaluación y preparación de datos.

## Capacidades

- Predicción de riesgo de supervivencia global (OS) y supervivencia libre de progresión (PFS) a partir de datos multimodales.
- Extracción de embeddings de WSI de 768 dimensiones cuando se aportan características de parches.
- Inferencia multimodal flexible: acepta WSI, clínica y genómica de forma conjunta o cualquier subconjunto.
- Inferencia solo clínica (sin WSI ni genómica) y solo visión (sin entradas de texto).
- Procesamiento de características de parches con coordenadas espaciales y gestión automática de vistas espaciales.
- Manejo de genes con alteraciones SNV y CNV, con convenciones para valores desconocidos (`-1`) y ausencia de alteración (`[]`).
- Condicionamiento por tipo de cáncer (por ejemplo, "Lung Adenocarcinoma") como entrada textual.
- No soporta generación de texto libre, tool calling ni razonamiento multi-step; es un modelo de extracción de características y predicción, no un LLM generativo.

## Casos de uso

- Pronóstico de pacientes oncológicos en investigación clínica: el modelo combina WSI, datos clínicos y genómica para producir puntuaciones de riesgo OS y PFS que pueden correlacionarse con desenlaces reales en cohortes retrospectivas.
- Triaje en entornos con recursos limitados: cuando no hay WSI disponible, la inferencia solo clínica permite obtener una estimación de riesgo con edad, sexo y estadio, útil para priorizar casos en listas de espera o estudios poblacionales.
- Análisis de cohorts de patología digital: extracción de embeddings de 768 dimensiones por portaobjetos para clustering no supervisado, búsqueda de similitud entre slides o como features para modelos downstream de clasificación.
- Estudios de asociación genómica con desenlaces: el modelo acepta listas de genes con SNV/CNV y devuelve riesgo, lo que permite explorar el impacto pronóstico de paneles genéticos concretos en un tipo de cáncer.
- Validación de biomarcadores multimodales: comparar la contribución relativa de cada modalidad (visión vs. clínica vs. genómica) al riesgo predicho mediante ablaciones de entrada, ya que el modelo admite omitir fuentes.
- Integración en pipelines de investigación traslacional: al ser un modelo de 185,8 M de parámetros con licencia MIT, puede desplegarse en servidores modestos y combinarse con herramientas de extracción de features como KEEP dentro de flujos de análisis de cohorts.
- Desarrollo de herramientas de apoyo a la decisión (con las cautelas regulatorias): servir como componente de puntuación de riesgo en prototipos de software clínico, siempre con validación externa y supervisión médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 185,8 M de parámetros en fp32, los pesos ocupan aproximadamente 0,75 GB; en fp16, unos 0,37 GB. El consumo real depende del número de parches WSI procesados y de la atención Nystrom sobre secuencias largas.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia con WSI de tamaño moderado; A100 o H100 no son necesarias pero aceleran el procesamiento de cohorts grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); también es viable en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado); no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no aplican directamente.
- Latencia y throughput: no disponibles en la información proporcionada. El coste dominante será la extracción previa de features con KEEP y el procesamiento de la atención sobre los parches.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. MOSAIC es un modelo de pronóstico multimodal específico de oncología computacional; las alternativas habituales en este nicho (modelos de supervivencia basados en WSI o en genómica) no se detallan en la información disponible, por lo que no se ofrece tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Las puntuaciones OS y PFS son índices de riesgo, no probabilidades de supervivencia calibradas; no deben interpretarse como probabilidades absolutas.
- No es un modelo de propósito general: no genera texto, no soporta tool calling ni agentes, y su uso está restringido a predicción de supervivencia y extracción de embeddings.
- Idioma: la model card solo declara inglés; el condicionamiento por tipo de cáncer y los campos clínicos están pensados para valores en inglés.
- Dependencia de KEEP para la extracción de features WSI; usar otro extractor puede degradar el rendimiento sin garantías.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de predicciones erróneas o mal calibradas en poblaciones fuera de la distribución de entrenamiento.
- No se han publicado datos sobre sesgos demográficos, composición del dataset de entrenamiento ni validación externa, lo que limita la evaluación de su robustez.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de desplegarlo en producción.
- Licencia MIT permite uso comercial, pero el uso clínico real exige validación regulatoria y no está cubierto por la licencia del modelo.
- Fecha de creación del repositorio: 19 de noviembre de 2026 (según metadatos de Hugging Face); verificar la vigencia de la versión antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astaxanthin/MOSAIC
- Repositorio GitHub (documentación, preparación de datos y evaluación): https://github.com/MAGIC-AI4Med/MOSAIC
- Modelo KEEP para extracción de features WSI: https://huggingface.co/Astaxanthin/KEEP
- Paquete nystrom-attention: https://pypi.org/project/nystrom-attention/
