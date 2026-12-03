# kaisers/Inkling-2-Mini-Pi-Tuned-LoRA

## Resumen

Inkling-2-Mini-Pi-Tuned-LoRA es un adaptador LoRA de rango 16 desarrollado por el usuario kaisers sobre el modelo base thinkingmachines/Inkling-2-Mini, de Thinking Machines Lab. El adaptador está especializado en codificación agéntica eficiente en tokens dentro de Pi, el entorno de agentes de código abierto de Earendil Works, y está pensado para ejecutarse localmente en Apple Silicon mediante MLX. El repositorio contiene únicamente el adaptador autónomo (identificado como s034), no los pesos completos del modelo base.

La propuesta de valor es concreta: según la model card, en Pi 1.6.0 el adaptador s034 igualó la tasa de resolución SWE del modelo base original (47,1 % de pass rate) generando un 16,5 % menos de tokens de salida por intento. El entrenamiento combinó autodestilación a partir de las soluciones verificadas más cortas del propio modelo, ejemplos de replay de una versión bilingüe previa, GRPO matemático y 34 actualizaciones de SWE-GRPO en Pi, con tests ocultos como señal de recompensa.

Se trata de un lanzamiento experimental y comunitario, con licencia Apache 2.0 heredada del modelo base, orientado a un nicho muy específico: desarrolladores que quieran un agente de código local, económico en tokens y ejecutable en un Mac. No es un modelo de propósito general ni sustituye al base para tareas fuera del flujo de Pi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre el transformer del modelo base Inkling-2-Mini; no se detalla la arquitectura interna del base |
| Parámetros totales | No disponible (adaptador LoRA; el repo pesa 0,1 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador se publica en safetensors PEFT y en formato omlx; el base recomendado para ejecución es oQ4e (MLX, ~16,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y export omlx para MLX; el base en MLX oQ4e |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre thinkingmachines/Inkling-2-Mini. El entrenamiento se articuló en varias fases: primero, autodestilación a partir de las soluciones verificadas más cortas generadas por el propio modelo, mezcladas con 100 ejemplos de replay procedentes de una preview bilingüe anterior. Después se aplicó GRPO matemático usando prompts de DAPO-Math-17k con soluciones generadas y verificadas por el modelo, y finalmente 34 actualizaciones de SWE-GRPO dentro de Pi, donde los tests ocultos del repositorio puntuaban las correcciones.

La innovación principal no está en la arquitectura sino en el objetivo de entrenamiento: reducir la longitud de las respuestas sin degradar la tasa de acierto en tareas SWE. El benchmark pareado cubrió 103 tareas retenidas con dos intentos por tarea, y se reportaron mejoras modestas en matemáticas, ciencia y HumanEval+ fuera del conjunto de entrenamiento. El adaptador s034 es anterior al fine-tune húngaro supervisado con DeepSeek que se menciona en la model card. El runtime recomendado, oMLX, aporta caché de prefijo de prompt para reutilizar contexto entre peticiones, aunque sus ganancias se midieron por separado de las del adaptador.

## Capacidades

- Generación de código y resolución de issues en repositorios (flujo SWE) dentro del entorno Pi.
- Razonamiento conciso y eficiente en tokens, con menos tokens de salida por intento que el base.
- Razonamiento matemático, reforzado mediante GRPO con DAPO-Math-17k.
- Uso de herramientas (tool calling) en el formato propio de Pi, que fue el usado tanto en entrenamiento como en evaluación.
- Flujos agénticos multi-paso: el adaptador está pensado para el bucle de agente de Pi, con definiciones de herramientas e historial de conversación.
- Búsqueda web mediante la extensión de Pi (SearXNG), recomendada para preguntas factuales y respuestas que requieran citas.
- Capacidades multilingües limitadas: el modelo declara únicamente inglés, aunque los ejemplos de replay provienen de un mix bilingüe previo.
- Ejecución local en Apple Silicon mediante MLX y oMLX.

## Casos de uso

- Resolución automática de issues en repositorios: el adaptador se entrenó con tests ocultos como recompensa, por lo que encaja en pipelines donde el agente debe proponer parches que pasen la suite de pruebas del proyecto dentro de Pi.
- Agente de código local en un Mac: con el base oQ4e (~16,9 GB) y el adaptador omlx, un desarrollador puede ejecutar el bucle completo de Pi sin depender de la nube, útil por privacidad del código.
- Reducción de coste por tarea en entornos agénticos: al generar un 16,5 % menos de tokens con la misma tasa de acierto SWE, es adecuado para flujos con muchas iteraciones donde el coste dominante son los tokens de salida.
- Refactorizaciones y correcciones guiadas por tests: el modelo responde bien cuando la señal de éxito es verificable (tests, compilación), que es exactamente el régimen con el que se entrenó.
- Asistencia matemática y de razonamiento en local: el GRPO matemático aporta mejoras modestas en matemáticas retenidas, aprovechables en cuadernos o scripts de cálculo con verificación.
- Preguntas factuales con búsqueda: combinado con la extensión de búsqueda de Pi, sirve para consultas que requieren fuentes y citas, compensando la limitación de conocimiento del modelo compacto.
- Evaluación e investigación de métodos de autodestilación y GRPO: el repositorio documenta el pipeline y los resultados, lo que lo hace útil como referencia reproducible para estudiar eficiencia de tokens en agentes de código.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| SWE pass rate (Pi 1.6.0, 103 tareas retenidas, 2 intentos) | 47,1 % | Igual que el modelo base original |
| Tokens de salida por intento | −16,5 % frente al base | Misma tasa de acierto SWE |
| Matemáticas retenidas | Ganancia modesta | No se detalla la métrica exacta |
| Ciencia retenida | Ganancia modesta | No se detalla la métrica exacta |
| HumanEval+ | Ganancia modesta | No se detalla la métrica exacta |

No se han publicado en la información disponible cifras absolutas de MMLU, GSM8K ni HumanEval+ para el adaptador, solo la descripción cualitativa de mejoras modestas.

## Requisitos de hardware

- VRAM/unificada estimada: el base oQ4e ocupa unos 16,9 GB, por lo que se necesita un Mac con al menos 24 GB de memoria unificada para dejar margen al sistema y al contexto; 32 GB o más es lo recomendable.
- GPU recomendadas: Apple Silicon (la model card cita resultados en un M2 Max); no se documentan requisitos para GPU NVIDIA ni CUDA.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con memoria unificada suficiente; no hay datos para RTX 4090 u otras GPU de consumo en formato MLX.
- Opciones de despliegue: MLX con oMLX (runtime recomendado), Pi como entorno de agente, y export PEFT estándar para el checkpoint original de Inkling; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Software necesario: macOS 15 o superior, Node.js 22.19 o superior, `uv` y la CLI `hf` de Hugging Face.
- Latencia y throughput: no disponibles; la model card remite a los benchmarks de runtime del repositorio, medidos por separado de las ganancias del adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | SWE pass rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Pi-Tuned-LoRA (s034) | LoRA rank 16 sobre Inkling-2-Mini | No disponible (adaptador de 0,1 GB) | No disponible | 47,1 % en Pi 1.6.0, con −16,5 % de tokens | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini (base) | Modelo completo de Thinking Machines Lab | No disponible | No disponible | 47,1 % en Pi 1.6.0 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Uncensored-Pi-Tuned-MLX | Base sin censura + adaptador s034 | No disponible | No disponible | No disponible | Apache 2.0 (según repo) | Hugging Face, MLX |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere descargar el base thinkingmachines/Inkling-2-Mini (o el snapshot MLX correspondiente) para funcionar.
- Estado experimental: la propia model card indica que es un lanzamiento LoRA experimental y que es probable que haya más fine-tuning.
- Idiomas: solo declara inglés; el uso en castellano no está validado y probablemente degrade la calidad.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; el adaptador se entrenó con soluciones generadas por el propio modelo, lo que puede propagar sus errores.
- Alucinación: al ser un modelo compacto, la model card recomienda explícitamente la búsqueda web para información reciente, hechos de nicho y respuestas que necesiten citas.
- Dependencia del entorno: el formato de herramientas y el flujo de entrenamiento son los de Pi 1.6.0; fuera de ese entorno los beneficios de eficiencia y la tasa de acierto podrían no reproducirse.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento (DAPO-Math-17k, Aya, NVIDIA Open-SWE-Traces) antes de un despliegue en producción.
- Plataforma: el flujo documentado está atado a macOS 15+, Node.js 22.19+ y MLX; no hay guía para CUDA ni para servidores Linux.
- Madurez: 51 descargas y 0 likes en el momento de la consulta; es un artefacto comunitario sin validación externa amplia.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/kaisers/Inkling-2-Mini-Pi-Tuned-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release MLX completa sin censura: https://huggingface.co/kaisers/Inkling-2-Mini-Uncensored-Pi-Tuned-MLX
- Base MLX oQ4e: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Repositorio del proyecto: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi
- Documentación de evaluación: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi/blob/main/docs/evaluation.md
- Guía de runtime: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi/blob/main/docs/runtime.md
- Guía de búsqueda en Pi: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi/blob/main/docs/pi-search.md
- Benchmarks de runtime: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi/blob/main/RESULTS.md
- Entorno Pi: https://github.com/earendil-works/pi
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset NVIDIA Open-SWE-Traces: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
