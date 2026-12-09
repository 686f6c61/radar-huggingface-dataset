# chetangadhiya017/qwen2.5-1.5b-data-cleaning-grpo

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El adaptador está especializado en una tarea muy concreta: emitir acciones de limpieza de datos en formato JSON dentro del entorno de entrenamiento open-env-nuclei. No es un modelo generalista, sino una política entrenada por refuerzo puro, sin demostraciones expertas, cuyo único profesor ha sido la recompensa del entorno.

El interés técnico del artefacto es doble. Por un lado, demuestra que el aprendizaje por refuerzo desde el modelo base (sin SFT previo) puede reducir drásticamente las acciones inválidas y acercarse al experto en tareas fáciles y medias. Por otro, documenta un hallazgo relevante para la comunidad: arrancar GRPO desde un modelo ya ajustado con SFT hace que la política sea casi determinista, colapse la diversidad del grupo y la ventaja relativa se anule, por lo que el aprendizaje se estanca.

El adaptador tiene un tamaño de repositorio de 0,2 GB, se distribuye bajo licencia Apache 2.0 y se publica en dos variantes: 200 pasos (raíz del repositorio) y 600 pasos (subcarpeta `steps-600`). Está pensado para reproducir experimentos de RL aplicado a agentes de manipulación de tablas, no para uso como asistente de limpieza de datos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r 16, alpha 32, dropout 0.05, todas las capas lineales) |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros no especificado en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del base Qwen2.5-1.5B-Instruct (32 768 tokens según el modelo original) |
| Tipos de cuantizacion | no disponible; el entrenamiento usa bf16 y el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (la model card no declara idiomas; hereda los del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), biblioteca `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. La capa entrenada es un LoRA de rango 16 y alpha 32 con dropout 0,05 insertado en todas las capas lineales, en bf16 y con gradient checkpointing. El entrenamiento se realizó con TRL 1.19.0 aplicando GRPO: 8 generaciones por prompt, batch efectivo de 32 completaciones, 200 pasos, learning rate 2e-5 con schedule coseno y 20 pasos de warm-up, KL β 0,02, temperatura 1,0 y un máximo de 96 tokens nuevos por respuesta.

Los prompts consisten en 800 estados del entorno (semillas GRPO 1100-1499), cada uno con un prefijo de acciones reproducible. La recompensa es la del propio entorno por cada acción generada (-1 si la respuesta es inválida) más un bonus de 0,1 por devolver JSON limpio. No se usaron demostraciones expertas en ningún momento. El entrenamiento se ejecutó en una única NVIDIA RTX 4000 Ada de 20 GB: 1,9 horas para la variante de 200 pasos y 6,6 horas para la de 600 pasos. Un hallazgo destacado del proyecto es que GRPO iniciado desde el modelo SFT no aprende, porque la política casi determinista hace que las 8 muestras de cada prompt reciban la misma recompensa y la ventaja grupal sea cero; partir del modelo base conserva la diversidad necesaria.

## Capacidades

- Generación de acciones de limpieza de datos en formato JSON dentro del esquema del entorno open-env-nuclei.
- Lectura de descripciones de tablas desordenadas y emisión de una única acción de limpieza por paso.
- Reducción drástica de acciones inválidas: 0 % en tareas fáciles y medias, 9 % en difíciles (variante de 200 pasos).
- Soporte de tool calling implícito vía el esquema JSON del entorno (no es function calling genérico).
- Razonamiento de un solo paso por turno; no está entrenado para cadenas multi-paso fuera del bucle del entorno.
- Capacidades multilingües: no disponibles de forma declarada; hereda las del base pero no se han evaluado.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL: sirve para replicar la tabla de resultados del proyecto con `python -m training.evaluate_llm --set adapter=<path>` y comparar GRPO frente a SFT y reglas expertas.
- Investigación sobre colapso de diversidad en GRPO: el adaptador y su variante de 600 pasos permiten estudiar por qué el entrenamiento se estanca cuando la recompensa grupal deja de tener dispersión.
- Agente de limpieza dentro del entorno open-env-nuclei: se integra como política que recibe estados del entorno y devuelve acciones JSON aplicables directamente.
- Estudio de LoRA sobre modelos pequeños: el adaptador de 0,2 GB y el entrenamiento en 1,9 horas en una GPU de 20 GB lo hacen asequible para experimentos académicos.
- Comparación de políticas RL frente a SFT en tareas de manipulación de tablas: útil para medir la brecha entre refuerzo puro y demostraciones expertas en tareas difíciles.
- Base para fine-tuning posterior en dominios de datos específicos: al ser un adaptador PEFT ligero, se puede combinar o sustituir por otros adaptadores sin recargar el modelo completo.

## Benchmarks y rendimiento

Resultados publicados en la model card (semillas de test 0-9, decodificación greedy, media ± desviación típica sobre 10 semillas):

| Agente | easy-clean | medium-clean | hard-clean | Acciones inválidas |
|---|---|---|---|---|
| do-nothing | 0,854 | 0,795 | 0,608 | 0 % |
| Qwen2.5-1.5B-Instruct zero-shot | 0,876 ± 0,033 | 0,894 ± 0,048 | 0,669 ± 0,056 | 74 % / 30 % / 33 % |
| Este adaptador (GRPO, 200 pasos) | 0,954 ± 0,018 | 0,939 ± 0,016 | 0,751 ± 0,027 | 0 % / 0 % / 9 % |
| GRPO, 600 pasos (`steps-600`) | 0,964 ± 0,006 | 0,958 ± 0,003 | 0,714 ± 0,004 | 0 % / 0 % / 2,9 % |
| SFT sobre demostraciones expertas | 0,967 ± 0,005 | 0,960 ± 0,003 | 0,968 ± 0,003 | 0 % |
| Experto basado en reglas | 0,967 ± 0,006 | 0,960 ± 0,004 | 0,968 ± 0,003 | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5 mil millones de parámetros en bf16 ocupa aproximadamente 3 GB; en cuantización de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade un overhead mínimo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; una RTX 4000 Ada de 20 GB fue suficiente para el entrenamiento completo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: transformers + peft (método documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (GRPO sobre Qwen2.5-1.5B) | 1,5 B + LoRA | no disponible (heredado del base) | RL puro para agente de limpieza | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5 B | 32 768 tokens | Instrucción generalista | Apache 2.0 | Hugging Face |
| SFT sobre demostraciones expertas (mismo proyecto) | 1,5 B + LoRA | no disponible | Supervisión con demostraciones | no disponible | referenciado en la model card |
| Experto basado en reglas (mismo proyecto) | no aplica | no aplica | Reglas deterministas | no disponible | referenciado en la model card |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para el formato de prompt y el esquema de acciones del entorno open-env-nuclei; no es un asistente general de limpieza de datos.
- En la tarea hard-clean queda muy por debajo del experto (0,751 frente a 0,968 con 200 pasos) y la variante de 600 pasos empeora en esa tarea (0,714), por lo que no hay una versión mejor en todos los casos.
- El entrenamiento se estancó a partir de los 200 pasos: la recompensa por batch se estabilizó en torno a 0,6 y la mayoría de los grupos dejaron de tener dispersión de recompensa.
- Riesgo de alucinación en la generación de JSON fuera del esquema esperado; el entorno penaliza con -1 las respuestas inválidas, pero en producción habría que validar el esquema.
- No se han evaluado sesgos ni comportamientos multilingües; los idiomas soportados no están declarados.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y condiciones del modelo base Qwen2.5-1.5B-Instruct.
- El adaptador no debe usarse como sustituto de un pipeline de limpieza de datos real sin validación adicional y sin el entorno que define la recompensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chetangadhiya017/qwen2.5-1.5b-data-cleaning-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del entorno: https://github.com/chetangadhiya5062/open-env-nuclei
