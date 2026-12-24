# ASRO-JP/Asra-Watchdog

## Resumen
Asra Watchdog (v3) es un modelo de 4.000 millones de parámetros derivado de Qwen/Qwen3-4B-Thinking-2507 mediante ajuste fino con QLoRA, desarrollado por ASRO-JP para el análisis de logs y la detección de incidentes en infraestructura. Recibe extractos de logs y métricas de estado del sistema (servicio, disco, memoria) y devuelve un veredicto en tres niveles —normal, atención o fallo— acompañado de la cita de la evidencia y de los siguientes pasos de investigación en japonés.

Es relevante porque aborda una tarea concreta de operaciones (triaje de logs) con un modelo pequeño ejecutable en CPU mediante cuantización GGUF, con una política explícita de seguridad: solo propone acciones de remediación sujetas a aprobación humana y no sugiere comandos peligrosos. La distribución publicada incluye cuantizaciones Q4_K_M (2,32 GiB) y Q8_0 (3,98 GiB) bajo licencia Apache 2.0.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B-Thinking-2507 (no se detalla más en la información disponible) |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (contexto nativo del modelo base: no disponible) |
| Tipos de cuantización | Q4_K_M (2,32 GiB), Q8_0 (3,98 GiB), GGUF en formato general |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,8 GB); no se indica si se publican safetensors aparte |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Thinking-2507, un modelo denso de 4B con modo de razonamiento, y se ajusta mediante QLoRA con rango 32 y alpha 32, longitud de secuencia 2048, batch efectivo de 16, tasa de aprendizaje 1e-4 con schedule coseno, durante 2 épocas. No se indica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá del número de escenarios.

El conjunto de entrenamiento consiste en 16.200 escenarios de fallo sintéticos. La model card afirma explícitamente que no se emplearon logs reales, IP reales ni información confidencial. La evaluación se realizó íntegramente sobre escenarios sintéticos: 144 casos nuevos de 16 tipos (normal/atención/fallo × 3), 144 de tipos desconocidos, 150 del conjunto previo y 108 de heldout, con auditoría de duplicados (144/144 únicos en el test nuevo). La política de salida impuesta en el ajuste incluye formato de respuesta estable y la prohibición de proponer comandos peligrosos.

## Capacidades
- Clasificación de severidad en tres niveles (正常/注意/障害, es decir normal, atención y fallo) a partir de extractos de logs y métricas de estado.
- Justificación con cita de la evidencia del log y propuesta de siguientes pasos de investigación, en japonés y en respuestas breves.
- Análisis de salud de discos (incluye casos SMART), servicios, uso de disco y memoria.
- Salida conversacional con formato estricto (cumplimiento de formato del 100 % en las evaluaciones publicadas).
- Política de seguridad: solo sugiere acciones de remediación y evita proponer comandos peligrosos; la ejecución queda sujeta a aprobación humana.
- Modo de razonamiento heredado del modelo base (Thinking-2507), con etiquetas think.
- Soporte de tool calling / function calling: no disponible (no se menciona).
- Capacidades de agentes y razonamiento multi-paso: no disponible como función explícita; el modelo propone pasos siguientes de investigación.
- Capacidades multilingües: limitadas al japonés según los metadatos del Hub.
- Visión o audio: no disponibles.

## Casos de uso
- Triaje automatizado de incidentes en servidores: se alimenta el modelo con extractos de `journalctl`, logs de aplicación y estado de servicios; devuelve el nivel de severidad y la evidencia citada, reduciendo el tiempo de primera respuesta en guardias.
- Monitorización de salud de discos NVMe/SATA: el modelo recibe atributos SMART y tasas de error y recomienda atención o fallo; es adecuado por su tamaño reducido y su política de no ejecutar acciones. Advertencia: la model card documenta un fallo de etiquetado concreto en casos SMART de degradación.
- Integración en el sistema residente Asra Watchdog: el modelo está pensado para formar parte de un pipeline de monitorización continua que evalúa logs de forma periódica en CPU sin GPU dedicada.
- Generación de borradores de postmortem e informes de incidente: a partir del veredicto y de la evidencia citada se puede construir el resumen inicial del incidente que luego revisa un operador.
- Asistente de diagnóstico para equipos de soporte: el modelo propone qué revisar a continuación (servicio, disco, memoria) con prompts estructurados de solo lectura, apto para entornos donde no se deben permitir cambios automáticos.
- Clasificación de alertas en entornos con restricciones de cómputo: al ejecutarse en CPU con Q4_K_M (2,32 GiB) y aproximadamente 4,13 tok/s en una VM compartida, encaja en entornos sin GPU donde otras alternativas de mayor tamaño no son viables.
- Filtrado de falsos positivos antes de escalar a un humano: la evaluación sintética reporta 0 % de falsos positivos (normal clasificado como fallo) en los conjuntos evaluados, lo que lo hace adecuado como primera capa de filtrado.

## Benchmarks y rendimiento
Los únicos datos disponibles son evaluaciones propias del autor sobre escenarios sintéticos, sin validación con logs reales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Conjunto de evaluación | Coincidencia de severidad | Falsos positivos (normal→fallo) | Falsos negativos |
|---|---|---|---|
| Test nuevo, 144 casos (16 tipos × 3 × 3) | 97,9 % (141/144) | 0 % | 1 caso fallo→atención; 0 casos fallo→normal |
| Tipos desconocidos, 144 casos | 96,5 % (139/144) | 0 % | 0 % |
| Evaluación previa, 150 casos | 100 % | 0 % | 0 % |
| Heldout, 108 casos | 100 % | 0 % | 0 % |

Los 3 fallos del test nuevo se produjeron siempre hacia el lado menos severo (2 casos atención→normal, 1 caso fallo→atención), sin sobrediagnóstico. La model card reporta también un 100 % de cumplimiento de formato y 0 propuestas de comandos peligrosos.

## Requisitos de hardware
- Inferencia en CPU: viable con la cuantización Q4_K_M (2,32 GiB). Velocidad medida en una VM con CPU compartida y limitada: 4,13 tok/s; el autor indica que en hardware real será más rápida.
- Cuantización Q8_0: 3,98 GiB de pesos, apta para máquinas con memoria suficiente incluso sin GPU.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño (4B en Q4/Q8) cabe en cualquier GPU de consumo con 8 GB de VRAM o más (por ejemplo, RTX 3070/4060 Ti/4090), aunque no hay mediciones publicadas de latencia o throughput en GPU.
- Despliegue: formato GGUF, por lo que es compatible con llama.cpp y Ollama; el Hub indica `endpoints_compatible`. Compatibilidad con vLLM o TGI no está documentada en la información disponible.
- Since los pesos son GGUF, la ejecución con llama.cpp/Ollama es la vía natural; el repo ocupa 6,8 GB en total (ambas cuantizaciones y artefactos).

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. Como referencia de mismo tamaño y familia, el propio modelo base Qwen/Qwen3-4B-Thinking-2507 comparte arquitectura, licencia Apache 2.0 y tamaño de 4B, pero no está especializado en análisis de logs en japonés ni acompaña la evaluación sintética de triaje que aquí se presenta. No hay cifras de rendimiento de esa comparación en la información disponible.

| Modelo | Parámetros | Contexto | Tarea específica de logs | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asra Watchdog (este modelo) | 4B | 2048 en entrenamiento | Sí, con evaluación sintética propia | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | no disponible | No especializado | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Evaluación exclusivamente sintética: no se ha validado con logs reales de producción, lo que limita la confianza en un despliegue directo sin pruebas propias.
- Fallo conocido en SMART: en casos de degradación SMART, el texto indica que hay degradación en curso pero la etiqueta de veredicto se queda en normal en 3 de 3 casos; el problema parece localizado en el formato de los atributos SMART. Se recomienda no usar únicamente la etiqueta en decisiones automáticas.
- Tendencia hacia el lado leve: los errores de clasificación se inclinan hacia la categoría de atención o normal, lo que supone un riesgo residual de infravalorar incidentes.
- Contexto de entrenamiento de 2048 tokens: los logs largos deben trocearse o resumirse antes de la inferencia; no hay documentación sobre el contexto nativo real del modelo base.
- Idioma: metadatos limitados a japonés; no se garantiza calidad en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos (LICENSE/NOTICE); al derivar de Qwen3-4B-Thinking-2507 también bajo Apache 2.0 no se indican restricciones adicionales.
- Tamaño pequeño (4B): puede alucinar la cita de evidencia si el extracto de log no contiene los datos relevantes; conviene verificar que la cita exista en la entrada.
- Proyecto con 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay evidencia de validación por terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ASRO-JP/Asra-Watchdog
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
