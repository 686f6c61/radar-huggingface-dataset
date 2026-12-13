# joebos/Second-1.1-0.8B

## Resumen

Second-1.1-0.8B es un modelo de lenguaje especializado en la generacion de comentarios de ajedrez en lenguaje natural, desarrollado por el usuario joebos y publicado en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, con 752.393.024 parametros totales y un tamano de repositorio de 3.5 GB. Su proposito es convertir las evaluaciones y lineas optimas calculadas por Stockfish en explicaciones de 2 a 4 frases en ingles llano, de modo que el motor de ajedrez aporta los hechos verificados y el modelo se limita a verbalizarlos.

El modelo esta pensado para ejecutarse en el navegador o en hardware modesto: la cuantizacion Q4_K_M ocupa aproximadamente 508 MB, lo que permite integrarlo en una extension de Chrome/Edge para el repaso de partidas. Su entrenamiento emplea tecnicas de aprendizaje por refuerzo con recompensas verificables (GRPO y DAPO), lo que resulta coherente con un dominio donde la correccion de la evaluacion puede comprobarse de forma objetiva contra Stockfish.

La relevancia actual del modelo reside en su enfoque acotado y verificable: en lugar de competir en capacidades generales, resuelve una tarea concreta (el comentario post-partida) con un coste computacional minimo y una licencia permisiva Apache 2.0. La model card declara un uso estrictamente orientado al analisis posterior a la partida y al estudio, con bloqueo explicito durante partidas en vivo y puzles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 1024`) |
| Tipos de cuantizacion | GGUF, con Q4_K_M disponible (aproximadamente 508 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo `Second-1.1-0.8B-GGUF`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen/Qwen3.5-0.8B, identificado con la arquitectura `qwen3_5_text` en los tags de Hugging Face. No se trata de una arquitectura MoE ni hibrida: es un modelo denso de aproximadamente 0,75 mil millones de parametros. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset de ajuste, aunque menciona el dataset `joebos/second-chess-bench-1.1` como material de evaluacion y de refuerzo.

La innovacion tecnica destacable es el uso de aprendizaje por refuerzo con recompensas verificables: los tags indican GRPO y DAPO, tecnicas que optimizan el modelo contra una funcion de recompensa comprobable. En este caso, la verificabilidad proviene de Stockfish, que calcula la evaluacion y las mejores lineas; el modelo aprende a producir comentarios que respetan esos hechos y que ademas cumplen restricciones de formato, como la longitud en banda objetivo (2 a 4 frases) y la precision del veredicto. La model card menciona un template de prompt estructurado y no-thinking, documentado en el repositorio de GitHub.

## Capacidades

- Generacion de texto en ingles orientada a comentarios de ajedrez: transforma evaluaciones y lineas de Stockfish en explicaciones de 2 a 4 frases.
- Razonamiento sobre posiciones de ajedrez a partir de hechos verificados externamente, no de calculo propio del motor.
- Formato de salida controlado: la evaluacion reporta un 100,0% de longitudes dentro de la banda objetivo.
- Precision de veredicto elevada (99,48% en el testset congelado de 320 items).
- Ejecucion local en navegador mediante `wllama` y en `llama.cpp` con cuantizacion Q4_K_M.
- Integracion como servicio de generacion de texto en pipelines de `transformers`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es de una sola pasada de verbalizacion.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: no dispone de vision, audio ni modo de razonamiento extendido; el template es explicitamente no-thinking.

## Casos de uso

- Repaso de partidas en el navegador: la extension de Chrome/Edge usa el modelo cuantizado (aproximadamente 508 MB en Q4_K_M) para generar comentarios post-partida sin enviar datos a un servidor, lo que encaja con el requisito de privacidad y de ejecucion local.
- Analisis post-partida en plataformas de ajedrez: dado un volcado de evaluaciones de Stockfish, el modelo produce explicaciones legibles para jugadores aficionados, sustituyendo la lectura de variantes por lenguaje natural.
- Estudio guiado de errores: el modelo puede describir por que una jugada fue imprecisa o un error, apoyandose en la evaluacion verificada y manteniendo la respuesta en 2 a 4 frases para no saturar al usuario.
- Herramientas educativas de ajedrez: integrado en una interfaz de entrenamiento, permite generar feedback inmediato sobre posiciones concretas con bajo coste de inferencia en CPU.
- Despliegue en entornos con recursos limitados: al caber en cuantizacion Q4_K_M en menos de 1 GB, puede ejecutarse en portatiles sin GPU dedicada mediante `llama.cpp` u Ollama.
- Prototipado de asistentes de dominio acotado: sirve como referencia de como combinar un motor determinista (Stockfish) con un LLM pequeno para verbalizar resultados, patron reutilizable en otros dominios con recompensas verificables.
- Evaluacion comparativa de modelos pequenos: el testset congelado `testset-1.1` y el rubric deevaluacion permiten medir variantes del modelo (por ejemplo, frente a `Second-1.1-2B`) en tareas de comentario factual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el testset congelado `testset-1.1` (320 items, Reward v3):

| Metrica | Resultado |
|---|---|
| Hard-Fail Rate | 2,81% (9 / 320) |
| Mean Reward | 0,9519 |
| Verdict Accuracy | 99,48% |
| Length in Target Band | 100,0% |
| Debiased Rubric (gemini-3.8-flash) | 3,54 / 5,0 |
| Comparacion rubric frente a Second-1.1-2B | 119W–122L–79T (49,53% LC-WR) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 508 MB con cuantizacion Q4_K_M; en precision completa (safetensors) el repositorio ocupa 3,5 GB, por lo que se recomienda al menos 4 GB de memoria.
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU consumer con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050 en adelante) es suficiente para el modelo cuantizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con la cuantizacion Q4_K_M; tambien puede ejecutarse en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), `wllama` para navegador, `transformers` con safetensors; Ollama y vLLM no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el ejemplo de ejecucion usa `--temp 0.0` y contexto de 1024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-0.8B | 752 M | no disponible | Comentario de ajedrez con recompensas verificables | Apache 2.0 | Hugging Face, GGUF, extension de navegador |
| Second-1.1-2B | no disponible | no disponible | Misma tarea, mayor tamano | no disponible | Referenciado en la model card como comparador |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | Modelo base generalista | no disponible | Hugging Face |

La comparativa con modelos de la misma categoria (LLM pequenos especializados en verbalizacion de analisis de ajedrez) es limitada: la informacion disponible solo permite contrastar con la variante Second-1.1-2B del mismo autor y con el modelo base Qwen3.5-0.8B. No se dispone de datos de rendimiento del modelo base ni de la variante de 2B en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado para comentar ajedrez a partir de hechos de Stockfish; su uso como modelo generalista no esta respaldado por la model card.
- Idioma unico: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Dependencia de un motor externo: la correccion del comentario depende de que Stockfish aporte la evaluacion y las lineas; el modelo no calcula ajedrez por si mismo.
- Riesgo de alucinacion: aunque el entrenamiento con recompensas verificables reduce errores factuales, el Hard-Fail Rate del 2,81% indica que una fraccion de salidas no supera las comprobaciones de calidad.
- Uso restringido por diseno: la extension falla de forma cerrada durante partidas en vivo y puzles, y la model card declara que el modelo es solo para revision post-partida y estudio; usarlo para asistencia en vivo puede contravenir las normas de las plataformas de ajedrez.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B y de las dependencias (Stockfish tiene su propia licencia GPL).
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible.
- Contexto no documentado: la longitud maxima de contexto no se especifica; el ejemplo usa 1024 tokens, lo que limita entradas largas.
- Fecha de publicacion futura en los metadatos (2026), lo que puede indicar datos de catalogo poco fiables; conviene verificar el repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-0.8B
- GGUF cuantizado: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina del proyecto: https://kleinebossie.github.io/second
- Codigo fuente y reportes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluacion del modelo: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-0.8B.md
- Logica de bloqueo en partidas en vivo: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
