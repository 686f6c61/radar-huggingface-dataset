# gambitech/ft-nemotron-rl-v6-b

## Resumen

ft-nemotron-rl-v6-b es un ajuste fino (fine-tuning) del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por Gambi Technologies en el marco de la White Circle Halo Competition. El modelo está especializado en la revisión de términos de fondos de inversión (fund terms review) en portugués e inglés, con el objetivo de asistir a asesores legales, administradores de fondos y gestores de activos en la verificación de documentación regulatoria. Se trata de un modelo de un solo propósito, entrenado mediante SFT y GRPO offline, que genera veredictos, pasajes citados, ediciones sugeridas y solicitudes de información faltante.

El modelo parte de una arquitectura Nemotron-H de NVIDIA con 31.577.940.288 parámetros totales, presumiblemente con diseño MoE (el sufijo A3B del nombre base sugiere 3 mil millones de parámetros activos, aunque este dato no se confirma de forma explícita en la información disponible). El contexto y los detalles de cuantización no se detallan en la model card. El checkpoint se distribuye en formato BF16 safetensors con un tamaño de repositorio de 63,2 GB.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, se evalúa con métricas específicas de dominio (F1 estricto por caso, falsas aprobaciones) sobre 300 casos de 24 familias, con resultados que superan al modelo base y al SFT en precisión de veredictos (355/900 frente a 261/900 del base), aunque con un aumento notable de falsas aprobaciones. Es un ejemplo de cómo el RL con recompensas específicas de dominio puede mejorar tareas de revisión documental, con las cautelas propias de un modelo experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible (el sufijo A3B del base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | OpenMDW 1.1 (con terminos upstream del modelo base) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del checkpoint base de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16@a9904d24bcc1d289a1950fa9d2b978c47cf903b9`). No se detallan en la informacion disponible las características internas de la arquitectura (tipo de atención, capas, mecanismos híbridos), más allá de la designación Nemotron-H y el tamaño de 31.577.940.288 parámetros.

El entrenamiento se realizó en dos fases. Primero, un SFT sobre 3.486 filas del dataset `gambitech/fund-terms-review-sft-audited-3486`, partiendo del checkpoint `mlemes/ft-nemotron-sft-v6`. Después, un GRPO offline sobre 96 grupos de ocho respuestas SFT, con 12 actualizaciones y semilla 42, usando el dataset `gambitech/ft-nemotron-v6-measured-rl`. La recompensa se definió así: un veredicto correcto válido obtenía 0,20 más 0,80 veces la puntuación de hallazgos; las aprobaciones correctas con lista de hallazgos vacía obtenían 1; otros veredictos puntuaban cero; y se restaban 0,20 por pregunta poco útil o afirmación contradicha, hasta un mínimo de cero. El entrenamiento se ejecutó con Halo 1.3.0 sobre ocho B200 por ejecución.

## Capacidades

- Generación de texto conversacional orientada a revisión documental de términos de fondos.
- Emisión de veredictos estructurados (aprobación, rechazo u otros) sobre casos fechados.
- Extracción y citación de pasajes relevantes del documento fuente.
- Sugerencia de ediciones sobre el texto revisado.
- Formulación de solicitudes de información faltante.
- Manejo bilingüe portugués-inglés.
- Razonamiento multi-paso limitado al flujo de revisión (veredicto, hallazgos, citas, edición, preguntas).
- No se documentan capacidades de tool calling, function calling, agentes generales, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Revisión preliminar de términos de fondos por asesores legales: el modelo genera un veredicto y una lista de hallazgos citados que el abogado contrasta manualmente con la fuente antes de cualquier decisión.
- Triaje de documentación regulatoria en administradoras de fondos: se usa para clasificar casos con posibles incidencias y priorizar la revisión humana, aprovechando su capacidad de señalar pasajes concretos.
- Control de calidad de borradores de prospectos o reglamentos: el modelo sugiere ediciones sobre el texto y solicita información faltante, sirviendo como primera pasada antes de la revisión formal.
- Formación interna de equipos de compliance: los revisores pueden comparar su propio análisis con el veredicto y las citas del modelo para detectar omisiones.
- Evaluación comparativa de flujos de revisión: dado que el modelo se publica con métricas estrictas por caso, sirve como referencia para medir otras herramientas o modelos en la misma tarea.
- Investigación sobre RL aplicado a dominios regulados: el checkpoint y los datasets públicos permiten reproducir el pipeline SFT + GRPO y estudiar el efecto de recompensas específicas de dominio.
- Procesamiento bilingüe de documentación de fondos en mercados lusófonos e internacionales, siempre con supervisión humana y sin uso para aprobaciones automáticas.

## Benchmarks y rendimiento

Evaluación con fecha posterior sobre 300 casos de 24 familias, semillas 0, 1 y 2 (900 decisiones repetidas), servida en una H100 PCIe de 80 GB con ajustes idénticos:

| Modelo | Correctas / 900 | F1 estricto por caso | Falsas aprobaciones / 600 |
|---|---:|---:|---:|
| Base | 261 | 4,47% | 0 |
| SFT | 329 | 16,19% | 115 |
| A | 340 | 21,06% | 202 |
| B (este modelo) | 355 | 22,61% | 208 |

Coincidencia con hallazgos de referencia: A 87 de 846, B 95 de 846, SFT 97 de 846. Los casos limpios con listas vacías correctas obtuvieron crédito completo de hallazgos. La mejora de precisión de A y B sobre SFT no alcanzó significación del 5% en pruebas unilaterales por familia. Contexto de puntuación: una lista vacía puntúa 33,33% en F1 medio por caso en este test balanceado; en casos con incidencias, Base 5,71%, SFT 9,95%, A 8,92% y B 9,58%.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, más overhead de activaciones y KV cache; se requiere al menos una GPU de 80 GB.
- GPU recomendadas: H100 PCIe 80 GB (configuración usada en la evaluación), B200 (usada en entrenamiento), A100 80 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; requeriría cuantización, no publicada ni validada en la información disponible.
- Opciones de despliegue: no se especifican en la model card; al ser safetensors BF16, es compatible con frameworks estándar de inferencia, pero no hay configuración validada documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Correctas / 900 (test propio) | F1 estricto | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| ft-nemotron-rl-v6-b | 31,58B | no disponible | 355 | 22,61% | OpenMDW 1.1 | Hugging Face |
| ft-nemotron-rl-v6-a (A) | mismo base | no disponible | 340 | 21,06% | OpenMDW 1.1 | Hugging Face (referencia) |
| SFT v6 | mismo base | no disponible | 329 | 16,19% | OpenMDW 1.1 | Hugging Face (referencia) |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,58B | no disponible | 261 | 4,47% | según upstream NVIDIA | Hugging Face |

No se dispone de comparación con modelos de propósito general o de otros dominios legales en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo propósito: no debe usarse como asistente general ni para tareas fuera de la revisión de términos de fondos.
- Los resultados son experimentales; nunca deben usarse para aprobación automática, asesoramiento legal ni prueba de aprobación regulatoria.
- Alto número de falsas aprobaciones (208 de 600) en la evaluación: riesgo de validar casos con incidencias.
- La mejora sobre SFT no alcanzó significación estadística del 5% en pruebas unilaterales por familia; una sola ejecución de entrenamiento por brazo.
- Limitaciones de generalización: familias de fuentes limitadas, ediciones sintéticas y etiquetas revisadas por modelo; capacidades generales y revisión humana ciega no medidas.
- Idiomas limitados a portugués e inglés; posible degradación fuera de ese par.
- Riesgo de alucinación en citas y pasajes, dado que las etiquetas de entrenamiento fueron revisadas por modelo.
- Licencia OpenMDW 1.1 con términos upstream del modelo NVIDIA; la revisión de derechos de los datos (CVM Open Data Portal, SEC EDGAR) sigue pendiente antes de distribución pública.
- Los datasets públicos no son idénticos byte a byte a las entradas históricas de entrenamiento (identificadores personales enmascarados).
- El código del proyecto es Apache-2.0, pero Halo está bajo la Halo License, con condiciones separadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gambitech/ft-nemotron-rl-v6-b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset SFT público: https://huggingface.co/datasets/gambitech/fund-terms-review-sft-audited-3486-public
- Dataset RL público: https://huggingface.co/datasets/gambitech/ft-nemotron-v6-measured-rl-public
- Repositorio Halo: https://github.com/whitecircle/halo
- White Circle Halo Competition: https://whitecircle.com/halo/competition
- Write-up de la competición: https://fund-terms-review.lovable.app/
