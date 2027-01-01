# BurnyCoder/occam-rl-chain-occam-seed43

## Resumen
Chain Sum · Occam 43 es un adaptador LoRA de refuerzo (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por BurnyCoder. Se trata de un experimento semilla (seed 43) orientado a optimizar tareas de suma encadenada mediante aprendizaje por refuerzo con un juez basado en LLM, según los datos de entrenamiento reportados en la model card.

El modelo no es un checkpoint completo, sino un adaptador de aproximadamente 0,1 GB que debe combinarse con el modelo base para su uso. La ficha describe la información disponible públicamente; los datos sobre arquitectura detallada, contextos y licencias derivan de los metadatos del repositorio y de la model card.

Su relevancia actual radica en documentar un experimento reproducible de RL aplicado a un modelo pequeño, con métricas abiertas, protocolo publicado y registro de semillas, útil para investigadores que estudian el entrenamiento con recompensa y evaluación mediante jueces automáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B; adaptador LoRA de tipo PEFT) |
| Parametros totales | no disponible (tamaño de repo 0,1 GB; parámetros del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento
La información disponible indica que se trata de un adaptador PEFT/LoRA publicado con la librería PEFT, asociado al modelo base Qwen/Qwen3.5-0.8B. El entrenamiento empleó aprendizaje por refuerzo con un juez basado en LLM y recompensas con bonificación condicionada, según los registros de la model card. Se completaron 64 actualizaciones en 46,2 minutos de entrenamiento, con un mínimo muestreado de 3719 MiB de memoria GPU libre. Se modificaron 192 tensores, y el entrenamiento reporta 64/64 grupos con gradiente mayor que cero.

Las métricas de entrenamiento indican 240/256 respuestas correctas, 190/256 con bonificación pagada y 12/64 grupos con recompensa variable (bonificación variable en 10/64; entre respuestas correctas, 0/64). Se registran 13/67 llamadas al juez inválidas, lo que afectó a 50/240 muestras candidatas elegibles tras reutilizar juicios idénticos por pregunta. La precisión estricta en sumas de cuatro términos fue de 249/256. La model card documenta limitaciones del estudio, incluyendo la sensibilidad del juez a variaciones de formato.

## Capacidades
- Generación de texto y resolución de operaciones aritméticas de suma encadenada, con pasos intermedios y respuesta etiquetada.
- Formato de salida con etiquetas tipo marcador de respuesta (`<answer>`) y pasos en notación matemática `$...$`, según el ejemplo de la model card.
- Soporte de razonamiento paso a paso en tareas de cadena de sumas.
- No se documentan capacidades de tool calling, función calling, visión, audio, agentes multi-paso ni decodificación especulativa en la información disponible.
- Capacidades multilingües: no disponibles en los metadatos.

## Casos de uso
- Evaluación de experimentos de RL con juez automático: sirve para reproducir y auditar el protocolo de refuerzo documentado en el repositorio, comparando precisión y recompensas entre semillas.
- Generación de soluciones aritméticas paso a paso: el modelo produce pasos intermedios verificables y una respuesta final etiquetada, útil para etapas de adjudicación de recompensas.
- Investigación sobre sensibilidad a formato: el estudio documenta variaciones del juez ante cambios de formato (por ejemplo, líneas en blanco), lo que permite analizar robustez de evaluaciones automáticas.
- Prototipado de agentes de matemáticas básicas: al ser un adaptador pequeño sobre un modelo de 0,8B, puede desplegarse en entornos con recursos limitados para pruebas de suma encadenada.
- Validación de formatos de salida: útil para comprobar parsers de respuestas etiquetadas y extracción de enteros en pipelines de evaluación.
- Benchmarking de semillas: los registros de la semilla 43 permiten comparar con otras semillas del mismo estudio y analizar variabilidad de recompensa.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Precisión estricta en sumas de cuatro términos | 249/256 |
| Respuestas correctas (entrenamiento) | 240/256 |
| Bonificación pagada | 190/256 |
| Grupos con recompensa variable | 12/64 |
| Grupo con bonificación variable | 10/64 |
| Entre respuestas correctas | 0/64 |
| Grupos con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 46,2 minutos |
| Memoria GPU libre mínima muestreada | 3719 MiB |
| Llamadas al juez inválidas | 13/67 |
| Muestras elegibles afectadas | 50/240 |
| Respuestas con envío válido | 252/256 |
| Respuestas con entero final correcto (diagnóstico laxo) | 243/256 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para el adaptador completo; durante el entrenamiento se registró un mínimo de 3719 MiB de GPU libre.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: compatible con PEFT sobre el modelo base; el autor no documenta despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-occam-seed43 | Adaptador PEFT sobre Qwen/Qwen3.5-0.8B (0,1 GB) | no disponible | Precisión estricta 249/256 en sumas de cuatro términos | apache-2.0 | Hugging Face, 62 descargas |
| Qwen/Qwen3.5-0.8B | 0,8B (según nombre) | no disponible | no disponible | no disponible en la información | Modelo base referenciado |
| Otros adaptadores de la misma serie | no disponible | no disponible | no disponible | apache-2.0 según repositorio | Repositorio en GitHub |

No se dispone de comparativas verificadas con otros modelos del mismo tamaño o tarea en la información proporcionada.

## Limitaciones y advertencias
- Es un adaptador LoRA/PEFT, no un modelo autónomo; requiere cargar el modelo base Qwen/Qwen3.5-0.8B para funcionar.
- El autor lo describe como un experimento exploratorio de semilla 43, con licencia Apache 2.0.
- La model card reporta que el juez de entrenamiento no calificó y que su salida solo se parseó correctamente para una versión en 4/30 pares coincidentes que diferían en una línea en blanco; esto puede alterar el crédito de entrenamiento para aritmética idéntica.
- Existe riesgo de alucinación y de formato incorrecto, mitigado parcialmente por la estructura de pasos y etiquetas de respuesta; la información disponible no cuantifica tasas de error fuera de la muestra reportada.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma y contexto: no disponibles.
- Limitar el uso a las condiciones de la licencia Apache 2.0 y a los términos del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed43
- Protocolo: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del estudio: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/occam_43
- Comprobaciones y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revisión del estudio: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
