# findawebguy/3-2-1-compact-bge-m3

## Resumen

3-2-1-compact-bge-m3 es una cabeza clasificadora de aproximadamente 3 millones de parámetros que se acopla al modelo de embeddings BGE-M3 (BAAI) para etiquetar automáticamente cada turno de una sesión de agente. Desarrollada por el usuario findawebguy dentro del proyecto 3-2-1-compact, su función es permitir que una sesión de agente se compacte por código, sin necesidad de ejecutar un modelo de lenguaje en tiempo de inferencia.

La pieza clave es que reutiliza las representaciones densas de 1024 dimensiones que ya genera BGE-M3, de modo que si un agente ya emplea BGE-M3 para memoria o búsqueda, la única incorporación es esta cabeza de 12 MB en formato ONNX. El modelo se entrenó con 3.606 sesiones públicas de agentes de programación (OpenHands, Codex y otros con subagentes) y etiquetas generadas por un profesor de pesos abiertos (Inkling-2-Mini).

Su relevancia actual radica en el auge de los agentes de código de múltiples pasos, donde la gestión del contexto es un cuello de botella: esta cabeza ofrece una alternativa ligera, determinista y ejecutable en CPU (milisegundos por sesión) frente a resumir con un LLM.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza clasificadora sobre embeddings BGE-M3 (entrada: embedding de 1024 dimensiones + 10 características de código; salida: 8 logits de etiqueta y 1 logit de "keep") |
| Parámetros totales | ~3 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los turnos se recortan a 6.000 caracteres antes de embeber; si exceden el contexto del embedder se recortan en pasos del 25 %) |
| Tipos de cuantización | Entrenada con vectores F16; validada con Q8_0 (coseno por turno >= 0.9941, macro-F1 -0.001, 0,96 % de etiquetas cambiadas). Bits inferiores no probados y rechazados salvo que superen la comprobación de huella |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`head.onnx`) más `head.json` con metadatos de uso |

## Arquitectura y entrenamiento

La cabeza es un clasificador pequeño que opera sobre la salida del embedder, no sobre texto. Para cada turno de la sesión toma el vector denso de 1024 dimensiones producido por BGE-M3 más 10 características de código, y devuelve 8 logits de etiqueta y un logit de "keep" (conservar el turno). El archivo `head.json` fija los parámetros de uso: prefijo de documento y de consulta vacíos, anchura de vector 1024, recorte de turnos a 6.000 caracteres, huella y umbral de verificación 0.995, y umbral de keep -0.85. La inferencia corre en CPU con un solo hilo en unos pocos milisegundos por sesión.

El entrenamiento emplea 3.606 sesiones públicas de agentes: sesiones de programación OpenHands de `nvidia/SWE-Hero-openhands-trajectories` (CC-BY-4.0), sesiones de agentes de código con traspasos a subagentes de `GOAT-AI/gatcv6` (Apache-2.0) y sesiones de Codex con subagentes de `cogito233/subagent-study-data` (CC-BY-4.0). Las etiquetas por turno provienen de un profesor de pesos abiertos (Inkling-2-Mini) ejecutado offline; no se usaron sesiones privadas ni de usuarios. Cada turno se embebió con BGE-M3 usando vectores de un GGUF F16 servido por llama.cpp (el mismo archivo que distribuye Ollama como `bge-m3`), solo vectores densos. Se entrenaron tres semillas y este archivo corresponde a la semilla 0, elegida por puntuación de validación. La cabeza es bidireccional y se entrenó con sesiones completas, aunque en producción ve sesiones en curso.

## Capacidades

- Etiquetado por turno de sesiones de agente a partir del embedding de BGE-M3, con 8 etiquetas y una decisión de conservar o descartar cada turno.
- Compactación de contexto dirigida por código, sin LLM en tiempo de ejecución.
- Verificación de compatibilidad del embedder: embebe una frase fija y la compara con el vector de entrenamiento; rechaza cualquier embedder con coseno inferior a 0.995.
- Integración con endpoints compatibles con OpenAI de embeddings; probado con `llama-server --embedding` de llama.cpp.
- API de Python (`compact321.Compactor`), servidor HTTP (`compact321-server`) y herramienta de diagnóstico (`compact321-doctor`).
- Soporte de múltiples motores de agente: sesiones OpenHands, Codex y otros con subagentes.
- Sin capacidades de generación de texto, visión, audio ni tool calling: es exclusivamente un clasificador.

## Casos de uso

- Compactación de sesiones de agentes de código: el clasificador etiqueta cada turno y el código decide qué conservar según el presupuesto de caracteres (`budget_chars=40_000`), evitando el coste y la latencia de un LLM resumidor.
- Agentes con memoria o búsqueda ya basados en BGE-M3: si el agente ya sirve BGE-M3, la única adición es esta cabeza de 12 MB, sin duplicar el modelo de embeddings.
- Pipelines de CI/CD para agentes autónomos: la inferencia en CPU con un hilo y milisegundos por sesión permite compactar en entornos sin GPU.
- Sistemas con presupuesto de contexto ajustado: los umbrales calibrados (keep en -0.85) mantienen el mismo tamaño de compactación que la cabeza por defecto, útil para controlar costes de tokens en producción.
- Despliegue en servidor HTTP compartido: `compact321-server` expone la compactación como servicio para varios agentes, con `compact321-doctor` comprobando la compatibilidad del embedder.
- Análisis offline de trazas de agentes: clasificar turnos de sesiones históricas para estudiar qué información se conserva o descarta en compactaciones.
- Entornos con modelos cuantizados: funciona con copias Q8_0 de BGE-M3 (macro-F1 -0.001), adecuado para despliegues con memoria limitada.

## Benchmarks y rendimiento

Precisión de la cabeza frente a las etiquetas del profesor en 80 sesiones reservadas (6.453 turnos etiquetados; media de 3 semillas). Las cuatro cabezas se entrenaron igual:

| Cabeza | Macro-F1 | Precisión de etiqueta | Precisión de keep |
|---|---|---|---|
| embeddinggemma-2 (cabeza por defecto) | 0.742 | 75,5 % | 77,5 % |
| nomic-embed-text v1.5 | 0.740 | 75,5 % | 77,6 % |
| Qwen3-Embedding-0.6B | 0.743 | 75,3 % | 77,4 % |
| BGE-M3 | 0.743 | 75,1 % | 78,0 % |

Este archivo (semilla 0): macro-F1 0.744, precisión de etiqueta 75,3 %, precisión de keep 78,0 %.

Compactación en el conjunto de ajuste KeepSake (43 sesiones públicas, separadas de las de test; respuestas evaluadas por un lector y juez local fijo), con esta cabeza frente a la cabeza por defecto:

| | Respuestas @20 % | Respuestas @10 % | Hechos conservados @20 % | Hechos conservados @10 % |
|---|---|---|---|---|
| esta cabeza | 79,7 | 70,2 | 95,9 | 88,9 |
| cabeza embeddinggemma-2 | 78,3 | 66,7 | 95,9 | 90,4 |

Las diferencias están dentro del ruido (comparación por pares por sesión, intervalos de confianza al 95 % que incluyen cero).

## Requisitos de hardware

- VRAM: la cabeza es de ~3 millones de parámetros (12 MB en ONNX) y corre en CPU; no requiere GPU. El modelo BGE-M3 al que se acopla sí necesita recursos propios (no detallados en la información disponible).
- GPU recomendadas: no aplica para la cabeza; el embedder BGE-M3 se sirve con llama.cpp y puede ejecutarse en CPU o en GPU consumer.
- Cabe en GPU consumer: sí, aunque la cabeza está pensada para CPU (un hilo, milisegundos por sesión).
- Opciones de despliegue: llama.cpp (`llama-server --embedding`, con GGUF F16 o Q8_0 de BGE-M3), servidor HTTP propio (`compact321-server`) y API de Python (`compact321`). Ollama (`ollama pull bge-m3`) no está probado a través del paquete: su endpoint recorta turnos demasiado largos por su cuenta en lugar de reportarlos, lo que altera el recorte respecto al entrenamiento.
- Latencia y throughput: unos pocos milisegundos por sesión en CPU con un hilo; no se han publicado cifras de throughput más detalladas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3-2-1-compact-bge-m3 (esta cabeza) | ~3 M | no aplica (turnos a 6.000 caracteres) | 0.744 (semilla 0) | Apache-2.0 | Hugging Face (ONNX) |
| Cabeza embeddinggemma-2 (por defecto del proyecto) | ~3 M | no aplica | 0.742 | Apache-2.0 | Hugging Face |
| Cabeza nomic-embed-text v1.5 | ~3 M | no aplica | 0.740 | Apache-2.0 | Hugging Face |
| Cabeza Qwen3-Embedding-0.6B | ~3 M | no aplica | 0.743 | Apache-2.0 | Hugging Face |

Las cuatro cabezas comparten arquitectura, datos y ajustes de entrenamiento; solo cambia el embedder subyacente. La comparativa con modelos de compactación basados en LLM no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con BGE-M3: la cabeza lee vectores de BGE-M3 y no opera con ningún otro modelo de embeddings.
- Dominio restringido: entrenada con sesiones de agentes de código (OpenHands, Codex y otros con subagentes); el rendimiento fuera de ese dominio no está validado.
- Sesiones en curso: la cabeza es bidireccional y se entrenó con sesiones completas, pero en producción ve sesiones incompletas.
- Las etiquetas de "findings" son las más débiles del conjunto.
- Riesgo de alucinación: no aplica directamente al no generar texto, pero una clasificación errónea puede descartar información relevante de la sesión.
- Restricciones de licencia: Apache-2.0 para la cabeza y sus archivos; los datos de entrenamiento tienen licencias CC-BY-4.0 y Apache-2.0 que exigen atribución; BGE-M3 es MIT y se usa sin redistribuirse.
- Cuantizaciones inferiores a Q8_0 no probadas y rechazadas por la comprobación de huella salvo que la superen.
- Ollama no probado a través del paquete: su endpoint recorta turnos largos de forma distinta a la del entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente (creado en diciembre de 2026), sin adopción pública demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/findawebguy/3-2-1-compact-bge-m3
- Repositorio raíz del proyecto: https://huggingface.co/findawebguy/3-2-1-compact
- Modelo base BGE-M3: https://huggingface.co/BAAI/bge-m3
- Dataset SWE-Hero OpenHands trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset gatcv6: https://huggingface.co/datasets/GOAT-AI/gatcv6
- Dataset subagent-study-data: https://huggingface.co/datasets/cogito233/subagent-study-data
