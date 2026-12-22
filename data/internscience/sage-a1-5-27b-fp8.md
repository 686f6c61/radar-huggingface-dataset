# InternScience/Sage-A1.5-27B-FP8

## Resumen

Sage-A1.5-27B-FP8 es la versión cuantizada en FP8 del modelo denso Sage-A1.5-27B, desarrollado por Shanghai AI Laboratory (publicado bajo la organización InternScience en Hugging Face). Se trata de un modelo de 27.000 millones de parámetros orientado a tareas científicas que requieren múltiples pasos de investigación, análisis y verificación, construido sobre Qwen3.8-27B y Sage-A1.5.

El modelo destaca por capacidades de orquestación agéntica: puede dividir una pregunta de investigación en subtareas independientes, delegarlas a subagentes con su propia ventana de contexto, y contrastar los hallazgos con la evidencia disponible, revisando su plan cuando hay resultados contradictorios. También incorpora un modo de verificación que le permite revisar su propio progreso y corregir el enfoque dentro del mismo turno.

Esta ficha corresponde específicamente al checkpoint FP8, que reduce el tamaño del repositorio a 36,8 GB y está pensado para servirse con SGLang o vLLM. Es relevante ahora porque permite desplegar un modelo agéntico de 27B con capacidades de visión y tool calling en hardware de inferencia estándar con precisión de 8 bits, manteniendo el rendimiento del checkpoint original según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `qwen3_5` en el repositorio; modelo base Qwen3.8-27B) |
| Parametros totales | 27B (según la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (formato `compressed-tensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8, compressed-tensors) |

## Arquitectura y entrenamiento

Sage-A1.5-27B es un modelo denso de 27.000 millones de parámetros construido sobre Qwen3.8-27B y Sage-A1.5, según indica el autor. El repositorio emplea la etiqueta de arquitectura `qwen3_5` y está preparado para procesamiento de imagen y texto (`image-text-to-text`), lo que confirma su naturaleza de modelo de visión y lenguaje (VLM). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica más destacable es la orquestación agéntica: el modelo puede delegar subtareas a subagentes en paralelo, cada uno con su propia ventana de contexto, y dispone de un modo de verificación que le permite revisar su progreso, comprobar la evidencia y revisar su enfoque dentro del mismo turno. Esta versión FP8 se obtiene mediante cuantización con `compressed-tensors` a partir del checkpoint original Sage-A1.5-27B.

## Capacidades

- Generación de texto y razonamiento agéntico multi-paso, con descomposición de tareas complejas y adaptación del plan según los resultados.
- Orquestación de subagentes: división de una pregunta en subtareas independientes ejecutadas en paralelo, cada una con su propio contexto.
- Modo de verificación: revisión del progreso, comprobación de evidencia y corrección del enfoque dentro del mismo turno.
- Uso de herramientas (tool calling / function calling) para conectar con motores de búsqueda, intérpretes de código y API externas.
- Capacidades de visión (entrada de imagen y texto), según el pipeline `image-text-to-text` y las etiquetas `vlm` y `vision`.
- Capacidades de código y tareas de ingeniería, según las etiquetas `code` y los benchmarks de ingeniería reportados.
- Seguimiento de instrucciones con múltiples requisitos simultáneos, incluidas restricciones de alcance y formato.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación científica automatizada: el modelo puede descomponer una pregunta de investigación en subtareas, delegarlas a subagentes con contexto propio y contrastar los hallazgos con la evidencia disponible, lo que lo hace adecuado para flujos de descubrimiento científico abierto.
- Búsqueda de largo alcance (long-horizon search): con tool calling a motores de búsqueda y un modo de verificación que corrige el rumbo cuando los resultados no encajan, es apto para tareas de recuperación de información que requieren múltiples consultas encadenadas.
- Análisis de datos y código en pipelines de ingeniería: las etiquetas `code` y los benchmarks de ingeniería reportados indican que puede integrarse en flujos de análisis reproducible con intérpretes de código como herramienta.
- Asistentes de investigación con verificación: el modo de verificación permite revisar el progreso y la evidencia dentro del mismo turno, útil en entornos donde las respuestas deben ser auditables.
- Procesamiento de documentos con imágenes: al ser un VLM, puede extraer información de figuras, tablas o capturas junto con texto en flujos de análisis documental.
- Orquestación de agentes en producción: la delegación a subagentes en paralelo permite repartir consultas independientes entre varios contextos, reduciendo la presión sobre una única ventana de contexto.
- Seguimiento de instrucciones complejas: útil en tareas con restricciones de formato y alcance, según los resultados reportados en IFBench.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original Sage-A1.5-27B, no a esta versión FP8. Se comparan seis modelos en 18 benchmarks; a continuación se muestran los datos disponibles en la información proporcionada.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93.2 | 95.2 | 87.4 | 92.2 | 92.2 | 88.3 |
| BrowseComp | 85.6 | 81.7 | 80.3 | 91.2 | 76.2 | 90.4 |
| XBench-DS-2510 | 90.0 | 92.0 | 80.0 | 85.0 | 84.0 | no disponible |
| MatTools | 59.1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| MLE-Lite | 77.3 | no disponible | no disponible | no disponible | no disponible | 77.3 |
| IFBench | 73.5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80.0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43.4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| CMT | 76.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Según el autor, Sage-A1.5-27B lidera en 10 de los 18 benchmarks entre modelos comparables, supera a los tres modelos de mayor escala en seis benchmarks y mejora a Qwen3.8-27B en 16 de 18. Las mayores ganancias frente a Qwen3.8-27B se dan en CMT (+64,0), FrontierScience-Research (+33,4) y HLE con herramientas (+26,2). No se han publicado en la información disponible los resultados completos de los 18 benchmarks ni las cifras de esta versión FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 36,8 GB en FP8, por lo que se necesita al menos ese espacio en memoria de GPU, más overhead de activaciones y KV cache.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, encaja en GPU de datacenter con 48-80 GB (A100, H100, L40S) y en configuraciones multi-GPU.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en FP8 sin técnicas adicionales de descarga o cuantización más agresiva; no se dispone de datos específicos.
- Opciones de despliegue: SGLang y vLLM, según la model card; el repositorio usa `transformers` y `compressed-tensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B-FP8 | 27B denso | no disponible | GAIA 93,2; BrowseComp 85,6; MatTools 59,1 | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.8-27B | 27B (base) | no disponible | GAIA 87,4; BrowseComp 80,3; XBench-DS-2510 80,0 | no disponible | Hugging Face |
| Sage-A1.5 | no disponible | no disponible | GAIA 95,2; BrowseComp 81,7; XBench-DS-2510 92,0 | no disponible | Hugging Face |
| Kimi-K3 | mayor escala | no disponible | BrowseComp 91,2; GAIA 92,2 | no disponible | no disponible |
| GLM-5.3 | mayor escala | no disponible | GAIA 92,2; BrowseComp 76,2 | no disponible | no disponible |
| GPT-5.6-sol | mayor escala | no disponible | BrowseComp 90,4; GAIA 88,3; MLE-Lite 77,3 | propietaria | no disponible |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al checkpoint original Sage-A1.5-27B; no hay datos de rendimiento específicos de esta versión FP8, por lo que puede haber degradación de precisión no cuantificada.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en entornos multilingües o de contexto largo.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de verificación está diseñado para mitigarlo, pero no lo elimina.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B y del checkpoint Sage-A1.5 del que deriva.
- El modelo está orientado a tareas científicas y agénticas; su rendimiento en dominios generales no está documentado en la información disponible.
- Requiere infraestructura de inferencia con soporte para FP8 y `compressed-tensors` (SGLang o vLLM); no se garantiza compatibilidad con otros motores.

## Enlaces

- Hugging Face: https://huggingface.co/InternScience/Sage-A1.5-27B-FP8
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Homepage: https://alpha-innovator.github.io/Sage-A1.5-27B/
- Technical Report (arXiv): https://arxiv.org/abs/2610.28578
- GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-FP8
- Free Trial: https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
