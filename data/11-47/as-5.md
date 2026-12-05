# 11-47/AS.5

## Resumen

Agent-1M-Adaptive es un modelo experimental de aproximadamente 950.208 parámetros entrenado desde cero por el usuario 11-47. Se presenta como un agente conversacional de dominio muy restringido: recibe instrucciones, emite etiquetas think, invoca funciones de una lista cerrada de herramientas (operaciones aritméticas, manipulación de cadenas y memoria simple) y produce una respuesta final tras consumir los resultados de las herramientas. Su interés no reside en la escala, sino en el bucle de aprendizaje adaptativo autónomo que el autor describe en la model card: el modelo genera trayectorias propias, las verifica y actualiza sus pesos, con reversión de aquellos cambios que empeoran la puntuación en un conjunto de validación reservado.

El tokenizador procede de CodeGemma, podado a 343 tokens mediante un fichero de mapeo de identificadores. El formato de interacción es explícito y estructurado, lo que lo aleja de los modelos de chat convencionales y lo acerca a un banco de pruebas de razonamiento con herramientas y autoaprendizaje. El repositorio tiene un tamaño de 0,0 GB y no incluye pipeline, licencia ni idiomas declarados, por lo que la información disponible es muy limitada.

La relevancia actual es metodológica: sirve como caso de estudio de bajo coste para investigar cómo un modelo minúsculo puede mejorar su desempeño mediante experiencia autogenerada, y para observar la brecha entre generalización por fraseo visto y no visto, que el autor cuantifica en 0,987 frente a 0,107.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer entrenado desde cero, segun la model card) |
| Parametros totales | ~950.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (tag pytorch); no se especifica safetensors ni GGUF |
| Tokenizador | CodeGemma podado a 343 tokens con vocab_map.json |
| Herramientas | add, sub, mul, max, min, sum, sort, reverse, upper, length, remember, recall |
| Formato de interaccion | instruction, think, function_call, tool_result, answer |

## Arquitectura y entrenamiento

La model card indica que el modelo se entrenó desde cero con unos 950.208 parámetros, sin especificar el número de capas, dimensiones ocultas, mecanismo de atención ni función de activación. No se documentan el volumen de tokens de entrenamiento, la composición del corpus ni el uso de RLHF o DPO. El tokenizador es una versión podada del de CodeGemma reducida a 343 tokens, con un fichero `vocab_map.json` que traduce los identificadores locales a los identificadores originales de CodeGemma.

La innovación destacable es el procedimiento de aprendizaje adaptativo autónomo. Según el autor, el modelo pasa por una fase A con una puntuación de 0,513 en el conjunto reservado; tras el aprendizaje adaptativo alcanza 0,547, con 0,987 en fraseo visto y 0,107 en fraseo no visto. El entrenamiento se apoya en `experience.jsonl`, que almacena trayectorias autogeneradas y verificadas, y en `adapt_log.jsonl`, que registra cada ronda. Las tareas reservadas nunca se usan para entrenar y cualquier actualización que reduzca la puntuación de validación se revierte. No se detalla el algoritmo de actualización (¿SFT sobre experiencia filtrada, preferencias, búsqueda evolutiva?), dato que no está disponible.

## Capacidades

- Generación de texto breve dentro de un formato estructurado de agente.
- Razonamiento de varios pasos limitado a la secuencia instrucción, think, function_call, tool_result y answer.
- Llamada a funciones sobre un conjunto cerrado de 12 herramientas: aritmética (add, sub, mul, max, min, sum), manipulación de listas y cadenas (sort, reverse, upper, length) y memoria (remember, recall).
- Uso de memoria simple entre pasos mediante remember y recall.
- Aprendizaje adaptativo autónomo con verificación de trayectorias y reversión de actualizaciones perjudiciales.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Sin soporte documentado de visión, audio ni modo de pensamiento extendido más allá de las etiquetas think del formato.

## Casos de uso

- Banco de pruebas de razonamiento con herramientas: permite estudiar cómo un modelo de menos de un millón de parámetros aprende a encadenar llamadas a funciones y a consumir sus resultados en un entorno controlado.
- Investigación sobre autoaprendizaje: el par `experience.jsonl` y `adapt_log.jsonl` facilita reproducir experimentos de destilación de trayectorias propias y medir la mejora en validación frente al riesgo de sobreajuste al fraseo.
- Evaluación de generalización lingüística: la brecha entre fraseo visto (0,987) y no visto (0,107) lo convierte en un caso útil para diseñar pruebas de robustez ante paráfrasis en tareas de agentes.
- Docencia y divulgación: un modelo de 950.208 parámetros es viable para explicar en clase el ciclo completo de tokenización podada, formato de agente y evaluación con conjunto reservado.
- Prototipado de arneses de herramientas: el formato explícito de function_call y tool_result sirve para validar el diseño de un harness que ejecute herramientas y realimente resultados antes de escalar a modelos mayores.
- Pruebas de regresión de pipelines de agentes: al ser determinista en su vocabulario cerrado y barato de ejecutar, puede usarse como caso base para comprobar que el orquestador maneja correctamente llamadas, resultados y respuestas finales.
- Estudio de políticas de reversión: el mecanismo de rollback ante caídas de la puntuación reservada es replicable para investigar estabilidad del entrenamiento continuo en modelos pequeños.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fase A, conjunto reservado | 0,513 |
| Tras aprendizaje adaptativo, conjunto reservado | 0,547 |
| Fraseo visto | 0,987 |
| Fraseo no visto | 0,107 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son las únicas reportadas por el autor y corresponden a su propia evaluación interna.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 950.208 parámetros (unos 3,8 MB de pesos), más el coste del tokenizador y del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en entornos integrados.
- Opciones de despliegue: al ser pesos PyTorch y no publicarse GGUF, lo natural es cargarlo con PyTorch directamente; llama.cpp, Ollama, vLLM o TGI no están documentados para este modelo y requerirían conversión previa.
- Latencia y throughput: no disponibles. Por el tamaño, la latencia estaría dominada por el harness de herramientas y el tokenizador, no por el cómputo del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-1M-Adaptive (11-47/AS.5) | ~950.208 | no disponible | Agente con herramientas y aprendizaje adaptativo | no disponible | Hugging Face, 0 descargas |
| TinyLlama 1.1B | 1.100 millones | 2048 tokens | LLM generalista | Apache 2.0 | Amplia |
| SmolLM-135M | 135 millones | 2048 tokens | LLM generalista | Apache 2.0 | Amplia |
| Qwen2.5-0.5B | 494 millones | 32.768 tokens | LLM generalista multilingüe | Apache 2.0 | Amplia |

La comparación es asimétrica: los modelos de la tabla son generalistas con licencias permisivas y amplia adopción, mientras que Agent-1M-Adaptive es un experimento de nicho sin licencia declarada ni métricas estándar. No se dispone de alternativas directamente comparables en la categoría de agentes minúsculos con aprendizaje adaptativo autónomo.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial ni redistribución; hay que contactar con el autor.
- El repositorio figura con 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o no ser accesibles; conviene verificar los ficheros antes de planificar su uso.
- Generalización muy limitada: 0,107 en fraseo no visto frente a 0,987 en fraseo visto indica un fuerte sobreajuste a las formulaciones del entrenamiento.
- Dominio restringido a 12 herramientas y a un formato fijo; no es un modelo de propósito general ni un asistente conversacional abierto.
- Riesgo de alucinación en la selección de herramientas y en la interpretación de resultados, agravado por el tamaño reducido y la ausencia de benchmarks estándar.
- Idiomas no declarados; el tokenizador podado a 343 tokens limita severamente la cobertura léxica.
- Contexto no documentado; la longitud máxima de secuencia es desconocida y probablemente corta.
- Sin pipeline declarado en Hugging Face, por lo que la integración requiere código propio.
- Las cifras de rendimiento proceden de la evaluación interna del autor y no han sido replicadas de forma independiente.
- El aprendizaje adaptativo autónomo puede introducir deriva si el conjunto reservado no es representativo; el propio autor reporta reversión de actualizaciones, lo que indica inestabilidad durante el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/11-47/AS.5
- Repositorio del autor: https://huggingface.co/11-47
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
