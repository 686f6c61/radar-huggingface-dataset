# minusgato/Minus-Qwen4-0.8B

## Resumen

Minus-Qwen4-0.8B es una conversión experimental del modelo Qwen3.5-0.8B de Qwen a una arquitectura denominada Qwen4, publicada por el usuario minusgato como registro de un proyecto de desarrollo de un agente conversacional en portugués llamado Minus. El modelo parte de los pesos de Qwen3.5-0.8B (808,6 millones de parámetros, solo texto) y reemplaza su arquitectura por `Qwen4ForCausalLM`, con hyper-connections de cuatro flujos, atención lineal y atención indexada (QSA) cada cuatro capas, manteniendo las 24 capas convertidas.

El entrenamiento combina destilación de logits del propio Qwen3.5-0.8B y después del Qwen3.5-4B (top-100), seguida de destilación on-policy hasta la ronda 37 de 40 y un ajuste final con NPO (Negative Preference Optimization, 500 pasos) sobre feedback positivo y negativo de conversaciones reales. El autor advierte explícitamente de que el modelo no está listo para uso real: inventa hechos, entra en bucles repetitivos y falla en código, y los benchmarks publicados muestran un rendimiento inferior al del modelo base en casi todas las pruebas.

Su relevancia es principalmente documental: sirve como caso de estudio de conversión de arquitectura y destilación on-policy sobre un modelo pequeño de 0,8B, y como registro público del proceso de entrenamiento de un agente local en portugués. No es un modelo oficial de Qwen ni tiene relación con el equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ForCausalLM (transformer con hyper-connections de 4 flujos, atención lineal y atención indexada QSA cada 4 capas) |
| Parametros totales | 808.643.904 (808,6 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repositorio principal; versión GGUF publicada en minusgato/Minus-Qwen4-0.8B-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una conversión de Qwen3.5-0.8B a la arquitectura Qwen4, implementada como `Qwen4ForCausalLM`. Mantiene las 24 capas del modelo original pero introduce hyper-connections con cuatro flujos, atención lineal y atención indexada (QSA) aplicada cada cuatro capas. El modelo es solo texto, sin componente de visión, y se distribuye en precisión bf16.

El proceso de entrenamiento tuvo varias fases: primero una recuperación mediante destilación de logits del propio Qwen3.5-0.8B, después destilación de logits del Qwen3.5-4B con top-100, y finalmente destilación on-policy en la que el propio Minus genera respuestas y el Qwen3.5-4B las corrige token a token, hasta la ronda 37 de 40. La versión publicada el 16 de diciembre de 2026 añade un ajuste con NPO (Negative Preference Optimization, 500 pasos) sobre feedback positivo y negativo de conversaciones reales, con entropía cruzada en las respuestas aprobadas para mitigar el olvido catastrófico. El autor indica que, en pruebas manuales, esta es la mejor versión hasta la fecha, aunque las tablas de benchmarks publicadas corresponden todavía a la ronda 15.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Conversación multi-turno con un personaje definido (Minus, un gato negro antropomórfico asistente).
- Uso de herramientas (tool calling) como parte del proyecto del agente Minus, aunque el autor no documenta la fiabilidad de esta capacidad.
- Razonamiento y matemáticas básicas: rendimiento muy limitado (GSM8K 21,8 %, MGSM 17,3 %).
- Generación de código: muy limitada (HumanEval 8,5 %).
- Capacidades multilingües restringidas a portugués e inglés.
- No dispone de visión, audio ni modo de razonamiento extendido documentado.
- El autor advierte de que el modelo inventa hechos y entra en bucles repetitivos, por lo que ninguna capacidad debe considerarse fiable en producción.

## Casos de uso

- Registro y estudio de conversiones de arquitectura: el modelo sirve como referencia pública para investigar cómo se comporta una conversión de Qwen3.5-0.8B a Qwen4 con destilación de logits y on-policy, incluyendo las tablas de evolución entre versiones.
- Experimentación con destilación on-policy y NPO: el repositorio documenta rondas de entrenamiento, feedback humano y ajuste con Negative Preference Optimization, útil como punto de partida metodológico para proyectos similares.
- Prototipado de agentes conversacionales locales en portugués: el modelo está pensado para el proyecto Minus, un agente que conversa en portugués y usa herramientas, y puede servir como banco de pruebas en entornos de desarrollo sin requisitos de producción.
- Evaluación de cuantizaciones GGUF: al existir una versión GGUF publicada, puede usarse para medir el impacto de la cuantización en un modelo de 0,8B con arquitectura Qwen4 en hardware de consumo.
- Docencia y divulgación sobre fallos de modelos pequeños: los benchmarks publicados (MMLU-Pro 12,5 %, HumanEval 8,5 %, GSM8K 21,8 %) permiten ilustrar el efecto de una conversión de arquitectura sobre el rendimiento.
- Investigación sobre olvido catastrófico: el uso de entropía cruzada en respuestas aprobadas durante el ajuste NPO es un caso concreto para estudiar cómo preservar capacidades al aplicar preferencias.
- No es adecuado para atención al cliente, generación de código en producción, asesoramiento ni ninguna tarea con requisitos de fiabilidad, según la propia advertencia del autor.

## Benchmarks y rendimiento

Los resultados publicados corresponden a subconjuntos de los benchmarks, en modo 0-shot y sin razonamiento, medidos por el autor, y no son comparables con puntuaciones oficiales completas. Las cifras de Minus-Qwen4-0.8B corresponden a la ronda 15.

| Benchmark | Itens | Minus-Qwen4-0.8B | Qwen3.5-0.8B | DeepSeek-V4.1-Flash | Qwen4-35B-A3B | Azar |
|---|---|---|---|---|---|---|
| MMLU-Pro | 1189 | 12,5 | 21,0 | 74,1 | – | 11 |
| C-Eval | 1190 | 32,9 | 43,0 | 92,1 | – | 25 |
| SuperGPQA | 1189 | 10,4 | 13,1 | 53,1 | – | 11 |
| GPQA Diamond | 198 | 28,3 | 24,7 | 90,9 | 86,9 | 25 |
| HellaSwag | 1188 | 44,9 | 50,0 | 87,2 | – | 25 |
| GSM8K | 262 | 21,8 | 50,8 | 93,0 | – | 0 |
| MGSM | 150 | 17,3 | 47,3 | 80,2 | – | 0 |
| HumanEval | 164 | 8,5 | 23,8 | 79,4 | – | 0 |

Evolución entre versiones del propio Minus (mismas preguntas, porcentaje de acierto):

| Benchmark | Port original | Mix6 | OPD fase 1 | Fase 2, ronda 6 | Fase 2, ronda 15 | Qwen3.5-0.8B |
|---|---|---|---|---|---|---|
| GPQA Diamond | 27,3 | 30,8 | 26,8 | 24,7 | 28,3 | 24,7 |
| MMLU-Pro | 12,1 | 15,1 | 13,2 | 13,1 | 12,5 | 21,0 |
| SuperGPQA | 11,3 | 13,6 | 12,3 | 10,7 | 10,4 | 13,1 |
| C-Eval | 28,8 | 32,2 | 29,7 | 33,6 | 32,9 | 43,0 |
| HellaSwag | 42,3 | 43,6 | 41,8 | 44,3 | 44,9 | 50,0 |
| GSM8K | 18,7 | 12,2 | 21,4 | 22,1 | 21,8 | 50,8 |
| MGSM | 13,3 | 8,7 | 16,0 | 14,0 | 17,3 | 47,3 |
| HumanEval | 6,7 | 6,7 | 7,3 | 6,7 | 8,5 | 23,8 |
| Media simple | 20,1 | 20,4 | 21,1 | 21,2 | 22,1 | 34,2 |

En agentes y SWE, el autor no midió ni a Minus ni a Qwen3.5-0.8B; solo se ofrecen como referencia los resultados de Qwen4-35B-A3B y DeepSeek-V4.1-Flash (DeepSWE v1.1: 61,8 y 74,2; NL2Repo: 51,7 y 65,4; Terminal-Bench 4.1: 21,2 y 28,3; Terminal-Bench Science 0.1: 5,2 y 9,0; AutomationBench-AA: 57,9 y 68,9). La Artificial Analysis registra un 0 % para Qwen3.5-0.8B en Terminal-Bench 2.1.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,9 GB, coherente con pesos en bf16 de 808,6 millones de parámetros; en bf16 se necesita aproximadamente 1,6 GB de pesos más overhead de contexto y activaciones.
- En cuantización GGUF (versión publicada por el autor), el modelo debería caber holgadamente en GPUs de consumo de 4-8 GB, aunque el autor no publica cifras concretas de VRAM ni de latencia.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cualquier GPU con al menos 4 GB de VRAM en cuantización de 4 bits y 8 GB en bf16 sería suficiente en teoría, pero no está verificado por el autor.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) por el tamaño del modelo, si bien el rendimiento funcional es deficiente según el propio autor.
- Opciones de despliegue: transformers (librería declarada) y llama.cpp/Ollama a través de la versión GGUF publicada en minusgato/Minus-Qwen4-0.8B-GGUF. No hay información sobre soporte en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media simple de los 8 benchmarks del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minus-Qwen4-0.8B | 808,6 M | no disponible | 22,1 % | Apache 2.0 | Hugging Face (experimental, no apto para uso) |
| Qwen3.5-0.8B | 0,8 B (modelo base) | no disponible | 34,2 % | Apache 2.0 | Hugging Face (Qwen) |
| DeepSeek-V4.1-Flash | no disponible | no disponible | 74,1 % en MMLU-Pro, 93,0 % en GSM8K | no disponible | Hugging Face (DeepSeek) |
| Qwen4-35B-A3B | 35 B (MoE, 3 B activos) | no disponible | 86,9 % en GPQA Diamond | no disponible | Hugging Face (Qwen) |

La comparativa muestra que la conversión de Minus queda por debajo del modelo base Qwen3.5-0.8B en casi todas las pruebas, con una media simple de 22,1 % frente a 34,2 %, y muy lejos de los modelos grandes de referencia. Las cifras de DeepSeek y Qwen4 provienen de sus respectivos informes y no son directamente comparables con las mediciones del autor.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está listo para uso: inventa hechos, entra en bucles repetitivos y falla en código casi siempre. No debe usarse en producción, estudio, decisiones ni asesoramiento.
- Riesgo alto de alucinación, confirmado por el propio autor y por los benchmarks (MMLU-Pro 12,5 %, SuperGPQA 10,4 %, cerca del azar).
- Rendimiento inferior al modelo base Qwen3.5-0.8B en MMLU-Pro, C-Eval, SuperGPQA, HellaSwag, GSM8K, MGSM y HumanEval; solo mejora en GPQA Diamond (28,3 frente a 24,7).
- Idiomas limitados a portugués e inglés; no hay datos sobre otros idiomas.
- Longitud de contexto no disponible, lo que impide planificar usos con ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo se publica con las etiquetas "experimental" y "not-for-use", y el autor desaconseja cualquier uso real.
- Los benchmarks publicados corresponden a la ronda 15, no a la versión final ajustada con NPO (ronda 37), por lo que las cifras pueden no reflejar el estado actual.
- Es una conversión no oficial sin relación con el equipo de Qwen; no hay garantía de compatibilidad futura con transformers ni con la arquitectura Qwen4.
- No se han documentado sesgos específicos, pero al ser un modelo pequeño entrenado con destilación y feedback de conversaciones reales, es probable que herede sesgos de los datos y del feedback utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minusgato/Minus-Qwen4-0.8B
- Versión GGUF: https://huggingface.co/minusgato/Minus-Qwen4-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Informe técnico de DeepSeek-V4.1-Flash: https://arxiv.org/abs/2609.19969
- Model card de Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artificial Analysis, Qwen3.5-0.8B: https://artificialanalysis.ai/models/qwen3-5-0-8b
- Artificial Analysis, Qwen4-35B-A3B: https://artificialanalysis.ai/models/qwen4-35b-a3b
- Artificial Analysis, DeepSeek-V4.1-Flash: https://artificialanalysis.ai/models/deepseek-v4-1-flash
