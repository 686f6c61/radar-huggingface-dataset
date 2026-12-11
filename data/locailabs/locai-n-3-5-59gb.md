# locailabs/Locai-N-3.5-59GB

## Resumen

Locai-N-3.5-59GB es un modelo multimodal de tipo imagen-texto a texto desarrollado por Locai Labs, obtenido mediante compresión del modelo propietario de NVIDIA Nemotron 3.5 Super VL 120B-A12B en su variante NVFP4. La compresión se realiza con SPACE, un algoritmo propietario de poda de expertos que reduce el total de parámetros de 120B a 93B (eliminando el 25% de los expertos) manteniendo los 12B activos por token, y conserva la precisión NVFP4 de 4 bits. El resultado es un checkpoint de 58,7 GB que cabe en una única GPU RTX Pro 6000 de 96 GB con espacio para la caché de contexto.

El modelo está pensado para cargas de trabajo agénticas y de generación de código, con una ventana de contexto de 1M de tokens y decodificación especulativa mediante cabecera MTP. La poda se dirige deliberadamente al conocimiento enciclopédico memorizado (closed-book), de modo que el modelo pierde capacidad de recuerdo factual sin herramientas pero mantiene aproximadamente el 99% del rendimiento del modelo base en tareas agénticas, de código, de contexto largo y de seguimiento de instrucciones cuando dispone de búsqueda web.

Es relevante ahora porque demuestra que la compresión agresiva de un MoE de gran tamaño puede preservar las capacidades operativas que importan en producción (agentes, código, instrucciones) a costa de sacrificar conocimiento paramétrico, un intercambio razonable en despliegues con acceso a herramientas de recuperación. La licencia es OpenMDW-1.1 y el modelo solo declara soporte para inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (nemotron_h_omni), transformer multimodal con poda de expertos |
| Parametros totales | 93B (51.303.156.106 según safetensors del repo) |
| Parametros activos | 12B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, modelopt_mixed, 8-bit reportado en tags) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (custom_code, transformers) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Super VL 120B-A12B, un MoE multimodal con 120B parámetros totales y 12B activos por token, en precisión NVFP4. Locai Labs aplica SPACE, su algoritmo propietario de compresión, que poda el 25% de los expertos dirigiendo la pérdida hacia el conocimiento cerrado (hechos enciclopédicos memorizados durante el preentrenamiento) y preservando las rutas asociadas a habilidades agénticas, código y seguimiento de instrucciones. El checkpoint resultante tiene 93B parámetros totales con los mismos 12B activos por token, y mantiene la cuantización NVFP4 original, pasando de 75,0 GB a 58,7 GB (22% menos).

Incluye una cabecera MTP (multi-token prediction) para decodificación especulativa, lo que acelera la generación en despliegues compatibles. La model card no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO posteriores a la poda; esos datos no están disponibles. La evaluación se realizó con NVIDIA NeMo Gym v0.7.0 y vLLM 0.30 sobre los pesos NVFP4, con temperatura 1.0, top_p 0.95 y modo thinking activado.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto e imágenes como entrada y produce texto.
- Generación de código y resolución de problemas de software, con resultados cercanos al modelo base en LiveCodeBench v6 y SWE-bench Verified.
- Razonamiento agéntico multi-paso y uso de herramientas (tool calling / function calling), incluyendo búsqueda web y lectura de páginas.
- Modo thinking (etiquetas think) activable, usado en todas las evaluaciones reportadas.
- Contexto largo de hasta 1M tokens, adecuado para trazas agénticas de 70-80K tokens y documentos extensos.
- Seguimiento de instrucciones complejas (IFBench) y tareas de razonamiento de conocimiento abierto con búsqueda.
- Capacidades multilingües limitadas: solo se declara inglés.
- Decodificación especulativa mediante cabecera MTP incluida en el checkpoint.

## Casos de uso

- Agentes de codificación concurrentes: el modelo sirve hasta 60 agentes de codificación simultáneos en una sola RTX Pro 6000 con Locai OS, gracias a su contexto de 1M tokens y a la poda que reduce la huella de memoria; encaja en plataformas de desarrollo asistido con múltiples sesiones paralelas.
- Automatización de revisión de código en CI/CD: con soporte de tool calling y SWE-bench Verified de 68,9, puede integrarse en pipelines que abren pull requests, ejecutan tests y proponen parches de forma autónoma.
- Asistentes de investigación con recuperación: al conservar el 98-100% del rendimiento del base en QA de dominio abierto con búsqueda, es adecuado para flujos que combinan búsqueda web y lectura de páginas para responder preguntas actuales.
- Razonamiento sobre documentos largos: su ventana de 1M tokens permite procesar expedientes, informes o bases de código completas en una sola pasada sin troceado.
- Despliegue en hardware de una sola GPU: al caber en 96 GB de VRAM, permite servir un MoE de 93B en estaciones de trabajo o servidores compactos sin clúster multi-GPU.
- Análisis de imágenes con salida textual: al ser un modelo imagen-texto a texto, puede describir, interpretar o extraer información de capturas, diagramas y documentos escaneados.
- Evaluación de instrucciones y formato: su IFBench de 69,6 lo hace útil en tareas que exigen cumplimiento estricto de formatos de salida y restricciones.

## Benchmarks y rendimiento

| Benchmark | Locai-N-3.5-59GB | Nemotron 3.5 Super 120B NVFP4 |
|---|---|---|
| IFBench (avg@8) | 69,6 | 71,7 |
| APEX Shortlist (avg@16) | 88,2 | 88,4 |
| AA-LCR v1.1 (avg@16) | 67,4 | 69,1 |
| LiveCodeBench v6 (avg@3) | 87,1 | 86,9 |
| SWE-bench Verified (avg@3) | 68,9 | 70,1 |
| Open-domain QA (con búsqueda) | 75,4 | 76,7 |
| HLE-Diamond (con búsqueda) | 33,2 | 33,5 |
| AA-Omniscience (con búsqueda) | 61,2 | 60,9 |
| Open-domain QA (sin herramientas) | 40,6 | 64,5 |
| HLE-Diamond (sin herramientas) | 10,7 | 11,4 |
| AA-Omniscience (sin herramientas) | 16,3 | 22,4 |
| SimpleQA-Verified | 4,1 | 21,6 |
| MMLU-Pro | 82,6 | 86,3 |

Recuperación media de puntuación en el conjunto preservado: 99% (mediana 99%). Verbosidad media: +8% (mediana +10%) en tokens de salida generados.

## Requisitos de hardware

- VRAM estimada: 58,7 GB de pesos en NVFP4; con caché KV para contexto largo se recomienda al menos 96 GB.
- GPU recomendada: NVIDIA RTX Pro 6000 (96 GB), objetivo de diseño del modelo; también válida cualquier GPU con 96 GB o más.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni en GPUs de 48 GB; requiere una GPU profesional de 96 GB.
- Opciones de despliegue: vLLM (versión 0.30 o superior según la model card), transformers con custom_code, y Locai OS en la gama Locai 1.
- Rendimiento: en trazas agénticas de codificación (prompts de 70-80K tokens), Locai OS sirve hasta 60 agentes concurrentes en una RTX Pro 6000; con vLLM estándar y la receta de NVIDIA, el modelo colapsa a 30 agentes (el base colapsa a 20). Se considera colapso una caída de throughput superior al 30% o un p90 de time to first token superior a 60 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Locai-N-3.5-59GB | 93B | 12B | 1M | OpenMDW-1.1 | safetensors NVFP4 |
| Nemotron 3.5 Super VL 120B-A12B NVFP4 | 120B | 12B | 1M | OpenMDW-1.1 | safetensors NVFP4 |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base muestra una pérdida de 2,5 puntos en MMLU-Pro, 17,5 puntos en SimpleQA-Verified y 23,9 puntos en QA sin herramientas, compensada por una retención del 99% en tareas agénticas y de código. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida severa de conocimiento factual memorizado: SimpleQA-Verified cae de 21,6 a 4,1 y MMLU-Pro de 86,3 a 82,6; no es fiable para responder de memoria sin herramientas de búsqueda.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- Riesgo de alucinación elevado en preguntas de conocimiento cerrado, precisamente el área que la poda degrada.
- Mayor verbosidad: entre un 8% y un 10% más de tokens de salida de media, lo que incrementa coste y latencia.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial; el modelo base es de NVIDIA y la compresión es propietaria de Locai Labs.
- Requiere hardware específico (96 GB de VRAM); no desplegable en GPUs de consumo.
- El rendimiento óptimo depende de Locai OS; con vLLM estándar la concurrencia sostenible baja de 60 a 30 agentes.
- No se han publicado detalles sobre sesgos, composición del dataset ni procesos de alineación posteriores a la poda.

## Enlaces

- Hugging Face: https://huggingface.co/locailabs/Locai-N-3.5-59GB
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Locai 1: https://locailabs.com/locai-1
- DeepResearcher (benchmark QA): https://github.com/GAIR-NLP/DeepResearcher
