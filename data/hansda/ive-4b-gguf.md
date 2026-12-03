# Hansda/IVE-4B-GGUF

## Resumen

IVE-4B es un modelo multimodal de 4.205.751.296 parámetros desarrollado por Illuin Technology, orientado a la comprensión de documentos y a la clasificación de opciones (decision model). El modelo base se publica en `illuin/IVE-4B` y esta ficha corresponde a la conversión a formato GGUF realizada por el usuario Hansda, pensada para inferencia local. El pipeline declarado es `text-classification`, aunque el modelo incorpora capacidades de visión para procesar imágenes de documentos y gráficos.

La relevancia de esta build GGUF radica en que permite ejecutar un modelo multimodal de 4B en hardware de consumo, con cuantizaciones que van de Q8_0 a Q2_K. El autor recomienda Q6_K (3,46 GB para el backbone), que según sus mediciones se mantiene a menos de un punto de Q8_0 en MMLU-Pro y dentro de dos puntos en los benchmarks de visión evaluados.

El modelo se evalúa sobre el Jev Decision Index 0.3, un conjunto de 15.771 casos de opción múltiple derivados de MMLU-Pro, GPQA Diamond, CV-Bench, Mind2Web y CharXiv. La licencia es Apache-2.0 y el repositorio ocupa 15,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; multimodal) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 15,2 GB); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna en la información proporcionada. Las etiquetas del repositorio indican `qwen3_5` y `multimodal`, lo que sugiere una base derivada de la familia Qwen 3.5 con capacidad de procesamiento de imágenes, pero no se confirma el tipo de transformer, el número de capas ni la estrategia de atención. El modelo es un `decision-model`: recibe una pregunta con sus opciones (y, cuando aplica, una imagen) y selecciona una opción, en lugar de generar texto libre.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La información disponible se limita al proceso de cuantización: la build GGUF se generó a partir de los pesos de `illuin/IVE-4B` (revisión `1e65613dfd83ba6949883325fc5f4791dae56a46`) y se evaluó con el kit de evaluación fijado del Jev Decision Index 0.3, con hashes SHA-256 de los ficheros de casos y del archivo fuente de GPQA.

## Capacidades

- Comprensión de documentos: procesa imágenes de documentos y preguntas asociadas para seleccionar respuestas.
- Razonamiento visual sobre gráficos: evaluado en CharXiv con preguntas de razonamiento sobre charts (81,58% en BF16).
- Razonamiento visual 2D y 3D: evaluado en CV-Bench con tareas de conteo, distancia y relaciones (85,48% en BF16).
- Comprensión de interfaces web: evaluado en Mind2Web con tareas de selección del siguiente elemento sobre capturas marcadas (92,29% en BF16).
- Razonamiento de conocimiento general y profesional: evaluado en MMLU-Pro en 14 materias (61,50% en BF16).
- Razonamiento científico de alto nivel: evaluado en GPQA Diamond (43,88% en BF16).
- Clasificación de opciones: el modo de uso principal es la selección de una opción entre varias, no la generación abierta.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible como capacidad documentada; Mind2Web evalúa una tarea de un solo paso.
- Capacidades multilingües: no disponible.
- Modo thinking, audio: no disponible.

## Casos de uso

- Extracción de respuestas en formularios y documentos escaneados: el modelo recibe la imagen del documento junto con la pregunta y las opciones, y devuelve la opción seleccionada, lo que encaja en pipelines de digitalización donde no se requiere texto libre.
- Clasificación de tickets y correos con categorías predefinidas: al tratar la tarea como selección entre opciones, se reduce el riesgo de respuestas fuera de catálogo y se simplifica la validación posterior.
- Automatización de pruebas sobre interfaces web: con el formato de Mind2Web (captura marcada y cuatro opciones de siguiente elemento), puede integrarse en flujos de verificación de UI o en asistentes de navegación de un solo paso.
- Análisis de gráficos en informes: para preguntas de opción múltiple sobre charts (tendencias, valores, comparaciones), el modelo ofrece un rendimiento de 81,58% en CharXiv en BF16, adecuado para triaje o preanotación con revisión humana.
- Preanotación en proyectos de etiquetado: al ser un decision model, genera etiquetas entre opciones fijas que luego se revisan, acelerando la anotación de datasets de documentos e imágenes.
- Despliegue local en estaciones de trabajo: con Q6_K (3,46 GB de backbone) puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, útil para prototipos y entornos con requisitos de privacidad que impiden enviar documentos a la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye resultados por build, lo que permite elegir el equilibrio entre tamaño y precisión según el presupuesto de memoria del entorno.

## Benchmarks y rendimiento

Resultados de precisión por build sobre el Jev Decision Index 0.3 (15.771 casos):

| Benchmark | Casos | Source BF16 | Q8_0 | Q6_K | Q4_K_M | Q3_K_M | Q2_K |
|---|---|---|---|---|---|---|---|
| MMLU-Pro | 12.032 | 61,50% | 61,54% | 61,55% | 60,26% | 57,16% | 25,84% |
| GPQA Diamond | 196 | 43,88% | 44,39% | 43,88% | 44,39% | 43,88% | 21,94% |
| CV-Bench | 2.038 | 85,48% | 85,43% | 85,48% | 85,72% | 84,79% | 81,11% |
| Mind2Web | 973 | 92,29% | 92,50% | 92,81% | 92,39% | 92,60% | 78,83% |
| CharXiv | 532 | 81,58% | 81,39% | 81,02% | 80,26% | 80,26% | 69,36% |

Desglose parcial de MMLU-Pro por materia (Source BF16 / Q8_0 / Q6_K):

| Subset | Casos | BF16 | Q8_0 | Q6_K |
|---|---|---|---|---|
| Biology | 717 | 84,80% | 84,94% | 84,52% |
| Business | 789 | 56,27% | 56,53% | 56,78% |
| Chemistry | 1.132 | 54,33% | 54,68% | 54,42% |
| Computer Science | 410 | 65,12% | 64,15% | 64,88% |
| Economics | 844 | 73,22% | 73,10% | 73,46% |
| Engineering | 969 | 55,83% | 56,86% | 56,24% |
| Health | 818 | 67,48% | 67,36% | 68,09% |
| History | 381 | 61,94% | 62,20% | 61,15% |
| Law | 1.101 | 50,50% | 49,86% | 49,95% |
| Math | 1.351 | 57,81% | 58,18% | 58,33% |

El desglose de Math en las builds Q4_K_M, Q3_K_M y Q2_K no está incluido en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente el doble de tamaño que Q6_K; Q6_K ocupa 3,46 GB para el backbone. Q4_K_M, Q3_K_M y Q2_K son progresivamente menores, pero sus tamaños exactos no se detallan en la información disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: sí, al menos en las builds Q6_K y menores, dado el tamaño del backbone; no se especifican modelos concretos de GPU ni requisitos de VRAM total (incluyendo componentes de visión).
- Opciones de despliegue: llama.cpp y Ollama son las vías habituales para GGUF; el repositorio no documenta integraciones con vLLM o TGI. La model card indica `inference: false`, por lo que la inferencia no está habilitada en el Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada para establecer una comparativa con cifras. Como referencia de categoría, el modelo base `illuin/IVE-4B` (BF16) es el punto de comparación directo incluido en los benchmarks, con los resultados de la columna "Source BF16". Para alternativas de 4B multimodales no se han publicado comparaciones en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IVE-4B GGUF (esta ficha) | 4.205.751.296 | no disponible | Apache-2.0 | GGUF en Hugging Face |
| illuin/IVE-4B (base) | 4.205.751.296 | no disponible | Apache-2.0 | Pesos en Hugging Face |
| Alternativas de 4B multimodales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un decision model: selecciona entre opciones dadas y no está pensado para generación abierta de texto. Usarlo fuera de ese formato puede producir resultados no representativos.
- Riesgo de degradación severa en cuantizaciones bajas: Q2_K cae a 25,84% en MMLU-Pro frente a 61,50% en BF16, y a 21,94% en GPQA Diamond. No se recomienda para producción.
- Q3_K_M pierde unos 4,3 puntos en MMLU-Pro respecto a BF16; el autor recomienda Q6_K como el menor tamaño dentro de un punto de Q8_0 en MMLU-Pro.
- El rendimiento en MMLU-Pro es desigual por materia: Law (50,50%) y Chemistry (54,33%) son las áreas más débiles en BF16, frente a Biology (84,80%).
- GPQA Diamond se sitúa en 43,88% en BF16, un rendimiento modesto para razonamiento científico de alto nivel.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se confirma el comportamiento multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base `illuin/IVE-4B` antes de desplegarlo en producción.
- La model card marca `inference: false`; la inferencia debe realizarse localmente con herramientas compatibles con GGUF.
- No se documentan la longitud de contexto ni los requisitos de memoria para el componente de visión, lo que dificulta dimensionar el despliegue completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Hansda/IVE-4B-GGUF
- Modelo base: https://huggingface.co/illuin/IVE-4B
- Revisión del modelo base usada para la cuantización: https://huggingface.co/illuin/IVE-4B/tree/1e65613dfd83ba6949883325fc5f4791dae56a46
- Dataset de salidas publicadas: https://huggingface.co/datasets/illuin/IVE-4B-decision-index
- Kit de evaluación (Jev Decision Index 0.3): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
- GPQA: https://github.com/idavidrein/gpqa
- CV-Bench: https://huggingface.co/datasets/nyu-visionx/CV-Bench/tree/bc284db50d036958861cb60cdd7b77612052ce0d
- Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web/tree/1b4c6a8cf9f77b7a5e0d641959935c80c4a05889
- CharXiv: https://huggingface.co/datasets/princeton-nlp/CharXiv/tree/f441eb632fc62f6f777830a0f47619e6e86459b0
