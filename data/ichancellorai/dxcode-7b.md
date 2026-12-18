# iChancellorAI/dxCode-7B

## Resumen

dxCode-7B es un modelo de agente de programación de 7.615.616.512 parámetros desarrollado por iChancellorAI, especializado en reparación automática de errores en repositorios reales mediante un bucle de ejecución de comandos, lectura de ficheros, edición de código y reejecución de tests. Se trata de un fine-tune de Qwen2.5-Coder-7B-Instruct (Apache-2.0) entrenado con reinforcement learning sobre el benchmark dxcode-mend, que premia una corrección solo cuando la suite de tests original pasa tras restaurar los tests.

El modelo destaca por su enfoque de entrenamiento orientado a resultados verificables (test outcomes) en lugar de imitación pura, y por publicar resultados con tamaños de muestra explícitos y caveats honestos. Incluye builds GGUF oficiales en 8 y 4 bits dentro del propio repositorio, lo que permite ejecución local en llama.cpp, Ollama y LM Studio. La licencia Apache-2.0 permite uso comercial y de investigación sin restricciones adicionales.

Es relevante porque cubre el nicho de agentes de reparación de código de 7B ejecutables en hardware de consumo, con linaje de entrenamiento limpio (sin salidas de modelos comerciales cerrados ni código privado) y una metodología de evaluación transparente, aunque sus métricas provienen de un benchmark propio y no son comparables con SWE-bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (ejemplo de uso con 8192 tokens en llama-server) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M oficiales; safetensors en precision completa |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parámetros. Sobre esa base se aplica un proceso de entrenamiento en dos fases: primero un bootstrap con rejection sampling usando como profesor el modelo abierto Qwen2.5-Coder-32B-Instruct, y después reinforcement learning sobre el benchmark dxcode-mend, donde la recompensa se concede únicamente cuando la suite de tests del proyecto pasa con los tests originales restaurados. El dataset de bootstrap creció de 400 a 2.449 tareas a lo largo del entrenamiento.

La innovación técnica principal es el bucle agente con feedback de ejecución real: el modelo emite una llamada a herramienta JSON por turno, ejecuta comandos, lee y edita ficheros y reejecuta tests, con un máximo de 10 pasos por tarea en la evaluación. No se emplearon salidas de modelos comerciales cerrados ni código privado en ninguna etapa. El checkpoint liberado fue seleccionado como el mejor de 11 checkpoints sobre una muestra fija de 90 tareas, por lo que su puntuación de entrenamiento es optimista.

## Capacidades

- Generación de texto y código en inglés y en lenguajes de programación.
- Reparación de errores en repositorios reales mediante bucle de agente multi-paso (ejecutar comandos, leer ficheros, editar código, reejecutar tests).
- Soporte de tool calling / function calling: emite una llamada a herramienta JSON por turno.
- Razonamiento multi-paso limitado a un máximo de 10 pasos de agente en la evaluación publicada.
- Capacidades conversacionales heredadas de la instrucción de Qwen2.5-Coder-7B-Instruct.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reparación automática de bugs en CI/CD: el modelo puede integrarse en un pipeline que, ante un test fallido, ejecute el agente en bucle para leer el código, aplicar un parche y reejecutar la suite, aprovechando que la recompensa de entrenamiento se alinea con el criterio de éxito de los tests.
- Mantenimiento de repositorios heredados: dado su entrenamiento en tareas de reparación de un solo punto de fallo sintético, es adecuado para corregir errores localizados en proyectos con cobertura de tests razonable.
- Asistente de desarrollo en local: con el GGUF Q4_K_M de aproximadamente 4,7 GB, puede desplegarse en un portátil con GPU de consumo mediante Ollama o LM Studio para tareas de depuración interactiva sin conexión a la nube.
- Automatización de triaje de incidencias: el modelo puede recibir el mensaje de error de un test y generar un plan de edición estructurado en llamadas a herramientas JSON, que un harness externo ejecuta y valida.
- Generación de parches verificables en entornos con tests: al estar entrenado para restaurar los tests originales antes de validar, encaja en flujos donde el parche debe superar la suite existente sin modificarla.
- Evaluación comparativa de agentes de código: sirve como referencia open-weight de 7B con licencia Apache-2.0 y builds GGUF oficiales para experimentos reproducibles en llama.cpp.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de 120 tareas de dxcode-mend (3 proyectos no vistos en entrenamiento), decodificación greedy, máximo 10 pasos de agente, servidos con llama.cpp:

| Modelo | Resueltas (de 120) | Tasa de exito |
|---|---|---|
| dxCode 7B antes del RL final (solo bootstrap) | 24 | 20,0 % |
| dxCode 7B, precision completa | 25 | 20,8 % |
| dxCode 7B, GGUF Q8_0 | 24 | 20,0 % |
| dxCode 7B, GGUF Q4_K_M | 28 | 23,3 % |

Progreso durante el entrenamiento sobre una muestra fija de 90 tareas del mismo split:

| Etapa | Resueltas (de 90) | Tasa de exito |
|---|---|---|
| Qwen2.5-Coder-7B-Instruct (base) | 5 | 5,6 % |
| + bootstrap, 400 tareas | 10 | 11,1 % |
| + RL, 400 tareas | 15 | 16,7 % |
| + bootstrap, 2.449 tareas | 20 | 22,2 % |
| + RL, 2.449 tareas (checkpoint liberado) | 27* | 30,0 %* |

\* El checkpoint liberado se eligió como el mejor de 11 sobre esa misma muestra, por lo que la puntuación es optimista; evaluado de forma independiente con llama.cpp queda en línea con el modelo de bootstrap.

El autor indica que las diferencias entre filas están dentro del ruido de ejecución (aproximadamente 2 a 3 tareas) y que la cuantización a 8 o 4 bits no supone pérdida medible de precisión. No se han publicado resultados en SWE-bench ni en otros leaderboards públicos; estas cifras no son comparables con SWE-bench.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa aproximadamente 4,7 GB, por lo que cabe en GPUs de consumo con 6-8 GB de VRAM; el Q8_0 requiere del orden de 8-9 GB; la precisión completa en safetensors demanda aproximadamente 16 GB en fp16.
- GPU recomendadas: para precisión completa, A100, H100 o RTX 4090; para cuantización 4 bits, cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070).
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M y Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server -hf iChancellorAI/dxCode-7B:Q4_K_M -c 8192`), Ollama (`ollama run hf.co/iChancellorAI/dxCode-7B:Q4_K_M`), LM Studio, Transformers y text-generation-inference (etiqueta `text-generation-inference` en el Hub).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Todos los modelos comparados son fine-tunes de 7B de Qwen2.5-Coder-7B-Instruct para reparación a nivel de repositorio. Las cifras de SWE-bench son resultados publicados por cada proyecto con su propio scaffold de agente y no constituyen una clasificación.

| Modelo | Licencia | Entrenamiento | GGUF en repo oficial | Resultado publicado (7B) |
|---|---|---|---|---|
| dxCode 7B | Apache-2.0 | Bootstrap con rejection sampling desde profesor abierto de 32B, después RL sobre resultados de tests | Si (Q8_0, Q4_K_M) | dxcode-mend test: 20,8 % (25/120); SWE-bench no evaluado |
| SWE-Dev-7B | MIT | SFT sobre trayectorias de agente + rejection fine-tuning | No | SWE-bench Verified 23,4 % (OpenHands) |
| SWE-agent-LM-7B | Apache-2.0 | SFT sobre trayectorias de SWE-agent generadas con Claude 3.7 Sonnet | No | SWE-bench Verified 15,2 %, Lite 11,7 % (SWE-agent) |
| SWE-Gym OpenHands-7B-Agent | No indicada en la model card | Rejection-sampling fine-tuning sobre 491 trayectorias | No | SWE-bench Verified 10,6 %, Lite 10,0 % (OpenHands) |
| Qwen2.5-Coder-7B-Instruct (base) | Apache-2.0 | Instruction tuning | No | Sin cifra SWE-bench publicada; muestra dxcode-mend: 5,6 % (5/90) |

## Limitaciones y advertencias

- Las métricas publicadas proceden de un benchmark propio (dxcode-mend) con fallos sintéticos de un solo punto y no son comparables con SWE-bench ni con otros leaderboards públicos.
- El checkpoint liberado fue seleccionado como el mejor de 11 checkpoints sobre la misma muestra de evaluación, por lo que la cifra de 30,0 % es optimista; la evaluación independiente con llama.cpp queda en línea con el modelo de bootstrap.
- La ronda final de reinforcement learning no aportó una ganancia medible sobre el modelo de bootstrap dentro del ruido de ejecución (2 a 3 tareas).
- El dataset dxcode-mend no es público, lo que dificulta la reproducción externa de los resultados.
- La evaluación se limita a 10 pasos de agente por tarea; tareas que requieran más pasos quedan fuera del alcance medido.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinación: no cuantificado en la informacion proporcionada; al ser un modelo de generación de código, existe riesgo de parches que compilen pero no corrijan la causa raíz si el harness no valida con tests.
- Idiomas: solo inglés y código; no se documenta soporte multilingüe conversacional.
- Restricciones de licencia: Apache-2.0 permite uso comercial y de investigación; no se indican restricciones adicionales.
- En producción, el modelo emite una llamada a herramienta JSON por turno, por lo que requiere un harness externo que ejecute comandos, lea y edite ficheros y reejecute tests; no es un modelo autónomo sin infraestructura de agente.

## Enlaces

- Hugging Face: https://huggingface.co/iChancellorAI/dxCode-7B
- Pagina de producto: https://www.ichancellors.com/dxcode
- iChancellor's AI: https://www.ichancellors.com
- Todos los modelos del autor: https://huggingface.co/iChancellorAI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset dxcode-mend (no publico): https://huggingface.co/datasets/iChancellorAI/dxcode-mend
- SWE-Dev-7B: https://huggingface.co/zai-org/SWE-Dev-7B
- SWE-agent-LM-7B: https://huggingface.co/SWE-bench/SWE-agent-LM-7B
- SWE-Gym OpenHands-7B-Agent: https://huggingface.co/SWE-Gym/OpenHands-7B-Agent
- Paper SWE-Dev (arXiv:2506.07636): https://arxiv.org/abs/2506.07636
- Paper SWE-smith (arXiv:2504.21798): https://arxiv.org/abs/2504.21798
- Paper SWE-Gym (arXiv:2412.21139): https://arxiv.org/abs/2412.21139
