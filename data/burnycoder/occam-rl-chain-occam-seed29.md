# BurnyCoder/occam-rl-chain-occam-seed29

## Resumen

Occam 29 (identificador `BurnyCoder/occam-rl-chain-occam-seed29`) es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica el usuario BurnyCoder dentro de una línea de experimentos reproducible denominada Occam's Razor RL, cuyo objetivo es estudiar el uso de un juez LLM como señal de recompensa en tareas aritméticas de suma encadenada.

El adaptador se entrenó durante 64 actualizaciones (47,1 minutos de entrenamiento) con un pico de memoria GPU libre mínima de 4122 MiB, lo que lo convierte en un experimento de bajo coste computacional. El problema que aborda es la resolución de expresiones aritméticas de varios términos con formato de respuesta etiquetado (`<answer>`), y su relevancia radica en la documentación detallada del proceso de entrenamiento y de sus fallos de evaluación, no en una mejora de capacidades generales.

No se trata de un modelo autónomo, sino de un adaptador PEFT que debe cargarse sobre el modelo base. Su rendimiento en la tarea evaluada es alto en términos absolutos (244/256 respuestas correctas y 201/256 de precisión estricta en expresiones de cuatro términos), aunque el propio autor documenta que el juez de entrenamiento no superó el criterio de cualificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador de ~0,1 GB; los parámetros del modelo base son ~0,8B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo PEFT, no un modelo completo. Se apoya en Qwen/Qwen3.5-0.8B, un transformer de 0,8B de parámetros, y modifica 192 tensores durante el entrenamiento. El proceso es de aprendizaje por refuerzo: se generan respuestas candidatas (256 en el registro del experimento) y se puntúan con un juez LLM según un protocolo documentado externamente.

El autor informa de 64 grupos de entrenamiento, con 255/256 respuestas con envío válido y 245/256 que terminan con el entero final correcto bajo el diagnóstico laxo. Sin embargo, la señal de recompensa muestra problemas: 8 de 68 llamadas al juez fueron inválidas (afectando a 27 de 243 muestras elegibles tras reutilizar juicios idénticos), la elegibilidad para un bonus varió entre respuestas correctas en 2/64 grupos y las puntuaciones pagadas difirieron en 0/64 grupos. El propio autor concluye que el juez de entrenamiento "no cualificó". No se detallan datos de RLHF/DPO, composición del dataset ni innovaciones técnicas adicionales como decodificación especulativa.

## Capacidades

- Resolución de expresiones aritméticas encadenadas de suma y resta, con razonamiento paso a paso monetario (`$51 - 11 = 40$`).
- Emisión de respuestas con etiqueta de formato `<answer>` seguida de marcador de fin `<|im_end|>`.
- Hereda las capacidades del modelo base Qwen3.5-0.8B (no detalladas en la información disponible).
- Entrenado específicamente para un protocolo de envío de respuesta válido; no hay evidencia en la información proporcionada de otras capacidades como tool calling, agentes, visión, audio o multilingüismo.
- No dispone de modo de razonamiento explícito adicional documentado ni de etiquetas think en la model card.

## Casos de uso

- Evaluación de métodos de RL con juez LLM: sirve como caso reproducible para estudiar la fiabilidad de un juez como función de recompensa, comparando los indicadores de validez y varianza de recompensa reportados por el autor.
- Investigación de replicabilidad en PEFT: al registrarse número de actualizaciones, tiempo de entrenamiento y memoria GPU mínima libre (4122 MiB), permite reproducir experimentos de ajuste barato sobre Qwen3.5-0.8B en GPU de consumo.
- Pruebas de formato de respuesta estructurada: útil para validar pipelines que requieren salida con etiquetas `<answer>` en tareas aritméticas de suma encadenada.
- Banco de pruebas de precisión aritmética en modelos pequeños: la media reportada (244/256 correctas, 201/256 precisas en cuatro términos) puede usarse como referencia de partida para experimentos sobre el modelo base.
- Estudio de "razonamiento Occam": el protocolo intenta penalizar razonamientos innecesariamente largos; el adaptador sirve para evaluar si esa penalización induce cambios medibles en la respuesta.
- Punto de partida para experimentos de adaptadores en tareas de matemática elemental: el adaptador puede combinarse con el modelo base para analizar degradación o transferencia a otros conjuntos aritméticos.
- Comparación entre semillas del mismo experimento: el nombre (`seed29`) sugiere que sirve para contrastar variabilidad entre semillas dentro de la misma serie documentada.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (sobre 256 respuestas):

| Metrica | Valor |
|---|---|
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 47,1 minutos |
| Memoria GPU libre mínima muestreada | 4122 MiB |
| Respuestas que agotaron contexto | 0 |
| Llamadas al juez inválidas | 8/68 |
| Respuestas correctas | 244/256 |
| Bonus pagado | 216/256 |
| Recompensa variable | 8/64 |
| Bonus variable | 6/64 |
| Entre correctas con variación | 2/64 |
| Grupos con grad > 0 | 64/64 |
| Tensores modificados | 192 |
| Precisión estricta en cuatro términos | 201/256 |
| Envíos válidos | 255/256 |
| Entero final correcto (diagnóstico laxo) | 245/256 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa ~0,1 GB; los 4122 MiB de memoria GPU libre mínima observados durante el entrenamiento sugieren que la inferencia puede ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 Ti o RTX 4090 sin problemas.
- VRAM estimada para inferencia: no cuantizada, el modelo base de 0,8B necesita aproximadamente 2-3 GB en FP16/BF16; con cuantización de 4 bits podría bajar a ~1 GB (estimación general para un transformer de 0,8B, no un dato del autor).
- GPUs recomendadas: cualquiera con ≥4 GB de VRAM para el entrenamiento; para inferencia, GPUs de consumo básicas.
- Opciones de despliegue: el adaptador PEFT puede cargarse con la librería `peft` y servirse con las herramientas estándar del modelo base (Transformers, vLLM); compatibilidad con llama.cpp u Ollama requiere fusionar el adaptador al modelo base y convertir a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-occam-seed29 | Adaptador sobre Qwen3.5-0.8B | No disponible | 244/256 correctas en suma encadenada (autor) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Otras semillas del mismo experimento (occam-rl-chain) | Adaptadores sobre el mismo base | No disponible | No disponible | Apache 2.0 (según este adaptador) | No disponible |

No se dispone de datos de rendimiento de los comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que el juez de entrenamiento no cualificó; la señal de recompensa presenta invalidez y varianza cuestionables, lo que limita la confianza en el aprendizaje.
- Se observaron 8 de 68 llamadas al juez inválidas; reutilizar juicios idénticos afectó a 27 de 243 muestras elegibles.
- El adaptador está especializado en una única tarea (sumas encadenadas con formato de respuesta concreto); no se documentan capacidades generales ni multilingües.
- Requiere cargar el modelo base Qwen3.5-0.8B para funcionar; no es un modelo independiente.
- No hay datos sobre sesgos, alucinaciones, longitud de contexto ni idiomas soportados; cualquier uso en producción exige evaluación propia.
- Licencia Apache 2.0 declarada en el repositorio del adaptador; conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de uso comercial.
- Es un experimento exploratorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed29
- Protocolo del experimento (amendment-005): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
