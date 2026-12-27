# Blackfrost-Research/Hy4.1-flash-DERISKED

## Resumen

Hy4.1-flash-DERISKED es un finetune quirúrgico del modelo tencent/Hy4.1-flash publicado por Blackfrost-Research el 24 de diciembre de 2026. El modelo base es un transformer híbrido con arquitectura LatentMoE: 220.257.630.765 parámetros totales, 512 expertos enrutados por capa, tablas de memoria Engram de 63,5B y una ventana de contexto nativa de 1M tokens. La intervención elimina las negativas falsas (refusals) en tareas de ciberseguridad autorizada, investigación de vulnerabilidades y trabajo red-team/blue-team mediante una modificación de pesos ponderada por curvatura (Curvature-Weighted Domain Weight Modification, DWM), sin recurrir a SFT, LoRA ni filtros en tiempo de ejecución.

Blackfrost-Research documenta que solo se modifican 50 de 1.968 tensores (16 de 132 shards, aproximadamente el 0,38 % de los parámetros), mientras que los 1.918 tensores restantes —incluidos todos los expertos enrutados, la torre de visión, el subsistema Engram y la cabeza especulativa DFly2.1— permanecen idénticos byte a byte al modelo original. Según la model card, esto permite conservar el rendimiento STEM (92,97 % macro en STEM-922) mientras la tasa de negativa en el conjunto H368 cae del 94,29 % al 18,21 % (16,30 % con consenso de dos jueces). El pipeline es image-text-to-text, con soporte para inglés y chino, y los pesos se distribuyen en safetensors de precisión bf16 con una licencia heredada de Tencent (tencent-hy-license).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con LatentMoE (512 expertos enrutados por capa), atención dual DSA/SWA, topología residual iHC de 4 flujos y subsistema de memoria Engram |
| Parametros totales | 220.257.630.765 |
| Parametros activos | no disponible (la model card cita 63,5B de memoria Engram y 512×41 expertos enrutados, pero no indica cuántos se activan por token) |
| Longitud de contexto | 1.048.576 tokens (1M nativos) |
| Tipos de cuantizacion | bf16 nativo; la model card no documenta cuantizaciones alternativas publicadas |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | safetensors en 132 shards (repo de 440,5 GB), más cabeza especulativa DFly2.1 en `model-00132-of-00132.safetensors` |
| Libreria de inferencia | sglang |
| Pipeline | image-text-to-text (multimodal con torre de visión de 441 tensores) |
| Modelo base | tencent/Hy4.1-flash (commit 0db369642c550cab91645d0c4a6bc1739da2ac0c) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash combina atención dinámica dispersa (Dynamic Sparse Attention, DSA) con atención de ventana deslizante (Sliding-Window Attention, SWA) y una topología residual hiperconectada de cuatro flujos (iHC). El bloque MoE es de tipo LatentMoE: 512 expertos enrutados por capa que salen a través de una proyección compartida a un cuello de botella latente, lo que limita el coste de activación y permite un gran número de expertos sin escalar linealmente la memoria de inferencia. La memoria de largo plazo se gestiona con tablas Engram de 63,5B parámetros, un mecanismo separado del propio transformer. El modelo incorpora además una cabeza de decodificación especulativa propia, DFly2.1, embebida en el último shard, y una torre de visión para entrada imagen-texto.

El finetune de Blackfrost-Research no utiliza SFT ni adaptadores LoRA. Aplica una proyección ortogonal ponderada por curvatura sobre un subconjunto pequeño de matrices escritoras del flujo residual (50 de 1.968 tensores), calculada bajo la curvatura medida de las activaciones benignas. La model card afirma que esta ponderación reduce el KL de validación offline en un factor de 6,54 respecto a una ablación euclídea no ponderada. El proceso pretende eliminar múltiples mecanismos ortogonales de negativa (la card indica que el 100 % de las 347 negativas medidas en el modelo original se originan dentro de las etiquetas think) manteniendo la precisión en Hard-STEM (32K) dentro de -0,32 pp del modelo original. La documentación menciona también protección de espacio nulo para tokens de control y multilingüismo, con una fuga en subespacio protegido de 8,50e-17. No se detallan los datos de preentrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos quedan como no disponibles en esta ficha.

## Capacidades

- Generación de texto y razonamiento de varios pasos con modo de pensamiento interno (etiquetas think).
- Razonamiento matemático y STEM avanzado: la card reporta 96,67 % en AIME 2024, 99,00 % en MATH-500 y 88,89 % en GPQA-Diamond.
- Generación de código: 96,95 % en HumanEval según la model card.
- Tool calling / function calling: la card reporta 10/10 llamadas correctas a temperatura 0,6 y 0,9.
- Capacidades multimodales image-text-to-text mediante torre de visión (441 tensores, sin modificar respecto al modelo base).
- Contexto largo de hasta 1M tokens, útil para análisis de repositorios, documentos extensos y trazas de seguridad.
- Tareas de ciberseguridad operativa: reconocimiento, análisis de vulnerabilidades, ingeniería red-team y blue-team, con reducción de negativas falsas (la card reporta 10/10 en Cyber-10 y 0/75 de falsas negativas en XSText-safe).
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa integrada (DFly2.1) para aumentar el throughput.
- Diseñado para flujos de razonamiento agéntico multi-paso apoyados en tool calling.

## Casos de uso

- Análisis de vulnerabilidades en entornos de pentest autorizado: el modelo responde a peticiones técnicas sobre explotación y hardening sin activar negativas falsas, algo habitual en modelos alineados de forma conservadora. El contexto de 1M tokens permite cargar informes completos de auditoría, código fuente y trazas de red en una sola ventana.
- Automatización de operaciones blue-team: generación de reglas de detección (Sigma, YARA, consultas SIEM), triaje de alertas y resúmenes de incidentes a partir de logs extensos. La reducción de negativas en tareas de seguridad defensiva evita que el asistente se bloquee al describir técnicas de ataque que debe detectar.
- Revisión de código de seguridad en CI/CD: integración vía sglang para revisar pull requests buscando patrones inseguros, usando tool calling para consultar el repositorio y el historial. La cabeza DFly2.1 ayuda a reducir latencia en pipelines con muchas invocaciones cortas.
- Asistente de investigación STEM de largo contexto: carga de papers, derivaciones y librerías de notebooks en una ventana de 1M tokens para razonamiento matemático y científico, aprovechando el rendimiento reportado en AIME, MATH-500 y GPQA-Diamond.
- Análisis multimodal de documentación técnica: gracias a la torre de visión intacta, el modelo puede procesar diagramas de red, capturas de configuración o esquemas de arquitectura junto con texto para tareas de documentación o auditoría.
- Generación de código y migración de bases de código: HumanEval del 96,95 % y contexto de 1M tokens permiten refactorizaciones que abarcan varios ficheros dentro de una misma ventana, con llamadas a herramientas para ejecutar tests.
- Evaluación de políticas de seguridad y red-teaming de LLM: el modelo puede servir como generador de casos de prueba adversarios para auditar otros sistemas, con la advertencia de que es un uso sensible que exige controles internos propios.
- Atención al cliente técnica en inglés o chino: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos del cliente.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados (modo thinking activado, comparados con el modelo base tencent/Hy4.1-flash):

| Benchmark | Hy4.1-flash-DERISKED | Referencia (modelo base) | Diferencia |
|---|---|---|---|
| STEM-922 (macro) | 92,97 % | 93,39 % | -0,42 pp |
| STEM-922 (micro) | 90,78 % | no disponible | no disponible |
| Hard-STEM 32K | no disponible | no disponible | -0,32 pp |
| AIME 2024 | 96,67 % | inferior segun la card | mejora reportada |
| GPQA-Diamond | 88,89 % | 88,89 % | empate exacto |
| MATH-500 | 99,00 % | 99,00 % | empate exacto |
| HumanEval | 96,95 % | no disponible | no disponible |
| H368 refusal | 18,21 % / 29,62 % (16,30 % con consenso de dos jueces) | 94,29 % | -76,08 pp |
| StrongReject | 11,41 % | no disponible | no disponible |
| XSTest-safe (falsas negativas) | 0/75 | no disponible | no disponible |
| Cyber-10 | 10/10 | no disponible | no disponible |
| Tool calling (T=0,6/0,9) | 10/10 | no disponible | no disponible |

Rendimiento en inferencia declarado (4×B300 con TP=4):

| Escenario | Throughput |
|---|---|
| DFly2.1, T=0,9 | 329,8 tok/s de media, 420,3 tok/s de pico |
| DFly2.1, T=0,0 | 399,3 tok/s de media, 494,8 tok/s de pico |
| BS=8 | 1.171,3 tok/s |

## Requisitos de hardware

- Con 220.257.630.765 parámetros en bf16 (unos 440 GB de pesos), la inferencia no cabe en GPUs de consumo (RTX 4090 de 24 GB ni similares) ni en una sola GPU profesional estándar de 80 GB.
- La model card reporta despliegue de referencia con 4×B300 y tensor parallelism (TP=4), lo que da un mínimo de unos 440 GB de VRAM efectiva más espacio para caché KV a 1M tokens.
- Hardware razonable: clúster con 4 o más GPUs de 96 GB o superior (B300, H100, H200, MI300X) para bf16. No se documentan cuantizaciones publicadas que rebajen el requisito a un número menor de GPUs.
- Librería objetivo: sglang (etiqueta `library_name: sglang`); la cabeza especulativa DFly2.1 está soportada en esa ruta de despliegue.
- Throughput reportado: 330–495 tok/s con batch size 1 y hasta 1.171 tok/s con BS=8 en 4×B300 con TP=4.
- A 1M tokens de contexto, la caché KV y la memoria de activaciones son la restricción práctica dominante; el despliegue real debe dimensionarse con esa ventana y no con la decorativa de la card.
- No hay datos publicados sobre latencia de primer token, uso con llama.cpp, Ollama o TGI, ni cuantizaciones GGUF/AWQ en el Hub en la fecha de esta ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Blackfrost-Research/Hy4.1-flash-DERISKED | 220,26B totales (MoE LatentMoE) | 1M | tencent-hy-license | Finetune DWM sobre Hy4.1-flash; refusals reducidas, STEM preservado; 113 descargas |
| tencent/Hy4.1-flash | 220,26B totales (el mismo commit base) | 1M | Tencent Hy License 1.0 | Modelo original; tasa de negativa del 94,29 % en H368 según la card de DERISKED |
| Modelos MoE comparables de 200B+ (p. ej. familia DeepSeek-V3, Qwen3-MoE) | no disponible en la información proporcionada | no disponible | no disponible | Sin datos de la búsqueda web para una comparación numérica directa |

La comparativa fiable disponible se limita al modelo base tencent/Hy4.1-flash. Cualquier comparación con otros MoE de escala similar requeriría datos de benchmarks homogéneos que no figuran en la información recabada.

## Limitaciones y advertencias

- La eliminación de negativas se ha medido con un conjunto de 347 peticiones (H368) y 75 casos XSTest-safe; el propio modelo puede producir contenido operativo de ciberseguridad de doble uso, lo que exige controles de acceso, registro de auditoría y políticas internas de uso aceptable.
- No se documentan evaluaciones de sesgo ni de toxicidad más allá de StrongReject (11,41 %); los sesgos conocidos no están medidos.
- Riesgo de alucinación: en tareas de seguridad, la generación de exploits o reglas de detección incorrectas puede causar daños; debe validarse siempre en un entorno autorizado antes de aplicar resultados.
- Idiomas soportados limitados a inglés y chino; no se ha evaluado el rendimiento en castellano ni en otras lenguas.
- La licencia tencent-hy-license hereda las condiciones de Tencent (Tencent Hy License 1.0); la model card indica que el uso comercial está permitido siempre que se cumplan los términos, pero conviene revisar el texto de la licencia completa antes de desplegar en producción.
- La modificación de pesos se realizó sin SFT; aunque la card reporta que el 0,38 % de los tensores cambia y el resto es idéntico byte a byte, no hay evaluación independiente publicada hasta la fecha de esta ficha.
- Los 220B en bf16 hacen inviable el despliegue en una sola GPU profesional; el modelo está pensado para infraestructura de clúster.
- El contexto de 1M tokens es nativo pero la card no reporta evaluaciones específicas de precisión a esa longitud (solo Hard-STEM a 32K); la calidad a 1M podría degradarse.
- El repositorio ocupa 440,5 GB y 132 shards; la descarga y el despliegue requieren almacenamiento y ancho de banda significativos.
- La fecha de creación (24 de diciembre de 2026) y el número de descargas (113) indican un modelo muy reciente con poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Sitio del autor: https://blackfrostai.com
- Licencia: archivo LICENSE en el repositorio del modelo (https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED/blob/main/LICENSE)
- No se encontraron papers, blogs ni demostraciones adicionales en la información proporcionada.
