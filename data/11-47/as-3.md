# 11-47/AS.3

## Resumen

Agent-1M-Adaptive (publicado en Hugging Face como `11-47/AS.3` por el usuario 11-47) es un modelo de lenguaje entrenado desde cero con un tamaño declarado de aproximadamente 950.208 parámetros. Su propósito es servir de banco de pruebas para el entrenamiento de agentes que razonan y ejecutan llamadas a funciones dentro de un bucle de herramientas, siguiendo un formato explícito de instrucción, etiquetas think, llamada a función, resultado de herramienta y respuesta final.

El modelo utiliza un tokenizador derivado de CodeGemma, podado a 343 tokens, con un fichero `vocab_map.json` que mapea los identificadores locales a los identificadores originales de CodeGemma. Dispone de un conjunto reducido de doce herramientas integradas (aritmética básica, ordenación, manipulación de cadenas y memoria simple) y está diseñado para ser ejecutado por un arnés externo que interpreta las llamadas y devuelve los resultados.

La relevancia de esta publicación es metodológica más que de rendimiento: documenta un proceso de aprendizaje adaptativo autónomo en el que el modelo genera sus propias trayectorias, las verifica y las incorpora como experiencia, con una política de rollback cuando la puntuación en el conjunto de validación empeora. Los resultados reportados son modestos (0.537 en la fase A y 0.553 tras el aprendizaje adaptativo), con una brecha muy marcada entre formulaciones vistas (0.993) y no vistas (0.113).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer entrenado desde cero; detalles de capas y atención no publicados) |
| Parametros totales | ~950.208 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (según la etiqueta `pytorch` del repositorio; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card indica que el modelo se ha entrenado desde cero, pero no detalla la arquitectura interna: no se especifica el número de capas, la dimensión del modelo, el número de cabezas de atención ni el esquema de posiciones. El tamaño de ~950.208 parámetros sitúa el modelo en el rango de los modelos experimentales de menos de un millón de parámetros, muy por debajo de cualquier LLM de uso general.

El entrenamiento se organiza en dos fases. La fase A produce una puntuación de 0.537 en el conjunto reservado (held-out). Sobre esa base se aplica un proceso de aprendizaje adaptativo autónomo que eleva la puntuación a 0.553. El mecanismo genera trayectorias propias, las verifica y las almacena en `experience.jsonl`, mientras que `adapt_log.jsonl` registra cada ronda. Las tareas de validación nunca se usan para entrenar y cualquier actualización que reduzca la puntuación held-out se revierte, lo que constituye una salvaguarda explícita contra el sobreajuste.

El tokenizador es CodeGemma podado a 343 tokens, con el mapeo en `vocab_map.json`. El formato de interacción es rígido: instrucción, etiquetas think, llamada a función, resultado de herramienta y así sucesivamente hasta la respuesta final. Las herramientas disponibles son add, sub, mul, max, min, sum, sort, reverse, upper, length, remember y recall, y las ejecuta un arnés externo, no el propio modelo.

## Capacidades

- Generación de texto limitada al formato de agente: instrucción, etiquetas think, llamada a función, resultado de herramienta y respuesta.
- Llamada a funciones (tool calling) sobre un conjunto cerrado de doce herramientas predefinidas.
- Razonamiento multi-paso dentro del bucle de herramientas, encadenando llamadas hasta producir una respuesta.
- Aritmética básica mediante herramientas externas (suma, resta, multiplicación, máximo, mínimo, suma de listas).
- Operaciones sobre listas y cadenas: ordenación, inversión, conversión a mayúsculas y cálculo de longitud.
- Memoria simple de tipo clave-valor mediante las herramientas remember y recall.
- Aprendizaje adaptativo autónomo: genera y verifica trayectorias propias que se incorporan como experiencia.
- Capacidades multilingües: no disponibles.
- Visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Investigación en aprendizaje autónomo de agentes: el modelo sirve como entorno controlado de menos de un millón de parámetros para estudiar cómo la generación y verificación de trayectorias propias afecta a la puntuación held-out, con registro completo en `adapt_log.jsonl` y `experience.jsonl`.
- Estudio de sobreajuste a formulaciones: la brecha entre 0.993 en formulaciones vistas y 0.113 en no vistas lo convierte en un caso práctico para analizar la generalización léxica en agentes pequeños.
- Validación de arneses de ejecución de herramientas: al tener un conjunto cerrado de doce funciones y un formato estricto, es adecuado para probar parsers, gestores de estado y bucles de ejecución antes de escalar a modelos mayores.
- Docencia y demostraciones: su tamaño reducido permite ejecutarlo en cualquier equipo y mostrar de forma tangible el ciclo instrucción, razonamiento, llamada a función y respuesta.
- Pruebas de políticas de rollback: el mecanismo que revierte actualizaciones cuando baja la puntuación held-out puede replicarse y evaluarse en pipelines de entrenamiento continuo.
- Experimentos de destilación de formato: útil para comprobar si un modelo mayor puede imitar el esquema de etiquetas think y llamadas a función generando datos sintéticos con este modelo como referencia.
- Análisis de tokenizadores podados: el mapeo de 343 tokens a CodeGemma permite estudiar el impacto de la poda de vocabulario en tareas de agente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuacion fase A (held-out) | 0.537 |
| Puntuacion tras aprendizaje adaptativo (held-out) | 0.553 |
| Puntuacion con formulaciones vistas | 0.993 |
| Puntuacion con formulaciones no vistas | 0.113 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son las únicas reportadas por el autor y corresponden a su propia métrica de evaluación sobre tareas held-out, sin que se especifique la composición exacta del conjunto ni la métrica empleada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de ~950.208 parámetros (aproximadamente 3,8 MB en FP32 y 1,9 MB en FP16, sin contar el tokenizador ni el arnés).
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o una iGPU moderna; también es viable en CPU.
- Cabe holgadamente en cualquier GPU de consumo, así como en dispositivos de borde y en entornos sin acelerador.
- Opciones de despliegue: PyTorch nativo es la vía natural; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no se especifica más allá de la etiqueta `pytorch`.
- Latencia y throughput: no disponibles; con este tamaño el cuello de botella será el arnés de ejecución de herramientas y el bucle de decodificación, no el cómputo del modelo.
- Requiere un arnés externo que interprete las llamadas a función y devuelva los resultados de herramienta; el modelo no ejecuta las herramientas por sí mismo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (agentes de menos de un millón de parámetros con tool calling y aprendizaje adaptativo). Los modelos de agente habituales, como Toolformer, Gorilla o los agentes basados en LLM de miles de millones de parámetros, no son comparables en tamaño ni en enfoque. Se indica "no disponible".

## Limitaciones y advertencias

- Rendimiento muy bajo en formulaciones no vistas (0.113), lo que indica una generalización léxica muy limitada y un fuerte sobreajuste a las frases de entrenamiento.
- La puntuación global tras el aprendizaje adaptativo (0.553) sigue siendo modesta y no se especifica la métrica ni el conjunto de evaluación.
- Conjunto de herramientas cerrado a doce funciones; no admite herramientas arbitrarias ni APIs externas.
- No se documentan idiomas soportados; el tokenizador derivado de CodeGemma sugiere un sesgo hacia inglés y código, pero no se confirma.
- No se especifica la licencia, por lo que no puede asumirse uso comercial sin consultar al autor.
- Riesgo de alucinación en las llamadas a función y en los resultados intermedios; el arnés debe validar y rechazar llamadas malformadas.
- No se detalla la arquitectura interna ni la longitud de contexto, lo que dificulta estimar el comportamiento en conversaciones largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- Las fechas de creación y actualización del repositorio (diciembre de 2026) deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/11-47/AS.3
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
