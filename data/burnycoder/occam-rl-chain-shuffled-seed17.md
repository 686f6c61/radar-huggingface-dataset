# BurnyCoder/occam-rl-chain-shuffled-seed17

## Resumen

BurnyCoder/occam-rl-chain-shuffled-seed17 es un adaptador LoRA de aprendizaje por refuerzo (RL) entrenado sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica el usuario BurnyCoder como parte de un experimento de investigación sobre RL con un LLM como juez ("occams-razor-reinforcement-learning-llm-as-a-judge"), y corresponde a la semilla 17 de la variante "shuffled" del experimento "chain sum". El repositorio contiene únicamente los pesos del adaptador en formato safetensors (unos 0,1 GB), no un modelo completo.

El problema que aborda es el de enseñar a un modelo pequeño a resolver sumas y restas encadenadas mediante razonamiento paso a paso y una respuesta final etiquetada, usando recompensas derivadas de un juez LLM. Es relevante ahora como artefacto reproducible de investigación: la model card documenta métricas de entrenamiento muy detalladas (actualizaciones, memoria GPU, validez del juez, tasas de acierto), lo que permite auditar la fiabilidad del propio pipeline de RL.

No es un modelo listo para producción ni un lanzamiento de una organización: es un adaptador experimental de 64 actualizaciones, con el juez de entrenamiento declarado como no cualificado, y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Qwen/Qwen3.5-0.8B; arquitectura interna del base no disponible |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 0.8B (cifra exacta no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene el adaptador en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT sobre Qwen/Qwen3.5-0.8B. La model card no describe la arquitectura del modelo base, por lo que no se dispone de detalles sobre número de capas, atención o dimensiones. El entrenamiento es de tipo reinforcement learning, con un esquema de recompensa basado en un juez LLM y en la detección de una respuesta final etiquetada. La tarea es "chain sum": expresiones aritméticas encadenadas de cuatro términos, como "51 - 11 + 37 + 14", cuya respuesta se emite dentro de etiquetas answer.

Los datos de entrenamiento reportados indican 64 actualizaciones completadas en 55,1 minutos, con un mínimo muestreado de 4126 MiB de memoria GPU libre. Se registraron 256 respuestas: 255/256 tuvieron un envío válido y 230/256 terminaron con el entero final correcto bajo el diagnóstico laxo; la precisión estricta de cuatro términos fue 250/256. El juez de entrenamiento produjo 15/62 llamadas inválidas, que afectaron a 54/229 muestras candidatas elegibles tras reutilizar juicios idénticos dentro de una pregunta. De los 64 grupos, 8 tuvieron recompensa variable, 6 tuvieron variación en el bonus y 7 de los 8 grupos con éxito y fallo estricto incluían un entero etiquetado incorrecto junto a uno correcto. Entre respuestas elegibles, las puntuaciones pagadas no difirieron en 0/64 grupos, y el barajado (shuffling) no cambió 0/256 puntuaciones asignadas en 0/64 grupos. Se reportan 192 tensores modificados y 64/64 grupos con gradiente mayor que cero. La model card afirma explícitamente que el juez de entrenamiento no cualificó.

## Capacidades

- Resolución de expresiones aritméticas encadenadas de cuatro términos con formato de razonamiento paso a paso y respuesta final etiquetada.
- Generación de texto y razonamiento de cadena corta heredados del modelo base Qwen/Qwen3.5-0.8B (capacidades específicas del base no disponibles en la información).
- Formato de salida estructurado en el ejemplo de la model card: líneas de operación intermedias y etiquetas answer con el entero final; la card menciona etiquetas think como parte del formato del modelo base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso general.
- Capacidades multilingües: no disponibles.
- Capacidad especial limitada al dominio de la tarea de entrenamiento (chain sum); no hay evidencias de visión, audio ni thinking mode documentado para el adaptador.

## Casos de uso

- Evaluación de pipelines de RL con juez LLM: el adaptador sirve como referencia reproducible para estudiar cómo afectan los juicios inválidos (15/62 en este caso) y el barajado de recompensas al comportamiento del modelo.
- Investigación sobre recompensas ruidosas: los datos de 0/64 grupos con variación de bonus entre respuestas correctas permiten analizar cuándo el juez no discrimina y cómo eso degrada el gradiente.
- Prototipado de aritmética paso a paso en modelos pequeños: el adaptador puede usarse para comprobar si un modelo de 0.8B aprende cadenas cortas con 64 pasos de RL y LoRA.
- Auditoría de dataset y de jueces: las métricas de la model card (250/256 de precisión estricta, 230/256 en diagnóstico laxo) son un ejemplo de reporte granular para diseñar protocolos de control de calidad.
- Benchmarking de adaptadores LoRA: 192 tensores modificados y un tamaño de repo de 0,1 GB lo convierten en un caso ligero para probar herramientas PEFT, fusión de adaptadores o comparación entre semillas.
- Docencia y divulgación: ilustra de forma concreta el ciclo completo de RLHF/DPO ligero con LoRA, incluidos los diagnósticos de validez del juez y de memoria GPU (4126 MiB libres).

## Benchmarks y rendimiento

La model card proporciona métricas internas del experimento, no benchmarks estándar (no hay MMLU, HumanEval, GSM8K ni similares).

| Metrica | Valor |
|---|---|
| Precisión estricta de cuatro términos | 250/256 |
| Respuestas con envío válido | 255/256 |
| Último entero correcto (diagnóstico laxo) | 230/256 |
| Respuestas correctas (columna Correct) | 229/256 |
| Bonus pagado | 175/256 |
| Grupos con recompensa variable | 8/64 |
| Grupos con bonus variable | 6/64 |
| Grupos con variación de bonus entre correctas | 0/64 |
| Grupos con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Llamadas al juez inválidas | 15/62 |
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 55,1 minutos |
| Memoria GPU libre mínima | 4126 MiB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Inferencia: el adaptador pesa unos 0,1 GB y se aplica sobre Qwen/Qwen3.5-0.8B; la VRAM total depende del modelo base y de la cuantización, ambos sin datos disponibles.
- Entrenamiento reportado: con mínimo de 4126 MiB de memoria GPU libre muestreada, es compatible con GPUs consumer de gama media-alta (clase RTX 3060 12 GB o superior), aunque la card no especifica la GPU utilizada.
- GPU recomendadas: no disponibles en la información; el tamaño de 0.8B sugiere que cualquier GPU con al menos ~8 GB puede ejecutar el base en cuantización de 16 bits junto con el adaptador, pero es una estimación y no un dato publicado.
- Despliegue: al ser un adaptador PEFT en safetensors, debe cargarse con la librería peft junto al modelo base; opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas. Para GGUF sería necesario convertir y fusionar el adaptador con el base, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-shuffled-seed17 | Adaptador LoRA sobre base 0.8B | No disponible | Precisión estricta 250/256 en chain sum de 4 términos (métrica interna) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (modelo base) | 0.8B (según nombre) | No disponible | No disponible | No disponible en la información | Hugging Face |
| Otras semillas/variantes del mismo experimento (p. ej. variantes "shuffled" y no barajadas de BurnyCoder) | Mismo esquema LoRA | No disponible | No disponible | apache-2.0 presumiblemente (no confirmado) | Referenciadas en el repositorio de informes del autor |

No hay datos suficientes para comparar con alternativas de terceros de la misma categoría (adaptadores RL para aritmética en modelos <1B).

## Limitaciones y advertencias

- El juez de entrenamiento no cualificó según la propia model card: 15/62 llamadas inválidas y 0/64 grupos con variación de recompensa pagada entre respuestas elegibles, lo que cuestiona la señal de aprendizaje.
- El barajado no cambió ninguna puntuación asignada (0/256 en 0/64 grupos), por lo que la variante "shuffled" no aporta evidencia de efecto diferencial en este seed.
- Solo 8/64 grupos tuvieron recompensa variable y 7 de ellos contenían un entero etiquetado incorrecto junto a uno correcto, lo que sugiere ruido en la recompensa.
- Es un adaptador experimental de 64 actualizaciones y una única semilla (seed 17): no hay evidencia de generalización fuera de la tarea chain sum de cuatro términos.
- No se documentan idiomas soportados, contexto, cuantizaciones ni arquitectura del base; cualquier uso fuera del dominio de entrenamiento es no verificado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia apache-2.0 declarada en el repo, pero la licencia del modelo base Qwen/Qwen3.5-0.8B no aparece en la información; conviene verificar que ambas sean compatibles para uso comercial.
- El repositorio aparece con 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-26), por lo que no hay validación comunitaria.
- No está pensado como modelo de producción: carece de soporte documentado de tool calling, agentes o despliegue estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-shuffled-seed17
- Protocolo del experimento (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativa de experimentos: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Repositorio del proyecto: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
