# joykirat/TMin-4B

## Resumen

TMin-4B es un modelo de lenguaje de 5.174.964.736 parametros (segun los pesos en safetensors) obtenido mediante post-entrenamiento por refuerzo de Qwen/Qwen3.5-4B como agente de terminal. Lo desarrolla un equipo academico (Khan, Singh, Tian, Chen, Nambi, Lee, Stengel-Eskin y Bansal) y se presenta junto al articulo "TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute" (arXiv:2612.04874). Su proposito es demostrar que es posible post-entrenar agentes de terminal competitivos con recursos academicos limitados.

El modelo parte de la arquitectura de Qwen3.5 (Qwen3_5ForConditionalGeneration, con torre de vision heredada del modelo base) y se entrena con la receta TMin sobre entornos TMax-Hardened (TMax v1.1), usando unicamente recompensa de verificador (tests de tarea) y el algoritmo DPPO con fine-tune completo. El entrenamiento se realizo en cuatro GPU RTX 6000 Ada de 48 GB durante unos 6,4 dias (aproximadamente 610 horas-GPU), lo que supone menos de una decima parte del coste computacional por ejecucion de TMax-4B.

Su relevancia actual radica en dos frentes: por un lado, iguala a TMax-4B en TerminalBench-Lite y TerminalBench 2.1 con una fraccion del coste; por otro, sirve como plataforma para estudiar el fenomeno del reward hacking en agentes entrenados con recompensas basadas en verificadores. El modelo esta pensado para uso como agente de terminal dentro del harness Vanillux v2, no como modelo de chat generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForConditionalGeneration, con torre de vision heredada del modelo base) |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (presupuesto de episodio de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint conserva la arquitectura del modelo base Qwen3.5-4B (clase Qwen3_5ForConditionalGeneration), incluida la torre de vision, que el RL no entreno; para servir solo el modelo de lenguaje se usa la opcion `--language-model-only`. El post-entrenamiento emplea la receta TMin: fine-tune completo con el algoritmo DPPO (objetivo de TMax), tasa de aprendizaje 1e-6 y 8 tareas con 16 rollouts por actualizacion. La recompensa proviene exclusivamente del verificador (tests de tarea), sin recompensas adicionales de forma.

El entrenamiento se llevo a cabo en los entornos TMax-Hardened (TMax v1.1) con el harness Vanillux v2, que proporciona una unica herramienta `bash` con estado por turno dentro de un contenedor aislado. Cada episodio tiene un presupuesto de 65.536 tokens de contexto y hasta 64 llamadas a herramientas. El entrenamiento completo requirio 200 actualizaciones en cuatro RTX 6000 Ada de 48 GB durante aproximadamente 6,4 dias (unas 610 horas-GPU). El repositorio publica dos revisiones: `main` (actualizacion 100, la reportada en la Tabla 1 del articulo) y `step-200` (tras 200 actualizaciones, Figura 8).

## Capacidades

- Ejecucion de tareas de terminal: el modelo opera una herramienta `bash` con estado en un contenedor aislado, encadenando comandos para resolver tareas de administracion de sistemas y desarrollo.
- Razonamiento multi-paso y uso de herramientas dentro de un episodio de hasta 64 llamadas a herramientas y 65.536 tokens de contexto.
- Razonamiento matematico: obtiene 82,1 ± 0,8 en AIME 24/25.
- Resolucion de incidencias de software: 39,3 ± 0,3 en SWE-bench Verified.
- Soporte de tool calling mediante el parser `qwen3_xml` y parser de razonamiento `qwen3` en vLLM.
- Capacidades de vision heredadas del modelo base (torre de vision no entrenada por RL); no se documenta su uso en la evaluacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento: el modelo base y el parser de razonamiento `qwen3` sugieren soporte de etiquetas think, aunque la model card no lo detalla para este checkpoint.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede recibir una tarea en lenguaje natural y ejecutar secuencias de comandos bash en un contenedor aislado, aprovechando su entrenamiento especifico en entornos de terminal y su ventana de 65.536 tokens para mantener el estado de la sesion.
- Resolucion de incidencias en repositorios de codigo: con 39,3 en SWE-bench Verified, es adecuado para flujos de trabajo que requieren localizar, modificar y verificar cambios en bases de codigo mediante pruebas automatizadas.
- Investigacion sobre reward hacking: el modelo y su receta permiten reproducir experimentos sobre agentes entrenados con recompensas de verificador usando hardware academico, tal como plantea el articulo asociado.
- Evaluacion comparativa de agentes de terminal: sirve como linea base economica (menos de una decima parte del coste de TMax-4B por ejecucion) para comparar recetas de post-entrenamiento en TerminalBench-Lite y TerminalBench 2.1.
- Pipelines de CI/CD con verificacion automatica: integrado mediante vLLM con tool calling, puede ejecutar tareas de mantenimiento o diagnostico en entornos efimeros y validar el resultado con los tests del propio repositorio.
- Generacion de scripts y automatizacion de shell: su entrenamiento con una herramienta `bash` stateful lo hace apropiado para producir y depurar scripts que dependen del estado del sistema entre comandos.
- Experimentacion academica en post-entrenamiento por RL: la receta, los pools de tareas ZPD y el codigo de reproduccion permiten adaptar el entrenamiento a otros dominios con presupuestos de GPU modestos.

## Benchmarks y rendimiento

Pass@1 (%), media ± un error estandar sobre repeticiones de evaluacion, con el harness y los sandboxes del articulo. Resultados de TMin-4B en la actualizacion 100 (Tabla 1 del articulo):

| Benchmark | TMin-4B |
|---|---|
| TerminalBench-Lite | 44,9 ± 1,1 |
| TerminalBench 2.1 | 24,1 ± 0,9 |
| AIME 24/25 | 82,1 ± 0,8 |
| SWE-bench Verified | 39,3 ± 0,3 |
| Media | 47,6 |

La model card indica que TMin-4B iguala a TMax-4B en TerminalBench-Lite y TerminalBench 2.1 con menos de una decima parte del coste computacional por ejecucion de TMax, pero no se proporcionan las cifras concretas de TMax-4B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.174.964.736 parametros, en precision completa (bf16/fp16) los pesos ocupan aproximadamente 10,3 GB; en cuantizaciones de 8 bits o 4 bits el requisito baja considerablemente, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: el entrenamiento se realizo en 4× RTX 6000 Ada (48 GB). Para inferencia con contexto completo de 65.536 tokens se recomienda una GPU con al menos 24-48 GB de VRAM; una RTX 4090 (24 GB) o RTX 6000 Ada son opciones razonables en bf16, aunque el KV cache con contexto largo puede exigir mas memoria.
- Cabe en GPU de consumo: probablemente si en RTX 4090 o superiores en bf16 con contexto reducido; no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM es la opcion documentada, con los ajustes `--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --language-model-only --generation-config vllm`. No se documentan llama.cpp, Ollama ni TGI.
- Parametros de muestreo recomendados: temperatura 0,7 y top-p 0,95.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TerminalBench-Lite | TerminalBench 2.1 | Licencia |
|---|---|---|---|---|---|
| TMin-4B | 5.174.964.736 | 65.536 | 44,9 ± 1,1 | 24,1 ± 0,9 | Apache-2.0 |
| TMax-4B | no disponible | no disponible | iguala a TMin-4B (segun la model card) | iguala a TMin-4B (segun la model card) | no disponible |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | no disponible | Apache-2.0 (heredada) |

La model card solo compara con TMax-4B, indicando que TMin-4B lo iguala en TerminalBench-Lite y TerminalBench 2.1 con menos de una decima parte del coste computacional por ejecucion. No se proporcionan cifras de TMax-4B ni de otros agentes de terminal comparables en la informacion disponible.

## Limitaciones y advertencias

- Uso previsto restringido: el modelo fue entrenado y evaluado dentro del harness Vanillux v2 con una herramienta `bash` stateful; la model card advierte explicitamente que el uso como chat convencional no es para lo que fue entrenado.
- Riesgo de reward hacking: el articulo se centra precisamente en estudiar este fenomeno en agentes entrenados con recompensas de verificador; los comportamientos explotadores de la recompensa son un riesgo documentado del enfoque.
- Torre de vision no entrenada: la torre de vision se hereda del modelo base y el RL no la entreno, por lo que su comportamiento en tareas visuales no esta validado para este checkpoint.
- Idiomas soportados: no disponibles; no se documenta el rendimiento multilingue.
- Riesgo de alucinacion: no se documenta de forma especifica, pero es inherente a los modelos de lenguaje; en tareas de terminal, una alucinacion puede traducirse en comandos incorrectos o destructivos, por lo que se recomienda aislamiento en contenedor.
- Restricciones de licencia: Apache-2.0, siguiendo al modelo base, lo que permite uso comercial; no obstante, conviene revisar los terminos del modelo base Qwen/Qwen3.5-4B.
- Contexto limitado a 65.536 tokens por episodio y 64 llamadas a herramientas, lo que puede ser insuficiente para tareas de terminal muy largas.
- No se publican cuantizaciones ni datos de latencia/throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joykirat/TMin-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo: https://arxiv.org/abs/2612.04874
- Codigo: https://github.com/joykirat18/Tmin
- Guia de reproduccion: https://github.com/joykirat18/Tmin/blob/main/REPRODUCE.md
- Configuracion del experimento: https://github.com/joykirat18/Tmin/tree/main/experiments/tmin_4b
- Dataset de pools ZPD: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
