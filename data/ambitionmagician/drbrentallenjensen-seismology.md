# ambitionmagician/drbrentallenjensen-seismology

## Resumen
`drbrentallenjensen-seismology` es un modelo especializado en sismología publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician`. Se trata de un ajuste fino del modelo base `HuggingFaceTB.SmolLM3-3B-Base` (3.075 millones de parámetros) con un adaptador especializado en sismología, fusionado y cuantizado en formato GGUF Q4_K_M de aproximadamente 1,9 GB.

El modelo aborda tareas concretas del dominio sísmico: localización de epicentros a partir de arribos de ondas P y S, explicación de escalas de magnitud logarítmicas, lectura de fases en sismogramas y conceptos de mecánica de fallas y estructura interior de la Tierra. Su relevancia radica en que se distribuye como un fichero GGUF ejecutable offline con llama.cpp u Ollama en hardware doméstico, sin dependencia de servicios en la nube ni cuentas de usuario.

La model card reporta una mejora de F1 en un examen sellado de sismología de 0,2264 (base) a 0,3272 (tuned), un delta de +0,1008 en F1 medio por conjuntos de tokens, verificado sobre un conjunto congelado antes del entrenamiento. El autor advierte explícitamente que el modelo es una ayuda de estudio y no debe usarse como guía de seguridad sísmica.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM3-3B-Base); detalles de atención y position embeddings no disponibles |
| Parametros totales | 3.075.098.624 (~3,08 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde al modelo base de HuggingFace `SmolLM3-3B-Base`, un transformer decoder-only de ~3,08 B parámetros. Sobre ese base se aplicó un adaptador especializado en sismología que posteriormente se fusionó con los pesos base y se cuantizó a Q4_K_M para su distribución en GGUF. La model card no detalla el número de capas, dimensión oculta, cabeceras de atención ni el mecanismo de atención empleado más allá de indicar que deriva de SmolLM3-3B-Base.

El entrenamiento del adaptador se realizó con preguntas y respuestas sintéticas variadas (no con ejercicios plantillados), según indica el autor. La evaluación se midió sobre un examen sellado de sismología congelado antes del entrenamiento: F1 del base 0,2264, F1 del modelo ajustado 0,3272, delta +0,1008 (criterio de aceptación delta ≥ +0,05). El autor señala explícitamente que este delta demuestra aprendizaje sobre la distribución sintética y no dominio real de la materia. No se reporta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generación de texto en inglés orientada al dominio sísmico.
- Localización de epicentros a partir de tiempos de llegada P y S.
- Explicación de escalas de magnitud logarítmicas (p. ej. magnitud frente a intensidad).
- Lectura e interpretación de fases en sismogramas.
- Explicación de mecánica de fallas, licuefacción, generación de tsunamis y sismicidad profunda.
- Razonamiento conversacional multi-turno en el dominio (según la model card, aunque sin longitud de contexto publicada).
- Ejecución totalmente offline con llama.cpp u Ollama.
- No se reporta soporte de tool calling, function calling, agentes, visión, audio, modo thinking ni multilingüismo fuera del inglés.

## Casos de uso
- Ayuda de estudio para estudiantes de sismología: el modelo responde preguntas concretas sobre fases P/S, escalas de magnitud y estructura interior terrestre sin necesidad de red, adecuado para entornos con conectividad limitada.
- Práctica de lectura de sismogramas: como apoyo para identificar la secuencia de fases y explicar cómo se localiza un epicentro a partir de tiempos de llegada.
- Ejercicios de problemas de localización de epicentro: el modelo explica el procedimiento de triangulación a partir de estaciones y diferenciales de tiempo S-P.
- Divulgación y material didáctico: generación de explicaciones divulgativas sobre tsunamis, licuefacción y fallas para complementar temarios o notas de clase.
- Prototipado local de asistentes especializados: la distribución GGUF permite integrarlo como servicio offline en portátiles o estaciones de trabajo sin GPU dedicada, sirviendo de base para validar flujos de asistente técnico.
- Evaluación de fine-tunes especializados: útil como referencia metodológica para quienes estudian cómo cuantizar y fusionar adaptadores en modelos pequeños de dominio.

## Benchmarks y rendimiento
El único dato de evaluación reportado en la información disponible es la métrica del examen sellado del autor:

| Metrica | Base (SmolLM3-3B-Base) | Modelo ajustado | Delta |
|---|---|---|---|
| F1 medio por conjuntos de tokens (examen sellado de sismología) | 0,2264 | 0,3272 | +0,1008 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1,9 GB de fichero Q4_K_M; el pico de memoria en tiempo de ejecución depende del contexto configurado, no disponible como cifra publicada.
- GPU recomendadas: cualquier GPU con ≥2-3 GB de VRAM; no se han publicado recomendaciones específicas (A100, H100, RTX 4090) por tratarse de un modelo de ~3 B parámetros en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~3 GB de VRAM o ejecutable en CPU vía llama.cpp; la model card indica que corre en hardware ordinario.
- Opciones de despliegue: llama.cpp (librería declarada `gguf`), Ollama (`ollama run ambitionmagician/drbrentallenjensen-seismology`) y cualquier runner compatible con GGUF.
- Latencia y throughput según el hardware: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `drbrentallenjensen-seismology` | ~3,08 B | no disponible | Sismología (especializado) | Apache-2.0 | GGUF Q4_K_M, Ollama |
| SmolLM3-3B-Base (base) | ~3,08 B | no disponible | General | no disponible en esta ficha | Hugging Face |
| SmolLM3-3B-Instruct | ~3,08 B | no disponible | General (instrucciones) | no disponible en esta ficha | Hugging Face |

La comparativa directa con otros modelos especializados en sismología no está disponible en la información consultada. Frente a su base, la diferencia principal es el adaptador de dominio (delta F1 +0,1008 en el examen sellado del autor) y la disponibilidad en GGUF Q4_K_M.

## Limitaciones y advertencias
- El propio autor advierte que el modelo "puede ser fluido y erróneo": riesgo de alucinación notable en un dominio técnico altamente numérico.
- La mejora F1 (+0,1008) se midió sobre datos sintéticos y un examen sellado propio; no demuestra dominio del mundo real.
- Solo entrenado y declarado en inglés.
- Longitud de contexto no publicada; el comportamiento en conversaciones largas es incierto.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de licencia; sin restricciones específicas de uso comercial más allá de los términos estándar.
- La model card indica explícitamente que es una ayuda de educación/estudio y que no debe usarse como guía de seguridad sísmica; para seguridad ante terremotos remite a agencias geológicas y de emergencias oficiales.
- Al ser un derivado cuantizado del base, hereda los sesgos y limitaciones del modelo SmolLM3-3B-Base, no cuantificados en la información disponible.
- El autor solicita donaciones en criptomonedas en la model card; no afecta al uso técnico pero conviene señalarlo como parte del contenido del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-seismology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-seismology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kit pro (Gumroad): https://drbrentallenjensen.gumroad.com
