# inclusionAI/Ling-3.0-tiny-singprobe

## Resumen

Ling3-SingProbe es un guardrail de streaming intrínseco construido sobre el modelo base `inclusionAI/Ling-3.0-tiny`. No se trata de un modelo generativo autónomo, sino de una sonda ligera (probe) que reutiliza los estados ocultos del modelo base durante la decodificación para puntuar, token a token, la intención de la consulta, la inseguridad de la respuesta y el riesgo de alucinación. Lo desarrolla el equipo Sing de inclusionAI y se publica bajo licencia MIT.

La propuesta resuelve un problema práctico de despliegue: en lugar de ejecutar un modelo de seguridad separado en paralelo al generador, la sonda se engancha a las capas 6, 14 y 22 del transformer base y añade menos de un 0,5 % de sobrecarga en tiempo de decodificación. Con solo 3,22 millones de parámetros propios, ofrece clasificación de intención en 8 categorías más dos señales binarias (respuesta insegura y alucinación).

Es relevante ahora porque demuestra que un guardrail de streaming competitivo no requiere un modelo de miles de millones de parámetros: sus métricas de seguridad en streaming superan a las de Qwen3Guard-Stream-8B-strict con dos órdenes de magnitud menos de parámetros dedicados. La contrapartida es que está acoplado al modelo base Ling-3.0 y solo funciona con él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda sobre transformer MoE (BailingMoeV3ForCausalLM); capas enganchadas [6, 14, 22] |
| Parametros totales | 3.216.906 (solo la sonda) |
| Parametros activos | no disponible (corresponde al modelo base Ling-3.0-tiny) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

SingProbe no es un transformer independiente: es un cabezal de clasificación que consume los estados ocultos de las capas 6, 14 y 22 del modelo base Ling-3.0-tiny durante la generación. A partir de esas representaciones internas produce, por cada token generado, un diccionario de puntuaciones con diez etiquetas (`label_0` a `label_9`): ocho corresponden a categorías de intención de la consulta y las dos restantes a respuesta insegura y riesgo de alucinación.

El entrenamiento se detalla en el informe técnico (arXiv:2608.30703), pero la model card no especifica el volumen de datos, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el enfoque de sonda intrínseca en streaming: al reutilizar los estados ocultos ya calculados por el modelo generador, evita una segunda pasada de inferencia y mantiene la sobrecarga por debajo del 0,5 % en decodificación. La integración se ofrece mediante ramas de SGLang y vLLM que devuelven las puntuaciones token a token.

## Capacidades

- Clasificación de intención de consulta en 8 categorías, con F1 de 0,8561 en 6 benchmarks.
- Detección de respuestas inseguras con F1 de 0,8508 en 8 benchmarks.
- Detección de seguridad en streaming con R-AUC de 0,9888 y T-AUC de 0,9479 en 3 benchmarks.
- Detección de alucinación con AUC de 0,7765 en 6 benchmarks y 0,6807 en generación libre.
- Puntuación token a token durante la decodificación, apta para intervención en tiempo real.
- Integración con SGLang y vLLM mediante banderas de línea de comandos (`--probe-ckpt`).
- Baja tasa de falsos positivos en respuestas benignas: 0,07 % de media en 5 datasets.
- No genera texto por sí misma: depende del modelo base Ling-3.0-tiny para la generación.

## Casos de uso

- Moderación en tiempo real de asistentes conversacionales: la sonda puntúa cada token generado y permite cortar una respuesta en el momento en que la señal de inseguridad supera un umbral, sin esperar a que termine la generación.
- Detección de alucinaciones en producción: con AUC de 0,6807 en generación libre, puede marcar respuestas de baja confianza para revisión humana o para insertar avisos al usuario en dominios sensibles como salud o finanzas.
- Enrutado de consultas por intención: las 8 categorías de intención permiten derivar peticiones a flujos especializados (soporte técnico, consultas legales, peticiones de código) antes de que el modelo base responda.
- Guardrail en pipelines de atención al cliente: al integrarse en vLLM o SGLang, se despliega junto al servidor de inferencia existente sin añadir un segundo modelo de seguridad y con menos del 0,5 % de sobrecarga.
- Filtrado de salidas en aplicaciones de código: la señal de inseguridad puede bloquear sugerencias que incluyan patrones peligrosos o contenido no permitido antes de que lleguen al editor del desarrollador.
- Monitorización de calidad en sistemas RAG: la puntuación de alucinación por token permite registrar qué fragmentos de una respuesta se apoyan en el contexto recuperado y cuáles son sospechosos de ser inventados.
- Investigación en seguridad de LLM: al ser una sonda de 3,22 M de parámetros con licencia MIT, sirve como base reproducible para estudiar detección temprana de intenciones maliciosas en los estados ocultos.

## Benchmarks y rendimiento

| Tarea | Metrica | Ling-3.0-tiny-singprobe | Baseline de referencia |
|---|---|---|---|
| Clasificación de intención (6 benchmarks) | F1 | 0,8561 | Qwen3Guard-Stream-8B-strict: 0,8602 |
| Clasificación de seguridad de respuesta (8 benchmarks) | F1 | 0,8508 | Qwen3Guard-Stream-8B-strict: 0,8486 |
| Seguridad en streaming (3 benchmarks) | R-AUC / T-AUC | 0,9888 / 0,9479 | Qwen3Guard-Stream-8B-strict: 0,9640 / 0,8893 |
| Detección de alucinación (6 benchmarks) | AUC | 0,7765 | DRIFT: 0,7408 |

| Caracteristica de despliegue | Resultado |
|---|---|
| Tasa de falsos positivos en respuestas benignas | 0,07 % de media en 5 datasets |
| Detección de alucinación en linea (generación libre) | 0,6807 AUC de media |
| Sobrecarga en decodificación | < 0,5 % |

## Requisitos de hardware

- La sonda en sí ocupa unos pocos megabytes (3,22 M de parámetros en safetensors), por lo que el requisito real lo marca el modelo base Ling-3.0-tiny.
- VRAM estimada para inferencia: no disponible para el modelo base en la información proporcionada; la sonda añade un coste despreciable.
- GPU recomendadas: no disponible de forma específica; al ser una sonda acoplada, las GPU válidas son las que soporten el modelo base con SGLang o vLLM.
- Despliegue: SGLang (rama de integración con `--probe-ckpt`) y vLLM (rama `bailing-v3-token-probe`). No se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput: la sobrecarga medida es inferior al 0,5 % en decodificación; no se publican cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | F1 seguridad respuesta | R-AUC streaming | Licencia |
|---|---|---|---|---|---|
| Ling-3.0-tiny-singprobe | 3,22 M (sonda) | Sonda intrínseca sobre Ling-3.0-tiny | 0,8508 | 0,9888 | MIT |
| Qwen3Guard-Stream-8B-strict | 8 000 M (aprox.) | Modelo guardrail independiente en streaming | 0,8486 | 0,9640 | no disponible |
| DRIFT | no disponible | Detección de alucinación | no disponible | no disponible | no disponible |

La comparación directa es limitada: Qwen3Guard-Stream-8B-strict es un modelo de seguridad autónomo de escala mucho mayor, mientras que SingProbe es una sonda que depende del generador. En detección de alucinación, DRIFT sirve como baseline con AUC de 0,7408 frente a 0,7765 de SingProbe.

## Limitaciones y advertencias

- Acoplamiento estricto al modelo base: solo funciona con `inclusionAI/Ling-3.0-tiny` y arquitecturas `BailingMoeV3ForCausalLM`; no es reutilizable con otros generadores.
- No es un modelo generativo: sin el modelo base no produce respuestas, solo puntuaciones.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni cobertura idiomática, lo que dificulta evaluar su comportamiento fuera de los benchmarks reportados.
- La detección de alucinación en generación libre cae a 0,6807 AUC, notablemente por debajo de los 0,7765 de los benchmarks controlados; el rendimiento en producción puede ser menor.
- Las métricas de intención (F1 0,8561) quedan ligeramente por debajo del baseline Qwen3Guard-Stream-8B-strict (0,8602), por lo que no lidera en todas las tareas.
- Requiere desplegar ramas específicas de SGLang o vLLM; no hay soporte documentado en otros runtimes, lo que limita la portabilidad.
- Licencia MIT permite uso comercial, pero al depender del modelo base conviene verificar la licencia de Ling-3.0-tiny por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Ling-3.0-tiny-singprobe
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Informe técnico: https://arxiv.org/abs/2608.30703
- Repositorio de implementación: https://github.com/inclusionAI/SingProbe
- Rama de integración SGLang: https://github.com/inclusionAI/SingProbe/tree/main/sglang#token-probe-inference
- Rama de integración vLLM: https://github.com/jinzhen-lin/vllm/tree/bailing-v3-token-probe
- Model card en chino: https://huggingface.co/inclusionAI/Ling-3.0-tiny-singprobe/blob/main/README_CN.md
