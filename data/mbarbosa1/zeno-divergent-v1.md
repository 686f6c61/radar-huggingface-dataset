# mbarbosa1/zeno-divergent-v1

## Resumen

Zeno Divergent es un modelo de series temporales orientado a la combinación y selección de pronósticos (forecast combination), desarrollado por el usuario mbarbosa1 bajo el identificador `mbarbosa1/zeno-divergent-v1`. Su planteamiento es el de un "modelo de modelos": en lugar de generar una predicción desde cero, recibe pronósticos ya existentes con sus marcas temporales, la información disponible en el momento de la predicción y el resultado observado, y aprende a decidir a qué pronóstico dar peso, cuándo aplicar una corrección acotada y cuándo dejar intacta la mejor estimación disponible. La formulación explícita que publica el autor es `predicción = pronóstico de confianza + puerta × corrección acotada`, donde la puerta puede permanecer cerrada si la corrección no se justifica en datos de validación.

El modelo es deliberadamente pequeño: 6.623.800 parámetros según los pesos en safetensors, con un repositorio de 1,1 GB que incluye además checkpoints de investigación en `.pt`, fixtures de replay y hashes de verificación. Se distribuye con licencia CC-BY-4.0 y etiquetas de investigación (`research`), no de producción. La versión liberada es la v0.15.0, mientras que la rama `v0.28-preview` contiene el candidato de investigación más reciente y una v0.29 está anunciada como pendiente de entrenamiento con nuevos dominios.

Su relevancia actual es acotada pero específica: cubre un nicho poco atendido por los modelos generativos grandes, el de la metacognición sobre pronósticos existentes en dominios donde el error es costoso (hidrología, riesgo financiero, infraestructura crítica, observación de la Tierra). No es un modelo de lenguaje ni un modelo multimodal, y no debe evaluarse con los criterios habituales de MMLU o HumanEval.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el autor describe un diseño "anchored" (anclado a un pronóstico de referencia) con una puerta de corrección acotada. No se especifica si es transformer, MLP u otra familia |
| Parámetros totales | 6.623.800 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuyen pesos en safetensors y `.pt`; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y `.pt` (PyTorch); el repositorio incluye además ONNX entre sus etiquetas |
| Framework | PyTorch |
| Pipeline declarado | time-series-forecasting |
| Tamaño del repositorio | 1,1 GB |
| Descargas / likes | 39 / 2 |
| Fecha de creación | 2026-08-23 |
| Última actualización | 2026-09-26 |

## Arquitectura y entrenamiento

La documentación pública describe el mecanismo pero no la topología interna de la red. El principio de diseño es el anclaje: el modelo parte de un pronóstico de referencia considerado fiable y aprende una corrección de magnitud acotada, modulada por una compuerta que puede cerrarse por completo. La evidencia que aporta el autor sobre la rama `v0.28-preview` es que los modelos anclados obtuvieron una pérdida de desarrollo de aproximadamente 6,64 en las tres semillas ensayadas, mientras que la variante sin anclaje colapsó en 2 de 3 semillas con 8,73. Es decir, el anclaje no es un detalle de implementación sino la condición de estabilidad del entrenamiento.

En cuanto a datos, la v0.15.0 se evaluó en la "hydrology evidence lane" y superó a una línea base de gradient boosting. La v0.28 se entrenó con 754 casos de desarrollo, de los cuales solo 34 eran elegibles como evidencia y 0 tenían referencia de mercado o de multitud comparable; la media entre semillas reportada es 6,638. La v0.29 prevista incorpora meteorología, terremotos, incendios forestales, datos económicos y el registro público de pronósticos del propio proyecto como nuevas líneas de entrenamiento. No se documentan volúmenes de tokens, composición exacta del dataset ni si hubo RLHF o DPO, algo esperable en un modelo de esta naturaleza.

## Capacidades

- Combinación y ponderación de pronósticos: selecciona qué pronóstico de un conjunto merece peso en cada instante, en lugar de promediar indiscriminadamente.
- Corrección acotada condicional: aplica ajustes solo cuando la compuerta los habilita; si no superan la validación en datos retenidos, el pronóstico original se mantiene.
- Manejo explícito de información temporal: consume pronósticos fechados junto con lo que era conocible en el momento de la predicción y el resultado observado, lo que evita fuga de información futura.
- Cuantificación de incertidumbre: la etiqueta `uncertainty` y la formulación de compuerta implican una señal de confianza sobre la corrección propuesta.
- Reproducibilidad verificable: cada checkpoint de la rama `v0.28-preview` incluye fixture de replay y hashes esperados para confirmar predicciones idénticas.
- Multi-dominio en evolución: hidrología en la versión liberada; meteorología, sismicidad, incendios y economía en la v0.29 anunciada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso textual ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Gestión de riesgo financiero: dado un conjunto de modelos de volatilidad y sus predicciones fechadas, Zeno decide cuál ponderar en cada ventana temporal y cuándo una corrección es defendible, lo que permite construir un meta-modelo de riesgo en lugar de confiar en un único proveedor de señales.
- Operación de infraestructura crítica: en gestión de embalses o redes eléctricas donde ya se ejecutan varios modelos hidrológicos o de demanda, el modelo actúa como capa de arbitraje que señala qué pronóstico está fallando antes de que el error tenga consecuencias operativas.
- Observación de la Tierra: combinación de pronósticos meteorológicos y de variables ambientales procedentes de fuentes heterogéneas, aprovechando que la v0.29 incorpora meteorología, incendios y sismicidad como líneas de entrenamiento.
- Monitorización de deriva de modelos en producción: al aprender cuándo un pronóstico deja de merecer confianza, puede usarse como detector de degradación de modelos de terceros en pipelines existentes.
- Investigación en combinación de pronósticos: su tamaño reducido (6,6 M de parámetros) y su reproducibilidad con hashes lo hacen adecuado como banco de pruebas académico para experimentos de anclaje y compuertas de corrección.
- Evaluación comparativa de proveedores de pronóstico: en un contexto con varios vendors de predicción (energía, clima, mercados), el modelo cuantifica qué proveedor acierta más por régimen temporal, útil para decisiones de compra o de asignación de peso.
- Registro público auditable: integración con el scoreboard append-only del proyecto para publicar y puntuar pronósticos diarios contra líneas base estándar, un caso de uso de transparencia más que de rendimiento.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas de desarrollo, no benchmarks de terceros.

| Métrica | Valor | Contexto |
|---|---|---|
| Pérdida de desarrollo, modelo anclado (v0.28) | ~6,64 en las 3 semillas | Estable |
| Pérdida de desarrollo, modelo sin anclaje (v0.28) | 8,73, colapso en 2 de 3 semillas | Evidencia del valor del anclaje |
| Media entre semillas (v0.28) | 6,638 | Sobre 754 casos de desarrollo |
| Casos elegibles como evidencia (v0.28) | 34 de 754 | Cobertura limitada |
| Casos con referencia de mercado o multitud (v0.28) | 0 | Sin comparación externa |
| Comparación con gradient boosting (v0.15.0) | Superado en la línea de hidrología | Sin cifra publicada |

No se han publicado resultados en benchmarks independientes (FutureEval está anunciado como objetivo, no como resultado obtenido). No se han publicado cifras de MMLU, HumanEval ni GSM8K, que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM para inferencia: con 6,6 M de parámetros, los pesos en precisión completa ocupan del orden de 26 MB (fp32) o 13 MB (fp16). Cualquier GPU consumer de la última década es suficiente; el repositorio de 1,1 GB se explica por checkpoints adicionales, fixtures y artefactos, no por el tamaño del modelo.
- GPU recomendadas: no se requieren GPU dedicadas para inferencia; una CPU moderna basta. Para entrenamiento o barridos de semillas, una RTX 4090 o una A100 son sobredimensionadas pero cómodas para paralelizar experimentos.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GTX 1650, RTX 3060 y superiores.
- Opciones de despliegue: PyTorch nativo mediante el `load_example.py` incluido en la rama `v0.28-preview`; exportación a ONNX posible dada la etiqueta `onnx` del repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje que no aplican aquí.
- Latencia y throughput: no disponibles. Por el tamaño del modelo se espera latencia de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría natural de comparación serían meta-aprendices de combinación de pronósticos (stacking, gradient boosting sobre predicciones, ensembles bayesianos), y el propio autor reporta una comparación cualitativa con gradient boosting en la línea de hidrología de la v0.15.0, sin cifras.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Zeno Divergent v0.15.0 / v0.28-preview | 6,62 M | No disponible | CC-BY-4.0 | Investigación, 39 descargas |
| Gradient boosting (línea base del autor) | No disponible | No aplica | No disponible | Superado en hidrología, sin cifras |
| Otros meta-modelos de forecast combination | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor califica la v0.28 como "candidato de investigación seleccionado en desarrollo, no un pronosticador probado". No debe desplegarse en producción sin validación independiente.
- Cobertura de evidencia muy baja: solo 34 de 754 casos de desarrollo eran elegibles y ninguno tenía referencia de mercado o de multitud, por lo que no hay evidencia de que supere a un ensemble simple o a un promedio ponderado.
- La comparación con gradient boosting se limita a una única línea (hidrología) y no se publican cifras, solo la afirmación de que lo superó.
- Riesgo de sobreajuste al dominio hidrológico en la versión liberada; el resto de dominios están anunciados para la v0.29, no validados.
- Sin benchmarks de terceros: la entrada en FutureEval y otros certámenes está anunciada como intención, no ejecutada.
- Al ser un modelo numérico, no hay sesgos lingüísticos, pero sí posible sesgo hacia los regímenes temporales presentes en los datos de entrenamiento; no se documenta análisis de sesgo por región, horizonte o tipo de serie.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el estado de investigación y la ausencia de garantías hacen desaconsejable su uso en decisiones con consecuencias reales sin supervisión humana.
- No hay información sobre manejo de valores perdidos, resolución temporal soportada, horizonte máximo de predicción ni formato exacto de entrada, lo que dificulta la integración sin leer el código del repositorio.
- El proyecto depende de infraestructura propia (zenodivergent.dev) para el registro público y la evaluación; no hay un ecosistema de terceros que lo respalde.
- Descargas muy bajas (39) y ausencia de comunidad: no hay informes independientes de reproducibilidad más allá de los fixtures del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mbarbosa1/zeno-divergent-v1
- Nota de release v0.15.0: https://huggingface.co/mbarbosa1/zeno-divergent-v1/blob/main/releases/v0.15.md
- Rama v0.28-preview: https://huggingface.co/mbarbosa1/zeno-divergent-v1/tree/v0.28-preview
- Scoreboard público: https://zenodivergent.dev/scoreboard
- Evidencia: https://zenodivergent.dev/evidence
- Arena: https://zenodivergent.dev/arena
- Sitio del proyecto: https://zenodivergent.dev
