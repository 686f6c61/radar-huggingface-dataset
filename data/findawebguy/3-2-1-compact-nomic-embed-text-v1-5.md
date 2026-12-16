# findawebguy/3-2-1-compact-nomic-embed-text-v1.5

## Resumen

3-2-1-compact-nomic-embed-text-v1.5 es una cabeza clasificadora de aproximadamente 3 millones de parámetros entrenada sobre los embeddings de nomic-embed-text v1.5. La desarrolla el usuario findawebguy y forma parte del proyecto 3-2-1-compact, cuyo objetivo es etiquetar cada turno de una sesión de agente a partir de su embedding para que la compactación del contexto se pueda ejecutar por código, sin necesidad de un modelo generativo en tiempo de ejecución.

El modelo resuelve un problema concreto de los agentes de programación: decidir qué turnos de una sesión larga deben conservarse y cuáles pueden descartarse cuando se acerca el límite de contexto. En lugar de invocar un LLM para resumir o seleccionar, la cabeza produce 8 logits de etiqueta y un logit de "keep" a partir del embedding de 768 dimensiones del turno más 10 características de código. Es relevante porque reduce el coste y la latencia de la compactación a milisegundos en CPU y un solo hilo, y porque reutiliza un embedder que el agente ya suele tener desplegado para memoria o búsqueda.

La cabeza se distribuye en formato ONNX (12 MB) y requiere nomic-embed-text v1.5 servido tras un endpoint de embeddings compatible con OpenAI. Está entrenada y evaluada únicamente en inglés y sobre sesiones de agentes de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza clasificadora (MLP) sobre embeddings de nomic-embed-text v1.5; entrada de 768 dimensiones + 10 características de código |
| Parametros totales | ~3 millones (cabeza); el embedder base no se redistribuye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Depende del embedder base; los turnos se recortan a 6.000 caracteres antes de embeber, con recorte en pasos del 25 % hasta que encajan |
| Tipos de cuantizacion | F16 (entrenamiento y referencia) y Q8_0 validados; bits inferiores no probados y rechazados salvo que pasen la comprobación de huella |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`head.onnx`) + `head.json` con metadatos |

## Arquitectura y entrenamiento

La cabeza es un clasificador pequeño que toma el vector de 768 dimensiones producido por nomic-embed-text v1.5 para cada turno, junto con 10 características de código, y devuelve 8 logits de etiqueta más un logit de keep. El paquete incluye un mecanismo de verificación: antes de usarse, embebe una frase fija y compara el vector con el que se usó en entrenamiento; si la similitud coseno baja de 0,995, rechaza el embedder, de modo que no se puede usar por error otro modelo o una copia muy cuantizada. El umbral de keep es -1,16, calibrado para conservar la misma proporción de turnos que la cabeza por defecto (umbral -1,0).

El entrenamiento usó 3.606 sesiones públicas de agentes: sesiones de programación OpenHands de nvidia/SWE-Hero-openhands-trajectories (CC-BY-4.0), sesiones con subagentes de GOAT-AI/gatcv6 (Apache-2.0) y sesiones Codex con subagentes de cogito233/subagent-study-data (CC-BY-4.0). Las etiquetas por turno provienen de un profesor de pesos abiertos (Inkling-2-Mini, Apache-2.0) ejecutado offline; no se usaron sesiones privadas ni de usuarios. Cada turno se embebió con nomic-embed-text v1.5 y se entrenaron tres semillas, seleccionando la semilla 1 por puntuación de validación. Los vectores F16 de Ollama y de llama.cpp son intercambiables (coseno por turno >= 0,9999, 0,27 % de etiquetas cambian y las puntuaciones de test son iguales).

## Capacidades

- Clasificación por turno de sesiones de agente: 8 etiquetas de contenido más una decisión binaria de keep.
- Compactación de contexto dirigida por código, sin LLM en tiempo de ejecución.
- Integración con agentes que ya usan nomic-embed-text v1.5 para memoria o búsqueda, compartiendo el mismo embedder.
- Detección de deriva del embedder mediante huella coseno (umbral 0,995).
- Funciona en CPU, un hilo, con latencia de pocos milisegundos por sesión.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso por sí mismo.
- Solo inglés y solo dominio de agentes de programación.

## Casos de uso

- Compactación de sesiones de agentes de programación: el agente embebe cada turno con nomic-embed-text v1.5 y la cabeza decide qué turnos conservar cuando el contexto se acerca al límite, reduciendo el coste frente a resumir con un LLM.
- Agentes con subagentes y hand-offs: las sesiones de GOAT-AI/gatcv6 y cogito233/subagent-study-data están representadas en el entrenamiento, por lo que la cabeza reconoce turnos de delegación y resultados intermedios.
- Memoria y búsqueda en agentes existentes: si el agente ya sirve nomic-embed-text v1.5 para recuperación, solo hay que añadir la cabeza de 12 MB y no duplicar el embedder.
- Servidores HTTP de compactación: `compact321-server` expone la compactación como servicio con `--embedder` apuntando a un endpoint compatible con OpenAI, útil en despliegues multiagente.
- Diagnóstico de despliegue: `compact321-doctor` comprueba si un servidor en marcha pasa la verificación de huella antes de enviar tráfico real.
- Filtrado previo de trazas: clasificar turnos de sesiones ya registradas para decidir qué partes de una trayectoria larga se indexan o se archivan.
- Entornos con recursos limitados: la inferencia en CPU de un solo hilo permite compactar en máquinas sin GPU, donde no sería viable un LLM juez.

## Benchmarks y rendimiento

Precisión de la cabeza frente a las etiquetas del profesor en 80 sesiones retenidas (6.453 turnos etiquetados; media de 3 semillas). Las cuatro cabezas se entrenaron igual:

| Cabeza | Macro-F1 | Precisión de etiqueta | Precisión de keep |
|---|---|---|---|
| embeddinggemma-2 (cabeza por defecto) | 0,742 | 75,5 % | 77,5 % |
| nomic-embed-text v1.5 | 0,740 | 75,5 % | 77,6 % |
| Qwen3-Embedding-0.6B | 0,743 | 75,3 % | 77,4 % |
| BGE-M3 | 0,743 | 75,1 % | 78,0 % |

Este archivo (semilla 1): macro-F1 0,745, precisión de etiqueta 76,0 %, precisión de keep 77,9 %.

Compactación en el conjunto de ajuste KeepSake (43 sesiones públicas, separadas de las de test; respuestas evaluadas por un lector y un juez locales fijos), 3-2-1 con esta cabeza frente a la cabeza por defecto:

| | Respuestas @20 % | Respuestas @10 % | Hechos conservados @20 % | Hechos conservados @10 % |
|---|---|---|---|---|
| esta cabeza | 78,7 | 68,8 | 96,7 | 90,9 |
| cabeza embeddinggemma-2 | 78,3 | 66,7 | 95,9 | 90,4 |

Las diferencias están dentro del ruido (comparación por pares por sesión, intervalos de confianza del 95 % que incluyen cero).

Cuantización: con una copia Q8_0 del embedder (80 sesiones de test), el coseno por turno frente a los vectores de entrenamiento es al menos 0,9962, la huella 0,9984, el macro-F1 baja 0,002 y cambia el 1,70 % de las etiquetas. F16 y Q8_0 funcionan; bits inferiores no se han probado y se rechazan salvo que pasen la comprobación.

## Requisitos de hardware

- VRAM: no requiere GPU; la cabeza es ONNX de 12 MB y se ejecuta en CPU con un hilo.
- El embedder nomic-embed-text v1.5 sí conviene servirlo en GPU o CPU según volumen; con llama.cpp `llama-server --embedding` basta una configuración como `-c 8192 -b 2048 -ub 2048 -np 4`.
- Cabe en cualquier equipo consumer: la cabeza ocupa 12 MB y el embedder base ronda los 137 millones de parámetros en F16, apto para tarjetas RTX 3060 o superiores y también para CPU.
- Opciones de despliegue: llama.cpp (`llama-server --embedding`), Ollama (`ollama pull nomic-embed-text`, aunque el paquete aún no lo ha probado y su endpoint recorta turnos demasiado largos de forma distinta al entrenamiento), servidor HTTP propio (`compact321-server`) y API Python (`compact321.Compactor`).
- Latencia: pocos milisegundos por sesión en CPU con un hilo para la cabeza; el coste dominante es el embedding de los turnos.
- Verificación: `compact321-doctor --head nomic-embed-text-v1.5` comprueba que el servidor en marcha pasa la comprobación de huella.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3-2-1-compact-nomic-embed-text-v1.5 | ~3 M (cabeza) + embedder 137 M | según embedder; turnos a 6.000 caracteres | 0,745 (semilla 1) | Apache-2.0 | ONNX en HF |
| 3-2-1-compact con cabeza embeddinggemma-2 | ~3 M (cabeza) + embedder | según embedder | 0,742 | Apache-2.0 | HF |
| 3-2-1-compact con cabeza Qwen3-Embedding-0.6B | ~3 M (cabeza) + embedder 0,6 B | según embedder | 0,743 | Apache-2.0 | HF |
| 3-2-1-compact con cabeza BGE-M3 | ~3 M (cabeza) + embedder | según embedder | 0,743 | Apache-2.0 | HF |

Las cuatro cabezas son variantes del mismo proyecto entrenadas con los mismos datos y ajustes; la diferencia práctica es qué embedder ya tiene desplegado el agente.

## Limitaciones y advertencias

- Solo funciona con nomic-embed-text v1.5: la cabeza lee sus vectores y no es compatible con ningún otro modelo.
- Dominio restringido a sesiones de agentes de programación (OpenHands, Codex y otros arneses con subagentes); el rendimiento fuera de ese dominio no está validado.
- Sesiones en curso: la cabeza es bidireccional y se entrenó con sesiones completas, pero en tiempo de ejecución ve una sesión en progreso.
- Las conclusiones o hallazgos son la etiqueta más débil del conjunto de etiquetas.
- Solo inglés.
- El endpoint de Ollama aún no está probado con el paquete y recorta los turnos demasiado largos de forma distinta al entrenamiento.
- Cuantizaciones por debajo de Q8_0 no están probadas y se rechazan salvo que superen la comprobación de huella (coseno 0,995).
- El embedder base no se redistribuye; hay que desplegarlo aparte (Apache-2.0).
- Las diferencias de compactación frente a la cabeza por defecto están dentro del ruido estadístico, así que no hay una ventaja medible clara más allá de compartir embedder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/findawebguy/3-2-1-compact-nomic-embed-text-v1.5
- Repositorio raíz del proyecto: https://huggingface.co/findawebguy/3-2-1-compact
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- GGUF del modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF
- Dataset nvidia/SWE-Hero-openhands-trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset GOAT-AI/gatcv6: https://huggingface.co/datasets/GOAT-AI/gatcv6
- Dataset cogito233/subagent-study-data: https://huggingface.co/datasets/cogito233/subagent-study-data
